# Reconstructing a real football highlight as synced 3D motion (methods, tools, accuracy)

Research date: 2026-12-29. Scope: turning a 10-20 s single-camera broadcast clip (2005-era SD) into camera + player + ball motion for our own renderer. "Analysis tool" below means a model that only *measures* the original video. None of the recommended tools generate images or video.

Labels used: **[source]** = from a cited page. **[our check]** = measured from our container on 2026-12-29. **[our simulation]** = small synthetic test run for these notes, not a published result. **[inference]** = our reasoning.

## 0. Which pipeline should we use? (ranked)

### Takeaway
Use a hand-assisted pipeline: mark pitch lines in about every 5th-10th frame, solve one camera per camera position with bundle adjustment, place players by foot contact, start poses from a commercial-safe CPU pose model, correct key poses by hand, and fit the ball by physics between contact frames. Fully automatic pipelines are not accurate enough alone: the best published single-camera soccer results still have a world position error of about 13-32 cm on 1080p footage with GPU models.

### Cited Findings
- FIFA's 2026 challenge report "SMART" (1080p, 50 fps, camera intrinsics and first-frame camera pose given): 0.324 m global joint error and 0.054 m local joint error on the test set. The author states camera tracking is "the primary bottleneck" — [SMART, arXiv 2605.31551](https://arxiv.org/html/2605.31551)
- Placing players with only "lowest foot pixel meets the pitch plane" gave 48.6 cm root error. A small temporal network cut it to 10.1 cm (13.2 cm world joint error) — [Field Converter, arXiv 2609.10498](https://arxiv.org/pdf/2609.10498)
- The dataset builders at ETH/FIFA did not rely on automatic calibration either: they hand-picked field markings in a few frames per clip with commercial software, which tracked the rest, and then refined the result — [WorldPose paper](https://arxiv.org/html/2501.02771v2)

### Inferences
**Rank 1 (recommended): hand-assisted, CPU only, licences safe for a monetised channel**

| Step | What to do | Tool | Licence | CPU on our machine |
|---|---|---|---|---|
| 1 | Get the best source; keep 50 fields/s if the file is still interlaced; list cuts and contact frames | ffmpeg `bwdif=send_field`, hand labels | ffmpeg | yes |
| 2 | Camera per frame: pitch lines + goal frame marked by hand in keyframes, background point tracks between frames, one shared camera centre, bundle adjustment | OpenCV + SciPy (or pyceres) | Apache-2.0 / BSD | yes |
| 3 | Player boxes and 2D joints | rtmlib (YOLOX + RTMPose 26-joint with feet) | Apache-2.0 | yes |
| 4 | First-guess 3D pose | InstantHMR `medium-commercial` ONNX, or lift RTMPose 2D with our own IK skeleton | SAM License / own | yes (speed not measured) |
| 5 | Hand-correct key poses in an overlay tool; lock feet during contact; IK | our own web tool | own | yes |
| 6 | Ball: physics segments between contact frames | SciPy | BSD | yes |
| 7 | Fill unseen parts (off-screen or tiny players, idle, run cycles) | CMU mocap, 100STYLE | free / CC BY 4.0 | yes |
| 8 | Re-render with the solved camera, overlay on the original, report the sync metrics in section 5 | our renderer | own | yes |

**Rank 2: same, plus automatic calibration (PnLCalib) as first guess.** Weights are CC BY 4.0, but they sit on GitHub Releases, which our container refused (see section 1).

**Rank 3: GPU route (SAM 3D Body, optionally Field Converter).** Better poses, but needs a GPU elsewhere and a manual access request that asks for personal details.

**Not recommended for a monetised channel:** GVHMR, WHAM, TRAM, 4DHumans, SMPLest-X, BroadTrack, LAFAN1, Bandai Namco motions (licence reasons in sections 2 and 7).

### Gaps
- No published end-to-end accuracy exists for 2005-era SD broadcast footage. All soccer figures found are from 720p to 1080p or better.

## 1. Camera calibration per frame

### Takeaway
Automatic methods reach a median of about 2-3 px on 1080p, or about 0.2-0.4 m on the pitch. With only one or two lines visible, single-frame solving fails; a shared camera centre plus background tracking between frames fixes this.

### Cited Findings
Automatic methods (all are analysis tools):

| Method | Result | Code licence |
|---|---|---|
| PnLCalib (extension of "No Bells, Just Whistles") | Pitch projection error 0.23 m mean / 0.20 m median (TS-WorldCup), 0.60 / 0.42 m (WC14); 78.7% of markings within 5 px on SoccerNet-2023 — [paper](https://arxiv.org/html/2404.08401v5) | Code GPL-2.0-or-later, weights CC BY 4.0, commercial use allowed — [README](https://raw.githubusercontent.com/mguti97/PnLCalib/main/README.md) |
| BroadTrack (tracks over time) | 5.02 px mean, 2.37 px median on 1080p; 56.9% of markings within 5 px — [paper](https://arxiv.org/html/2412.01721v1) | Non-commercial research only — [LICENSE](https://raw.githubusercontent.com/evs-broadcast/BroadTrack/main/LICENSE) |
| NBJW, same 1080p test | 10.28 px mean — [BroadTrack paper](https://arxiv.org/html/2412.01721v1) | GPL-2.0 — [LICENSE](https://raw.githubusercontent.com/mguti97/No-Bells-Just-Whistles/main/LICENSE) |
| TVCalib, same 1080p test | 12.4 px mean — [BroadTrack paper](https://arxiv.org/html/2412.01721v1) | MIT — [LICENSE](https://raw.githubusercontent.com/MM4SPA/tvcalib/main/LICENSE) |

- Lens distortion matters: adding one radial term raised BroadTrack's 5 px score from 42.1% to 54.1% — [BroadTrack](https://arxiv.org/html/2412.01721v1)
- Frame-by-frame solving is unstable: the camera position estimated by NBJW travelled up to 20 m within one sequence — [BroadTrack](https://arxiv.org/html/2412.01721v1)
- A TV camera on a tripod is not a perfect fixed point; its focal point shifts with zoom. A fixed centre still gave 5.39 px against 5.02 px with the full tripod model — [BroadTrack](https://arxiv.org/html/2412.01721v1)
- If the camera base (position and base rotation) is known, two point matches are enough per frame to solve pan, tilt and focal length — [Two-point method](https://arxiv.org/html/1801.09005)
- PTZ-SLAM tracked a 720p soccer clip from one reference frame with 0.08° pan and 0.08° tilt error. The human annotations used as truth had about 2 px error themselves — [PTZ SLAM](https://ar5iv.labs.arxiv.org/html/1907.08816)
- Optical-flow camera tracking reached 0.041-0.043° rotation error on World Cup clips. Classic Lucas-Kanade tracking (0.043°) was almost as good as the neural RAFT tracker (0.041°), so no GPU is needed for this step — [SMART](https://arxiv.org/html/2605.31551)
- In the 2025 FIFA challenge, improving only the camera cut one team's error score from 5.23 to 1.62. Steps: field-line points instead of players, global re-anchoring against drift, smoothing, and line refinement — [Xarles et al.](https://g3p-workshop.github.io/assets/pdfs/solution-arturxarles.pdf). (The table header says "Global MPJPE"; it may be the combined challenge score, so use it as a relative change only.)
- "Soccer on Your Tabletop" used four hand-marked points in the first frame, then tracked the lines frame to frame — [paper](https://arxiv.org/html/1806.00890)
- PnLCalib takes 164-439 ms per frame depending on settings, with the network on an RTX 2080 Ti and the optimisation on a Xeon CPU — [paper](https://arxiv.org/html/2404.08401v5)

### Inferences
Suggested hand-assisted procedure [inference]:
1. Mark 5-10 points along each visible line (box, 6-yard box, goal line, touchline, circle) plus goalposts and crossbar in keyframes about every 5-10 frames, and denser during fast pans or zooms.
2. Track static background points (stands, ad boards, line corners) between neighbouring frames with Lucas-Kanade, masking players out.
3. Solve everything at once: one camera centre per physical camera, and pan, tilt, roll, focal length per frame, plus one distortion value. Use a robust loss.
4. Goalposts and crossbar are the only common off-ground reference, so always include them when visible.

[our simulation] Synthetic 720x576 penalty-area view, camera 20 m high, ~70-90 m away, no lens distortion, perfect pitch dimensions. Median pitch-position error:

| Marking noise 1 px | Frames with many lines | Frames with only 2 lines |
|---|---|---|
| Each frame solved alone | 0.08 m | 3.81 m |
| Shared camera centre | 0.04 m | 1.46 m |
| Shared centre + 12 background tracks per frame pair | 0.04 m | 0.05 m |

With 2 px noise the last row becomes 0.08 m and 0.09 m. Real footage will be worse (blur, distortion, interlace). The ranking of the three approaches is the useful part, not the absolute numbers.

[inference, geometry only] What one pixel means at 720 px wide, camera 20 m high and 75 m away:

| View width | Player height | Ball | 1 px sideways | 1 px of foot height = depth error |
|---|---|---|---|---|
| ~26 m (tight) | 49 px | 6 px | 4 cm | 14 cm |
| ~47 m (medium) | 27 px | 3 px | 7 cm | 25 cm |
| ~62 m (wide) | 21 px | 2.5 px | 9 cm | 32 cm |

Depth errors are the weak direction, but they point along the original camera's line of sight. If we render from the solved original camera, they barely show. They become visible in new camera angles.

[our check] Reachable from the container: PyPI, npm, arXiv, raw.githubusercontent.com. `github.com` release downloads returned 403, so the PnLCalib weights cannot be fetched unless that repository is enabled for the session. No Hugging Face mirror was found by a name search.

### Gaps
- No published accuracy for hand-assisted calibration on SD footage.
- PnLCalib's network speed on a 4-core CPU is not published.
- Real pitch length and width vary by stadium. The match venue's 2005 size must be looked up. The penalty box, goal and circle sizes are fixed by the laws of the game.

## 2. Players: tracking and 3D pose

### Takeaway
RTMPose (2D) runs on CPU with a clean licence. For 3D, the only ungated, CPU-capable model with a licence that fits a monetised channel is InstantHMR `medium-commercial`. Most famous 3D pose systems depend on the SMPL body model, whose free licence forbids commercial use.

### Cited Findings
**2D (analysis tools)**
- rtmlib runs RTMPose/ViTPose with only numpy, OpenCV and onnxruntime, supports `device='cpu'`, and includes 26-joint body models with feet. Apache-2.0 — [rtmlib README](https://raw.githubusercontent.com/Tau-J/rtmlib/main/README.md)
- RTMPose-m: 75.8% AP on COCO at 90+ fps on an Intel i7-11700 CPU (pose network only, one person per run) — [RTMPose paper](https://arxiv.org/abs/2303.07399v2)
- Pose accuracy drops quickly for people who are small in the image — [Hardy et al. 2022](https://www.scitepress.org/PublishedPapers/2022/108637/108637.pdf). One model fell from 75.1 to 48.5 AP when its input shrank from 256x192 to 64x64 — [SimDR paper](https://arxiv.org/pdf/2107.03332v2) (figure read from a search extract)

**3D**

| Tool | Accuracy | Hardware | Licence for our use |
|---|---|---|---|
| InstantHMR `medium-commercial` | 47.5 mm (3DPW), 68.3 mm (EMDB), aligned error — [README](https://raw.githubusercontent.com/mohamdev/InstantHMR/main/README.md) | ONNX, has a `cpu` option | SAM License; other sizes are marked non-commercial |
| SAM 3D Body (Meta) | 54.8 mm MPJPE on 3DPW — [Fast SAM 3D Body paper](https://arxiv.org/html/2603.15603v1) | about 0.8 frames/s on an RTX 6000 Ada (same source); no CPU figure | [SAM License](https://raw.githubusercontent.com/facebookresearch/sam-3d-body/main/LICENSE): royalty-free, no non-commercial clause. The body model MHR is [Apache-2.0](https://raw.githubusercontent.com/facebookresearch/MHR/main/LICENSE) |
| Field Converter (world placement only) | root error 48.6 → 10.1 cm — [paper](https://arxiv.org/pdf/2609.10498) | 1.3 M parameters; expects 50 fps and calibrated cameras | Code [Apache-2.0](https://raw.githubusercontent.com/KhanSimon/field_converter/main/LICENSE), weights tagged MIT on [Hugging Face](https://huggingface.co/KhanSimon/field_converter). Trained on WorldPose, which was released for academic research |
| GVHMR | not compared here | GPU | Commercial use only for health and activity features; "animation production for entertainment" is explicitly not licensed — [LICENSE](https://raw.githubusercontent.com/zju3dv/GVHMR/main/LICENSE) |
| WHAM | foot sliding 4.4 mm; 8.8 fps on an A100 — [paper](https://arxiv.org/html/2312.07531) | GPU | Code [MIT](https://raw.githubusercontent.com/yohanshin/WHAM/main/LICENSE), but needs SMPL files behind registration — [README](https://raw.githubusercontent.com/yohanshin/WHAM/main/README.md) |
| 4DHumans, TRAM | 4DHumans 116.5 mm aligned error on World Cup footage — [WorldPose](https://arxiv.org/html/2501.02771v2) | GPU | Code MIT ([4DHumans](https://raw.githubusercontent.com/shubham-goel/4D-Humans/main/LICENSE.md), [TRAM](https://raw.githubusercontent.com/yufu-wang/tram/main/LICENSE)); SMPL-based output |
| MotionBERT | not checked | not checked | [Apache-2.0](https://raw.githubusercontent.com/Walter0807/MotionBERT/main/LICENSE) |

- SMPL free licence: "Any other use, in particular any use for commercial purposes, is prohibited." Non-commercial research, education and artistic projects are allowed; paid licences come from Meshcapade — [SMPL licence](https://smpl.is.tue.mpg.de/modellicense.html)
- General "global motion" systems fail on football: GLAMR was off by 18.9 m and SLAHMR by 8.3 m on World Cup footage, mostly from wrong relative positions between players and bad camera estimates on plain grass — [WorldPose](https://arxiv.org/html/2501.02771v2)
- Fixing the lowest foot to the pitch cut world error by 44 mm and local error by 12 mm, but it breaks for airborne and diving players — [SMART](https://arxiv.org/html/2605.31551)
- For airborne players, foot-ray placement error rose from about 46 cm to almost 1 m — [Field Converter](https://arxiv.org/pdf/2609.10498)
- A learned smoother blurred fast actions and made the score worse; a narrow Gaussian filter was used instead — [SMART](https://arxiv.org/html/2605.31551)
- Automatic tracking with identities is still weak: the 2024 SoccerNet Game State winner scored 63.8 out of 100 (GS-HOTA) — [From Broadcast to Minimap](https://arxiv.org/html/2504.06357v1). The SoccerNet code is GPL-3.0 — [LICENSE](https://raw.githubusercontent.com/SoccerNet/sn-gamestate/main/LICENSE)
- "Soccer on Your Tabletop" does not reconstruct the ball and assumes players never jump — [paper](https://arxiv.org/html/1806.00890)

**Hosting and size [our check]**

| File | Size | Host | Reachable |
|---|---|---|---|
| RTMPose-m 26 joints | 52 MB | download.openmmlab.com | yes |
| RTMPose-x 26 joints | 186 MB | download.openmmlab.com | yes |
| YOLOX-m person detector | 94 MB | download.openmmlab.com | yes |
| RTMW3D-x (133 joints, 3D) | 369 MB | Hugging Face | yes |
| InstantHMR medium-commercial | 83-129 MB | Hugging Face, not gated | yes |
| MediaPipe Pose heavy | 31 MB | storage.googleapis.com | yes |
| SAM 3D Body | 2.1 GB per a [mirror page](https://huggingface.co/embedl/sam-3d-body) (search extract) | Hugging Face, manual approval; form asks name, birth date, country, affiliation | needs the user |

Python 3.13 wheels exist on PyPI for torch, OpenCV, pyceres, pycolmap, rtmlib and MediaPipe. onnxruntime 1.29 is already installed. Hugging Face rate-limited us after repeated API calls.

### Inferences
- For a 10-20 s clip, hand-assign player identities instead of trusting automatic tracking.
- In SD wide shots a player is about 20-50 px tall. Treat automatic poses as a first guess for hips, knees and feet only. Expect arms, head direction and the kicking foot to need hand work.
- Give full pose work to the 4-8 players who matter. Others need a correct path and speed plus a matching run cycle.
- Apply foot contact as a per-foot, per-frame label (left, right, none). For airborne phases, fit a gravity arc for the hips between take-off and landing.
- InstantHMR's README lists Python 3.10-3.12. The ONNX file should load directly in our onnxruntime on 3.13, but we did not test this.

### Gaps
- No CPU timing on our machine was measured (task was web research only). No published CPU timing was found for SAM 3D Body.
- No source reports soccer pose accuracy for players 20-50 px tall.
- Training-data restrictions behind the Apache-2.0 RTMPose weights were not examined.

## 3. Ball: 3D path from one camera

### Takeaway
Do not estimate ball depth from its size in SD. Split the path at contact frames and fit physics between known 3D contact points, including air drag and spin.

### Cited Findings
- A 10% error in ball size causes about 6-14 m of 3D error; a centre shift of 2% of the image diagonal causes about 0.6-1.6 m — [SoccerNet-v3D](https://arxiv.org/html/2504.10106v1)
- The best size-based baseline had 4.2 m average error — [SoccerNet-v3D](https://arxiv.org/html/2504.10106v1)
- A physics filter with player contacts put the ball within 0.5 m in 59% of frames and within 1 m in 66%, at 53 fps on one CPU core. The source video was 6144x3240, truth came from four cameras, and no code release is mentioned — [Yandex 2025](https://arxiv.org/html/2506.07981v1)
- That model uses gravity and bounces only, no spin — [Yandex 2025](https://arxiv.org/html/2506.07981v1)
- WASB, a sports ball detector, is MIT-licensed — [LICENSE](https://raw.githubusercontent.com/nttcom/WASB-SBDT/main/LICENSE.md)

### Inferences
[our simulation] A 0.85 s shot (about 23 m/s) and a 1.7 s cross, SD camera as in section 1, camera assumed perfect, ball clicked by hand each frame with 1-2 px noise, true path with drag and random spin:

| Fit | Average 3D error (median of 30 runs) |
|---|---|
| Gravity only, no contact points | 5.1-8.1 m |
| Gravity + drag + spin | 0.5-1.2 m |
| Same, start point known to 15 cm | 0.4-1.4 m |
| Same, start **and** end points known to 15 cm | 0.06-0.10 m |

So the end contact (net, post, keeper's glove, head, bounce) is the most valuable input. For a goal, the ball crosses a known plane inside a frame of known size (7.32 x 2.44 m), which pins the end point well.

Procedure: hand-click the ball in every frame, using the ends of the blur streak for direction; mark every contact frame; take ground contacts from the pitch plane and body contacts from the player's posed foot or head; then fit segment by segment. While dribbling, tie the ball to the pitch plane and the foot.

### Gaps
- No open-source football ball-physics fitter with a clear licence was found. We would write it (small SciPy script).

## 4. Hand-assisted work: how professionals do it and how long it takes

### Takeaway
Professionals calibrate from a few hand-marked frames and then track. No source gives a time per second for football recreations; general animation figures suggest full hand-keying of a 15 s clip would take weeks for one person.

### Cited Findings
- Broadcast calibration software lets the operator pick field markings in a few frames per clip and tracks the rest — [WorldPose](https://arxiv.org/html/2501.02771v2)
- An older LiberoVision product (now Vizrt) claimed 3D on-air analysis "in as little as 30 seconds" (vendor claim, search extract) — [NextTV](https://nexttv.com/news/ibc-vizrt-and-liberovision-demo-new-playbook-48624)
- Game animators commonly report 5-10 s of animation per day, 25-50 s per week (blog, conversations with studios) — [Animator Island](https://www.animatorisland.com/how-fast-should-you-animate/)
- 2D rotoscoping: an animator quoted by Adobe estimated 5-10 hours for a 5-second clip — [Adobe](https://www.adobe.com/creativecloud/video/discover/rotoscoping-animation)
- One VFX studio advertises camera tracks in 1-3 business days per shot — [FXiation](https://fxiation-digitals-vfx.pages.dev/services/matchmove)
- Google DeepMind's 2026 recreation of Pelé's lost goal used about 3,600 historical images, eyewitness interviews, a stunt player filmed on the real pitch, and generative video. It reports no accuracy figures or duration. The generative part does not fit our rule — [Google](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/reconstructing-peles-lost-goal/)
- A Spanish Blender tutorial recreates one play as an 8 s, 24 fps scene with IK rigs, but gives no tracking or timing method — [foro3d](https://foro3d.com/articulo/recreacion-blender-jugada-yeremay.html)

### Inferences
- 15 s x 6 key players = 90 character-seconds. At 5-10 s per day that is about 9-18 animator-days by hand. Automatic first-guess poses should cut this, but no source gives the saving.
- Efficient order: camera → feet and hip path → contact frames → ball → key poses at contacts (plant, strike, follow-through, save, landing) → in-between poses → arms and head → background players.
- Key poses roughly every 4-6 frames for hero players, and every frame within about 5 frames of a strike.
- An alternative is to film ourselves acting the kick or save from the same angle, extract that motion, and retime it to the contact frames.

### Gaps
- No verified time per second for football-specific rotomation. No description of how the benchmark channel or other PES-style recreators work was found.

## 5. Measuring and reporting sync quality

### Takeaway
Report six numbers per shot: line reprojection error, joint accuracy, event timing, foot sliding, ball reprojection, and cut timing. Back them with an overlay video and a side-by-side.

### Cited Findings
- SoccerNet's standard camera metric JaC@t counts a pitch marking as correct only if all its points are within t pixels of the projected line: TP/(TP+FN+FP). The main threshold is 5 px — [sn-calibration README](https://raw.githubusercontent.com/SoccerNet/sn-calibration/main/README.md)
- Global MPJPE is joint error in world position; local MPJPE is the same after removing the hip position — [SMART](https://arxiv.org/html/2605.31551)
- Foot sliding = movement of the foot while it is in ground contact, which should be zero — [WHAM](https://arxiv.org/html/2312.07531)
- Precise event-spotting research uses tolerances of 0-2 or 1-5 frames — [survey](https://arxiv.org/html/2505.03991v2)
- 576i European TV carries 50 fields and 25 frames per second — [Wikipedia](https://en.wikipedia.org/wiki/576i). ffmpeg's `bwdif` can output one frame per field (`send_field`) or per frame — [filter docs](https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/bwdif.html)

### Inferences
Proposed pass marks (ours, not an industry standard), at 720x576:

| Check | How | Pass mark |
|---|---|---|
| Camera | median distance of marked lines to projected lines, on frames **not** used in solving | ≤ 2 px median, ≤ 5 px for 95% |
| Joints | PCK: share of joints within 10% of the player's box height from hand labels | ≥ 90% for key players |
| Silhouette | overlap (IoU) of rendered and hand-drawn player masks in key frames | ≥ 0.7 |
| Events | frame difference for each touch, shot, bounce, save, net hit | 0 frames; 1 allowed if the frame is ambiguous |
| Ball | projected centre against clicked centre | ≤ 2 px median |
| Feet | slide per contact | ≤ 3 cm |
| Cuts | frame number of each camera cut | exact |

- Keep the original frame rate and time base: one source frame = one solved pose set. If a "PS2 60 fps" look is wanted, interpolate the solved curves, never retime events.
- True time resolution is 20 ms if 50 fields survive, 40 ms if the file is 25p. A web copy at 25/30 fps has usually lost the fields, and 25→30 conversion adds duplicate or blended frames. Remove those before labelling.
- Without 3D ground truth we can only prove sync in the original view. Say this openly: "2D match measured; depth estimated".
- Evidence to publish internally: 50% overlay, edge overlay (projected lines on the original), wipe or side-by-side, and an event table.

### Gaps
- No standard threshold for "looks synced" to viewers was found.
- No source on using crowd or ball sound to locate kick frames in football broadcasts was found.

## 6. Broadcast cuts and replays

### Takeaway
Calibrate each shot separately, reuse one camera centre per physical camera, and link the shots by contact events. Replays are the best way to fix depth and leg poses, but slow motion must be time-mapped first.

### Cited Findings
- SoccerNet-v3D pairs main-camera images with synchronised replay frames to triangulate the ball. It started from 12,764 multi-view sets and kept 4,297 after calibration filtering; replay views needed at least 1 m of camera displacement — [SoccerNet-v3D](https://arxiv.org/html/2504.10106v1)
- 3D human pose can be recovered from unsynchronised, uncalibrated wide-baseline cameras by using the 2D joints themselves as matching points — [Takahashi et al. 2018](https://openaccess.thecvf.com/content_cvpr_2018_workshops/papers/w34/Takahashi_Human_Pose_As_CVPR_2018_paper.pdf)
- Freely moving people can also calibrate and synchronise several cameras — [arXiv 2502.12546](https://arxiv.org/html/2502.12546v3)
- WorldPose's multi-camera reference itself has 8.0 cm global error against a Vicon system, so centimetre accuracy is not realistic from broadcast views — [WorldPose](https://arxiv.org/html/2501.02771v2)

### Inferences
- **Main wide shot:** the time master. All other shots map onto its clock.
- **Replay from another angle:** mark the same events (plant foot, strike, net hit, landing) in both. Fit `main_time = a × replay_time + b`, with a new `a` whenever the slow-motion speed changes. Two events give a solution; a third checks it.
- **Triangulation:** once both cameras are solved, intersect the rays for ball and joints at matched times. The best angle between views is near 90°, such as main camera plus behind-goal camera. Then re-project into the main view and keep that error small, because the main view is what viewers compare.
- **Goal-area replays:** the goal frame, 6-yard box and penalty box usually give enough structure to calibrate.
- **Celebration close-ups:** often no lines are visible, so exact world calibration is impossible. Solve the camera relative to the player instead (2D joints against a 1.8 m skeleton), place the player at a plausible pitch position, and check only the 2D overlay and cut timing.
- Reuse the same solved 3D scene for replays, as a game engine would. This also exposes 3D errors that the main view hides.

### Gaps
- No source combines unsynchronised broadcast replays with full 3D player pose in football.
- Slow-motion factors used by 2005 broadcasters were not found; measure them per clip.

## 7. Free motion-capture data

### Takeaway
CMU mocap and 100STYLE are the safest for a monetised channel. Mixamo is also allowed but needs an Adobe login. LAFAN1 and Bandai Namco are non-commercial.

### Cited Findings

| Dataset | Terms | Football content | Access |
|---|---|---|---|
| CMU Mocap | "free for use in research and commercial projects worldwide", as quoted from the CMU site in 2010 — [BVH README](https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/READMEFIRST.txt). Another quoted version allows commercial products but not reselling the data itself — [4TU](https://data.4tu.nl/datasets/0448aab2-3332-449f-a8e2-d208cb58c7df) | Soccer kicks in subjects 10 and 11 (6 clips seen in the index), many run/jog and turn clips — [index](https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/cmu-mocap-index-text.txt) | CMU site returned 503; the raw GitHub BVH copy is reachable [our check] |
| 100STYLE | CC BY 4.0, credit required; BVH at 60 fps; forward, backward and sidestep runs — [project page](https://www.ianxmason.com/100style/) | no ball actions | Zenodo, 1.47 GB zip [our check] |
| Mixamo | "royalty free for personal, commercial, and non-profit projects", including films and video games — [Adobe FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) | not verified | Adobe login (user step) |
| SoccerKicks | CC0 data, MIT code — [README](https://raw.githubusercontent.com/larocs/SoccerKicks/main/README.md) | 38 penalty and free-kick videos | Google Drive |
| LAFAN1 (Ubisoft) | CC BY-NC-ND 4.0: non-commercial, no derivatives — [licence](https://raw.githubusercontent.com/ubisoft/ubisoft-laforge-animation-dataset/master/license.txt) | – | not usable for us |
| Bandai Namco | CC BY-NC 4.0 — [README](https://raw.githubusercontent.com/BandaiNamcoResearchInc/Bandai-Namco-Research-Motiondataset/master/README.md) | – | not usable for us |
| Rohr free soccer pack | licence not stated in the article; about 3 minutes with dribbles, kicks and keeper saves — [80.lv](https://80.lv/articles/get-this-free-soccer-mocap-animation-pack-with-dribbles-juggling-more/) | yes | Gumroad; check terms first |

- The 4TU FBX conversion of CMU is labelled CC BY-NC 4.0, so avoid that copy — [4TU](https://data.4tu.nl/datasets/0448aab2-3332-449f-a8e2-d208cb58c7df)
- SoccerKicks is not real motion capture: its 3D poses were estimated from video with the HMMR model and stored with SMPL parameters — [README](https://raw.githubusercontent.com/larocs/SoccerKicks/main/README.md)

### Inferences
- Use mocap only for what the video does not show: far players, arm swing, idle and run cycles matched to the measured speed and step timing. Hero actions must follow the video.
- For SoccerKicks, use the joint positions rather than the SMPL parameters, and treat it as pose reference only, because its SMPL and source-video origin makes the CC0 label less certain.

### Gaps
- The current wording on the CMU site could not be read (site unavailable).
- No free, commercially licensed football set with tackles, headers, keeper dives and celebrations was confirmed.
