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
