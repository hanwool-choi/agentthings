# PES5 / PES6 (Winning Eleven 9 / 10) on PlayStation 2: numeric visual specification

## 1. What are the output resolution, frame rate, aspect, and PS2 hardware limits that shape the image?

**How to read the evidence tags used in every section**

- **[DOC-F]**: stated as *verified* by a reverse-engineering project working on the PES6 PAL disc (its own tag is `[F]`). **[DOC-I]**: that project marks it as *inferred*. **[DOC-?]**: that project marks it as open.
- **[TOOL]**: from the manual or source of a community modding tool. It is lore, but written by people editing the real files.
- **[FORUM]**: fan claim, not checked.
- **[OBS]**: observed or measured for these notes on a public YouTube thumbnail. These are JPEG-compressed, usually emulated or upscaled, and often stretched from 4:3 to 16:9. Colours are ±10 per channel at best.
- Everything under "Inferences" is reasoning by the author of these notes, not a documented fact.
- No disc image, ROM or extracted asset was downloaded. The main source is a GPL-3.0 project, so use its facts and do not copy its code.

### Takeaway
Render at 512 px wide (512x448 NTSC or 512x512 PAL), 4:3, with per-vertex lighting only, 8-bit palettised bilinear textures and a 5:5:5 final frame softened by a half-line vertical blur. The best current measurement is that match play draws at full rate (50 images/s PAL) and only the pre-match entrance draws at half rate.

### Cited Findings

**Frame and output**
- PES6 PAL runs in interlaced field mode at **512x512, 50 Hz**; the NTSC mode is **512x448** interlaced. [DOC-F] [PHASE0_REPORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/PHASE0_REPORT.md), [GAME_INTERNALS](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- **Conflict:** an earlier log in the same project says the game "draws whole 512x448 frames". The live HUD vertical scale of 512/448 = 1.1429 on PAL supports 512 lines with 2D art authored for 448. [PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/main/docs/PHASE2_STATUS.md), [GAME_HUD](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_HUD.md)
- The projection is built for **4:3**: vertical scale = 640*H/(480*W). The PS2 game has no widescreen option; "Wide" is only a camera name. [DOC-F] [GAME_CAMERA](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_CAMERA.md), [PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/main/docs/PHASE2_STATUS.md)
- PES6 PAL offers a 60 Hz mode at boot. [DOC-F] [PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/main/docs/PHASE2_STATUS.md)

**Frame rate (conflicting sources)**
- Latest and most careful measurement: match interval = 1 vblank, **50 images/s PAL**; pre-match entrance interval = 2 vblanks, **25 images/s**. It was repeated with and without skipping the entrance and explicitly corrects the older note. [DOC-F] [GAME_INTERNALS §2.2](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- The older note in the same project says the match draws 25 fps PAL / 30 fps NTSC. [PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/main/docs/PHASE2_STATUS.md)
- The project adds that a real PS2 might fall to every second vblank when a frame exceeds 20 ms; its emulated CPU never misses the deadline, so this is not measured. [DOC-I] [GAME_INTERNALS §2.2](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- Game logic runs one step per vblank; PAL movement uses dt = 60/50 = 1.2. [DOC-F] [GAME_INTERNALS §2.2](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- [FORUM] One evoweb user says PES3-PES6 PC were direct PS2 ports that stutter at any refresh rate other than 60 Hz. [evoweb](https://evoweb.uk/threads/pes-6-pc-fps.57681/latest)

**Frame buffers, colour depth and softness**
- 3D is drawn into a 32-bit buffer (PSMCT32) with a **16-bit Z buffer**, then copied 1:1 into a **16-bit 5:5:5 display buffer (PSMCT16S)**. That gives 32 levels per channel, so banding is possible in skies, haze and dark areas. [DOC-F] [GAME_INTERNALS](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md), [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md)
- Both display circuits read that buffer one line apart and mix 50/50: a two-line **flicker filter**, i.e. a half-line vertical blur. [DOC-F] [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md)
- In 420 s of logging there were no shadow maps, bloom, blur chain or half-resolution post effects. [DOC-F] [GS_METAL](https://github.com/kilnan/pes6-recomp/blob/main/docs/GS_METAL.md), [PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/main/docs/PHASE2_STATUS.md)
- **Exception:** close-ups use a blurred background made from a **256x256, 16-bit copy of the scene** stretched over the screen. [DOC-F] [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md). The soft, blocky background is clearly visible behind celebrating players. [OBS] [PES6 PS2 video](https://www.youtube.com/watch?v=wwWZR3lFbL0)

**Texturing, fog and lighting**
- PS2 GS: 4 MB embedded video memory; bilinear and trilinear filtering, mipmaps, dithering, fog, alpha blending, Gouraud and flat shading; interlaced NTSC/PAL output. [Wikipedia, PS2 technical specifications](https://en.wikipedia.org/wiki/PlayStation_2_technical_specifications)
- About **90 % of textured pixels are 8-bit palettised (T8) with a 32-bit palette, bilinear filtered**; 4-bit and 16/32-bit textures are used mainly for UI. Mipmap levels exist. [DOC-F] [GS_FAST_RENDERER](https://github.com/kilnan/pes6-recomp/blob/main/docs/GS_FAST_RENDERER.md), [FRAME_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md)
- Fog is on in the match but close to constant: fog = clamp(233 + 11226/W, 0..255), on the PS2 scale where 255 means no fog. [DOC-F] [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md)
- Lighting is **per vertex: 3 directional lights + ambient**, with a vertex specular highlight term. Players and ball are lit; **stadium and pitch are unlit** (texture times a colour stored per vertex, no light calculation). [DOC-F] [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md)
- Cost share of one match image: player bodies 41 %, heads 33.7 %, shadows 20.4 %, pitch/stadium/crowd/net/boards 2.8 %, 2D 2.1 %; about 8,200 GS primitives. Draw order: stadium, shadows, more stadium, players, ball, net, HUD, copy. [DOC-F] [GAME_INTERNALS §3.5](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- **Doubtful claim:** Wikipedia says PES6 uses RenderWare. [Wikipedia](https://en.wikipedia.org/wiki/Pro_Evolution_Soccer_6). The reverse-engineering notes describe custom VU1 microcode and do not report RenderWare. [FRAME_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md)

### Inferences
- A faithful chain: render 3D at 512x448 (or 512x512), bilinear textures, no MSAA; quantise to 5:5:5; average each line with the next; scale to 4:3 for display.
- YouTube nostalgia footage usually shows a cleaner image: higher internal resolution, and 4:3 stretched to 16:9, which makes players about 33 % wider. "Real CRT memory" and "YouTube memory" are different looks; choose one deliberately.
- Some capture frames show doubled translucent players ([WE9 replay 3](https://www.youtube.com/watch?v=pzuthW8Z4Yo)). That is most likely capture or deinterlace frame blending, because no blur chain was logged in PES6, but WE9 itself was not checked.
- With that fog formula the haze never exceeds about 9 % (22/255), so distance haze should be barely visible.
- 50/60 images/s suits live-play shots; 25/30 is right for entrance scenes. If the output is 30 fps, sample the 60 Hz motion without motion blur.

### Gaps
- Whether the real game switches on GS ordered dithering: unknown. The renderers in the project do not implement it.
- Real-console frame-rate measurement of match, replays and celebrations: not found.
- Resolution of PES5 PS2: not found. It is assumed, not proven, to match PES6.
- Measured composite/RF capture artefacts (chroma bleed, dot crawl) for these games: not found.

## 2. How are the player models, faces, hair, kits and balls built?

### Takeaway
The close-up PES6 PS2 body has 3,820 vertices / 3,863 triangles including switchable parts, 19 bones and no finger bones. Heads are separate rigid models with 64x128 face textures, and kits are 512x256 8-bit sheets with all folds painted in. Five detail levels are switched by distance.

### Cited Findings

**Body geometry (PES6 PS2)**
- LOD0 body: **3,820 vertices, 3,863 triangles, 87 parts**; all 22 players share the same five LOD models. Boots, studs and socks belong to the body mesh. [DOC-F] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)
- LOD table (skeleton bones / bone pairs / parts / bytes): [DOC-F] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)

| LOD | bones | bone pairs | parts | size (bytes) |
|---|---|---|---|---|
| 0 | 19 | 27 | 87 | 130,016 |
| 1 | 19 | 21 | 52 | 58,432 |
| 2 | 19 | 21 | 28 | 32,960 |
| 3 | 13 | 17 | 28 | 31,104 |
| 4 | 5 | 0 | 9 | 11,488 |

- LOD0 skinning: 1,971 vertices on 1 bone, 1,510 on 2, 311 on 3, 28 on 4. Joints therefore bend with a visible rigid crease. [DOC-F] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)
- 19 bones: pelvis, hips, 2 thighs, 2 knees, 2 feet, spine, 2 clavicles, 2 upper arms, 2 forearms, 2 hands, neck, head. Bone indices are documented; the anatomical names are partly inferred. Parent list: `-1,0,1,1,2,3,0,6,6,7,8,6,4,5,9,10,11,14,15`. [DOC-F/I] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)
- Bind pose (T-pose, model units, body without head): height -18..674, arm span -379..379, depth -82..58; hip joint 463.2, foot joints about 40, head joint about 650. Height and build per player come from per-axis bone scales of 0.123-0.13. [DOC-F] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)
- Per-player body variants on disc: about 150, of 197-266 KB each. [DOC-F] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)
- Hands are a separate model with four LODs in the kit files. [TOOL] [wepes3d, stadiums and kits](https://github.com/FVitor7/wepes3d/blob/main/docs/09-stadiums-and-kits.md)

**LOD use by camera (PES5, PC build of the same engine)** [TOOL] [LOD Mixer README](https://github.com/juce/lodmixer/blob/master/README.txt)

| Level | Kit texture | Where used |
|---|---|---|
| #1 | 512x256 | cut-scenes, many replays |
| #2 | 256x128 | many cameras incl. Normal Long and Wide; some replays and cut-scenes |
| #3 | 256x128 | many cameras incl. Normal Long and Wide |
| #4 | 128x64 | Wide, Bird's-eye |
| #5 | 128x64 | Bird's-eye only |

- At low LOD, shorts numbers, national-team chest numbers and captain armbands disappear, and hair can vanish ("player balding"). [TOOL] [LOD Mixer README](https://github.com/juce/lodmixer/blob/master/README.txt)

**Head, face and hair**
- PES6 head = two rigid one-bone models: generic **face 357 vertices** in 7 parts (6 of them morph per player) plus **hair 127-294 vertices** in 2-7 parts. [DOC-F] [MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/main/docs/MOD_PLAYER_MODELS.md)
- A sample star face file has 8 parts, **696 vertices, 984 triangles**. [TOOL] [wepes3d, face byte by byte](https://github.com/FVitor7/wepes3d/blob/main/docs/13-face-byte-by-byte.md)
- **Face textures are 64x128 and 32x64 sharing one palette; hair textures are 128x64 and 64x32.** [TOOL] [Kitserver 6 manual §4.3](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html), [Kitserver 5 manual](https://github.com/kitserver/kitserver5/blob/master/docs/manual.html)
- Close-ups show photographic face textures with baked brow, nose and stubble shading, ears as low-poly shapes, a faceted skull outline, and hair as a textured shell with a ragged alpha edge at the nape. [OBS] [PES6 PS2 video](https://www.youtube.com/watch?v=wwWZR3lFbL0), [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU)

**Kit, skin, boots, gloves and ball textures** (PC manual; the PC game is a direct conversion of the PS2 engine per [Wikipedia](https://en.wikipedia.org/wiki/Pro_Evolution_Soccer_6))
- Kit sheet **512x256, 8-bit with 32-bit palette**; name font sheet 256x64; number sheet 256x128 (4/8-bit). [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html)
- Skin 256x128; boots 170x256 region; goalkeeper gloves 64x128, with left and right different only at LOD #1. [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html)
- Ball texture 256x256. [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html). Ball mesh: 3 parts, 107/106/31 vertices, 65/76/15 triangles drawn per image. [DOC-F] [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md)
- Snow matches use a red-and-white striped ball. [OBS] [PES6 snow video](https://www.youtube.com/watch?v=n9kPwSspTjw)

**Names, numbers, sleeves, collars** (from kit-tool source) [TOOL] [GDBManager 6](https://github.com/juce/GDBManager6/blob/master/GDBManager.py)
- Back-number glyph on the 512x256 sheet: 32x64 px (older templates) or 32x43 px ("pes6-new"). Chest and shorts numbers: 16x32 or 16x18 px. Name letters: 20 px wide, 24 or 18 px high.
- Name shapes: straight, or curved with end letters rotated +/-15 or +/-30 degrees. Name position: off, above or below the number.
- Front number: off / centre / top right. Shorts number: off / left / right / both. Collar: yes/no. Shirt model IDs 0-199.
- National teams carry the front number; the manual says the shirt front-number setting applies only to national teams. [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html)
- Names and numbers follow the shoulder curve and look slightly soft on the back. [OBS] [WE9 replay](https://www.youtube.com/watch?v=pzuthW8Z4Yo)
- Both long and short sleeves appear on the same model family. [OBS] [PES6 video](https://www.youtube.com/watch?v=uPkyWwJqgSs), [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU)

### Inferences
- Total for one close-up player: about 4,300-4,800 vertices (body + face + hair). A renderer that wants the look should stay in that range and let the silhouette be visibly faceted at shoulder, neck and elbow.
- Body ratios from the bind pose: hip joint at about 69 % of the body-without-head height; arm span about 1.1 times that height.
- Paint shirt folds into the 512x256 sheet (soft grey gradients), do not simulate cloth. Collar and sleeve cuffs can be geometry.
- For the play camera use the 256x128 kit version; reserve 512x256 for replays and cut-scenes.
- Hands should be a closed or half-open mitt with drawn fingers; there is no finger animation.

### Gaps
- PES5 PS2 vertex and triangle counts: not found. PES5 LOD facts come from the PC build.
- Exact triangle counts for LOD1-LOD4: not found (only parts and bytes).
- Which of the 87 LOD0 parts are sleeve or accessory variants: marked open by the source.
- Native PS2 confirmation of the PC texture sizes for boots, gloves and skin: not found.
- Skin-tone palette values: not found.

## 3. How are the pitch, shadows, stadium, crowd, boards and weather drawn?

### Takeaway
The pitch is 105.2 x 68.2 m with unlit textures: two-tone mowing bands, ragged edges and thin, greyish semi-transparent lines. Shadows are the player's own mesh flattened onto the grass, once per light for four lights; at night this gives the signature dark "X" under every player, and in the daylight reference frame one long shadow is visible.

### Cited Findings

**Pitch dimensions** (256 units = 1 m, origin at the centre spot) [DOC-F] [PITCH_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/PITCH_MAP.md)
- Pitch 105.2 x 68.2 m. Penalty area 16.5 m deep, half-width 20.16 m. Goal area 5.5 m deep, half-width 9.16 m. Penalty spot 11 m.
- Goal inner width 7.33 m; crossbar underside 2.44 m, top 2.5 m (640 units); net back 1.84 m behind the line.
- Lines, grass, stands, boards and net are all part of the stadium model. Whether the lines are painted in the grass texture or separate geometry is open. [DOC-?]

**Turf look**
- Reference video at kick-off (day): mown chequerboard of light and dark bands, ragged at the borders, with a worn brown patch at the centre spot and both club crests lying on the grass inside the centre circle. [OBS] [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU)
- Colours measured there (RGB): light band (120,147,76) to (131,158,84); dark band (96,118,61) to (111,130,72); worn centre (121,129,69); line peaks (165-180, 182-198, 126-142). Dark/light ratio is about 0.8. [OBS] [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU)
- PES5 replay: light band (93,121,63), dark band (79,102,55), same ragged edge, chequerboard. [OBS] [PES5 PS2 video](https://www.youtube.com/watch?v=szyt9jzsPb0)
- Other stadiums differ: straight stripes only ([WE9 replay 2](https://www.youtube.com/watch?v=eE-p8oz9Y2A)), and a saturated green in a PES6 replay ([PES6 replay](https://www.youtube.com/watch?v=q_01xN_vLQU), which may be patched). [OBS]
- Close-up turf is a blurred, horizontally smeared green noise with no blades: median (66,93,46), standard deviation about 8 per channel. [OBS] [PES6 video](https://www.youtube.com/watch?v=uPkyWwJqgSs)
- Some grounds have a red-brown running track, about (84,57,64), between pitch and stand. [OBS] [PES5 PS2 video](https://www.youtube.com/watch?v=szyt9jzsPb0)

**Shadows**
- Each player's skinned mesh is projected flat on the ground as an **untextured constant dark colour, alpha-blended, once for each of 4 lights**. Alpha varies with the height of the bone, and overlaps get darker. The ball gets 4 shadows too. [DOC-F] [NATIVE_PORT §2.5](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md), [GAME_INTERNALS §3.5](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- **Confirmed visually:** PES5, WE9 and PES6 replay frames (apparently floodlit matches) show four shadow arms in an X under each player. [OBS] [PES5](https://www.youtube.com/watch?v=szyt9jzsPb0), [WE9](https://www.youtube.com/watch?v=eE-p8oz9Y2A), [PES6](https://www.youtube.com/watch?v=q_01xN_vLQU)
- Measured in the PES5 free-replay frame: an arm multiplies the grass by about 0.57-0.8 (typically around 0.7), darkest near the feet and fading outward. [OBS] [PES5](https://www.youtube.com/watch?v=szyt9jzsPb0)
- Daylight reference frame: one long, soft-dark shadow per player, falling to the left. [OBS] [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU)

**Net, boards, flags**
- The net is a **239-node spring-mass mesh**. [DOC-F] [FRAME_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md). On goal it bulges as a coarse white square grid. [OBS] [WE9 replay filmed from a CRT](https://www.youtube.com/watch?v=HkIo12frDYA)
- Boards are flat, very legible logos on white, red, yellow or black panels, sometimes two rows behind the goal. [OBS] [PES5](https://www.youtube.com/watch?v=szyt9jzsPb0), [PES6 replays](https://www.youtube.com/watch?v=N4JLguRmFbs). Structure and textures are separate files. [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html)
- Corner flag: thin yellow pole with a triangular flag. [OBS] [PES6 PS2 video](https://www.youtube.com/watch?v=VKi39f5Hu58)

**Crowd and stadium**
- The crowd is a curved sheet of textured quads in 1-3 models; a stadium main file has about 15 models. [TOOL] [wepes3d](https://github.com/FVitor7/wepes3d/blob/main/docs/09-stadiums-and-kits.md)
- Each stadium has six versions: day/night x fine/rain/snow. Home and away crowd-and-flag files exist in four support levels each (0-3 stars). [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html)
- In PES5 the engine **hides the crowd** for Normal Medium/Long, Wide, Bird's-eye and Vertical Medium/Long cameras. [TOOL] [LOD Mixer README §4.2](https://github.com/juce/lodmixer/blob/master/README.txt)
- Seen from a middle distance the crowd is a repeating photo texture of small seated figures with visible gaps; in close-ups it dissolves into coloured blocks. [OBS] [PES5](https://www.youtube.com/watch?v=UMctUJFs81o), [WE9](https://www.youtube.com/watch?v=rhX-sJqAlOM)
- Pitch-side stewards and photographers are simple standing figures. [OBS] [PES6](https://www.youtube.com/watch?v=n9kPwSspTjw)

**Weather and effects**
- In some stadiums rain is drawn as thousands of 1-px-wide untextured lines. Floodlight glare is additive triangles. Turf particles and confetti routines exist. [DOC-F/I] [FRAME_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md), [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/main/docs/NATIVE_PORT.md)
- Floodlight glare reads as soft white-blue blooms at the top corners. [OBS] [WE9 on CRT](https://www.youtube.com/watch?v=HkIo12frDYA), [PES5](https://www.youtube.com/watch?v=GkVlAupLnPA)
- Snow pitches are patchy white over green, not a full white cover. [OBS] [PES6](https://www.youtube.com/watch?v=n9kPwSspTjw)

**Stadium list (partial)**
- [FORUM] Totals: 35 stadiums in PES5 and 36 in PES6. [evoweb history](https://evoweb.uk/threads/history-of-pes-stadiums.73912/). **Conflict:** a PES6 stadium-select screen counts "x/37". [OBS] [PES6 all stadiums](https://www.youtube.com/watch?v=xTrTIlPQL48)
- Shown on that screen: San Siro (Europe A, built 1926, capacity 83,679), Estadio Palo (Europe B, 1923, 53,000), Queens land Park (Asia, 1996, 45,409). [OBS] [PES6 all stadiums](https://www.youtube.com/watch?v=xTrTIlPQL48)
- [FORUM] PES6 aliases: Red Cauldron = Anfield, Magpie Park = St James' Park, Lutecia Park = Parc des Princes, Massillia Stadium = Vélodrome, Borussia Stadion = Westfalenstadion, Hauptstadion = Berlin Olympic, Orange Arena = Amsterdam ArenA, Rotterdam Stadion = De Kuip, Catalonia Stadium = Camp Nou, Estadio Palo = Mestalla, Stockholm Arena = Råsunda. [cyberly](https://www.cyberly.org/game-cheats/pc/pro-evolution-soccer-6.html)
- [FORUM] PES6 added the Bernabéu and two PES Shop bonus grounds (Nangsoh, Kusunoki-Mihama), and removed the German club grounds and Blue Bridge. [evoweb history](https://evoweb.uk/threads/history-of-pes-stadiums.73912/). The removal claim does not sit easily with "Borussia Stadion" in the alias list above.

### Inferences
- The four-arm X shadow is the cheapest and strongest recognition cue. Build it by flattening the posed mesh with four light directions (about 45, 135, 225 and 315 degrees), each multiplying the grass by about 0.7. For day, let one direction dominate.
- For the default play view, draw almost only grass and boards. Spend crowd effort on behind-goal replays and close-ups.
- Mowing pattern: two flat tints at a ratio of about 0.8, borders broken by a noise mask of a few texels. Lines should be blended, not pure white: the measured peaks equal grass mixed about 40-50 % toward white, slightly less in blue.

### Gaps
- Turf texture resolution and mowing band width in metres: not found.
- Crowd sprite size, number of animation frames and board texture size: not found.
- Camera flashes in the crowd: no source found for PES5 or PES6.
- Complete stadium list with day/night availability: not found.
- Exact shadow colour and alpha constants: the source gives only their memory addresses.

## 4. Which cameras does the game use, and how do replays and close-ups behave?

### Takeaway
The iconic play view is a long lens: 20.3 degrees horizontal, 22.7 m high, 48.5 m back, 24.6 degrees down (Normal Long). Replays and close-ups range from about 10 to 55 degrees horizontal. Slow-motion ratio and wipe graphics could not be documented.

### Cited Findings

**Camera names (PES6 menu order)** [DOC-F] [GAME_MENUS §11.3](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_MENUS.md)
- 0-2 Normal Close / Medium / Long; 3 Wide; 4 Bird's-eye (unlockable); 5-7 Broadcasting 1 / 2 / 3; 8 Zoom; 9-11 Vertical Close / Medium / Long; 12 Player (unlockable). A separate "camera angle" value 0-9 changes how much the side camera pans.
- [FORUM] Fans mostly name Wide and Normal Long as favourites. [evoweb camera thread](https://evoweb.uk/threads/the-best-camera-in-pes-6.53588/latest)

**Side camera numbers** [DOC-F] [GAME_CAMERA](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_CAMERA.md)
- Fixed focal length 1430 px on the 512-px-wide frame for types 0-5 and 8.
- **Normal Long:** eye at (x, 5,800 up, 12,426 back), looking at (x, 100 up, 0), in units of 1/256 m.
- Over all types in the table: eye height 2,432-23,552 (9.5-92 m); distance 7,417-16,512 (29-64.5 m).
- The camera follows the ball (or a chosen player) with smoothing. Near plane about 1 m, far plane about 312 m.
- Other lenses: entrance scene focal 850.39; scripted shots, replays and close-ups focal 497-3000; Player camera focal 600, about 18 m behind and 3.5 m high.

**Replays, celebrations and close-ups**
- The automatic replay camera keeps three players inside x +/-210, y +/-180 px of screen centre. [DOC-F] [GAME_INTERNALS](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- The replay recorder is a ring of 300 frames. [DOC-F/I] [FRAME_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md)
- After a goal the game goes through goal reaction, close-up and replay viewer; Start leaves the viewer. The replay cuts, it does not blend from the play camera. [DOC-F] [GAME_CAMERA](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_CAMERA.md), [GAME_INTERNALS](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_INTERNALS.md)
- Goal replays are shown from several angles, and in the last one the player can move the camera with L1/L2/R1/R2. This text was seen only as a search excerpt; the page itself could not be opened. [outnow.ch PS2 review](https://outnow.ch/en/Games/2006/WorldSoccerWinningEleven10/Review/)
- PES5 free-replay screen: thin rounded frames at the top (play bar with yellow progress, L1/R1 rotate icons, D-pad panel), silver bar at the bottom, and a footer "Save / View / End / Ctrl". [OBS] [PES5](https://www.youtube.com/watch?v=szyt9jzsPb0)
- Typical replay framings seen: raised corner view across the box; low view from inside the net with the ball in the foreground; low, ground-level tracking of the dribbler; behind-goal high view. [OBS] [PES5](https://www.youtube.com/watch?v=szyt9jzsPb0), [WE9 CRT](https://www.youtube.com/watch?v=HkIo12frDYA), [WE9 replay 3](https://www.youtube.com/watch?v=pzuthW8Z4Yo), [PES6 replay](https://www.youtube.com/watch?v=q_01xN_vLQU)
- Close-ups are chest-up or waist-up shots of the scorer, booked player or referee, with turf or blurred crowd behind. [OBS] [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU), [PES5](https://www.youtube.com/watch?v=UMctUJFs81o)

### Inferences
- Derived from the numbers above for 4:3: hFOV = 2*atan(256/1430) = **20.3 degrees**, vFOV = **15.3 degrees**, eye **22.7 m high, 48.5 m back**, distance 53.4 m, pitch **24.6 degrees** down. The view covers about 19.1 m across and 14.3 m high at the look-at point; a 1.8 m player is about 11 % of the frame height.
- **Cross-check:** in the reference video's kick-off frame the 18.3 m centre circle spans about 98 % of the frame width (x 8 to 1,265 of 1,280), against 96 % predicted at the centre spot's distance. So the reference video uses this view or one very close to it, stretched to 16:9.
- Focal range 497-3000 equals about 54.5 to 9.8 degrees horizontal. The entrance lens is about 33.5 degrees.
- The source states about 56 degrees for the Player camera, but 2*atan(256/600) gives 46 degrees. Treat that one number as uncertain.
- 300 replay frames equal about 6 s if one is stored per 50 Hz step, so a goal clip of up to about 6 s would match the original rhythm.

### Gaps
- Slow-motion ratio in replays, number of automatic replay angles, and length of each: not found.
- Replay wipe or logo transition: not documented. A video review is needed; thumbnails cannot show transitions.
- Eye position table for each camera type other than Normal Long: the source gives only the range.
- PES5-specific camera numbers: not found.

## 5. What do the HUD and captions look like, and how do PES5 and PES6 differ?

### Takeaway
PES6 play HUD positions are known to the pixel: clock top left, score and crests top right, radar bottom centre, two name panels at the bottom. PES5 captions are silver bars with cut corners; PES6 captions are flat full-width strips with black gradients.

### Cited Findings

**PES6 play HUD coordinates.** x from screen centre on a 512-px-wide frame; y from centre in 448-line units (multiply by 1.1429 on PAL). [DOC-F unless marked] [GAME_HUD](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_HUD.md)

| Element | Position | Size |
|---|---|---|
| Period label ("1st") | x -229..-189, y -207 | 40x18 |
| Clock digits | x -183, -173, colon -163, -155, -145; y -207 | 10x14 (colon 6x16) |
| Score digits | x 155 and 182, dash 169; y -207 | digits 10x14, dash 7x16 |
| Crests | x 122..147 and 199..224, 1 px black shadow | source gives both 24x24 and 32x32 |
| Radar | centre (-0.5, 161); x about +/-61, y 115..207 | 123x92 |
| Radar dots | players 10x10, ball 16x16, controlled-player ring 14x14 | |
| Name panels | x -207..-75 and 75..207, y 177..200 | 132x23 |
| Position badge / name / power bar | inside panels; shot bar at y 172..176 | badge 28x15, name 70x16 |
| Player cursor | 59-64 units above the feet | 14x14 |
| Replay-time logo element | (100, -200), only during goal/replay [DOC-I] | 86x34 |

- Cursor and radar ring colour: (79,143,255). Panel fill: (19,19,19) at 76/255 opacity. Radar dot colours come from the kits. [DOC-F] [GAME_HUD](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_HUD.md)
- Radar scale: 0.00434 px per unit in x and 0.00474 in z. [DOC-F] [GAME_HUD](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_HUD.md)
- Clock shown = 45*(15000 - t)/15000 minutes for a 5-minute half at 50 steps per second. It counts only while the ball is in play. [DOC-F] [GAME_HUD](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_HUD.md), [MEMORY_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/MEMORY_MAP.md)
- Fonts are bitmap fonts (31 in the game) with a 16-colour palette: 8 steps of white plus black outline entries. The outline is baked in; there is no separate drop shadow. [DOC-F] [GAME_MENUS §3](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_MENUS.md)

**PES6 play HUD appearance** [OBS] [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU), [PES6 corner kick](https://www.youtube.com/watch?v=VKi39f5Hu58)
- "1st 00:00" and "crest 0 - 0 crest" sit directly on the picture in a white, wide, rounded sans with dark outline. No box behind them.
- Radar: thin white pitch outline with no fill, blue and red dots with dark outline, yellow ball dot, light-blue square halo on the controlled player.
- Name panels: left reads [square gauge with yellow band][position badge] Name; right is mirrored. Badge is black with white letters and an underline: red for forwards (CF), green for midfielders (AMF, DMF, LMF, CMF).
- Controlled player: white name with dark outline over a small blue downward triangle, measured (73,120,202) to (50,147,222).
- An advertising or competition logo can sit at the top right (Canon in a highlight, UNICEF and anti-racism logos in a replay). [OBS] [PES6 snow](https://www.youtube.com/watch?v=n9kPwSspTjw), [PES6 replay](https://www.youtube.com/watch?v=q_01xN_vLQU)

**Captions: PES5 vs PES6** (positions as a fraction of the picture area) [OBS]

| Caption | PES5 / WE9 | PES6 |
|---|---|---|
| Replay mark | White outlined "Replay", top left, x 0.12-0.22, y 0.04-0.075 ([PES5](https://www.youtube.com/watch?v=szyt9jzsPb0)); Japanese ハイライト on a soft dark strip, plus minute and scorer ([WE9](https://www.youtube.com/watch?v=pzuthW8Z4Yo)) | "Replay" or "Highlights", same place and style ([replay](https://www.youtube.com/watch?v=q_01xN_vLQU), [highlights](https://www.youtube.com/watch?v=n9kPwSspTjw)) |
| Player bar in replay | Silver bar with cut corners, (145,145,147), x 0.22-0.78, y 0.84-0.89, position badge + dark name ([PES5](https://www.youtube.com/watch?v=szyt9jzsPb0)) | Not seen |
| Scorer / booked player | Silver bar with cut corners and thin bright outline, dark top edge, x 0.09-0.91, y 0.80-0.90; "Goals today 1" in a separate short dark tab at the right ([PES5](https://www.youtube.com/watch?v=_fpw3B8q1-o)) | Square-ended strip x 0.09-0.90, y 0.80-0.94: black gradient edge, near-white row (219,229,221) at about 0.8 opacity, full-width black gradient row with centred "Goals today 1" ([PES6](https://www.youtube.com/watch?v=wwWZR3lFbL0)) |
| Goal score panel | Dark translucent box (about 0.5 black) in the middle with crests and white outlined digits, above a silver cut-corner name bar (162,163,162), x 0.06-0.94, y 0.68-0.88 ([PES5](https://www.youtube.com/watch?v=szyt9jzsPb0)) | Full-width dark translucent panel with a scorer row on top ("Ronaldo 68'"), flags or crests and digits, silver name strip below, x 0.08-0.92, y 0.64-0.90 ([PES6 PS2](https://www.youtube.com/watch?v=n9kPwSspTjw)) |

- Scorer strip content in both games: crest, position badge, shirt number, name, height in cm, "Age NN". A booking adds a yellow square at the right end. [OBS] [reference video](https://www.youtube.com/watch?v=IrfZkFQvoIU), [PES5](https://www.youtube.com/watch?v=UMctUJFs81o)
- **Conflict:** a PC PES6 video shows the reverse colours on the goal panel (white panel at about 0.4 opacity over a black name strip), and another PS2 upload uses blue and red. [OBS] [PC PES6](https://www.youtube.com/watch?v=uPkyWwJqgSs), [PS2 upload](https://www.youtube.com/watch?v=VKi39f5Hu58)

### Inferences
- HUD coordinates were checked against the reference video's kick-off frame after its 16:9 stretch and they line up, so the table can be used directly.
- The coloured goal panels are probably patches or a colour setting. The dark panel with silver strip is the safest PES6 default because it appears in a PS2 clip with PES6-only costume models.
- To signal "PES5" rather than "PES6" with one element, use the silver cut-corner bar.
- Original typeface, crests and logos are protected. A self-drawn wide rounded sans with a baked 1-px black outline, 10x14 px for digits, gives the same read.

### Gaps
- Typeface name: not found.
- PES5 in-play HUD coordinates: not found. No PES5 play frame with clock and radar appeared in the thumbnails reviewed.
- Meaning of the square gauge and lower bar (stamina, condition or attack level): the source marks it open.
- Fade or slide timing of the captions: not found.

## 6. How do the players move?

### Takeaway
Motion is captured clips on a 19-bone skeleton with short blends, authored on a 60 Hz clock, with sampled rather than physical foot contact. The characteristic feel comes from stepped headings, short blend times and clips scaled to running speed.

### Cited Findings
- Clips are interpolated with quaternion rotation and linear translation; up to 4 layers can blend. Movement keys are stored every 2 frames and odd frames are interpolated. [DOC-F] [GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_ANIM_MAP.md), [FRAME_MAP §6](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md)
- Clips appear authored for 60 Hz and are converted to 50 Hz steps on PAL. Blend lengths are literal values of 2-20 frames. [DOC-I] [GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_ANIM_MAP.md)
- Clip speed is scaled by the requested running speed; mirrored versions of clips are used. [DOC-F] [GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_ANIM_MAP.md)
- About 311 distinct motion IDs are referenced by number, in the range 1-1449. Examples: eight run clips 103-110; sprint and jog families 277-294; ready stance 447; goalkeeper dives 669, 670, 678; celebrations in the ranges 1033-1036, 1096-1121 and 1159-1166. [DOC-F for IDs, DOC-I for several meanings] [GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_ANIM_MAP.md)
- Headings use 45-degree steps for pad-like input; steering while running is limited to 2.8 degrees per step; stops coast to a fixed foot-plant frame (6 or 19). [DOC-F] [GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_ANIM_MAP.md)
- Kick clips are chosen by testing the clip's contact point against the ball. Footsteps are detected and trigger turf particles. The head turns toward targets procedurally. Faces morph. [DOC-F] [GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/GAME_ANIM_MAP.md), [FRAME_MAP](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md)
- Players have two goal-celebration slots and separate dribble, free-kick, penalty and drop-kick styles; celebration values up to at least 51 are selectable. [OBS] [PES6 edit screen](https://www.youtube.com/watch?v=lMCtdz898tc), [PES6 edit screen, Spanish](https://www.youtube.com/watch?v=6biKhOE8TU4)
- A 2005 preview says Winning Eleven 9 used "all-new motion capture". [Worthplaying 2005](https://worthplaying.com/article/2005/9/1/news/27055-winning-eleven-9-pspps2xboxpc-screens/)
- Celebration poses seen: both arms raised with clenched fists, one arm punched up, one finger pointing up, both fingers pointing to the sky, team-mates embracing. [OBS] [WE9](https://www.youtube.com/watch?v=rhX-sJqAlOM), [PES6](https://www.youtube.com/watch?v=uPkyWwJqgSs), [PES6 PS2](https://www.youtube.com/watch?v=VKi39f5Hu58)

### Inferences
- When driving the figures from real-match tracking, sample poses at 60 Hz, key every second frame, and blend for about 4-12 frames. Do not add cloth, finger or muscle motion.
- Small foot sliding is authentic: clip speed is scaled to movement speed and no foot-locking step is described.
- Quantising headings to 45 degrees would damage accuracy to the original scene. Keep real headings and imitate the feel through snappy blends and planted stops.
- Snap to a kick clip whose contact frame matches the real ball-contact time; that is how the game aligns foot and ball.

### Gaps
- Raw motion-capture frame rate and number of clips on disc: not found. The 60 Hz figure is the playback clock.
- Clip lengths for run cycle, shot, slide tackle and dives: not found.
- PES5 vs PES6 animation differences in numbers: not found.
- A source that explicitly describes foot skating in PES5 or PES6: not found.

## 7. What is the audio signature?

### Takeaway
Streamed two-voice commentary cut into event clips sits over a looping crowd bed. The English pair is Peter Brackley with Trevor Brooking. This section is descriptive only; the original recordings are protected.

### Cited Findings
- Music, commentary and crowd are streamed in CRI ADX format; commentary is triggered by match events such as throw-ins and corners. [DOC-F] [FRAME_MAP §5-6](https://github.com/kilnan/pes6-recomp/blob/main/docs/FRAME_MAP.md)
- Peter Brackley was the series commentator up to and including PES6, then Jon Champion took over. [Wikipedia](https://en.wikipedia.org/wiki/Peter_Brackley)
- Trevor Brooking is named as his partner for PES5 and PES6. Seen as a search excerpt only; the page could not be opened. [Giant Bomb](https://www.giantbomb.com/wd/3025-596/). A fan thread is dedicated to the pair. [evoweb](https://evoweb.uk/threads/the-best-of-peter-brackley-and-trevor-brooking.78729/latest)
- A PS2 review of PES6 praises the crowd roars. [Impulse Gamer](https://impulsegamer.com/ps2proevolutionsoccer6.html)
- Home and away support has four levels per stadium in the crowd files, so crowd presence changes by team. That is documented for visuals only. [TOOL] [Kitserver 6 manual](https://github.com/kitserver/kitserver6/blob/master/docs/manual.html)

### Inferences
- An original sound design in this spirit: constant mid-frequency crowd bed, a quick swell before a shot, a short dry kick "thud", post "ping", net rustle, and short commentary phrases with small gaps between clips.
- Do not reuse Konami audio or imitate the named commentators' voices.

### Gaps
- Commentators in other languages (including Japanese and Korean): no source found.
- Description or timing of kick, whistle and net sounds: not found.
- Audio sample rates of commentary and effects: not found.
