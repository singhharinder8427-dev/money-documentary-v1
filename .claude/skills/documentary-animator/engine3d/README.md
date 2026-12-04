# engine3d - the 3D picture engine (engine upgrade 7, owner 4 Dec 2026)

Why: the owner's study of a competitor video ("MEGASPEED", 4 Dec 2026) found 5 gaps in our videos. engine3d closes them:

1. **The camera moves INTO the world** (real perspective, dolly through rooms, doors and windows) instead of sliding over a flat picture.
2. **One continuous action** - every place hands over to the next **through an object** (door, window, screen, photo, beam).
   Owner: "the best, perfect example of creativity and video flow".
3. **One hero object** carries the story and keeps coming back, changed (Jho Low: the 1MDB vault).
4. **Simpler frames** - fewer items, the camera does the work (rules loosened for engine3d scenes, CLAUDE.md 4e).
5. **Sound never stops** - code music + room / city beds under everything, mixed to -14 LUFS.

## How it is built
- **Remotion + three.js** (pinned versions in `package.json`, same stack as the harry-animator-v3 skill). 1920x1080, 30 fps.
- **Places** = 3D meshes in the flat-vector look (soft gradients, no outlines, warm lights on navy nights): `src/places.tsx`
  (towers, skylines, signs, marquee bulbs, silhouette people, gradient walls), `src/kit3d.tsx` (fonts, textures, glows, light beams,
  brand vignette, captions, name tags), `src/World3D.tsx` (world, perspective camera, shadows, our cast as image layers).
- **Everything LOCKED still comes from Python** through `../bridge3d.py`: the cast (engine/actor.py, lip-sync, gestures, listening),
  paper props + stamps (engine/paper.py), name tags (widgets.lower_third), captions, voices, music, SFX and the -14 LUFS mix.
- **One scene = two files**: `videos/<slug>/scenes3d/<scene>.py` (cast, papers, tags, event times, sound) and
  `src/scenes/<Scene>.tsx` (places + camera). Picture times always come from `timing.json` (real voice lengths).

## Render on the Windows PC (owner)
One-time: install Node.js LTS (`winget install OpenJS.NodeJS.LTS`), reopen PowerShell, then in `engine3d`: `npm install`.
Each time (from `videos\<slug>`): `D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\bridge3d.py <scene>`,
then from `engine3d`: `npx remotion render src/index.ts <Composition> out/<scene>.mp4 --video-bitrate=24M`.
The PC uses the NVIDIA card through ANGLE automatically (`remotion.config.ts`).

## Cloud (check stills only, owner OK)
`VOICES_DIR=voices_estimate python <skill>/bridge3d.py <scene>` (estimated, silent line lengths), then
`SCALE=0.5 node tools/stills.mjs 1.0 5.2 ...` -> `qa/still_*.png`. Software WebGL, about 1-2 s per still.

## Rules
- Characters are NEVER redrawn here: only the bridge's frames of our locked cast. Generic crowds = faceless silhouettes.
- Real company / flag colours only on their own objects (CLAUDE.md 3b); graphics keep gold = money, orange = losses.
- Every hand-over between places goes through an object (`into: 'push'` or `'dissolve'` in the scene's segment list).
- Counters sit on a real object (a display, a screen) and are centred on their ink with padding (4c.7).
- Name tags only while that person is on screen, one at a time (A7, A10).
