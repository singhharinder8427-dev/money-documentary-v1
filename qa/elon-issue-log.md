# QA log - "How Elon Musk Became the First Trillionaire": props + places (5 Dec 2026)
Method (CLAUDE.md 3f + 4b): checklist of what the real thing contains -> build -> still sheet -> grounding / logic / overlap check -> fix -> re-check, until clean.

## Paper props (14) - `videos/elon-trillionaire/props_elon.py`, preview `previews/props_sheet.png`
Round 1 (7 findings): 1 Blastar check payer name overlapped the check number; 2 boarding pass ">>>" overlapped SOUTH AFRICA and the barcode overlapped the date;
3 loan form labels sat on the handwriting lines and the DENIED stamp covered the office box; 4 NASA folder title overflowed the folder and "12 FLIGHTS"
overlapped "$1.6 BILLION"; 5 tax form title touched the card edges and the name label overlapped the name; 6 stock certificate title overflowed its border;
7 pay-contract "SALARY: $0" was coral (reads as a loss, but 0 salary is not one).
Fixed all. Round 2 (2 findings): DENIED stamp stuck out past the card edge; NASA date low contrast on the tan folder. Fixed. Round 3: clean.

## 3D props (cash cart, Falcon-style rocket, roadster, dinner plate, TWITTER sign) - `engine3d/src/scenes/ElonPlaces2.tsx`, `previews/props_3d.png`
Findings: cart too small next to the car (scaled x1.5, 4 bundles); roadster glass looked like a mattress (dark glass, windshield, spoiler, nose); preview cropped the
end props (camera widened). Everything rests on y = 0 or on a visible table; nothing floats. Clean.

## 3D places (9 + bank + childhood) - `previews/place_01_bank_lobby.jpg`, `place_02_childhood.jpg`, `places_2c_all.jpg`
Round 1 (7 findings): sawmill too dark / saw tiny / logs hidden behind the character; launch-pad tally board "0 FOR 3" cut off by the frame; Tesla shop too dark and the
roadster looked like a slab on stands; NASA office US flag was a plain red rectangle and covered the poster; shareholder-hall title overflowed its screen;
Nasdaq camera too close (SPCX cropped) and "+19%" was GREEN (no green in graphics); props bland. Fixed all.
Round 2 (3 findings): roadster glass read as a mattress; the car hovered on stands that were not under it; NASA bookshelf read as a wardrobe. Fixed (car on the floor,
dark glass, books on the shelf). Round 3: clean - every person on a floor with a shadow, objects resting on surfaces, furniture complete (desk + chair, bed + pillow, couch + blanket).
Earlier (bank / childhood) rounds are logged in FIXES.md 66-67 and the chat: bank looked like a train station -> TV instead of split-flap, tellers behind windows, product posters;
childhood: door hidden behind a bookshelf, desk without chair, floating objects -> fixed.

## Known / accepted
- Real-company marks (Compaq, X.com, Tesla T, NASA badge, Twitter bird sign, Nasdaq blue) are rough text/shape versions; Compaq, X.com and Twitter colours not verified (sources.md S28 note) - confirm before upload.
- Preview figures on boards (Jan 2021 list rows 3-5, Nasdaq ticker numbers) are sample values; the video uses the sourced figures in sources.md.

## Owner finding (5 Dec 2026, phone screenshot): NASA office, "the table is behind the character, looks odd"
Cause: the character sprite is drawn over the 3D scene, so the desk (nearer the camera) could not cover him. Fix: desk + phone + nameplate + mug moved to the World `front`
layer (`NasaDesk`), the official sits in his chair behind it (desk hides his lower body). Same-class check on every place: shareholder was standing among the front rows ->
moved in front of all rows in the aisle and the camera re-framed; farm, sawmill, dorm, Zip2, launch pad, Tesla shop, bedroom: characters are nearer than the furniture - OK.
New standing rule: CLAUDE.md 3f "Depth order".

## Shot coding + QA rounds (6 Dec 2026): ElonFull.tsx, 70 shots, stills only (no video rendered)
Round 1 (contact sheets of all 70 shots) found and fixed:
- No characters in most shots -> `ac` list per shot: Elon at 4 ages (kid / teen / adult / worried) idle-looped, shareholder, NASA official.
- Launch tally board always "0 FOR 3" and a second rocket standing behind the launching one -> `LaunchPad` got `rocket` + `tally` props (0 FOR 1 / 2 / 3).
- Counters not on an object (n002 floating over the counter, n028 under the Zip2 sign, n060 Twitter) -> counter now ON the hero TV (n002), a COMPAQ sign plate drops over the ZIP2 sign with the counter under it (n028), counter right under the hoisted sign (n060).
- Cash carts never visible in the vault run (n033) -> they roll from the door into the vault.
- Shareholder cut in half by the teller counter (depth order, `front` layer) -> new `overFront` flag on Actor3 (World3D.tsx): a person nearer the camera than a counter is drawn above the front layer.
- Kid too big / cropped in bedroom, stairs, map shots -> moved back; Elon in the 1989 plane left out (seat shot, tag only).
- Dark, unreadable phone (n049) and fax (n053) shots -> phone macro on the shop-office desk, fax machine recoloured and re-framed.
- Airplane window hidden behind a seat; Nasdaq screen cropped at the end of n068 -> cameras re-framed.
Round 2: re-checked every changed shot on stills - fixed. NOT yet checked: motion between frames (only mid-shot stills), caption timing with REAL voice files (the cloud run uses silent estimated clips), sound mix by ear.

## Round 3 (5 Dec 2026, owner's PC): 210 GPU stills (3 per shot, estimated timing), sheets `videos/elon-trillionaire/previews/sheet_*.jpg`
Found (owner: "correct all these mistakes"):
1. Bank TV over-used with the same wide -> TV push (S02 03 06 29 52 56 62 64 65 69 70): new angle each return (A6).
2. S53 / S55 / S63 identical framing + pose; S27 / S28 near-identical.
3. Elon idles in ~25 shots, same blank face (S12 beaten on stairs, S41-42 "weeks from running out of money").
4. Elon wears the Tesla chest logo at Zip2 in 1995 (S23-26) - Tesla did not exist yet.
5. Characters pop up huge / cut at the frame edge: last frame S09 S11 S15 S25 S26 S37 S50; first frame S18 S26 S38 S51.
6. Line about a person, nobody on screen: S13-14 hospital, S16-17 Blastar desk, S19 plane (ELON MUSK tag with no person, A10),
   S40, S44, S47, S48, S57 / S59 courtroom (no judge), S66, S68.
7. S01 last: "+19%" full screen, on no object.  8. S30 $1.43B counter floats in the vault.  9. S54 $44B counter floats on the sky.
10. S58 $1T counter floats over the crowd / shareholder.  11. S66 "$234" twice in one frame; plate gone in the last frame.
12. S27 / S28 last: Compaq check / X.com card cover the teller's face.  13. S55 / S63 certificate floats or overlaps the shareholder.
14. S43 two DENIED stamps stacked.  15. S10 quote card covers the door; tag still typing at the cut.  16. S68 card covers the bullies.
17. S52 / S65 date tag on top of the bank sign (S65 half hidden).  18. S46 NASA check covers the official.
19. S14 "WORTHLESS" card faint, gone by the last frame.  20. S33 / S47 cards half-typed at mid-shot (typing too slow).
21. S20 line says lumber mill, picture is a farm.  22. S21 nothing says University of Pennsylvania.
23. S36 tally "0 FOR 1" before the first launch.  24. S37 rocket intact after "another failure".  25. S38 tally cut at the edge.
26. S60 (2026) old "0 FOR 3" sign still standing.  27. S42 "the last money he has" - no money shown.
28. S69 names 2-5 vanish from the ranking (unclear on mute).  29. S48 fax paper + shelf float.  30. S13-14 grey box floats on the wall.
31. S11 / S34 ceiling light blows out the top.  32. S03 / S04 teller tags + ranking board cut at the edge.  33. S67 bank sign cut at the edge.
Fixed how (round 3, re-checked on 213 new stills, then 16 shots again, then S18 again):
1. Every TV return has its own camera (centre push, left/right trucks, low left, right, crane, low tilt, high left/right, pull-out).
2. S55 = close two-shot from the right, S63 = high left, S28 = reverse angle from the teller side.
3. 15 acting variants in `scenes3d/full.py` (kid reading / sad / hurt / happy, teen confident, Zip2 tired / rich, worried, shock, sad,
   relief, proud, judge, saver thinking / shocked); each shot uses the one that matches its line.
4. New `musk_1995` in `engine/cast.py` = the locked adult Musk without the Tesla chest logo, used for the Zip2 shots (S23-26).
5. Characters moved / cameras pulled back: S09 S11 S15 S18 S25 S26 S37 S38 S44 S50 S51 (S16/S26 stay as medium shots, head fully in).
6. People added: kid in the hospital (S13-14) and at the Blastar desk (S16-17), teen on the plane (S19), Elon sad by a face-down photo
   frame (S40), worried by the ringing phone (S44), relieved by the fax (S48), saver at the kitchen table (S47, S66), the judge on
   the raised bench behind a `front`-layer desk (S57, S59), adult Elon at the foot of the stairs (S68). Gate/plane/court/kitchen/fax
   places now draw actors (S22's teen was missing because the gate ignored them).
7. S01 ends on the whole SPCX screen.  8. eBay check prop with the counter on it (S30).  9. Twitter check prop (S54).
10. 2025 pay award paper with the $1T counter (S58).  11. S66 counter removed; the plate is the number, "gone by dinner" empties it.
12-13. Papers moved off faces / beside people (S27 S28 S46 S50 S51 S55 S63).  14. New `loan_form_blank` (only the live stamp).
15. S10 quote card above the door, tag starts at 40 %.  16. S68 card moved to the bottom, kept the bullies clear.
17. Date tags removed where the board already shows the date (S52 S56 S67); S65 date put ON the TV title.  18. NASA folder moved left.
19. S14 cards light, hold to the end.  20. S47 card starts at the line start; S33 was complete (blinking cursor only).
21. S20 split: farm, then a new sawmill shot (S20b at 50 % of n022).  22. PENN sign in the dorm (Penn navy #011F5B / red #990000).
23-25. Tally reads 0 FOR 0 / 1 / 2 and changes the moment each rocket blows up; S37 rocket now fails inside the shot; S38 re-framed.
26. LaunchPad `tally` optional; the 2026 pad has none.  27. New `check_allin` prop on "the last money he has" (no amount invented).
28. S69 TV says ALL IN (callback) instead of names vanishing.  29. Fax tray rests on the machine top.  30. Hospital sink on a pedestal.
31. Corridor, school hall and sawmill lights toned down.  32. S04 camera lowered; set signs at the frame edge otherwise accepted.
33. S67 pull-out ends with the bank sign inside the frame.
Not checked yet: motion between frames, timing with the real narration, sound (stills only, estimated timing).

## Round 4 (5 Dec 2026): 213 stills on the owner's real ElevenLabs narration (5:42)
Timing: pictures, cards, tallies and counters land on their words on the real voice. One fix:
1. TV titles showed "Â·" instead of "·" (NET WORTH · MUSK, ONE-DAY LOSS · NOV 5 2026) - a text-encoding slip from a round-3
   edit; restored in `ElonFull.tsx` (S02, S62, S65, S70) and re-checked on stills.

## Round 5 (5 Dec 2026): owner watched the 30 s test - "still a slideshow"; graphics too dark (opening 30 s only)
Owner: "the 3D world looks good but it is still like a slide show ... we did the research on one of the videos from Paper Billions";
"ignore the brand colour for once and make things easy to read, easy on the eyes". The 3D places stay as they are.
1. **Story through action (MEGASPEED study).** Each opening line is now acted out on its words instead of a card on a TV:
   n001 the Nasdaq screen shows the date, then a rocket climbs ("rocket company"), the bell swings with confetti and phone flashes
   ("rings the opening bell"), then the price jumps $135 -> $161 ("at the Nasdaq"), and the camera pushes INTO the screen; n002
   comes out of the bank TV showing the same screen: a closing-bell clock runs to 4:00, Musk's portrait appears on "one man", the
   counter crosses $1 trillion on "trillion"; n003 seen from behind the queue, customers lift phones to film FIRST PERSON EVER;
   n004/n005 the teller squints at her terminal and points ("typo?"), the banker behind her lifts a counting hand ("Count the
   zeros"), insert over her shoulder: the 12 zeros light up one by one; n006 the TV rewinds 2026 -> 1981 and $1.1T -> $0, the
   1981 class photo, our kid circled on "he", shoved on "other kids", hit by a paper ball on "pick on"; n007 pull out: the photo
   (1981) -> dotted road -> the trillion (2026). 0.6 s pause added before n006 for the zero-count insert.
2. **Light, easy-to-read graphics (this video only).** Graph-paper / white screens, dark ink text, blue = money up, coral =
   losses; TV screens, date pages, typed cards, stamps, counters, name tags, chapter page, title card and outro restyled
   (`kit3d.tsx` `LT`, `gridPaper`, `LightTag`; `ElonKit.tsx`). The 3D world is unchanged.
3. Queue customers moved into the counter's front layer so they stay in front of it; teller terminal added at window 1.
4. Sounds on every new action (bell, shutter, clock, counter, ka-ching, clicks, rewind riser, highlighter, crumple, pop).
QA on the first stills (48 frames, 0-31 s), all fixed:
5. S01 ended on a blurry, cut-off close-up and the crowd's phone flashes were never in frame -> split into 3 cuts (wide push-in on date +
   rocket; low among the crowd for the bell with flashes + glowing confetti; straight on for the price, ending on the full SPCX page).
6. The tower screen and the bank TV now draw the SAME SPCX page (`drawSpcx`), so the S01 -> S02 cut is a match cut; tower screen 2048 px.
7. S03 "WORTH" and "$1 TRILLION" overlapped -> measured layout. Raised arms looked like poles -> thinner, and the phones show their lit
   screens (white page, red BREAKING band) to the camera behind.
8. S04 / S04b: the window-1 wall lamp sat exactly on the banker's head (looked like a light bulb) -> banker moved clear of it, S04b re-aimed.
   The terminal hid the teller's pointing hand -> terminal moved right.
9. S04c said "12 ZEROS" but $1,100,000,000,000 has 11 zeros (fact error) -> counts the zeros of the shown number: "11 ZEROS".
   Pause before n006 0.6 -> 1.0 s so the banker's line plays fully and "11 ZEROS" stays readable.
10. Counter digits (thin 7-segment, "$ 1, 100") -> clear bold digits, sized so they do not jump while counting.
11. S05 class-photo caption line was cut at the bottom and repeated the name tag -> removed (plain print border).
12. S06 money box cut at the right edge (pull-back happened under the title) -> the camera now pans along the arrow from the photo
    (THERE) to the trillion (HERE) and lands on "here", before the title.
13. Second check (66 stills): S01b re-framed (whole bell in frame, crowd heads + phone flashes along the bottom); S04 push-in ends with
    the wall lamp clear of the teller's head; S06 holds on the photo through "there", then pans to the trillion on "here".
14. Bridge fix: a scene pause (`PADS`) moved the voices but not the title / chapter cards, so the title covered the word "here" ->
    `bridge3d.py` now moves every card that comes after a pause by the same amount.

## Round 6 (5 Dec 2026, cloud): Chapter 1 "The Kid From Pretoria" redrawn in the LOCKED flat 2.5D style (32.5-90.6 s)
Owner: the approved reference is the bank opening v4; the rest of the video is redrawn in that style, reusing the 70-shot plan.
Code: `videos/elon-trillionaire/flat_ch1.py` (+ shared kit `flat25.py`, real word times `make_words.py` -> `flat_words_all.json`).
Places (one continuous camera each, hand-overs THROUGH objects): Pretoria street at night -> his bedroom -> the family hall ->
the street again (to his father's gate) -> the father's closed door -> school corridor -> the concrete stairs -> hospital room ->
the bedroom computer -> the wall map -> chapter card "ONE-WAY TICKET". 74 check stills (cloud), all findings fixed:
1. The held sci-fi book was navy on his navy blazer (unreadable) -> orange cover with a rocket.
2. Street: a verge tree trunk stood in front of house B and right behind his head at the name plate; he also covered the plate ->
   tree moved to the gap between the houses (never on his path), he stops beside the plate, plate made gate-sign sized.
3. SCALE: on the street he was as tall as the houses and walked on the road -> real scale (~1.3 m next to a ~1.25 m garden wall),
   on the pavement, suitcase in his hand.
4. Stairs: the boy himself was never on screen (only a bag fell) -> "One day" cuts to a new angle of the landing: he stands at the
   top, the older boys (taller, faceless) arrive on "group", one pushes on "throws", his bag tumbles down the steps, their shadows
   grow on the wall on "beats", the picture closes to black on his face on "blacks out". No blow is shown.
5. The school bell rang out of frame -> moved above the 2nd classroom door; the stairwell pillar was a blank slab -> lit face,
   shaded edge, capital + base.
6. Hospital: his legs showed under the bed -> clipped above the mattress (he sits up in bed); the "bandage" read as two white
   squares -> a band round the forehead + gauze pad; the side rail floated -> posts down to the frame; GET WELL card cut at the edge.
7. The biography page slid down through the captions on its way out -> fades in / out in place.
8. Bedroom desk: he stood BEHIND the desk end (desk leg through his body, arms spread out) while the screen faced us -> he stands in
   front of the desk corner, hand on the keys; desk front moved behind him.
9. Watch on mute: "A magazine buys it for about five hundred dollars" had no magazine and no money -> the magazine lands on the
   desk (BLASTAR cover, no real masthead), he holds the check in both hands with the amount counting $0 -> $500 ON the check, holds
   it up on "paycheck", then it hangs at his side.
10. Full-screen BASIC listing was nearly empty -> typing starts on "hides", bigger type, 8 lines.
11. Blastar ship ran under the captions full-screen -> ship, aliens and title moved inside the visible part of the screen.
12. "He already knows" cut his head at the bottom of the frame -> wider frame of him under the map, then the push into the map.
13. Wide stairwell cut his head at the top -> wider frame. A floating schoolbag handle by the door -> removed.
14. The camera showed past the edge of the bedroom, hall and corridor pictures (black strips) -> `cam()` keeps every camera inside
    its place picture; checked on every frame of every path.
15. Sound: the old Chapter 1 SFX belonged to the 3D shots -> 38 new sounds on the flat pictures (`scenes3d/full.py`, light switch,
    page flips, paper rip, car passing, plate glint, typewriter, sticky note, school bell, shove, bag thud, low braaam, blackout drop,
    monitor ping, highlighter, stamp, typing, sci-fi blip, magazine, counter, cash, ka-ching, laser whoosh, boom, pin flight).
    Mix rebuilt, line timing unchanged. Sound rule check: Ch1 clean. Pre-existing, later chapter: 'boom' 3 in a row at ~181 s (n040-n042).
Not yet done: a video render of Chapter 1 (needs the owner's OK), the PC run on the real ElevenLabs narration, Chapters 2-5.

## Owner feedback on `flat_ch1_v1.mp4` (5 Dec 2026)
1. 0:06 (38.5 s) "the tree is leaking inside window": the jacaranda behind the bedroom window spilled onto the wall and below the sill
   -> every window view is now clipped to its glass (`flat25.window_view`), bedroom + hall windows fixed; permanent rule FIXES.md 68,
   QA_CHECKLIST M2, CLAUDE.md grounding check. Other windows checked: father's hall, hospital, school landing (only the light glow
   spills onto the wall, which is the intended lamp/moon light).
2. Chapter / title card background with stars -> the next place out of focus under a navy grade + gold light, focus pull into it
   (opening title + "The Kid From Pretoria" + "One-Way Ticket"); FIXES 69. While checking: a hard edge in the jacaranda canopy
   at the start of the street (camera above the top of the picture) -> street camera now kept inside the picture too.
3. Stamps in the brand orange -> red `#C8102E` (`paper.STAMP_RED`, default of `paper.stamp`); FIXES 70, BRAND.md.
4. Red stamp still hard to read (thin outline) -> circular rubber stamp `paper.round_stamp` ("ERROL MUSK" ring, "DENIES IT" on a solid red band), placed fully on the bio card at 71.5 s; FIXES 70, BRAND.md.
5. Full-video pass (5 Dec 2026): Ch3-5 built; fixes while checking: fax/phone close-ups too dark (desk lamp + wider camera), shop vignette centred on the camera,
   payroll / contract props kept above the caption band, court contract on the foreground table, hall camera pulled back, ranking TV ties (Musk/Ellison, Bezos/Arnault)
   removed, typed note on the stairs no longer cut at the edge, letterbox opens smoothly at the chapter-5 hand-over. Seam stills at every chapter hand-over checked.
   Sound: every new movement has a cue on its real word (scenes3d/full.py `_CUES`), no sound 3x in a row, mix -14.0 LUFS.
