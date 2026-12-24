"""python3 make_shot_plan.py -> shot_plan.md (estimated times until the real narration exists; rule: CLAUDE.md 3g, 4, 4a, 4c)"""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; S = json.loads((HERE / 'script.json').read_text()); T = {l['id']: l for l in S['lines']}
OFF, KIT, MAN, DOCK, UND, CLUB, SHOW, WH, PACK, PARK, LANE, ADO = 'OFFICE', 'KITCHEN', 'MANSION', 'DOCK', 'UNDER', 'CLUB', 'SHOWROOM', 'WAREHOUSE', 'PACK', 'PARKING', 'LANE', 'ADOBE'
# lines | place | camera + hand-over | what appears (on which word) | muted, the viewer understands
R = """
n001|OFFICE desk, close|opens INSIDE the cut: blade already in the seam, slow push|case file CASE 003 slides under the bear; seam opens, cash pushes out on "inside"; tag $25,000 on "25,000"|a toy is stuffed with cash
n002|PACK, box close|the bundle tips off the desk into an open shipping box (object travels)|box flaps; orange counter $245,000,000 on the box lid on "245"|a crew mails cash; the theft was $245 million
n003|KITCHEN phone close|flap closes = black, the phone lights it up|phone rings; typed card WITH A PHONE CALL.|it was done by phone
n004|CLUB, Lam enters|phone light becomes a club beam|LAM steps in on "guy"; name tag MALONE LAM / Ringleader, pleaded guilty 2026; card 20 YEARS OLD on "20"|the ringleader is a very young man in a club
n005|OFFICE desk, top-down|beam whips down to the desk lamp|car keys fan out on "30 cars", watch lands on "watch", handcuffs snap over both on "handcuffs", DAY 31 page|cars, a watch, then handcuffs: 31 days
n006|OFFICE wide, DETECTIVE|pull back from the cuffs|he stands the bear up like a witness; card LET'S FOLLOW THE MONEY|a detective starts the case
n007|CHAPTER 1 -> bedroom, Singapore|case-file tab EXHIBIT 1: THE PHONE CALL (2.5 s still); then push at a monitor|blocky game world (our own design), chat bubbles|it starts with a video game
n008|bedroom, Singapore (BEDROOM, high-rise view)|pull back out of the screen|teen Lam at the desk; tag SINGAPORE; two gold strings run from his avatar to two others|he meets friends online
n009|flat world map -> empty living room, Texas|a plane carries the string over the map|date tag OCT 2023; three gaming chairs drop in on "three"|he flies to the US and moves in with two others
n010|same room, over his shoulder|push into his glasses-bright eyes|game window closes, a list opens, reflected on his face|they are not playing
n011|name list on a table|the reflection becomes the paper|name_list unrolls; more lists stack on "dozens"; red ring on one name|they have stolen lists of crypto owners
n012|MANSION desk, side tracking|one long slide past three pairs of hands|pen circles on "picks", headset goes on on "calls", key press on "empties"|three jobs: pick, call, empty
n013|MANSION from outside to inside|push through the arched window|date tag EARLY 2024; tag LOS ANGELES; rows of callers|a mansion full of callers
n014|MANSION gallery|tilt up from the callers to the doors|eleven BATH plates light one by one; a caller opens BATH 7 and backs out|eleven bathrooms for a call center
n015|MANSION desk close|the headset is hung up, a glove takes its place in frame|gloved hand picks up a brick|when a call fails, there is a rougher plan
n016|ADOBE wide|the brick leaves the hand and flies through the cut (match on action)|date tag JULY 2024; tag NEW MEXICO; window smashes on "window"; phone on a tripod, LIVE|a break-in, streamed live
n017|ADOBE through the security camera|whip to the camera under the roof, then its view|burglar freezes, looks up at the lens; REC frame|he is caught on camera
n018|MANSION screen close|the camera frame becomes a call screen|date tag JULY 24; orange counter $14,000,000 on the screen; caller spins his chair|one fake call takes $14 million
n019|calendar on the mansion wall|push past the caller to the wall|pages flip JULY 24 -> AUG 18; hold on the last page|25 days later, something bigger
n020|KITCHEN wide|the page's paper white becomes the kitchen lamp|date tag AUG 18, 2024; tag WASHINGTON, D.C.; phone rings on "rings"|a man at home gets a call
n021|KITCHEN laptop close|slow push to the screen|safe with a B; tag 4,100 BITCOIN on the handle|he owns a lot of bitcoin
n022|SPLIT: KITCHEN / MANSION|the frame splits along the phone line|caller smiles, boots on the desk; Google mark above his headset on "Google"|the "Google" caller sits in the mansion
n023|phone close (alerts)|the split closes into his phone|seven alerts drop in, SUN to SAT|he has had a week of warnings
n024|MANSION desk, reverse of the phone|pull back THROUGH the phone: it is on the crew's desk|a finger on SEND; typed card THE CREW SENT THOSE TOO.|the warnings were fake
n025|SPLIT: KITCHEN / MANSION, new angle|the other half slides open|second caller lifts a new headset; Gemini mark on "Gemini"|a second fake caller
n026|KITCHEN laptop|push in as he clicks|INSTALL box, his hand stops, then clicks (three poses); no program name|he lets them in
n027|KITCHEN laptop close|stay on the screen|a second, RED cursor glides in; key icon by the safe|someone else is moving on his screen
n028|KITCHEN laptop|no camera move: only the safe door moves|safe swings open, empty; tag flips to 0; hold, sound drops out|it is gone
n029|KITCHEN wide|slow pull back|orange counter $245,093,239 on the laptop; card ONE MAN. ONE PHONE.; he lowers his head|he lost $245 million
n030|MANSION wide|the dark kitchen window becomes the mansion window|chairs roll, a caller jumps on a table; paper quote "I'm going to spaz out!", tag SPEAKER NOT IDENTIFIED|the crew celebrates
n031|OFFICE board, DETECTIVE|cans on the table = pins on the board|he pins the phone photo; red string to an empty card|they have money, but how do they spend it
n032|CHAPTER 2 -> dark map|tab EXHIBIT 2: CASH IN THE MAIL; the empty card becomes the map|glowing coin footprints cross the map; magnifier follows|every move leaves a trail
n033|dark map|track with the coins|one gold stream splits into dozens|they split the money up
n034|gray tumbler machine|the streams pour in|gold coins in, blank coins out, footprints stop|the trail goes blank
n035|CLUB cashier|a blank coin rolls to a counter|a hand slides it back; sign CASH OR CARD|a club will not take it
n036|PARKING, two phones|the coin is dropped into a duffel|phones tap; duffel slides over; one bundle in ten is pushed aside with tag 10%|cash guys swap it for a fee
n037|airport X-ray|the duffel rides the belt|solid blocks of cash show on the screen; traveler backs away|you can't fly with it
n038|OFFICE close, DETECTIVE|the X-ray outline turns into the bear's outline|he turns the bear to camera; typed card YOU MAIL A STUFFED ANIMAL.|so they mail a toy
n039|PACK wide|pull back from the bear to a row of them|cash guy packs bundle, stuffing, seam; tag ABOUT $25,000 EACH|each toy hides cash
n040|front porch (LANE house)|the taped box is carried out of frame and lands on a porch|date tag AUG 26; box opens, two bears look out; counter $50,000 on the box|$50,000 arrives by mail
n041|OFFICE chalkboard|the two bears hop onto the ledge|chalk: 1 BEAR = $25,000|one bear is the unit
n042|WAREHOUSE full|crane back: one bear, a shelf, the whole aisle|counter 9,800 BEARS on the aisle sign|the heist fills a warehouse
n043|PARKING wide|warehouse lamps become garage strip lights|date tag SEPT 2024; cash guy lowers the duffel into the open trunk; $400,000 on the bag|he hands over $400,000
n044|PARKING, low angle|the car pulls away past the lens|he stands empty-handed; 16 bears line up and fade|it is stolen: 16 bears gone
n045|PARKING, his phone close|push to his thumb|9-1-1 typed, thumb hovers, screen off|he can't call the police
n046|OFFICE board, DETECTIVE|the dark phone = a dark photo on the board|he pins a photo of a quiet street; no smile|worse is coming
n047|LANE wide, day|push through the photo into daylight|date tag AUG 25; tag DANBURY, CONNECTICUT; DAY 7 page|one week after the heist, a quiet town
n048|LANE, tracking with the SUV|the car drives in from the left|two silhouettes inside; FOR SALE sign passes|a couple looks at houses
n049|LANE house driveway (flash back)|the bow on the hood fills the lens, then we are in the past|son's hand drops the keys into a palm; bow on the hood|the car was a gift from their son
n050|LANE, low angle|keys land = the jolt|bumper hit, coffee cup flies; van swings across|they are boxed in
n051|LANE, van side close|shadows only on the white van|six masked shadows; a shoe drops; van door slams; nobody is hit on screen|they are taken
n052|black|music out|typed card THEY WANT THE SON'S BITCOIN.|this is about the money
n053|LANE, neighbors -> van mirror|white card = a phone screen, 9-1-1|neighbors on phones; police light fills the mirror; van door opens to daylight|witnesses save them
n054|court paper on a bench|daylight becomes paper|court order, stamp 15 YEARS on "15"|the organizer goes to prison
n055|LANE after, DETECTIVE|tilt down to the road|keys with the bow; he picks them up; card ONE WEEK.|the thieves became the target
n056|CHAPTER 3 -> SHOWROOM dark|tab EXHIBIT 3: THIRTY CARS; the key turns|lights thunk on; Lam in the only bright spot; name tag again|he does not hide, he shops
n057|SHOWROOM, long track|glide along the row, no visible end|Lamborghini, Ferrari, Rolls-Royce badges on the words; a light per car; card 30+ CARS|dozens of supercars
n058|SHOWROOM, hyper car|stop at the last car|tag $3.8 MILLION; the next bay fills with bears; 152 BEARS|one car costs 152 bears
n059|SHOWROOM office desk|a car key slides a form in|Lam signs, pleased|he hides them behind a company
n060|form close|push to the name|CRYPTO ADMINISTRATION LLC types in; stamp FILED; the magnifier lowers slowly|the worst secret name ever
n061|gates of a big house, night|the pen stroke becomes the gate bars|reaches for the gate, asks, shrugs and pays (three poses); $3,000,000 on the envelope|he pays $3 million without looking
n062|lease close|the envelope opens|lease: Man, age 55, his family; beside it Lam's chain and hoodie|the papers name someone else
n063|Los Angeles streets -> CLUB door|headlights streak into neon|rope drops|at night, the clubs
n064|CLUB table close|sparkler flash|receipt prints and prints; orange counter $569,000|one night costs $569,000
n065|CLUB table|the receipt curls into a bottle row|23 bears ride in on bottles|that is 23 bears
n066|CLUB wide|follow the bag in slow motion|Lam winds up and throws; hands reach; partners on the balcony stop laughing 0.8 s later|he throws designer bags away
n067|CLUB ice bucket|a bag lands by the bucket|pages AUG 19 to SEPT 10 drop in; orange counter $4,000,000|$4 million in three weeks
n068|CLUB balcony, reverse|tilt up to the balcony|two partners look at each other, then down|his friends are worried
n069|dark car|a balcony phone lights up|date tag SEPT 6; thumbs typing|someone texts about him
n070|phone thread|push into the screen|exact words "a huge chance of getting caught"|they think he'll be caught
n071|phone thread|stay|reply bubble: Hoping he simmers down|the other hopes he calms down
n072|windshield -> runway|look past the phone: Lam drives by; then a jet door opens|tag MIAMI; friends pour out|he does not
n073|CLUB receipt under a real spotlight, DETECTIVE|the runway light narrows to a spotlight|he pins the receipt in the light|he lit himself up
n074|CHAPTER 4 -> log on a screen|tab EXHIBIT 4: OFF THE DOCK; the spotlight becomes the magnifier|magnifier slides down a log and stops|there is a tiny mistake
n075|monitor close|push through the lens|sign-up page, $30 MILLION; a small house icon glows and nobody sees it|he left his address visible
n076|dark map -> front door|a glowing line runs from the icon to a door|tag $47,500 A MONTH on the door|it leads to his house
n077|apartment hallway|the door opens on another hallway|date tag SEPT 9; two agents knock; the bow key ring hangs inside|the FBI is at the son's door
n078|evidence table|the key ring slides into a bag|laptop in an evidence bag; gold counter $37,000,000|they find $37 million
n079|laundry room|the round lens becomes the washer door|agent opens it; duffel of cash in the drum; tag $500,000|cash in the washing machine
n080|laundry room, two agents|agents look at the drum, then at each other; beat|typed card ACTUAL MONEY LAUNDERING.|money laundering, for real
n081|interview room|the washer door closes = a chair slides out|he sits; a recorder light goes on|he talks
n082|DOCK wide|the red light becomes the calendar's red page|DAY 31 page; date tag SEPT 18, 2024; tag MIAMI|the last day
n083|DOCK terrace, close|push to his phone|message glow on his face, smile goes; tag PROSECUTORS SAY|he is warned
n084|DOCK, long track from behind|slide with him past the parked cars|he looks back once|he walks to the water
n085|DOCK end, close|the hand fills the frame|hand opens; phone falls; splash; hold|he drops the phone in the bay
n086|UNDER|go down with the phone|phone sinks, still lit; red and blue ripple above|too late
n087|SPLIT: DOCK / airport gate|the surface line splits the screen|cuffs click twice|two arrests on one day
n088|wrist close|push to the cuff|watch beside the cuff; 20 bears in a row|a watch worth 20 bears
n089|courtroom, judge|the cuff's shine becomes the judge's glasses|she lowers them; paper quote "Ferris Bueller gone bad"|the judge can't believe it
n090|jail phone|the gavel-less bench edge becomes a steel shelf|Lam at the wall phone; REC light|a recorded call from jail
n091|transcript paper|the cord curls onto the paper|exact quote, line by line|his own words
n092|doorstep|the paper is wrapped as a gift|orange-free designer box with ribbon lands|still shopping
n093|SPLIT: jail / hallway|jail tray slides in as a bag slides out|pink handbag; hands only|gifts bought while he is in jail
n094|OFFICE board, big|the ribbon becomes red string|18 blank cards fill the board; tag 18 CHARGED; tag RACKETEERING|a whole crew is charged
n095|courtroom, Lam in a suit|one card opens like a door|date tag SEPT 8, 2026; name tag; stamp GUILTY PLEA|he pleads guilty
n096|courtroom, his face|push to his eyes|tiny cars circle his head; he counts on his fingers|he can't remember them all
n097|SHOWROOM, tow trucks|a tiny car drops onto a real flatbed|trucks leave one by one, lights go off with them|the cars are taken away
n098|SHOWROOM empty, DETECTIVE|pull back|oil stain, notebook; tag UP TO 20 YEARS|the cars are gone, so where is the money
n099|OFFICE desk|tow truck light sweeps over the desk|the first bear, seam open; chalkboard 9,800|back to the bears
n100|evidence room|bears roll in on a cart|two carts: $37M and ABOUT $20M|some was found
n101|three quick callbacks|SHOWROOM bay / CLUB receipt / PARKING trunk, cut on each "some"|one object each|some was spent, some was stolen
n102|WAREHOUSE nearly empty|crane back through the bare aisle|date tag OCT 2024; orange counter $100,000,000 on a bare shelf|$100 million is missing
n103|WAREHOUSE nearly empty, low|slow drift, dust|4,000 BEARS outlines on the empty shelves; card STILL MISSING; date tag 2026|and still missing
n104|KITCHEN|the last lamp becomes the kitchen lamp|empty chair, dark phone; hold|it was one man's money
n105|KITCHEN phone, DETECTIVE|the phone lights again|INCOMING CALL; gloved finger presses decline|hang up
n106|OFFICE close on the bear|the dark phone glass becomes the bear's eye|empty garage reflected in its eyes; typed card|they could hide the cash, not the spending
n107|OFFICE desk, DETECTIVE|pull back to the first frame|bear turned over, nothing falls out; file closes; red CASE CLOSED stamp|case closed
"""
rows = [r.split('|') for r in R.strip().split('\n')]; assert [r[0] for r in rows] == list(T), 'line ids differ'
t, out = .4, []
for lid, place, cam, new, mute in rows:
    l = T[lid]; d = len(l['text'].split()) / 155 * 60 + .15 + (.4 if l['hold'] else 0); out.append((lid, t, d, place, cam, new, mute)); t += d
bad = [m for m in ('train', 'paper bird', 'hamster', 'seated pair') if re.search(rf'\b{m}\b', R)]; assert not bad, bad
md = [f"# Shot plan - {S['title']} (case 003)", '', f'APPROVED by the owner (24 Dec 2026). {len(out)} shots for {len(T)} lines. Times are ESTIMATES at 155 words a minute (about {int(t // 60)}:{int(t % 60):02d}) + the 10 s end screen, until the real narration exists. Long lines get extra cuts inside the shot when coded.', '',
 '## Rules applied', '- **Hero object:** the bear (n001, n002, n038-n042, n044, n058, n065, n088, n099-n103, n106-n107). Teal is only ever the bear (one exception: the Gemini mark, its real colour).',
 '- **The phone:** n003, n020-n028, n045, n053, n083-n086, n104-n105. **31 days:** n005, n047, n082. **Car lineup:** n056-n058, n084, n097-n098, n101.',
 '- **Detective on screen (10):** n001, n006, n031, n038, n046, n055, n073, n098, n105, n107.', '- **Name tag MALONE LAM:** n004, n056, n095. The partners, callers and agents get no name and no tag.',
 '- **Quotes on paper:** n030 (AP, speaker not identified), n070 (indictment p. 23), n089 (AP), n091 (indictment p. 31). Everything else is paraphrased without quote marks.',
 '- **Hand-overs:** every shot leaves on something moving that opens the next one (column 4).', '- **End screen:** The Coin, 10 s (tell Claude to skip it).', '', '## Small sets still to draw with the shots',
 'Singapore bedroom window view, world map, airport X-ray belt, tumbler, porch, big-house gate, dark car, jet door, FBI hallway, interview room, jail phone, evidence room. All simple, mostly from existing pieces.', '',
 '| # | Line | Start | Length | Narration | Place | Camera + hand-over | What appears | Muted, the viewer understands |', '|---|---|---|---|---|---|---|---|---|']
for i, (lid, a, d, *x) in enumerate(out, 1): md.append(f"| {i} | {lid} | {int(a // 60)}:{int(a % 60):02d} | {d:.1f}s | {T[lid]['text']} | " + ' | '.join(x) + ' |')
(HERE / 'shot_plan.md').write_text('\n'.join(md) + '\n', encoding='utf-8'); print(len(out), 'shots', f'{int(t//60)}:{int(t%60):02d}', 'over 6 s:', [(o[0], round(o[2], 1)) for o in out if o[2] > 6])
