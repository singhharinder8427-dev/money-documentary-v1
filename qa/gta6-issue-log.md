# GTA 6 - "How GTA 6 Sold $3.79 Billion in One Day" - QA issue log

Minimal QA as asked by the owner (7 Dec 2026): code dry run, shot-plan check, then QA stills (first / middle / last frame
of every shot, `python3 gta_full.py qa`), every sheet reviewed by eye. Rounds 1-2 ran on ESTIMATED timing (155 wpm);
round 3 runs on the owner's ElevenLabs narration (pauses tightened to 0.12 s, `make_narration.py` -> `timing.json`,
report: `qa/gta6-narration-report.md`).

Tools: `python3 gta_full.py check` (every shot at 4 points + every 0.5 s), `plan` (-> `qa/gta6-shot-plan-qa.md`),
`qa [shots]` (-> `videos/gta6-one-day/previews/qa/qa_sheet_NN.jpg`, re-checks -> `qa_fix_NN.jpg`), `still t ...`.

## Round 1 (sheets 1-18, 103 shots) - all fixed

| # | Shot | Finding | Fix |
|---|---|---|---|
| 1 | n001a | Street clock cut at the right edge on "Midnight" | Clock moved to x 2120, camera path re-measured |
| 2 | n001b, n002, n009, n064, n068 | Register's $79.99 sign cut at the right edge in every receipt shot (and a 2nd $79.99 in frame) | Store set: printer moved left (slot x 1000), register moved right and shows WELCOME; all receipt cameras re-pointed (`RX`, `REG`) |
| 3 | n003 | Opened on an empty dark window | Starts on the TV with the download running |
| 4 | n004a | Take-Two wordmark cut at the top and floating over the shelves | Logo on a standee on top of the box pyramid, world tag "THE COMPANY THAT OWNS GTA" |
| 5 | n004b, n007, n012, n014, n024, n040, n044, n047, n071, n089, n092 | Counters still running at the cut (e.g. $3,789,936,178) | New `count_to()`: every counter lands on the script value 0.45 s before its word ends |
| 6 | n005 | Typed card: sharp board showed through while the text faded in | Card background opaque on the cut; text types from +0.1 s |
| 7 | n006, n007, n036, n052 | Signs / counters cut at the frame edge | Camera paths re-measured |
| 8 | n010, n023 | Calendar flip showed the same year on both pages; pin over the month name | Next page drawn underneath, old page tears away; extra pin removed; new `cal_year()` for the GTA 5 sales years |
| 9 | n012 | REPORTED tag cut at the top, A RECORD tag covered it | Re-framed; tag "AMONG THE PRICIEST EVER" beside the clipboard |
| 10 | n016 | Yellow sales line had no label | GTA 5 tag on the line |
| 11 | n003, n017, n019, n020, n073 | 2020s console read as a big "0" ring | New white-fin console (gen 3) and black tower (gen 4); generic shapes only |
| 12 | n017 | 2022 shelf + tag under the caption | First framing keeps the 2022 row out (zoom 2.1), then tilts down |
| 13 | n018 | First seconds an empty blurred frame | Receipts drop in on "bought", "again", "again." |
| 14 | n020 | Shop prices "$ 1,000,000" | In-game prices as GTA$1,000,000 etc., fitted to the cards |
| 15 | n021 | "JAMMED" label (labels our own metaphor, 4c-5) | Label removed; a rush of bills into the slot instead |
| 16 | n029-n034, n048, n097 | Scoreboard cut at the right ("300M"), row 4 under the caption | One measured framing for the whole board (fx 1560, zoom 1.7-1.92, fy ~400); tags moved above the board |
| 17 | n031 | Cowboy hat cut at the top | Hat sits on the board's top edge, in frame |
| 18 | n035 | Unlabeled box stacks covered the game names | Close-up on the blurred arena: GTA 5 stack (36 cases) vs Cyberpunk (6), dashed "1/5 OF GTA 5" line |
| 19 | n039 | Date tag said 2013/2018 on "since 2001" | Date tag 2001 |
| 20 | n041 | Sales bars stood on the box tops (floating look) | Bars stand on the plinth top, behind the box |
| 21 | n042 | 2026 plate under the caption, 2013 cut at the left | Re-framed (plates above the caption band) |
| 22 | n046 | Clock floating over the billboards | Clock on a visible post with a shadow; tag moved low |
| 23 | n047 | Screen said "Trailer 1" during trailer 2 and counted on from 90M | `scr_trailer(n=2)`, counts 0 -> 475M; one tag "TRAILER 2 - ROCKSTAR SAYS" |
| 24 | n048, n097 | GTA VI row was numbered like an all-time best-seller | GTA VI gets a star, above the ranked rows |
| 25 | n050 | $2B tag under the caption; "?" stamp covered the $2B | Re-framed; stamp beside the tag |
| 26 | n053, n098 | Tags covered the BREACH sign | Tags moved low |
| 27 | n058 | DELAYED stamp on Nov 19 (the new date) | Stamp on May 26 (the date that slipped), on "pushed" |
| 28 | n063 | SALARIES tag floating in the air | Tag sits on top of the payroll pile as it grows |
| 29 | n064 | Printer light at the old printer spot; no sales display | Light at the new printer; register shows "$0 GTA VI SALES" from "monster" |
| 30 | n072 | 18% / 82% printed (source says "more than eight in ten") | Labels "<20%" and "80%+" once the bars settle; tag moved low |
| 31 | n073 | PS5 and Xbox drawn the same; PS tag dark blue on navy | Xbox = black tower, PS5 = white-fin console; tags filled with the real brand colours, white text |
| 32 | n074 | "GRAND THEFT AUTO VI" cut by the screen edge | Checkout screen scaled to the TV; title fitted |
| 33 | n080 | First seconds an empty wall; ticket stamped CLOSED (not in the line) | First code card on "buyers"; ticket without a CLOSED stamp |
| 34 | n082 | Hacker screen rows "EEEE AAAA" looked like a font test | Real hex-style rows (random per character) |
| 35 | n082, n083 | "404" neon cut at the left edge | Camera keeps it out of frame |
| 36 | n084 | Pinned photo cut at the top | Photo pinned lower on the wall, camera re-framed |
| 37 | n085, n086 | TARGET text and cash-out pill overflowed the phone | Text fitted to the phone screen |
| 38 | n088 | Error dialog and installer icon were blank | "ERROR / CANNOT RUN" window; EXE file icon with MALWARE tag |
| 39 | n090 | Envelope flew to a closed drawer and vanished | Envelope lands as the drawer opens on "pay" |
| 40 | n092 | FY27 counter covered the Take-Two wordmark | Wordmark under the screen title |

## Round 2 (full re-QA of all 103 shots after the fixes) - all fixed

| # | Shot | Finding | Fix |
|---|---|---|---|
| 41 | n003 | "DOWNLOADING" cut at the right edge on the first frame | Starts on the whole TV (zoom 2.45, x 1350) |
| 42 | n012 | BUDGET sign cut at the left edge on the first frame | Starts clear of the sign (zoom 1.8, x 1120) |
| 43 | n017 | 2022 tag cut at the bottom edge (camera clamp) | Zoom 2.1 for the first two keys |
| 44 | n040 | CRT counter cut at the left edge (it sits on the 0.85 layer) | Opening framing zoom 1.6, x 1800: counter fully out, then the pan to it on "five" |
| 45 | n045 | Tag touched the counter's bottom border | Tag lower and smaller (y 948, size 30) |
| 46 | n058 | DELAYED stamp's lower half under the captions | Stamp higher and smaller (y 590, r 95) |
| 47 | n066, n067 | The shelf price strip was hidden behind the box pyramid and the register; $79.99 two or three times per frame | Re-designed as a close-up of one shelf on the blurred store: $69.99 (most big games) and $79.99 on the strip, the Mario Kart-style box pops in, then the GTA VI box glows; $79.99 appears once per frame |
| 48 | n068 | Push to zoom 5 cut the receipt header at the top | Ends on the whole receipt (zoom 4.0) |
| 49 | n075 | "-$24" covered the CONSOLE STORE 30% label | Tag moved beside the label |
| 50 | n085 | "$30,000,000" twice in one frame (phone + tag) | Tag reads "FULL LEAK ONLY IF THE COIN HITS ITS TARGET" |
| 51 | n086 | Cash-out panel unreadable (tiny red text on red) | Filled panel, two fitted lines "CASHED OUT / $250,000"; chart sits above it |
| 52 | n009, n081, n090, n094, n095 | The STORE slice band covered the receipt's TOTAL line | Band starts between TOTAL and the barcode (.84) |
| 53 | n091 | Stacked envelopes read "TAKE-1..." | Only the front envelope carries the label |
| 54 | n098 | Release row plates cut at both edges ("01", "2") | Whole row measured with `fit()`: all four plinths, bars and plates in frame |

## Round 3 (real narration, 7 Dec 2026: story 449.0 s + end screen = 459.0 s, 7.65 min) - all fixed
Code check: 1322 frames, 0 errors. Shot-plan QA: all 6 checks PASS (67% seamless transitions). All 18 sheets reviewed.

| # | Shot | Finding | Fix |
|---|---|---|---|
| 55 | n066 | The $79.99 shelf tag slid in from 400 px to the right, so the first frame showed it cut at the frame edge ("$79") | Slide shortened to 150 px along the strip: the tag stays whole and inside the frame |

## Accepted (by design, not defects)
- Date tags slide in from the right on their word, so a first frame can catch one mid-slide (n004a, n011, n012, n037).
- Background signs (SALE / MIDNIGHT LAUNCH billboards, wall posters) may run past the frame edge during camera moves;
  all tags, counters, typed text, stamps and story props stay whole.
- Middle frames that land inside a 0.3 s blend or a whip (n090) show the two places mixed; that is the transition itself.
- Last frames of n101 fall inside the 0.5 s fade to the end screen; the closing tag is fully visible for 2.5 s before it.
- Chapter cards (n010, n028, n049, n065, n094) cover the start of their shot while the narration runs on (no pauses);
  the place they open on appears behind the card and takes over on the line's key word.
- The 2013 sales bar in n041 runs past the top of the frame: it is the tallest bar ("each one opened bigger"); no text on it.

## Open notes for the owner
- The end screen uses the LOCKED brand style A "The Coin" (navy / gold) although brand colours are off for this video.
- The $99.99 Ultimate Edition price is not confirmed by an official source yet.
- PlayStation blue: heritage #003791 is used; the current web blue is #0070CC (sources.md). Switch if preferred.
- Narration: 4 ElevenLabs files joined, 265 pauses cut to 0.12 s (5 soft-breath gaps of 0.23-0.33 s remain, all under the
  0.35 s research bar), words untouched, 187 words a minute. The video is 7.65 min (not the 9.9 min estimate).

## Final render (cloud, owner OK 7 Dec 2026) - `videos/gta6-one-day/out/gta6_one_day.mp4`
- 1920x1080, 30 fps, H.264 (24 Mbps target), AAC 320k; 459.0 s = 13,770 frames (checked frame count), 4 parallel parts joined.
- Mix (`gta_audio.py`): -14.1 LUFS integrated in the final file, loudness range 3.4 LU, no silence over 0.3 s anywhere, SFX
  variety check ok. Captions for the upload: `out/captions.srt` (335 captions from the real word times).
- Post-render frame check: frames on both sides of every part join (114.7 s, 229.5 s, 344.2 s) match, opening / end screen /
  subscribe caption correct.

## Owner feedback after watching (8 Dec 2026)
- "Great video." Still missing: someone who draws the conclusions during the video - a fixed character used as the
  channel's brand identity. Next step: design that recurring brand character (to plan with the owner before the next video).
