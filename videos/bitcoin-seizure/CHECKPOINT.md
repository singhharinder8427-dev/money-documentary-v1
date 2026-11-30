# Checkpoint - The $15 Billion Bitcoin Seizure (CLOSED 30 Nov 2026)

"How the US Seized $15 Billion in Bitcoin From a Scam Empire" - English, US audience, ~5:20, render on the owner's PC,
NO end screen (subscribe line ends it), no wallet chapter. Angle A "follow the coins". Nothing rendered as video yet.

## Done
- Research: `fact_sheet.md`, `sources.md` (DOJ release 25-1031, Elliptic, Arkham, NBC/OCCRP, CourtListener 1:25-cv-05745, Treasury).
  Chen Zhi is CHARGED, not convicted (always "prosecutors say"). BTC ~$59,500 on 28 Nov -> "about seven and a half billion".
- Script LOCKED by the owner (73 lines, 23 dialogue): `script.md`, `script.json`, `voice_script.md`, `narrator_clean.txt`.
- Assets LOCKED (ASSET_LIBRARY.md): Chen Zhi (`chen`), The Judge (`judge`, kit `outfit='robe'`), kit `goatee`, Prince crown logo,
  sets mining_farm / prince_hq / compound / scam_floor / phone_farm / brooklyn_court / courtroom / courtroom_bench / auction,
  props_btc (wallet, address match, gold coin, golden key, watch, yacht, jet, painting, gavel), flags cambodia / uk.
  PENDING: `night/gala` (built 29 Nov for shot n012-n014, owner has not approved it yet).
- `shot_plan.md` approved; `shots.py` coded (84+ pictures). QA run twice, 18 findings fixed (counters off the caption bar,
  every phone held by a hand, judge behind the bench, no day set in a night chapter, stamps/labels in the HUD, n039 cut on the words).
- Owner's ElevenLabs narration (two files joined, 4:23): `narration.mp3` -> `make_video.py voices` -> 73 clips.
  Speech check (Whisper) on every clip: all complete (only number-format / "Lou Bien" flags).
- Engine: voices.py falls back to Whisper for English when Parakeet is missing (owner's PC); set cache tracks real_places_btc.py.

## CLOSED (30 Nov 2026) - project finished
- `night/gala` LOCKED by the owner. Rendered on the PC: `out/final.mp4` (5:57, 92 shots), `out/captions.srt`, speech check 0.936.
- `youtube.md` ready (title, description, chapters, sources, tags, pinned comment).
- Thumbnails: 3 painted prompts (relatable, ordinary man) in `thumbnails/prompts.md`; the owner paints them in ChatGPT. Test A first.
- Only open item: if the video goes out after ~6 Dec, change n068 "Last week" to "In late November" and re-record that line.
