# Checkpoint - 26 Dec 2026 (read this right after START_HERE.md)

## LATEST (26 Dec 2026) - MALONE LAM (case 003): ALL SHOTS CODED, automatic check clean, NOT rendered, no narration yet
Video: `videos/malone-lam` - "How a 20-Year-Old Stole $245 Million and Got Caught in 31 Days", THE DIRTY DOLLAR FILES case 003, English, about 8:24 incl. the end
screen (owner, 26 Dec: keep "The Coin"). Script locked + shot plan approved 24 Dec.
- **Code:** `ml_core.py` (timing, captions, chapter tabs, transitions, acting), `ml_kit.py` (shared pieces), `ml_places4.py` (16 small sets), shots in `ml_ch0.py` (hook)
  .. `ml_ch5.py` (verdict), runner `ml_video.py` (`check`, `qa`, `still`, `list`, `render`). Every element lands on a word.
- **Timing is an ESTIMATE** (155 wpm). When the narration arrives: write `timing.json` (as `videos/gta6-hacker/owner_voice.py` does); every shot re-times itself; run the check again.
- **Check:** `python3 videos/malone-lam/ml_qa.py` -> `qa/malone-lam-qa-report.md`, all rows pass; stills of every shot looked at (owner OK for check stills, 26 Dec).
- **Not done:** court news (hearing of 8 Dec 2026; the script says "facing up to 20 years"), narration, sound mix (no `ml_audio.py` yet, row A4 not run), company colours on their
  brand pages, render (cloud, ask first), thumbnails, `youtube.md`.
- Small sets and props of this pass are CREATED (Claude) in `ASSET_LIBRARY.md`.
- Finished in between: GTA 6 One Day (Dec 8) and The GTA 6 Hacker, case 002 (final render 13 Dec, title chosen 17 Dec); upload status not recorded.

## EARLIER (6 Dec 2026) - ELON video FINISHED: full video rendered (cloud), owner: "Perfect"; upload files done; all merged into main
Video: `videos/elon-trillionaire` - "How Elon Musk Became the First Trillionaire", English, 6:01 (361.3 s), whole video in the
flat 2.5D style (opening `flat_trial_bank30.py` + `flat_ch1..4.py`, joined by `flat_full.py`, shared kit `flat25.py`), the owner's
ElevenLabs narration, end screen 'The Coin'. Work came from branch `claude/vigilant-cerf-1um0kq`; merged into `main` on 6 Dec 2026.
- Render: cloud, 5 Dec 2026 (owner OK). 24 Mbps master `out/elon_trillionaire_flat.mp4` (~994 MiB) stayed on that cloud machine,
  NOT in git; the owner got a 9 Mbps copy. 11 frames of the finished file checked; -14 LUFS. Owner watched it: "Perfect".
- Check log (every QA round, owner findings, full-video pass): `qa/elon-issue-log.md`. Owner rules from this video: FIXES.md 65-71,
  CLAUDE.md 3f (Claude designs places/props itself, research first, grounding + depth order), 4e (engine3d "flow" style),
  dialogue rules (speakers inside the action, recurring cast, no tags on generic roles), window views clipped to the glass,
  chapter cards = next place blurred (no stars), red round stamps (`paper.round_stamp`).
- Upload: `youtube.md` (3 titles - recommended "How Elon Musk Became the First Trillionaire", description with chapters + 22
  sources, tags, checklist), `thumbnails/prompts.md` (3 painted prompts, test A "ALL IN / $1 TRILLION" first). A pinned comment
  was written in chat on 6 Dec (not saved in the repo; it says "one every week" - change that to the real upload schedule).
- Before upload: re-check $887B (Bloomberg, changes daily); S24 (Tesla in the S&P 500) + S26 (US population) primary links;
  Tesla red #E82127; Compaq / X.com / Twitter colours (sources.md S28).
- Assets: every Elon place / prop / character in `ASSET_LIBRARY.md` is now LOCKED (owner, 6 Dec 2026: approved the finished
  video), incl. `musk_1995` in `engine/cast.py`. The engine3d Jho Low hook pieces stay CREATED (Claude) - that test video is not approved yet.
  The other open notes above (master file, upload re-checks, pinned comment, the Elon session's unsaved one-line edits) were set
  aside by the owner on 6 Dec ("ignore all").
- Re-render on the PC (only with the owner's OK), from `D:\money-documentary-v1`: `make_video.py voices` (in the video folder) ->
  `bridge3d.py full` (writes `engine3d/public/elon-trillionaire/full/` incl. `mix.wav` + `timing.json`) -> `make_words.py` ->
  from `.claude\skills\documentary-animator`: `python ..\..\..\videos\elon-trillionaire\flat_full.py` (stills: `flat_full.py still 12.3 100`,
  a clip: `flat_full.py seg 150 170`).
- Jho Low: `videos/jho-low/youtube.md` + `thumbnail_prompts.md` exist (made in the Elon branch). The engine3d Jho Low hook test
  (`videos/jho-low/scenes3d/hook.py`) is still waiting for the owner's PC render. Whether the final Jho Low PC render was watched is not recorded.
- Next: owner uploads Elon (thumbnails A/B/C) -> next video (ask script / length / PC-or-cloud / Hindi-or-English, search evidence first).

## EARLIER (5 Dec 2026, IST night) - ELON video: Chapter 1 redrawn in the LOCKED flat 2.5D style (code + cloud check stills only)
Video: `videos/elon-trillionaire` - "How Elon Musk Became the First Trillionaire". Work branch of this session: `claude/vigilant-cerf-1um0kq`
(fast-forwarded from `claude/hopeful-einstein-yitvcx`; NOT pushed - the owner said "later").
- Owner-approved reference: bank opening v4 (`flat_trial_bank30.py`, 0-32.5 s, "mindblowing ... everything on point"). The rest of the
  video is redrawn in this style, reusing the tested 70-shot plan content.
- Chapter 1 (32.5-90.6 s, n008-n020) built: `flat_ch1.py` + shared kit `flat25.py`; real word times `make_words.py` ->
  `flat_words_all.json` (cloud voices, matches the PC Whisper times within ~0.2 s). Ends on the "ONE-WAY TICKET" chapter card.
- QA round 6 in `qa/elon-issue-log.md` (15 findings, all fixed). New places/props in `ASSET_LIBRARY.md` (CREATED (Claude)).
  Chapter 1 sounds re-placed in `scenes3d/full.py`; mix rebuilt.
- Check stills: `python flat_ch1.py still 40.7 59.8 ...` (from the skill folder) -> `videos/elon-trillionaire/previews/ch1_*.png` (not in git).
- Next: owner looks at the stills -> OK to render Chapter 1 as a video (PC or cloud, ask) -> then Chapter 2 "One-Way Ticket" (n021-) the same way.
  PC order: `make_video.py voices` -> `bridge3d.py full` -> `make_words.py` -> `flat_ch1.py`.

## EARLIER (4 Dec 2026, evening IST) - NEW 3D ENGINE (engine3d) built, Jho Low hook test ready for the owner's PC render
Branch `claude/hopeful-einstein-yitvcx`. Owner studied a competitor ("MEGASPEED", Paper Billions / Atlas Napkin style) and asked
for its 5 qualities in our engine "any how" (CLAUDE.md 4e, FIXES.md 65).
- Built `engine3d` (Remotion + three.js, `.claude/skills/documentary-animator/engine3d/README.md`) + `bridge3d.py` (our locked cast,
  papers, tags, captions, voices + music + beds + SFX at -14 LUFS from Python).
- Test scene = the Jho Low hook n001-n008 as one camera ride: red carpet -> doors -> cinema -> beam -> booth + gold DOJ stamp ->
  WALL ST -> sky -> globe -> Malaysia -> KL -> photo on the FBI board (Agent + Analyst) -> vault photo -> the 1MDB vault (hero object).
  Files: `videos/jho-low/scenes3d/hook.py`, `engine3d/src/scenes/JhoLowHook.tsx`.
- Cloud check stills done on estimated timing (owner OK); preview sheet `videos/jho-low/previews/engine3d_hook_preview.jpg` (not in git).
- Owner decisions: Remotion + 3D; rules loosened for engine3d scenes; final test render on the Windows PC (needs Node.js once).
- Next: owner renders the test on the PC (bridge3d.py hook -> npx remotion render), watches, gives feedback -> approve the look
  (ASSET_LIBRARY.md "engine3d places", PENDING) -> plan the next video in the flow style.


## EARLIER (4 Dec 2026, IST afternoon) - Jho Low DONE in code, QA all clean, cloud render made, owner renders on the PC
Branch `claude/affectionate-ptolemy-kb25wu` (merged into `main` since).
- Video: `videos/jho-low` - "The $4.5 Billion Heist That Paid for The Wolf of Wall Street", 109 shots, 9:35, end screen
  'The Coin', real ElevenLabs narration (`narration.mp3`).
- QA before render: layout probe 0 findings (now incl. SCALE OFF), `scripts/qa_check.py` A1-A11 PASS, stage + beat checks ok.
  Issue log `qa/jho-low-issue-log.md`. FIXES.md 63 (layout probe), 64 (real-world scale check).
- A cloud test render was made (owner OK, 4 Dec): speech match 0.931, frames sheet checked. Files are NOT in git (`out/` is
  ignored). Lesson: `make_video.py render` SKIPS shot files that already exist in `out/` - use `FORCE=1` (or delete
  `out/shot_*.mp4`) after code changes, or old shots end up in the video.
- Owner renders the final on the Windows PC (commands: voices -> render (FORCE) -> audio -> final -> check).
- New PENDING asset: `flat/jl_street_close` (street_day with the painted-in cars removed, n028). Other PENDING assets as below.
- Next: owner watches the PC render once for timing -> feedback -> thumbnails (ask for reference thumbnails, 3 prompts,
  `thumbnail-prompt` skill) -> `youtube.md` (title, description with chapters + sources, tags).

## EARLIER (4 Dec 2026) - Jho Low FULL FIX PASS done in code, nothing rendered
Owner task "Full fix pass + permanent QA upgrade" (Parts A-F) + "Fix every flaw right now and give me log".
Branch `claude/affectionate-ptolemy-kb25wu`.
- Issue log with "Fixed how": `qa/jho-low-issue-log.md`. Automated QA: `qa/jho-low-qa-report.md` (A1-A9 all PASS).
- New rules: CLAUDE.md 4d + QA_CHECKLIST.md "Visual QA Checklist", `SCALE_REFERENCE.md`, FIXES.md 56-62, the script `scripts/qa_check.py`.
- PENDING approval (need preview stills = ask first): parchment stage, calm room, contact shadow, new transitions,
  SFX families, premiere press pen, walking silhouettes + ID card (ASSET_LIBRARY.md, bottom).
- Open: confirm the n025 tag wording ("THE FAMILY MEMBER") against sources.md; check the 1MDB / Red Granite brand colours;
  manual checks M1-M7 need stills; D7 (in-memory frame checks) not run yet.
- Next: owner approves preview stills of the PENDING assets -> QA stills -> test clip -> full render (ask PC or cloud).

## EARLIER CHECKPOINT (1 Dec 2026)

## LATEST (2 Dec 2026, evening) - ENGINE UPGRADES 1-4 DONE (owner-approved, tested on National Debt shots in the cloud)
Branch `claude/practical-hawking-6eiz33` (not merged into main yet - ask the owner). All opt-in; National Debt is untouched.
1. Camera + transitions (`engine/camera.py`, `engine/transitions.py`, rack focus in `shots.wide`) - owner: "looks awesome".
2. Character motion (`engine/motion.py`, `engine/actor.py`) - owner: "everything on point".
3. Depth that follows the camera, foreground pieces, light + air, stricter QA beat checks, flat-vector bridge
   (`engine/depth.py`, `engine/foreground.py`, `engine/ambience.py`, `engine/beats.py`, `engine/flatlib.py`).
4. Live graphics (`engine/live.py`, `Wd.LIVE = True`): LED chapter titles, typed cards with self-underlining gold words, rolling
   LED counters, split-flap date tags, swinging tags, live charts.
How to switch them on: `.claude/skills/documentary-animator/SKILL.md`, "Engine upgrades 1-4". Owner feedback: FIXES.md 45-48.
DECIDED (owner, 3 Dec 2026): flat-vector illustration is the OFFICIAL video style (CLAUDE.md 3d, BRAND.md); thumbnails
stay painted. Engine upgrades 5-6 also done: infographic kit + motion pack (ASSET_LIBRARY.md).
Open: chapter titles ~4 s in the next video (confirm); the script
checklist + topic lanes below still apply to the next video.

## EARLIER (2 Dec 2026) - flat-vector test video DONE in the cloud, merged into main, owner renders the final on the PC
- `videos/national-debt/` "Who's Still Lending America $40 Trillion?" (English, 10:55, flat vector + soft shading look).
  v2 = owner feedback applied: night + day only (no rain / snow / blossoms / sunset, no rain sound), no clouds over the flag,
  charts inside their screens, fewer longer shots (same-place lines merged, smooth joins), channel end screen A.
- Channel end screen A "The Coin" LOCKED for every video (`branding/end_screens.py`, BRAND.md, CLAUDE.md step 4).
- Owner's narration: `videos/national-debt/narration.mp3` (5 ElevenLabs parts joined). n118 "four hundred one k" kept (owner).
- Owner watched the PC render (2 Dec): FINAL, do not change. youtube.md + thumbnail_prompts.md done (test A vs B).
- Still open: owner liked the style; "make flat-vector the standard look" not said yet. Next-video upgrades (transitions,
  camera, character motion, more elements + script checklist) to propose at the start of the next video.

### NEXT VIDEO - owner's notes (2 Dec 2026), propose these first, change nothing until the owner says
- Engine: smooth transitions (match cut / push / wipe / dissolve - today hard cuts via concat copy), camera that follows
  the action (pan to the speaker, push in on a new prop at beat times, rack focus), better character motion (blended
  poses with wind-up/settle, head turns to the speaker, word-timed gestures, better walk), more elements (living sets,
  foreground parallax, stricter 3 s beat check). Test on 2-3 shots, show stills. Order: camera + transitions, motion, elements.
- Script checklist: hook opens on a concrete object/number; conflict + players + one mystery before the title card;
  no >40 s of rules/filings without money/power/everyday impact; tie every big topic to the viewer's paycheck, savings or
  prices early and often; one-line spoken transition at every new country/company/time jump; pattern interrupt (quote card,
  map zoom, comparison chart) on technical parts; end on a strong summary line (no "that's it", no slow-down); narrator
  names one specific Dirty Dollar video on the end screen; no silent padding past the 10 s end screen.
- Topic lanes (owner's outlier report, Sept-Nov 2026): "who funds the system" mechanism stories (debt / who's lending,
  up to 8.6x); resource & infrastructure chokepoints (mining, energy, data-center water/power, 17.7x); AI money (Nvidia,
  Anthropic IPO, 44x). Small channels win with ONE concrete hook, not a broad summary. Still show search evidence first.

### Render on the PC (PowerShell, one command at a time)
```
cd D:\money-documentary-v1
git pull
cd videos\national-debt
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py voices
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py render
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py audio
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py final
```
`voices` cuts narration.mp3 into line clips + makes the Kokoro character lines (needs the Kokoro model in D:\models).
First run builds the 25 flat-vector sets into `.cache\flat_sets` (a few minutes). If a render is ever repeated after
changes, add FORCE=1 (`$env:FORCE=1` before `render`) - otherwise old shot files are reused. Result: `out\final.mp4`.
