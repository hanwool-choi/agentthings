# PES5 / PES6 (WE9 / WE10) patch scene: formats, tools, painting, names, legal

Research date: 2026-12-29 (UTC). Purpose: reference for writing an **original** renderer and **original** assets in the PS2-era PES style. No game files were downloaded and none are linked here.

How to read the evidence:
- `[RE]` = measured by reverse-engineering projects from the running PES6 PS2 binary. Strong, but second-hand: I read their documents, not the binary.
- `[excerpt]` = the page itself refused access (402/403); only the search-result excerpt was read.
- Items under "Inferences" are my reasoning, not sourced facts.

Short names for the most used sources:
- **recomp** = [kilnan/pes6-recomp docs](https://github.com/kilnan/pes6-recomp/tree/HEAD/docs) (PES6 PS2, mostly in Italian)
- **wepes3d** = [FVitor7/wepes3d docs](https://github.com/FVitor7/wepes3d/tree/HEAD/docs)
- **ks6 manual** = [kitserver6 manual](https://github.com/kitserver/kitserver6/blob/HEAD/docs/manual.html)
- **lodmixer** = [kitserver6 lodmixer.txt](https://github.com/kitserver/kitserver6/blob/HEAD/docs/lodmixer.txt)

---

## 1. File formats and data layout: textures, palettes, UVs, models, bones, animation, camera, HUD, ball

### Takeaway
The look is defined by small numbers that are now well documented: 512×256 8-bit kit sheets (used at full size only in close-ups), 64×128 faces, a ~3,800-vertex 19-bone body, per-vertex lighting from 3 directional lights + ambient, four projected shadows per player, a ~20° telephoto side camera, and a 512-pixel-wide 4:3 frame. All of these are facts that can be re-implemented without touching a Konami file.

### Cited Findings

**Containers**
- `.bin/.str` files are a 32-byte header (magic `00 06 01 00`, compressed size at offset 4, decompressed size at offset 8) followed by zlib data. [wepes3d 01-bin-format](https://github.com/FVitor7/wepes3d/blob/HEAD/docs/01-bin-format.md)
- AFS archive: magic `AFS\0`, 32-bit file count, offset/size pairs, then a name table. [lazanet/PES6-AFS-Tools](https://github.com/lazanet/PES6-AFS-Tools)
- PS2 model magic is `03 00 FF FF`; the PC PES6 model format is different (float32 vertices, 16-bit strips per vertex group). [wepes3d 12-pes6-pc](https://github.com/FVitor7/wepes3d/blob/HEAD/docs/12-pes6-pc.md)

**Texture sizes and palettes**

| Asset | Size | Notes | Source |
|---|---|---|---|
| Kit sheet (`all.png`) | 512×256 | 8-bit paletted, 32-bit palette entries (24-bit colour + 8-bit alpha) | [ks6 manual](https://github.com/kitserver/kitserver6/blob/HEAD/docs/manual.html) |
| Kit at LOD 1 / 2–3 / 4–5 | 512×256 / 256×128 / 128×64 | LOD 1 = cut-scenes and replays; LOD 2–3 typical for Normal Long and Wide; LOD 4 on Wide and Bird's Eye | [lodmixer](https://github.com/kitserver/kitserver6/blob/HEAD/docs/lodmixer.txt) |
| Name font | 256×64 | paletted | [ks6 manual](https://github.com/kitserver/kitserver6/blob/HEAD/docs/manual.html) |
| Numbers | 256×128 | 4- or 8-bit paletted; shorts numbers use a separate palette | same |
| Face | 64×128 + 32×64 | the two share one palette | same |
| Hair | 128×64 + 64×32 | | same |
| GK gloves | 64×128 | | same |
| Skin | 256×128 | left and right hand share the same area | same |
| Ball | 256×256 | standard size | same |
| Boots | 9 slots in the game | | same |

- About 90% of textured pixels in a match frame are 8-bit indexed with a 32-bit palette and bilinear filtering; UI uses 4-bit textures. `[RE]` [recomp GS_FAST_RENDERER](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GS_FAST_RENDERER.md)

**Kit sheet layout (pixel rectangles in the 512×256 sheet).** These are the areas kitserver5 samples to draw its mini-kit preview, so they locate the main panels but are not the full UV map. [kitserver5 kserv.cpp](https://github.com/kitserver/kitserver5/blob/HEAD/src/kserv.cpp)

| Panel | PES6 template | PES5 wide-back | PES5 narrow-back |
|---|---|---|---|
| Shirt front | x75–240, y0–90 (centre x157) | x41–143, y0–144 (centre x92) | x41–192, y0–144 (centre x115) |
| Sleeves | x75–190 and x268–385, y160–200 | x336–397 and x448–512, y82–153 | x349–402 and x459–512, y159–256 |
| Shorts | x224–332, y90–160 | x120–172, y144–256 | same as wide-back |
| Sock | x412–512, y215–239 (with-logo variant x402–454) | x395–433, y0–66 | same as wide-back |

- Per-kit attributes used by the game/patches: body model, collar yes/no, chest number position, shorts number side, name curve (straight / slightly curved / curved), radar colour, shorts colour. [ks6 manual](https://github.com/kitserver/kitserver6/blob/HEAD/docs/manual.html)

**Body model** `[RE]` all from [recomp MOD_PLAYER_MODELS](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/MOD_PLAYER_MODELS.md)
- Five body LODs are shared by all 22 players. LOD0: 19 bones, 87 parts, 3,820 vertices, 3,863 triangles. LOD3 drops to 13 bones and LOD4 to 5.
- LOD0 skin weights: 1,971 vertices on 1 bone, 1,510 on 2, 311 on 3, 28 on 4. Boots and socks are part of the body mesh.
- Bone parents: `-1,0,1,1,2,3,0,6,6,7,8,6,4,5,9,10,11,14,15`. The document's anatomical reading (marked as inferred there): 0 pelvis, 1 hips, 2/3 thighs, 4/5 knees, 12/13 feet, 6 spine, 7/8 clavicles, 9/10 upper arms, 14/15 forearms, 17/18 hands, 11 neck, 16 head.
- Bind pose is a T-pose. Height and build are per-bone scales on the shared mesh.
- Head = two rigid one-bone models. Generic face: 357 vertices with per-player morphing. Hair: 127–294 vertices.
- Independent check: a kit file's LOD0 is ≈79 parts / 3,620 vertices. [wepes3d 09](https://github.com/FVitor7/wepes3d/blob/HEAD/docs/09-stadiums-and-kits.md) A special face example is 696 vertices / 984 triangles in 8 parts. [wepes3d 13](https://github.com/FVitor7/wepes3d/blob/HEAD/docs/13-face-byte-by-byte.md)

**Lighting, shadows, draw order** `[RE]` [recomp GAME_INTERNALS](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_INTERNALS.md), [NATIVE_PORT](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/NATIVE_PORT.md), [PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/PHASE2_STATUS.md)
- Players: per-vertex (Gouraud) lighting, 3 directional lights + ambient, clamped to 8 bits; optional specular. Pitch and stadium are unlit textures.
- Shadows: the player mesh is flattened onto the ground and drawn 4 times, once per floodlight, untextured, with alpha depending on bone height. The ball also gets 4.
- No shadow maps, blur or bloom. Linear depth fog.
- Order: stadium → all shadows → rest of stadium → players (body, then head) → ball → goal net → HUD.

**Stadium and crowd**
- A stadium `.bin` holds ~15 models; a crowd file is "a curved sheet of quads"; adboards are separate. [wepes3d 09](https://github.com/FVitor7/wepes3d/blob/HEAD/docs/09-stadiums-and-kits.md)
- Stadium sets have day/night × fine/rain/snow variants, and crowd sets by supporter level (0–3 stars) for home and away. [ks6 manual](https://github.com/kitserver/kitserver6/blob/HEAD/docs/manual.html)
- PES6 turns the animated crowd **off** on Normal Medium/Long, Wide, Bird's-Eye and Vertical Medium/Long and shows a flat crowd texture instead; PES5/WE9 showed no crowd at all on those cameras. [lodmixer](https://github.com/kitserver/kitserver6/blob/HEAD/docs/lodmixer.txt)

**Resolution and frame rate** `[RE]`
- 512-pixel-wide frame, 4:3; PAL is 512×512 interlaced, no widescreen option on PS2. [recomp PHASE2_STATUS](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/PHASE2_STATUS.md)
- **Conflict:** the repo's README and "Session 39" say matches draw 25 frames/s on PAL. A later per-frame measurement says the match draws one image per vblank (50/s PAL) and only the entrance/pre-match runs at 25/s. The later table is the more direct measurement. [recomp GAME_INTERNALS §2.2](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_INTERNALS.md)
- Logic: one tick per vblank, 50 Hz PAL / 60 Hz NTSC. Same source.

**Animation** `[RE]` [recomp GAME_ANIM_MAP](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_ANIM_MAP.md), [GAME_INTERNALS §5](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_INTERNALS.md)
- 1,434+ motion ids, with mirror flags (left/right from one clip) and follow-up ids.
- Clip-to-clip blends are 2–20 frames; 4 frames in about 70% of cases.
- Root-motion keys (angle, speed) every 2 frames, interpolated in between; each kick clip has a ball-contact interval.
- Steering is capped at 2.8° per tick; 8 run clips; celebration ids include 1033–1036, 1096–1121 and 1161–1166.

**Camera** `[RE]` [recomp GAME_CAMERA](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_CAMERA.md)
- Side camera focal length is fixed at 1430 px on a 512-px width, i.e. ~20° horizontal FOV.
- "Normal Long": eye (x, −5800, 12426), target (x, −100, 0) game units; pitch 24.6°. The eye follows the ball along x with damping.
- Entrance scene focal 850; scripted close-ups focal 497–3000.

**Pitch** `[RE]` [recomp PITCH_MAP](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/PITCH_MAP.md)
- 256 units = 1 m, origin at the centre spot. Goal line 13,465, touchline 8,729 (105.2 × 68.2 m). Penalty-area line 9,241, half-width 5,160. Goal area 12,057 / 2,344. Penalty spot 10,649.

**HUD** `[RE]` coordinates from the centre of a 512×448 frame. [recomp GAME_HUD](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_HUD.md)
- Clock top-left: digits 10×14 px at x −183, −173, −155, −145, y −207; period label ("1st") 40×18 to its left.
- Score top-right: digits at x 155 and 182, separator 169, y −207; team emblems on both sides with a 1-px black shadow.
- Radar bottom-centre, origin (−0.5, 161), dots 10×10, ball 16×16.
- Name plates y 177–200 at both bottom corners, black (19,19,19) at 76/255 alpha.
- Player marker 14×14, blue (79,143,255) with the pad number, just above the head.

**Ball physics** `[RE]` [pes6decomp ball_physics](https://github.com/Subarasheese/pes6decomp/blob/HEAD/docs/ball_physics.md), [recomp GAME_BALL](https://github.com/kilnan/pes6-recomp/blob/HEAD/docs/GAME_BALL.md)
- Gravity 188/256 units per tick²; bounce restitution 0.53–0.63 rising with speed; quadratic air drag; curl turns the heading; spin adds lift.

### Inferences
- "Normal Long" converts to an eye about 22.7 m high, 48.5 m back from the target line, ~53 m away (units ÷ 256).
- Vertical FOV ≈ 15.3° from the vertical focal of 1906.67 over 512 lines.
- For wide-shot authenticity, use the 256×128 kit size, not 512×256. A full-size kit in the match camera will look "too HD".
- For matching real highlights, the camera path should come from the real footage; the numbers above set lens and framing for the "game view" version.
- Rendering at 25 or 30 fps versus 50 or 60 fps is a style choice; the source conflict means neither is wrong for PAL.

### Gaps
- Native clip frame rate (30 or 50) is marked open in the recomp docs.
- No complete published UV map of the kit sheet was found, only the mini-kit rectangles.
- No motion-file (MTN) specification was found in documentation form.
- PES5-specific body, camera and HUD numbers were not found; all `[RE]` numbers are PES6 PS2.

---

## 2. Tools and open-source projects: URL, language, licence, activity, what to reuse

### Takeaway
Only MIT / BSD / Unlicense / Apache items are safe to copy code from in a closed or monetised pipeline; GPL code is usable but forces GPL on a distributed derivative; repos with no licence are look-only. The most useful *reusable* find is not a PES tool at all: Gameplay Football (Unlicense) with ready-made football animations.

### Cited Findings
Licence and last-push values are from the GitHub search API on 2026-12-29 and each repo's own LICENSE/README.

**Reusable with few conditions**

| Project | Language | Licence | Last push | Use |
|---|---|---|---|---|
| [BazkieBumpercar/GameplayFootball](https://github.com/BazkieBumpercar/GameplayFootball) | C/C++ | [Unlicense](https://github.com/BazkieBumpercar/GameplayFootball/blob/HEAD/LICENSE) | 2021-03-29, discontinued | Complete football game source |
| [google-research/football](https://github.com/google-research/football) | Python/C++ | Apache-2.0; its [engine folder carries the Unlicense](https://github.com/google-research/football/blob/HEAD/third_party/gfootball_engine/LICENSE) | 2025-06-17, archived | Ships [animations](https://github.com/google-research/football/tree/master/third_party/gfootball_engine/data/media/animations) by category (ballcontrol, celebration, deflect, highpass, interfere, movement, pass, shot, sliding, trap, trip…) and [segmented player models](https://github.com/google-research/football/tree/master/third_party/gfootball_engine/data/media/objects/players/models) |
| [FVitor7/wepes3d](https://github.com/FVitor7/wepes3d) | Python | MIT | 2026-11-01 | Best format documentation. The README excludes its bundled game files from the MIT grant |
| [juce/fiveserver](https://github.com/juce/fiveserver) | Python | BSD-2-Clause | 2026-11-11 | Network server; little visual value |
| [moth1995/PES5_WE9_LE_CameraTool](https://github.com/moth1995/PES5_WE9_LE_CameraTool) | C# | MIT | 2025-09-18 | Camera zoom patcher |

- The Gameplay Football animation files are plain text: one line per joint (player, body, middle, neck, left_shoulder, left_elbow, left_thigh, left_knee, left_ankle…) with frame number and quaternion. [base.anim.util](https://github.com/google-research/football/blob/HEAD/third_party/gfootball_engine/data/media/animations/base.anim.util)

**Copyleft (GPL): fine to run and study; copying code makes a distributed derivative GPL**

| Project | Language | Licence | Last push |
|---|---|---|---|
| [kilnan/pes6-recomp](https://github.com/kilnan/pes6-recomp) | C++ | GPL-3.0 | 2026-12-16 |
| [lazanet/PES6-AFS-Tools](https://github.com/lazanet/PES6-AFS-Tools) | Java | GPL-3.0 | 2019-07-02 |
| [lazanet/PES-Editor-6](https://github.com/lazanet/PES-Editor-6) (fork of Compulsion's PES Editor, © 2008–9) | Java | GPL-3.0 | 2019-07-03 |
| [moth1995/PES5WE9LE-model-importer](https://github.com/moth1995/PES5WE9LE-model-importer) | Python (Blender) | GPL-3.0 | 2026-08-29 |
| [lazanet/io_scene_sef](https://github.com/lazanet/io_scene_sef) (PES6 stadium importer, basic export) | Python (Blender) | GPL-2.0 | 2026-01-09 |
| [ThePrits/pes6-basekits](https://github.com/ThePrits/pes6-basekits) (batch kit generator) | not recorded | GPL-3.0 | 2026-09-19 |

**Not usable in a monetised project, or look-only**

| Project | Licence | Last push | Note |
|---|---|---|---|
| [PES-GANG/PES-6-EZ-KITMAKER](https://github.com/PES-GANG/PES-6-EZ-KITMAKER) | PolyForm Noncommercial 1.0.0 | 2026-12-15 | 3D kit maker; non-commercial only |
| [Subarasheese/pes6decomp](https://github.com/Subarasheese/pes6decomp) | none | 2026-12-04 | Decompiled Konami code: read the docs for facts, never copy |
| [kitserver6](https://github.com/kitserver/kitserver6), [kitserver5](https://github.com/kitserver/kitserver5) | no licence file | 2021-04-23 / 2026-06-09 | The reference for texture conventions |
| [PeterC10/PESEditor](https://github.com/PeterC10/PESEditor) | none | 2024-03-03 | Option File Editor |
| [MjTs140914/PES_Face_Hair_Modifier](https://github.com/MjTs140914/PES_Face_Hair_Modifier) | none | 2023-03-05 | Blender face/hair editor |

- Game Graphic Studio, DKZ Studio and AFS Explorer circulate as closed freeware; I found no source repository. [GGS mention](https://www.moddingway.com/file/290.html), [DKZ Studio page](https://www.moddb.com/downloads/dkz-studio-v092-beta)

### Inferences
- The Unlicense text in the engine folder says "this software"; the animation and model files sit in the same folder with no separate notice, so they are most likely covered, but no file says so explicitly. Some player textures there are image files of unknown origin, so take animations and avoid textures.
- Retargeting Gameplay Football clips onto an original 19-bone skeleton is the fastest legal route to a football motion library.
- File-format facts, sizes and constants are safe to use; copying source text from unlicensed or decompiled code is not.

### Gaps
- No open-source PES5/PES6-style *renderer* or remake engine with a permissive licence was found.
- Frame rate of the Gameplay Football clips was not checked.

---

## 3. How kits, faces and hair are painted

### Takeaway
Sizes and pipelines are documented, but no good public tutorial on the *shading conventions* (fold painting, colour ramps) could be read; those will have to be derived from visual study of gameplay footage.

### Cited Findings
- Kits are one flat sheet for shirt, shorts and socks, saved as an indexed PNG with at most 256 colours; the ks6 manual uses a mask image where red marks the shirt, blue the shorts and yellow the socks. [ks6 manual](https://github.com/kitserver/kitserver6/blob/HEAD/docs/manual.html)
- Names and numbers are separate font textures placed by the game, not painted on the shirt. Same source.
- A PES 6 face tutorial describes two routes: default-size faces ("128 x 64") or HD faces with a free size; it starts from a shared "Face Base" in Blender with model left and texture right, and says not to move the marked edge points because they join the neck. `[excerpt]` [Scribd tutorial](https://es.scribd.com/document/880028793/Script-Tutorial)
- Community face makers use a 50%-opacity photo behind the model as reference and finish textures in Photoshop or GIMP. This thread is about FIFA-era faces, not PES6. `[excerpt]` [soccergaming "Ivo's faces"](https://soccergaming.com/forums/threads/ivos-faces.179796/)
- PES5 kits often layered generic shirt components from 2004 designs. [Museum of Jerseys](https://museumofjerseys.com/2020/10/21/the-case-for-evolution/)

### Inferences
- Since pitch and stadium are unlit and players only get per-vertex light, folds, seams and facial shadow must be **painted into the texture**.
- A workable original pipeline: draw kits in code at 512×256 → add painted folds and seams → quantise to 256 colours → downsample to 256×128 for match shots. Faces: paint at 64×128 with one 256-colour palette.

### Gaps
- No readable source for fold-shading conventions, typical colour ramps, or hair painting.
- The evoweb thread on [PES6 kit editing](https://evoweb.uk/threads/kit-editing-on-pes6.35188/) was read and contains no technical detail.

---

## 4. Classic patches and what Korean fans remember

### Takeaway
Korean demand is well evidenced: a fully Korean-voiced K-League edition, a widely spread fan 한글화 patch, and press noting 박지성 in the starting line-up. A specific 2005/06 PES6 patch or a 박지성 face patch could not be documented.

### Cited Findings
**Korea**
- WE9 was released in Korea on 25 August 2005 with only the manual translated. [gamemeca 55358](https://www.gamemeca.com/view.php?gid=55358)
- "K리그 위닝 일레븐 9 아시아 챔피언쉽" was announced for December (2005) with K-League, J-League and European clubs, and **fully Korean commentary and subtitles**. [gamemeca 56532](https://www.gamemeca.com/view.php?gid=56532)
- A ~400 MB fan 한글화 patch for PC PES4/WE8, built from the PS2 K-League edition's Korean text and voice, spread through warez sites; Konami Marketing Asia said it would act strongly against distributors. [gamemeca 52716](https://www.gamemeca.com/view.php?gid=52716)
- WE10 (Korean listing: 11 May 2006) feature: the Manchester United licence was not obtained, but 박지성 is in the team's starting line-up, "매우 즐거운 일" for Korean fans. It also describes friends settling things at the 플스방 with "그래. 근데 너 위닝 좀 하냐?", the new L1+R1 quick restart, and ~200 teams / 5,000 players. [gamemeca 121630](https://www.gamemeca.com/view.php?gid=121630)
- Review of the WE9 LE PC version: Man Utd without its proper name, 박지성 on the bench list but with high ratings and two assists on the right wing in the test match, 이영표 strong. [etnews 2006-04-08](https://m.etnews.com/200604080005)

**International**
- The long-running hub is evoweb's [Retro-PES Corner](https://evoweb.uk/threads/the-retro-pes-corner.78697/); a page I read lists PES6 option files by Fabri55 and Juventino32 and a PES5 referee module by marqisspes6. [page 536](https://evoweb.uk/threads/the-retro-pes-corner.78697/page-536)
- A user there was looking for a 1990s Premier League patch for PES6. [thread](https://evoweb.uk/threads/newbie-to-the-pes-6-modding-scene-looking-for-90s-premier-league-patch.91015/)
- Real 2005/06 Premier League kits for reference: [Footy Headlines gallery](https://www.footyheadlines.com/2017/08/all-kits-of-premier-league-05-06.html)

### Inferences
- Strong nostalgia triggers for Korean viewers: 플스방 rivalry, Man Red with 박지성, and the clock/score/radar layout. This is my reading of the articles, not survey data.
- 박지성 bench (WE9 LE) vs starting (WE10) is a difference between two games, not a contradiction.

### Gaps
- Not found: a named 박지성 face patch, a WE10 한글패치 page, a K-League patch for PES6, or a documented 2005/06 PES6 patch.
- namu.wiki refused access (403), so its fan-memory sections were not read.

---

## 5. Team names, licences and player ratings

### Takeaway
In PES5, Man Utd was "Man Red" and Birmingham City "West Midlands City"; in PES6 Man Utd was licensed and Tottenham was "North East London". Burnley appears in no list I found, so it needs a fully original kit and name plate.

### Cited Findings

| Real club (2005/06) | PES5 / WE9 | PES6 / WE10 |
|---|---|---|
| Manchester United | "Man Red", unlicensed. [Museum of Jerseys](https://museumofjerseys.com/2020/10/21/the-case-for-evolution/) | Licensed under its real name. `[excerpt]` [MobyGames](https://www.mobygames.com/game/24827), [Neoseeker](https://neoseeker.com/forums/32467/t772453-real-club-names). See conflict below |
| Birmingham City | "West Midlands City". `[excerpt]` [Neoseeker PES5 list](https://www.neoseeker.com/forums/25233/t591985-real-club-names-list/), [PES wiki](https://proevolutionsoccer.fandom.com/wiki/English_League) | Absent from the fan lists found. `[excerpt]` [Neoseeker](https://neoseeker.com/forums/32467/t772453-real-club-names) |
| Tottenham Hotspur | Not confirmed | "North East London". `[excerpt]` [Neoseeker](https://neoseeker.com/forums/32467/t772453-real-club-names) |
| Arsenal | Licensed. [Wikipedia PES5](https://en.wikipedia.org/wiki/Pro_Evolution_Soccer_5) | Licensed. `[excerpt]` [Neoseeker](https://neoseeker.com/forums/32467/t772453-real-club-names) |
| Chelsea | Licensed. [Wikipedia PES5](https://en.wikipedia.org/wiki/Pro_Evolution_Soccer_5) | "London FC". `[excerpt]` [MobyGames](https://www.mobygames.com/game/24827) |
| Burnley | Not found | Not found |

- **Conflict:** gamemeca says WE10 had no Man Utd licence, while sources on the European PES6 say the club was licensed. WE10 came out in April 2006 (Japan) and PES6 in October 2006 (Europe), so they are different releases. [gamemeca](https://www.gamemeca.com/view.php?gid=121630), [Wikipedia PES6](https://en.wikipedia.org/wiki/Pro_Evolution_Soccer_6)
- PES5's Man Red was the only unlicensed club whose in-game change kit matched reality (blue with red trim). [Museum of Jerseys](https://museumofjerseys.com/2020/10/21/the-case-for-evolution/)
- WE10 had national-team licences for Argentina, Italy, England, the Netherlands and Spain with real player names. [gamemeca](https://www.gamemeca.com/view.php?gid=121630)

### Inferences
- Birmingham's absence from PES6 fits its relegation in 2006; Burnley played in the second tier in both seasons.
- For a 2005/06 Man Utd v Birmingham scene, "MAN RED v WEST MIDLANDS CITY" is the period-accurate PES5 caption. It also avoids using club names as if licensed.

### Gaps
- The in-game stat names and 박지성's exact numbers in PES5/PES6 were not found in a readable source.
- Which Man Red players had altered names was not found.

---

## 6. Legal: Konami's position and what a monetising creator should avoid

### Takeaway
I found no Konami guideline for PES5/PES6 or for fan-made look-alikes. The eFootball guideline shows what Konami objects to: modified content, extracted elements, game music, and false "official" claims. A code-only recreation with original assets avoids the first three by construction, but club, player and broadcast rights are separate and remain open.

This is research, not legal advice.

### Cited Findings
From Konami's [eFootball video guidelines](https://www.konami.com/efootball/en/page/video-guidelines) (effective 02/12/2026, individual users, eFootball only; a [Korean version](https://www.konami.com/efootball/ko/page/video-guidelines) exists):
- Platform monetisation "is not considered commercial use for the purpose of these Guidelines only".
- Prohibited: "Posting content that includes modifications or results of analysis of the Game not publicly disclosed by us".
- "Do not extract and use only specific elements contained in the Game, such as images of players."
- "You may not use music from the Game in your Gameplay Imagery."
- Titles, thumbnails and tags should "not focus on any specific league, club, team, player, emblem".
- No false claims such as "official", "authorized" or "provided by the club".
- Player images from the game may not be used as generative-AI input.
- Konami may request deletion of any post, and does not answer questions about interpretation.

Other:
- Konami's Korean arm publicly threatened action against distributors of a fan patch that contained extracted Korean text and voice. [gamemeca 52716](https://www.gamemeca.com/view.php?gid=52716)
- One search for a Konami takedown of a PES patch or PES decompilation repository found none. The same search did surface Take-Two's action against the [reverse-engineered GTA III/Vice City code](https://pcgamer.com/hackers-release-reverse-engineered-versions-of-gta-iii-and-vice-city-rockstar-busts-them).

### Inferences
**Avoid**
- Any extracted Konami texture, mesh, animation, font, sound, commentary or menu music, including anything inside a fan patch.
- The PES / Winning Eleven / Konami / eFootball names or logos as channel branding, or a pixel copy of the game's logo and menus.
- Real broadcast footage or broadcast audio in the upload.
- Kit crests and sponsor logos copied from image files.
- Wording that suggests an official link to Konami, a league or a club.

**Lower risk**
- Original code; original meshes and textures drawn to the same sizes and limits.
- An original HUD with similar layout but its own font and graphics.
- PES-style alias names and simplified, unbranded kits in the right colours.
- "PS2-style" or "retro football game style" as a description.

**Still open even with original assets**
- Player likeness and names, club trade marks and kit designs. These need a separate decision by the channel owner, ideally with professional advice.

### Gaps
- No Konami statement on legacy titles, on mods of PES5/PES6, or on look-alike fan renderings.
- Korean-law specifics (퍼블리시티권, trade marks) were outside this task and not researched.
