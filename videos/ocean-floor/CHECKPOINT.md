# Checkpoint - The race for the ocean floor (30 Nov 2026, night IST)

English, US audience, **about 6 minutes**, render on the **owner's PC**, no wallet chapter. Pillar: **Resource Wars**
(content pillars locked in BRAND.md, 30 Nov). Nothing scripted or rendered yet.

## Decided
- Topic chosen by the owner after rejecting Backward Hat Capital (too small) and Nvidia Files Part 3 (already a series).
- **Outline A "The Rock in Your Phone"** approved by the owner (after studying a 50-min reference documentary):
  1. HOOK - "Imagine you're holding a black rock the size of a potato..." (only the hook is second person, then the
     narrator tells the real story - owner's rule for this video).
  2. CH1 Three Miles Down - nodules, "four mines in one rock", grow a few mm per million years, why they matter now.
  3. CH2 China Got There First - most ISA contracts (5), biggest ISA funder 2026, ~75% of cobalt refining, Kunpeng
     robot trial mid-Nov 2026 at 17,500 ft.
  4. CH3 The Island Loophole - "common heritage of mankind", sponsor countries, Nauru sponsors TMC, two-year rule
     (June 2021), ISA missed the deadline, then America's shortcut (Trump EO Apr 24 2025, NOAA decision mid-Dec 2026).
  5. MIDPOINT The Rocks Might Breathe - "dark oxygen" (2024), partly funded by TMC, then disputed; unresolved.
  6. CH4 Who Pays - plumes / noise / unknown species vs rainforest land mines (both sides), EV + phone metals,
     who controls supply and price.
  7. ENDING - callback to the rock in your hand.
- Metaphor objects for the beats system: the rock with a battery inside, a depth gauge 0 -> 17,500 ft, a chessboard on
  the seabed (China vs US), an oxygen bubble rising from a rock.
- From the reference documentary use FACTS only (verified); do NOT copy its watermelon opening, Nauru-history structure,
  "metal apples" nickname, WTC/Titanic depth dive, ocean-god legend ending, or any quotes.

## Files
- `fact_sheet.md` - all facts, sources, the verified additions from the reference documentary, and the uncertain list.

## Script DRAFT written (30 Nov 2026) - waiting for the owner to read and lock
- `script.md` (owner copy), `script.json` (87 lines, 852 words, 21 dialogue = 24%, 7 cards, 5 counters, 4 metaphors),
  `voice_script.md` (narrator lines + PAUSE marks), `narrator_clean.txt`, `sources.md` (S1-S23 + uncertain list), `youtube.md`.
- `build_script.py` regenerates all script files from one line list: edit lines there, then
  `python videos/ocean-floor/build_script.py videos/ocean-floor`.
- Length: 5.5 min speech -> about 6:45-7:00 final (Bitcoin ratio). Optional cuts to 6:00 listed at the end of script.md.
- Correction found while checking: NOAA's mid-December step is a CERTIFICATION; the final permit is expected early 2027.

## Script LOCKED by the owner (30 Nov 2026, "great script"). Fact check 1 Dec 2026: 9 wording fixes (n004 n007 n019 n024 n030 n052 n055 n062 n068, owner approved), all source links filled, list in sources.md. Then 6 American-English rewordings (n024 n047 n049 n053 n055 n087), owner approved; stamps in n047 (NEVER APPROVED) + n049 (ILLEGAL?) + n024 headline (MINING TEST) updated. QA re-run 1 Dec on estimate timing: stage check clean, beat check clean (end screen only), changed shots reviewed OK. Shots n019 card + n062 (no Germany flag) + n024 masthead updated; re-run qa on those 3.

## Assets (step 3) - plan in `asset_plan.md`
- Batch 1 LOCKED (30 Nov): seabed sets + 4 metaphor props + Kunpeng collector (`assets_preview.py`).
- Batch 2 LOCKED (30 Nov): ship at sea, ship deck, control room, winch, lander (`assets_preview2.py`).
- Batch 3 LOCKED (30 Nov): sweetman (ref: SAMS staff photo), geologist, engineer, engineer2, delegate, scientist, scientist2 (`character_preview.py`).
- Batches 4-5 LOCKED (30 Nov): 6 places, small props, logos (NOAA / TMC / ISA), flags, diplomat + executive (`assets_preview45.py`).
  QA: 11 findings fixed (emblem, podium, plates, airstrip, graph, mine, bird, book colour, text overflow, ruler, TMC badge).
  One sheet with everything: `previews/ALL_ASSETS_sheet.jpg`. Minmetals logo BLOCKED (colours unverified).
- (old plan line) batch 4 places, batch 5 small props + logos. Kunpeng real look + Minmetals colours unverified (generic yellow, no logo).
- Cloud setup for previews: `pip install skia-python numpy pillow soundfile scipy`, `apt-get install libegl1 libgl1`, `bash fetch_fonts.sh`.

## ALL ASSETS LOCKED (owner, 30 Nov 2026) - only the Minmetals logo is blocked (colours unverified).

- Batch 6 LOCKED (30 Nov, owner asked for more variety): midwater, seabed_top, seabed_close, isa_hq + 11 props + foreground drift
  (`assets_preview6.py`). Beat estimate: ~153 visual beats for 87 lines (one every ~3 s).

## Next (in this order)
1. End screen: YES (owner, 30 Nov; script.json end_screen 20 s). `beats.md` FILLED (30 Nov, ~153 beats, stages / counters / callbacks planned)
   - owner OK. `shots.py` CODED (30 Nov, ~110 pictures). QA run on ESTIMATED line lengths (`make_estimate_clips.py` ->
   `VOICES_DIR=voices_estimate make_video.py qa`): 18 sheets reviewed, 20 findings fixed, stage check clean, beat check clean
   (only the 20 s end screen, by design). After the narration arrives: delete voices_estimate/, run voices, re-run qa.
   Old plan line: code shots.py from it -> `make_video.py qa` (QA_CHECKLIST.md) -> owner records narration -> voices -> ask before render.
2. Step 3 asset plan: China Minmetals / Kunpeng robot, research ship, TMC collector, seabed set (real-colour night), UN/ISA
   hall, Nauru, White House (LOCKED set exists), the metaphor props; show the library for reuse. Real people only if needed.
3. `make_video.py beats` -> fill beats.md -> shot plan -> QA -> ask before render.
- Watch: NOAA's TMC permit decision (mid-Dec 2026) and any dark-oxygen expedition results - may change the ending.

## Loose files (not part of this video)
- `videos/backward-hat/` (fact sheet + draft script of the dropped topic) - local only, never committed. Delete or keep
  as a future idea - ask the owner.

## Narration + audio mix (1 Dec 2026)
- Owner's ElevenLabs narration (5:33) -> `narration.mp3` -> `make_video.py voices` -> 87 clips, all lines matched.
- Speech-to-text on every clip: OK. Hand fixes in `voices/` (backup of the old list: `voices/clips.before_fix.json`):
  the end of "waters" (n024) and of n032 had been cut into n025 / n035 and moved back; a 0.05 s click cut from n052.
  Kokoro said "Sure." like "shore" -> n018 "Yeah. From three miles down.", n051 "Yep. Different rule books." (remade one by one).
- **Do NOT re-run `make_video.py voices`** while `narration.mp3` is there: it re-cuts the narration and undoes these fixes.
- `make_video.py audio` -> `out/mix.wav`: 7:29, -14.1 LUFS, peak -1.2 dBFS; `check` transcript match 0.978.
- QA on the real timing (1 Dec): 18 sheets reviewed, 8 fixes (calendar years overflowed the card in n030/n053 - fixed in engine/anim.py for all videos; n009 rule book off-frame; n041 flag cropped; analyst name tag on return n034/n050; n026 role "Mining test ship"; extra beats n005/n025/n048_2). Re-checked: clean (only the end screen is thin, by design).
- RENDERED on the owner's PC (1 Dec 2026, owner OK): `out/final.mp4` 7:29, 1920x1080 30 fps ~19 Mbps, 1.1 GB, `out/captions.srt`; 105 shots, 32 min. Frame sheet `out/frames.jpg` checked.
- Next: owner watches once; then thumbnails (ask for reference thumbnails -> 3 prompts, thumbnail-prompt skill) + youtube.md.

## PROJECT CLOSED by the owner (1 Dec 2026)
- Owner: "mind blowing", the most interesting and least repetitive video so far.
- Final: out/final.mp4 (7:29, on the PC in D:/mdv1-ocean/videos/ocean-floor/out), youtube.md (title "China Got There First.
  Now America Wants the Ocean Floor."), thumbnail_prompts.md ("THE $7 TRILLION RACE").
- Open before/at upload (owner's call): (1) record the $7 trillion narration line (youtube.md) so the video matches the
  thumbnail; (2) the owner mentioned "some flaws" but never sent the list; (3) NOAA decision (mid-Dec) / dark-oxygen
  results may date lines n053, n063, n080.
