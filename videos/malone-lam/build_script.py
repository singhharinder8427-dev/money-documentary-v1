"""Full script, Malone Lam (THE DIRTY DOLLAR FILES, case 003), outline A "follow the money".
   python3 build_script.py -> script.json, script.md, voice_script.md
One narrator = the money detective. Nobody else speaks. Only Malone Lam is named; partners appear by role.
Running unit (our own math): 1 stuffed animal = $25,000, the amount the indictment gives."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
STATUS = 'LOCKED by the owner (24 Dec 2026)'
TITLE = 'How a 20-Year-Old Stole $245 Million and Got Caught in 31 Days'
ALTS = ['The $245 Million Bitcoin Heist That Fell Apart in 31 Days', 'Malone Lam: Where Did the $245 Million Go?',
        'He Stole $245 Million. Then He Went Shopping']
C1, C2, C3, C4 = 'EXHIBIT 1: The Phone Call', 'EXHIBIT 2: Cash in the Mail', 'EXHIBIT 3: Thirty Cars', 'EXHIBIT 4: Off the Dock'
def o(n): return {'from': 0, 'to': n, 'unit': '$', 'colour': 'orange'}
def g(n): return {'from': 0, 'to': n, 'unit': '$', 'colour': 'gold'}
def b(n): return {'from': 0, 'to': n, 'unit': 'stuffed animals', 'colour': 'gold'}
# (beat, chapter, text, flags: C = card, D = detective, H = hold; counter, sources, shot hint)
L = [
('HOOK', None, "This stuffed animal has $25,000 inside.", 'D', None, 'S1', "OPENING: case file No. 003 slides onto the detective's desk; he slits the seam of a plain round teal plush (no brand); banded cash pushes out. Paper tag on it: $25,000."),
('HOOK', None, "The crew that mailed it just stole $245 million.", '', o(245000000), 'S1 S2', "Pull back: the plush sits on an open shipping box; the counter runs on the evidence photo of a bitcoin wallet screen."),
('HOOK', None, "With a phone call.", 'C', None, 'S1 S3', "A phone lights up on a dark kitchen table: INCOMING CALL."),
('HOOK', None, "The guy running it is 20. An eighth-grade dropout.", '', None, 'S2 S8', "Lam steps out of a gold sports car into club light. NAME TAG: MALONE LAM / ringleader, pleaded guilty 2026."),
('HOOK', None, "He'll buy more than 30 cars. A $2 million watch. And he'll be in handcuffs in 31 days.", '', None, 'S1 S2 S3', "Car keys drop on the desk one by one, then the watch, then handcuffs land on top."),
('HOOK', None, "So where did $245 million go? Let's follow the money.", 'CD', None, 'S1', "Detective stands the plush on the desk like a witness, magnifier up. Title card: THE DIRTY DOLLAR FILES, CASE 003."),

('CH1', C1, "It starts with Minecraft.", '', None, 'S4 S6', "CHAPTER TAB. A blocky generic game world on a monitor (our own design); chat bubbles pop."),
('CH1', C1, "That's where Malone Lam, a teenager in Singapore, meets the friends he'll steal with.", '', None, 'S4 S6', "Bedroom in Singapore at night, high-rise windows; Lam at the monitor; string lines run from his avatar to two others across a world map."),
('CH1', C1, "In October 2023, he flies to the US. Three of them share a house in Texas.", '', None, 'S1 S4', "Date tag OCT 2023. Plane crosses the map; three gaming chairs in an empty living room."),
('CH1', C1, "They're not there to play games.", '', None, 'S1', "The game window closes; a spreadsheet of blurred names replaces it, reflected in Lam's eyes."),
('CH1', C1, "They have stolen lists. Dozens of them, full of people who own crypto.", '', None, 'S1', "Long printout unrolls off a desk, names blacked out; Lam circles one line."),
('CH1', C1, "Somebody picks a name. Somebody calls. Somebody else empties the account.", '', None, 'S1', "Three pairs of hands down one table: a pen circles, a headset goes on, a cursor clicks."),
('CH1', C1, "By early 2024, the office is a rented mansion in Los Angeles. Six bedrooms. Eleven bathrooms.", '', None, 'S1', "Encino mansion exterior, camera pushes through the window to rows of desks and screens in a marble living room."),
('CH1', C1, "Eleven bathrooms. For a call center.", 'C', None, 'S1', "A caller in a headset walks past door after door marked WC, looking for his desk."),
('CH1', C1, "And when a call doesn't work, they have a backup plan.", '', None, 'S1 S7', "A phone hangs up; a gloved hand picks up a brick."),
('CH1', C1, "In July, one of them flies to New Mexico and throws a brick through a window.", '', None, 'S1 S7', "Night, adobe house; brick through glass; a phone on a tripod streams the house from across the street."),
('CH1', C1, "The victim's own security camera gets the whole thing.", '', None, 'S7', "Security-monitor view: the burglar freezes and looks straight into the lens."),
('CH1', C1, "Later that month, a fake support call brings in $14 million.", '', o(14000000), 'S1', "Date tag JULY 24, 2024. Counter runs on a crypto-account screen while the caller's chair spins."),
('CH1', C1, "It's their biggest score yet. It lasts 25 days.", 'H', None, 'S1', "Wall calendar flips from July 24 to August 18."),
('CH1', C1, "August 18, 2024. Washington, D.C. A man is at home when his phone rings.", '', None, 'S3', "Same phone from the hook, now in a warm row-house kitchen; silhouette man (no face) reaches for it."),
('CH1', C1, "He got into bitcoin early. He has more than 4,100 of them.", '', None, 'S1 S3', "A safe door drawn on his laptop screen; a paper tag 4,100 BTC hangs on the handle."),
('CH1', C1, "The caller says he's from Google. Someone's trying to break into your account.", '', None, 'S3 S5', "Split screen: the man at home, the caller in the marble living room, boots on the desk."),
('CH1', C1, "And that sounds true. He's been getting security alerts all week.", '', None, 'S5', "Seven alert banners stack up on his phone, one per day."),
('CH1', C1, "The crew sent those too.", 'C', None, 'S1 S5', "Pull back from the alerts: a crew member's finger is on the send button."),
('CH1', C1, "Then a second call. This one says he's from Gemini, the exchange where he keeps crypto.", '', None, 'S3 S5', "A second phone line lights; the caller swaps to a different headset. Gemini shown as a rough brand mark, rule 3b."),
('CH1', C1, "He's very helpful. He gets the man to install a program so he can see the screen.", '', None, 'S1 S5', "The man's laptop screen appears, live, on the caller's monitor. No program name shown."),
('CH1', C1, "Now they're looking right at the keys to his bitcoin.", '', None, 'S5', "Two cursors on one screen: the man's, and one that isn't his."),
('CH1', C1, "Before he even hangs up, it's gone. All of it.", 'H', None, 'S5', "The safe door on the screen swings open: empty. The paper tag flips to 0."),
('CH1', C1, "$245 million. One man. One phone.", 'C', o(245093239), 'S1', "Counter on the laptop screen; the man sits down slowly."),
('CH1', C1, "In a recording from that day, one of them yells that he's going to spaz out.", '', None, 'S3', "Marble living room explodes: chairs roll, someone jumps on a desk; paper quote on the desk mic: \"I'm going to spaz out!\" (speaker not identified)."),
('CH1', C1, "They have the money. Now they need a way to spend it.", 'D', None, 'S1', "EVIDENCE BOARD: detective pins the phone, runs red string to an empty space."),

('CH2', C2, "Here's the thing about stolen bitcoin. Everybody can watch it move.", '', None, 'S1 S5', "CHAPTER TAB. Glowing footprints of coins cross a dark map; the detective's magnifier follows them."),
('CH2', C2, "So they split it up. Account to account. Exchange to exchange.", '', None, 'S1 S5', "One gold stream breaks into dozens of thin ones, twisting through pipes."),
('CH2', C2, "Then they swap it into a coin that's built to hide who's paying who.", '', None, 'S1', "Gold coins drop into a gray tumbler and come out blank."),
('CH2', C2, "But a nightclub doesn't want a blank coin. It wants cash.", '', None, 'S1', "Club cashier window: a hand taps a sign CASH OR CARD."),
('CH2', C2, "So they call the cash guys. For about 10 percent, crypto goes in, and bags of bills come out.", '', None, 'S1', "Back room: phone taps phone; a duffel slides over the table; one bundle in ten is pushed aside."),
('CH2', C2, "How do you get a bag of cash across the country? You don't fly with it.", '', None, 'S1', "Airport X-ray belt: a duffel shows solid blocks of bills; the traveler backs away."),
('CH2', C2, "You mail a stuffed animal.", 'CD', None, 'S1', "The detective holds up the plush from the hook. Same seam."),
('CH2', C2, "Prosecutors say each one had about $25,000 hidden inside.", '', None, 'S1', "Kitchen table assembly line: bundle in, stuffing in, zip-tie, box, tape. (Say 'hidden inside'; how it was closed is not in the record.)"),
('CH2', C2, "On August 26, one of the guys gets his delivery. Fifty grand. In plush.", '', o(50000), 'S1', "Date tag AUG 26. Front porch: a courier hands over a cheerful box; two plush faces look out."),
('CH2', C2, "So let's use that as our measuring stick. One stuffed animal, $25,000.", '', None, 'S1', "Detective chalks on a board: [plush] = $25,000."),
('CH2', C2, "The whole heist? About 9,800 of them.", 'C', b(9800), 'S1', "Crane-up: one plush, a shelf, a room, then a warehouse packed to the ceiling."),
('CH2', C2, "Cash is dangerous, though. In September, one of their money guys sends $400,000 for a swap.", '', None, 'S1', "Parking garage at night: a duffel full of cash goes into an open car trunk."),
('CH2', C2, "The other side just keeps it. Sixteen stuffed animals. Gone.", '', b(16), 'S1', "The car drives off; the money guy stands holding nothing; sixteen plush shapes fade off the chalkboard."),
('CH2', C2, "Who do you call when somebody robs you of stolen money?", '', None, 'S1', "He looks at his phone, thumb over 9-1-1, then puts it away."),
('CH2', C2, "Nobody. And that's not even the worst of it.", 'D', None, 'S3', "Board: detective pins a photo of a road in Connecticut and doesn't smile."),

('MID', None, "August 25. One week after the heist. Danbury, Connecticut.", '', None, 'S3 S6 S9', "Quiet leafy street, daylight. Date tag."),
('MID', None, "A couple is out looking at houses in their Lamborghini.", '', None, 'S3 S9', "Lamborghini SUV rolls past a FOR SALE sign. Silhouettes only."),
('MID', None, "It's a gift from their son. He's 18, and he was in on the heist.", '', None, 'S3 S6 S9', "Flash back: a bow on the hood; the son's hand drops the keys into a parent's palm."),
('MID', None, "A car rams them from behind. A white van cuts them off.", '', None, 'S6 S9', "Hard jolt, coffee cup flies; the van swings across the windshield."),
('MID', None, "Six masked men drag them out, beat the father with a bat, and tie them up.", '', None, 'S3 S9', "No violence shown: masked shadows on the van's side, a dropped shoe on the road, the van door slams."),
('MID', None, "They want the son's bitcoin.", 'CH', None, 'S3 S6', "Music cuts out. Typed card."),
('MID', None, "People on the street see it all and call 911. Police chase down the van, and the couple gets out alive.", '', None, 'S3 S9', "Neighbors on phones; police lights fill the van's mirror; the van door opens to daylight."),
('MID', None, "The man who helped set it up, another hacker, later gets 15 years.", '', None, 'S9', "Court paper prop: 15 YEARS."),
('MID', None, "One week. That's how long it took for the thieves to become the target.", 'CD', None, 'S3 S9', "Detective on the empty street, picks up the car keys with the gift bow still on."),

('CH3', C3, "So does Malone Lam lie low? He goes shopping.", '', None, 'S1', "CHAPTER TAB. Smash cut: showroom lights thunk on, row by row."),
('CH3', C3, "Lamborghinis. Ferraris. Rolls-Royces. More than 30 cars in about a month.", '', None, 'S1', "Cars slide into a long lineup; the camera can't find the end. Rough marks only."),
('CH3', C3, "The priciest car in the crew's fleet? $3.8 million. That's 152 stuffed animals. For one car.", '', b(152), 'S1', "A silver hypercar parks on a painted bay; the empty bay next to it fills with plush, layer by layer, until the pile hides the car."),
('CH3', C3, "He doesn't put them in his name. He's careful. He sets up a company.", '', None, 'S1', "Lam slides a form over a desk, looking pleased."),
('CH3', C3, "He calls it Crypto Administration LLC.", 'C', None, 'S1', "The form turns around: CRYPTO ADMINISTRATION LLC. Detective's hand slowly lowers the magnifier."),
('CH3', C3, "He wants another rental house too. It takes $3 million to get it, and he asks if he can see it first.", '', None, 'S1', "Lam at tall gates, peeking between the bars."),
('CH3', C3, "Bad idea, he's told. On paper, the house is for a 55-year-old man and his family.", '', None, 'S1', "Lease paper prop: a 55-year-old family man; beside it, Lam in a hoodie and a diamond chain."),
('CH3', C3, "And at night, there are the clubs.", '', None, 'S1 S2', "City lights streak; a velvet rope drops."),
('CH3', C3, "One Los Angeles club. One night. $569,000.", '', o(569000), 'S2 S3', "Club receipt prints on and on; counter on the receipt."),
('CH3', C3, "That's 23 stuffed animals on one tab.", '', b(23), 'S1 S2', "Sparkler bottles arrive one by one, each with a plush riding on it."),
('CH3', C3, "He throws designer handbags into the crowd like T-shirts at a ball game. Some cost more than a year's rent.", '', None, 'S1 S3', "Lam on the banquette winds up and throws; hands reach up; orange handbags spin in slow motion. (Bags worth tens of thousands: S1, S3.)"),
('CH3', C3, "In about three weeks, he and his friends burn through more than $4 million in LA clubs.", '', o(4000000), 'S1', "Calendar pages Aug 19 to Sept 10 fall into an ice bucket."),
('CH3', C3, "His own people see where this is going.", '', None, 'S1', "Two crew members on a balcony look down at him; music muffled."),
('CH3', C3, "On September 6, one of the money guys texts another partner.", '', None, 'S1', "Phone in a dark car. Date tag SEPT 6."),
('CH3', C3, "He thinks Malone has \"a huge chance of getting caught.\"", 'C', None, 'S1', "Text bubble, exact words from the indictment, p. 23: \"a huge chance of getting caught\"."),
('CH3', C3, "The partner hopes he'll simmer down.", '', None, 'S1', "Reply bubble; behind it, through the windshield, Lam drives by in another new car."),
('CH3', C3, "He does not simmer down.", '', None, 'S1 S5', "Private jet door opens; friends pour out onto a Miami runway."),
('CH3', C3, "He hid the money. He put the spending under a spotlight.", 'D', None, 'S1 S3', "BOARD: detective pins the club receipt under a real spotlight."),

('CH4', C4, "But Malone isn't their only weak spot. The other one is tiny.", '', None, 'S3', "CHAPTER TAB. Magnifier slides over lines of a log and stops."),
('CH4', C4, "Another partner opens an account to hold almost $30 million. Prosecutors say he forgets to hide his internet address.", '', None, 'S3', "A sign-up page; a small glowing home icon pops up next to it and nobody notices."),
('CH4', C4, "Investigators follow it to his rental house. $47,500 a month.", '', None, 'S3 S5', "The glowing line runs from the screen across the map to a front door in Encino."),
('CH4', C4, "Then, on September 9, the FBI knocks on a door in New Jersey. It's the son from Connecticut.", '', None, 'S3', "Date tag SEPT 9. Apartment hallway, two agents."),
('CH4', C4, "They find $37 million in stolen crypto.", '', g(37000000), 'S3', "Counter on a seized laptop in an evidence bag."),
('CH4', C4, "And at his parents' house, he'd stashed $500,000 in cash. In the laundry machine.", '', None, 'S3', "Laundry room: agent opens the round door, a duffel sits in the drum."),
('CH4', C4, "Yes. Actual money laundering.", 'C', None, 'S3', "The agent looks at the drum, then at his partner. Beat."),
('CH4', C4, "He agrees to cooperate. Now the FBI has somebody on the inside.", '', None, 'S3 S6', "A chair slides out across an interview table; he sits."),
('CH4', C4, "September 18. Miami. Day 31.", 'C', None, 'S1 S3', "Calendar stops at 31. Waterfront mansion at dusk."),
('CH4', C4, "Prosecutors say an off-duty cop leaks the news. They're on their way to arrest you.", '', None, 'S1', "Lam's phone lights his face; the smile goes."),
('CH4', C4, "Malone Lam walks out behind his mansion, down to the boat dock.", '', None, 'S1', "Long tracking shot from behind, the line of parked supercars on one side, the water on the other."),
('CH4', C4, "And drops his phone in the bay.", 'H', None, 'S1', "Hand opens. Slow fall. Splash. Sound goes underwater."),
('CH4', C4, "It doesn't help.", '', None, 'S1 S2', "Blue and red light ripples across the water above the sinking phone."),
('CH4', C4, "The FBI arrests him. Same day, they get his partner at the Los Angeles airport.", '', None, 'S3 S5', "Split screen: dock, airport gate. Cuffs click twice."),
('CH4', C4, "He's wearing a $500,000 watch. Twenty stuffed animals. On his wrist.", '', b(20), 'S3', "Cuff closes beside the watch."),
('CH4', C4, "In court, a judge hears about the cars and the clubs. She says it sounds like \"Ferris Bueller gone bad.\"", 'C', None, 'S3', "Judge (silent) lowers her glasses; typed quote card: \"Ferris Bueller gone bad\". Magistrate Judge Alicia Valle, Miami."),
('CH4', C4, "And from jail, on a recorded line, Lam talks to his friends.", '', None, 'S1', "Jail phone on the wall, a small red REC light above it."),
('CH4', C4, "\"We always talked about what it would be like if I were to go down, but never thought it would be this crazy.\"", 'C', None, 'S1 S2', "Transcript paper prop, exact words, indictment p. 31. Narrator reads it flat; Lam's mouth does not sync."),
('CH4', C4, "And the shopping still doesn't stop.", '', None, 'S1 S7', "Orange box with a ribbon on a doorstep."),
('CH4', C4, "While he sits in jail, his friends use stolen money to buy his girlfriend Hermes bags.", '', None, 'S1 S7', "Split: a jail tray slides in; a designer bag slides out of tissue paper. Girlfriend = hands only, not named."),
('CH4', C4, "Prosecutors end up charging 18 people. Most of them under the law built to take down the mob.", '', None, 'S1 S2', "Board fills: eighteen blank cards, one tied to the next."),
('CH4', C4, "September 2026. Malone Lam pleads guilty. He's 22.", 'C', None, 'S2 S4', "Courtroom: Lam in a plain suit stands. Name tag again."),
('CH4', C4, "The judge asks if he remembers which cars he bought himself.", '', None, 'S2', "Lam's eyes go up, counting; a parade of tiny cars circles his head."),
('CH4', C4, "He's giving up a lot of them, to help pay back the victims.", '', None, 'S4', "Tow trucks pull the lineup away, one by one, until the garage is empty."),
('CH4', C4, "He's facing up to 20 years. But a garage full of cars isn't $245 million. Where's the rest?", 'D', None, 'S2 S4', "Detective alone in the empty garage, one oil stain, notebook out."),

('END', None, "Back to the stuffed animals.", '', None, 'S1', "Detective's desk, the first plush, seam open. Chalkboard: 9,800."),
('END', None, "The FBI found a lot of them. The $37 million. About $20 million one partner agreed to hand over.", '', None, 'S3 S5', "Rows of plush roll into an evidence room."),
('END', None, "Some went to cars. Some went to clubs. Some got stolen from the guys who stole it.", '', None, 'S1 S3', "Three quick callbacks: the bay full of plush, the club receipt, the open trunk in the garage."),
('END', None, "But a month after the arrests, prosecutors said at least $100 million was still missing.", '', o(100000000), 'S5', "Warehouse from Exhibit 2: a huge empty section under one light."),
('END', None, "That's 4,000 stuffed animals. And two years later, a lot of it still can't be traced.", 'C', b(4000), 'S1 S4', "Camera drifts over the empty shelves; dust."),
('END', None, "It belonged to a man who picked up his phone.", 'H', None, 'S3', "The Washington kitchen. The phone, face up, dark."),
('END', None, "So if somebody calls about your account, and they sound really helpful? Hang up. Look up the number yourself.", 'D', None, 'S1', "The phone lights: INCOMING CALL. Detective's gloved finger presses decline."),
('END', None, "They could hide the money in a toy. They couldn't hide what it bought.", 'C', None, 'S1 S3', "Plush in front, Lam's empty garage reflected in its plastic eyes."),
('END', None, "Thirty-one days. $245 million. Case closed.", 'CD', None, 'S1 S3', "Detective turns the plush upside down: empty. Closes the file; red CASE CLOSED stamp. End screen: The Coin, 10 s."),
]
lines = []
for k, (bt, ch, tx, fl, cn, src, hint) in enumerate(L):
    lines.append(dict(id=f'n{k+1:03d}', beat=bt, chapter=ch, speaker='NARRATOR', text=tx, card='C' in fl, counter=cn, detective='D' in fl, hold='H' in fl, sources=src.split(), shot_hint=hint))
def idof(s): return next(l['id'] for l in lines if l['text'].startswith(s))
meta = dict(title=TITLE, alternatives=ALTS, format='THE DIRTY DOLLAR FILES', case_no='003', runtime_target='8 min', lang='en', render='cloud (ask before any render)',
    status=STATUS, no_dialogue=True, title_after=idof('So where did'), chapters=[C1, C2, C3, C4],
    direction=dict(event='Malone Lam and partners took $245 million in bitcoin from one man on Aug 18, 2024; Lam pleaded guilty on Sept 8, 2026',
        conflict='A crew that can steal anything by phone cannot stop showing off, and becomes a target itself',
        stakes='$245 million; at least $100 million unaccounted for a month after the arrests', viewer_question='Where did $245 million go?'),
    hero_object='the stuffed animal with $25,000 inside (cut open in the hook, the measuring stick, empty at the end)',
    metaphors=['the stuffed animal = $25,000 (full, counted, empty)', 'the ringing phone (hook, heist, sinking in the bay, declined)', 'the 31-day calendar', 'the car lineup (fills up, towed away)'],
    clues=[dict(plant=idof('With a phone'), payoff=idof('So if somebody'), new_meaning='the same call, this time declined'),
           dict(plant=idof("It's a gift"), payoff=idof('Then, on September 9'), new_meaning='the son with the gift car is the one who talks'),
           dict(plant=idof('This stuffed'), payoff=idof('Thirty-one days'), new_meaning='full of cash, then empty')],
    cast={'caller': 'the crew partner on the phone (silent)', 'cash guy': 'packs and mails the cash (silent)', 'agent': 'FBI, builds the case (silent)', 'judge': 'reacts in court (silent)'},
    real={'lam': "Malone Lam - tag 'MALONE LAM' / 'Ringleader, pleaded guilty 2026'"})
(HERE/'script.json').write_text(json.dumps(dict(meta, lines=lines), indent=1, ensure_ascii=False), encoding='utf-8')
words = sum(len(l['text'].split()) for l in lines); mins = words/155
cards = [l['id'] for l in lines if l['card']]; det = [l['id'] for l in lines if l['detective']]
md = [f'# {TITLE}', '', f'**STATUS: {STATUS}.**', '', f'**Length:** {len(lines)} lines, {words} words, about {mins:.1f} min of narration at 155 wpm, about {mins+.35:.1f} min with holds and the 10 s end screen.',
 '**Format:** THE DIRTY DOLLAR FILES, case 003. One voice, the money detective. Nobody else speaks.', '**Title alternatives:** ' + ' · '.join(ALTS),
 '**Viewer promise:** where $245 million went, and how the people who stole it got caught in a month.',
 '**Opening image:** a stuffed animal cut open, cash inside. **Ending image:** the same one, empty.', '**Hero object + metaphors:** ' + ' · '.join(meta['metaphors']) + '.',
 f"**Detective on screen:** {', '.join(det)}. **Text cards:** {len(cards)}.",
 '**Legal handling:** only Lam is named. "Prosecutors say" on claims found only in the indictment and about the partner whose case was still pending in Sept 2026. Three exact quotes: the text (indictment p. 23), the jail call (p. 31), the judge (AP). Stuffed-animal totals are our own math.']
nm = {'HOOK': 'HOOK', 'MID': 'MIDPOINT TWIST', 'END': 'THE VERDICT'}
vs = ['# Voice script - Malone Lam (ElevenLabs narrator = the money detective)', '', 'Calm and dry, like a detective walking someone through a case file. Let the jokes land flat. (hold) = leave about half a second.',
      'Say: "Lam" = "lamb". "LLC" = "L L C". "Hermes" = "air-MEZ". "$245 million" = "two hundred forty-five million dollars".']
cur = 0; t = .4; marks = []
for l in lines:
    key = nm.get(l['beat'], l['chapter'])
    if key != cur: cur = key; md += ['', f'## {key}', '']; vs += ['', f'### {key}']; marks.append((t, key))
    c = l['counter']; tag = (' [CARD]' if l['card'] else '') + (f" [COUNTER 0 -> {c['to']:,} {c['unit']}]" if c else '') + (' [DETECTIVE]' if l['detective'] else '') + (' (hold)' if l['hold'] else '')
    md.append(f"- `{l['id']}` {l['text']}{tag}"); vs.append(f"{l['id']}  {l['text']}{'  *(hold)*' if l['hold'] else ''}")
    t += len(l['text'].split())/155*60 + .15 + (.4 if l['hold'] else 0)
md += ['', '## YouTube chapters (estimate)', ''] + [f'{int(a//60)}:{int(a%60):02d} {k}' for a, k in marks]
(HERE/'script.md').write_text('\n'.join(md)+'\n', encoding='utf-8'); (HERE/'voice_script.md').write_text('\n'.join(vs)+'\n', encoding='utf-8')
print(len(lines), words, round(mins, 2), 'cards', len(cards), 'det', det, [f'{int(a//60)}:{int(a%60):02d} {k}' for a, k in marks])
