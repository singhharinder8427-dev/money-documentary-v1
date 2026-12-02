# Checkpoint - 1 Dec 2026 (read this right after START_HERE.md)

## Latest (1 Dec 2026, evening) - branch `style/flat-vector` (NOT merged into main)
- Owner explored code-only looks (`experiments/style-looks/`) and **LOCKED "flat vector + soft shading"** for places and props,
  with our cast unchanged. Details, files and open items: `experiments/style-looks/STYLE_FLAT_VECTOR.md`.
- Not used in any video yet; engine and library untouched.
- 1 Dec (later): 6 more situation stills (`flat_5..10.png`, `flat_more.py`). Owner: keep it on this branch only; make ONE FULL NEW
  VIDEO in this style as the test (cloud render, needs render OK); lock style + instructions on `main` only if that video is good.

- 1 Dec (night): TEST VIDEO started on this branch: `videos/national-debt/` - "Who's Still Lending America $40 Trillion?"
  (English, ~10 min, CLOUD render, Outline B). Script LOCKED. Assets batches 1-3 LOCKED (cast accessories, Bessent / Warsh / Truss /
  guard in `cast.py`, 20 flat-vector places in mixed weather, metaphor props) - see the branch section at the end of `ASSET_LIBRARY.md`.
  Batch 4 background life LOCKED. beats.md filled + APPROVED (estimated timing: `make_estimate_clips.py` -> voices_estimate/).
  End screen: 10 s, variant A (Treasury night), ONE video left + subscribe right (owner format) - `end_screens.py`.
  Next: code shots.py from beats.md (+ small props: top-down desk, price-tag scale, trading counter, London desk, Russia vault door,
  sepia rate dial; company logos after colour check) -> `VOICES_DIR=voices_estimate make_video.py qa` -> owner narration -> ask before render (cloud).
  2 Dec: shots.py CODED (128 shots) on flat_sets.py (25 flat-vector engine sets + moving life) + nd_props.py. QA on estimated timing:
  22 sheets reviewed, 18 findings fixed + re-checked (stage check clean, beat check: end screen only). kit.py: accessory + watch fixes;
  audio.py: 'rain' room tone. NEXT: owner sends narration (voice_script.md, NARRATOR lines only) -> narration.mp3 in videos/national-debt
  -> make_video.py voices -> check -> qa -> ask before cloud render. Logos (SVB, Alphabet, BNP Paribas) still PENDING colour check.

## Earlier (1 Dec 2026)
- **The Race for the Ocean Floor** (English, 7:29, PC render, end screen) is DONE and CLOSED: rendered, youtube.md +
  "$7 TRILLION RACE" thumbnail prompts ready. Owner: best and least repetitive video so far - reuse its recipe.
  Open items (the $7T narration line before upload, etc.): `videos/ocean-floor/CHECKPOINT.md`.
- Next: a NEW project - start with CLAUDE.md step 2.

## Earlier (29 Nov 2026)
- **The $15 Billion Bitcoin Seizure** (English, ~5:20, PC render, no end screen): script + assets locked, shots coded, QA fixed,
  owner's narration in. NOT rendered yet. Full status + next steps: `videos/bitcoin-seizure/CHECKPOINT.md`.
- Trillion Morning HINDI is still paused at its own checkpoint: `videos/trillion-morning-hindi/CHECKPOINT.md`.

# Older notes (24 Nov 2026)

## 0. Latest (24 Nov 2026)
- **The Nvidia Files - Part 2** ("Who Warned Trump About Nvidia's CEO?", 6:10) is **DONE and LIVE on YouTube** (category
  Education). Rendered on the owner's PC; the owner made the thumbnail. Details: `videos/nvidia-files-part2/CHECKPOINT.md`.
- All Part 1 + Part 2 assets are LOCKED in `ASSET_LIBRARY.md`.
- **New standing rule (CLAUDE.md step 2):** every next video is about what people are actively SEARCHING for - show the search
  evidence before picking the topic and title.
- **Next video:** start with CLAUDE.md step 2 (search-demand idea, script / length / PC-or-cloud questions). Also apply
  `research/APPLY_NEXT_VIDEO.md` (competitor-style research).
- PC note: the Parakeet speech-to-text model is not in `D:\models`, so `make_video.py check` fails on the PC (download it or check in the cloud).

## 1. Where we were (22 Nov 2026)
- **"The Nvidia Files - Part 1"** ("How Nvidia's CEO Ended Up at Dinner With a Suspected Spy", ~10 min, cloud render,
  no end screen, "subscribe for Part 2" card) - **the owner declared Part 1 done (22 Nov 2026).**
  - Script: `videos/nvidia-files-part1/script.json` (copy in `videos/nvidia-files-part1-draft/`). Shots: `videos/nvidia-files-part1/shots.py` (~173).
  - The last preview render (v2) was made BEFORE the final fixes (quieter sounds, "United States", the new real-colour sets). If the
    owner wants a final file with everything: ask first (cloud or PC), then delete `videos/nvidia-files-part1-draft/voices/` and
    `out/shot_*.mp4`, and run `make_video.py voices -> qa (QA_CHECKLIST.md) -> render -> audio -> final`.
  - ElevenLabs narration (if the owner sends it): `videos/nvidia-files-part1-draft/narration.mp3`, narrator only - character
    dialogue stays Kokoro. The text he records from: `videos/nvidia-files-part1/narrator_clean.txt`.
  - Still open for Part 1: thumbnails (ask for reference thumbnails -> 3 prompts with the `thumbnail-prompt` skill); check the
    unconfirmed facts in `videos/nvidia-files-part1/sources.md`.
- **Next video:** Part 2 (or a new story) - start with CLAUDE.md step 2 (script / length / PC-or-cloud questions).

## 2. The NEW LOOK for every new asset (locked 22 Nov 2026) - CLAUDE.md 3d
1. Draw the real place / office / street / company building / prop scene in **flat 2D with its REAL colours**, matching the real
   one (reference photos give layout + colours; draw fresh in code, never paste or trace a photo). Code goes in
   `engine/sets_src/real_places.py` as `draw_<name>(c)` + `<name>_night()` (light pools, lamp glows, logo colours to keep, which
   colours are light sources).
2. `looks.real_night` puts our brand on it: navy night sky with dots + stars, unlit parts on our 4 navies with a hint of real
   colour, light only from real sources, halftone dots in shadows, gold lamp heads, exact logo colours, **dark-navy dotted
   vignette from the BOTTOM edge only**, paper grain.
3. Register in `engine/sets.py` with `real=` + `night=` (+ `real_fg=` for tables in front of actors), preview with a character
   in front, owner approves, add to `ASSET_LIBRARY.md`, ask "save now or later?".
- Sets already in this look: `night/nvidia_hq`, `night/sg_street`, `night/megaspeed`, `night/diner93`, `night/restaurant`,
  `night/datacenter`, `night/nvidia_office`, `night/newsroom`, `night/desk_clean`. The old navy versions (`ng_scenes.py`) were deleted.
- The Ponzi-era night-print sets (`night/office`, `night/street`...) still work and stay LOCKED.
- Reference stills: `branding/real_night_look_step1_flat.png` (step 1) and `branding/real_night_look_nvidia_hq.png` (step 2,
  made with the earlier round vignette - the locked vignette is bottom-only).

## 3. Everything learned in this project (also FIXES.md 27-38, QA_CHECKLIST.md, CLAUDE.md)
- **QA every time** with `make_video.py qa` + `QA_CHECKLIST.md`, before a render and on the finished video. The owner checks every
  small detail: picture matches the line, props held / grounded, faces match the emotion, every movement has a sound, stamps gold,
  no text overflow, no repeated backdrops, the camera never crops a graphic, speech-to-text on every voice clip.
- **Sound levels:** ring, pops, chapter boom and card typing all stay soft under the voice.
- **Voices:** write "United States", not "U.S."; delete `voices/` after any script change; espeak-ng must be installed (Kokoro
  drops words without it).
- **Props** are built in `engine/props.py` and listed in the library; never drawn ad hoc inside a shot.
- **Real companies:** brand colours + a rough 2D logo drawn fresh (Nvidia green eye `#76B900`).
- **Synopsis hook** before chapter 1 (like Ponzi) builds suspense - keep doing it.
- **Use library modules** (maps, flags, calendars...) where the story fits, never many at once.
- **Owner workflow:** collect the full feedback list before changing anything; PowerShell commands one per block; never save or
  render without the owner's OK.

## 3b. Research to apply to the NEXT video (23 Nov 2026)
Read `research/APPLY_NEXT_VIDEO.md` (owner's competitor-style research, files in `research/competitor-style/`). Not applied to Nvidia Files Part 2. Nothing built, nothing rendered.

## 4. On the owner's PC
```
cd D:\money-documentary-v1
git pull
claude
```
First message to Claude Code: "Read CHECKPOINT.md and continue."
