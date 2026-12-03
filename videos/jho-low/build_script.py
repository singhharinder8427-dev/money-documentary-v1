"""Builds script.json / script.md / voice_script.md / narrator_clean.txt for videos/jho-low (same pattern as ocean-floor)."""
import json, re, sys, pathlib
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent)
N = 'NARRATOR'
C = lambda f, t, u, col: {'from': f, 'to': t, 'unit': u, 'colour': col}
# (beat, speaker, voice, text, card, counter, sources, hint)
L = [
 # ---------------- HOOK ----------------
 ('HOOK', N, None, "December 2013. A red carpet in New York.", 0, None, ['S3'],
  "OPENING IMAGE: premiere night, red carpet, camera flashes, marquee 'THE WOLF OF WALL STREET' (metaphor 1: the film reel); date tag DEC 2013"),
 ('HOOK', N, None, "The movie is The Wolf of Wall Street. It's about a guy who steals from the people who trust him.", 0, None, ['S3'],
  "film reel spins, frames show a broker grabbing cash from a crowd of investors"),
 ('HOOK', N, None, "And according to the US Justice Department, the money that paid for it was stolen.", 1, None, ['S1', 'S3'],
  "card; a movie ticket flips over, back side stamped STOLEN FUNDS - ALLEGED (gold stamp)"),
 ('HOOK', N, None, "Not from Wall Street. From a whole country.", 1, None, ['S1'],
  "camera whips from the New York skyline to the Kuala Lumpur skyline (Petronas towers at night)"),
 ('HOOK', 'AGENT', 'agent', "We followed the money for the movie.", 0, None, [],
  "FBI agent at a desk, a red string runs from the film reel on the cork board; tag THE AGENT"),
 ('HOOK', 'ANALYST', 'analyst', "Back to where?", 0, None, [],
  "analyst leans in; tag THE ANALYST"),
 ('HOOK', 'AGENT', 'agent', "A fund that was supposed to build up Malaysia.", 0, None, ['S1'],
  "string ends on a vault door labeled 1MDB with the Malaysian flag (sting)"),
 ('HOOK', N, None, "More than four and a half billion dollars went missing from that fund.", 0, C(0, 4500000000, '$', 'orange'), ['S1'],
  "vault door swings open: shelves empty; counter $ orange on the vault's own display"),
 ('HOOK', N, None, "That's more than it cost to build two new NFL stadiums.", 0, None, ['S21'],
  "two stadiums drop in beside the vault, both fit inside the missing pile outline"),
 ('HOOK', N, None, "And one of the banks in the middle of it might be sitting in your 401(k) right now.", 0, None, ['S5'],
  "a US kitchen table: a 401(k) statement, one line glows with a bank tower icon (money tie, early)"),
 ('HOOK', N, None, "Prosecutors say one man was behind it. Not a banker. Not a politician.", 0, None, ['S1'],
  "silhouette steps out; a banker figure and a politician figure cross out one by one"),
 ('HOOK', N, None, "A twenty-seven-year-old with no official job at the fund.", 0, None, ['S1', 'S19'],
  "silhouette lights up: young Jho Low (REAL cast), round face, glasses; ID card on him reads TITLE: NONE"),
 ('HOOK', N, None, "And today, nobody can find him.", 1, None, ['S16'],
  "card; Low fades from the frame, a WANTED poster is left behind; then TITLE CARD"),
 # ---------------- CH1 ----------------
 ('CH1', N, None, "Casinos have a name for gamblers who bet millions. Whales.", 0, None, ['S25'],
  "Las Vegas casino floor, a giant whale shadow glides over the tables (fresh beat after the title)"),
 ('CH1', N, None, "A casino executive later testified that this one bet about eighty-seven million dollars at a single Las Vegas casino.", 0, C(0, 87000000, '$', 'orange'), ['S25'],
  "baccarat table, chip stacks pile up; counter $ orange on the chip tray; a hand pushes it all in"),
 ('CH1', 'PIT BOSS', 'banker', "How much is he down?", 0, None, [],
  "pit boss with an earpiece watching the table; tag THE PIT BOSS"),
 ('CH1', 'DEALER', 'grad', "Tonight? Or this hour?", 0, None, [],
  "dealer slides another tower of chips across (sting); tag THE DEALER"),
 ('CH1', N, None, "His name is Low Taek Jho. Everyone calls him Jho Low.", 0, None, ['S19'],
  "Jho Low full figure, lower-third 'Jho Low' / 'Malaysian financier, accused'"),
 ('CH1', N, None, "He grew up in Penang, Malaysia. His family had money. Not crazy money. Just money.", 0, None, ['S19'],
  "day look: Penang shophouse street, a family car, a modest money bag on a scale"),
 ('CH1', N, None, "He went to a fancy boarding school in London. Then Wharton, in Philadelphia.", 0, None, ['S19'],
  "two school crests stamp onto a passport: London -> Philadelphia; date tags"),
 ('CH1', N, None, "And there, he figured something out. Rich people love hanging out with other rich people.", 0, None, ['S19'],
  "party room, Low hands a bill to a waiter, guests turn to look (PLANT: he always pays)"),
 ('CH1', N, None, "Big tabs. Big parties. Just like in the movie.", 0, None, ['S19'],
  "motif: a film-reel frame border wraps the party shot for a beat"),
 ('CH1', 'GUEST', 'saver', "Who's paying for all this?", 0, None, [],
  "guest with a drink, eyebrows up; tag THE GUEST"),
 ('CH1', 'FRIEND', 'grad', "Jho. He always pays.", 0, None, ['S19'],
  "friend shrugs, Low waves a card behind him (sting)"),
 ('CH1', N, None, "Back home, he got close to the family of a man about to run the country.", 0, None, ['S19'],
  "Low shaking hands at a garden party; a portrait frame in the back shows a politician"),
 ('CH1', N, None, "In 2009, Najib Razak becomes Prime Minister. And a new fund is born. 1MDB.", 0, None, ['S1', 'S7'],
  "Najib (REAL cast) at a podium, lower-third 'Najib Razak' / 'Prime Minister of Malaysia, 2009-2018'; a sign 1MDB is unveiled"),
 ('CH1', N, None, "Its job? Borrow money, invest it, and build up the country. Power plants. Jobs.", 0, None, ['S1'],
  "blueprint on a desk: power plant, office towers, workers (metaphor 2: the empty building site, still a plan)"),
 ('CH1', N, None, "And if the fund couldn't pay, the country would. Every Malaysian taxpayer was on the hook.", 0, None, ['S23'],
  "a big IOU with the Malaysian flag; a line of everyday people (teacher, driver, shop owner) each holds a corner of it"),
 ('CH1', N, None, "On paper, Jho Low had no job there. But prosecutors say he called the shots.", 0, None, ['S1'],
  "org chart board: Low's name not on it, but strings from every box run to him off the edge"),
 ('CH1', 'BANKER', 'banker', "Who signs off on this deal?", 0, None, [],
  "banker with a contract; tag THE BANKER"),
 ('CH1', 'CLERK', 'grad', "Officially? Nobody named Jho.", 0, None, [],
  "clerk at a filing cabinet; tag THE CLERK"),
 ('CH1', 'BANKER', 'banker', "And unofficially?", 0, None, [],
  "banker leans closer"),
 ('CH1', 'CLERK', 'grad', "Jho.", 0, None, [],
  "clerk points at a phone that's ringing, caller ID 'JHO' (sting)"),
 ('CH1', N, None, "The fund's first big deal is with a Saudi oil company called PetroSaudi.", 0, None, ['S18'],
  "oil rig in the desert, PetroSaudi sign (rough 2D logo), date tag 2009"),
 ('CH1', N, None, "1MDB puts in one billion dollars.", 0, C(0, 1000000000, '$', 'gold'), ['S18'],
  "a wire slip moves across the desk to the oil company; counter $ gold on the wire slip"),
 ('CH1', N, None, "The Justice Department says seven hundred million of it went to a company Jho Low controlled.", 0, C(0, 700000000, '$', 'orange'), ['S18'],
  "the slip splits: a big chunk peels off into a side pipe; counter $ orange on the side pipe meter"),
 ('CH1', N, None, "Its name? Good Star.", 1, None, ['S18'],
  "card; a shell company mailbox labeled GOOD STAR, a gold star sticker on it (dry joke)"),
 ('CH1', N, None, "Nobody stopped it. So the next question was simple. How much more could they borrow?", 1, None, [],
  "cliffhanger: the vault door, a bigger empty shelf glows"),
 # ---------------- CH2 ----------------
 ('CH2', N, None, "Seven hundred million dollars gone, and nobody blinked. So they went bigger.", 1, None, ['S18'],
  "re-hook: the side pipe from Ch1 still dripping, the vault door, a 'NEXT' arrow points to New York"),
 ('CH2', N, None, "To borrow big, you need a big bank. Enter Goldman Sachs.", 0, None, ['S5'],
  "New York, Goldman Sachs tower (company colors, rough logo); lower-third 'Goldman Sachs' / 'Wall Street bank'"),
 ('CH2', N, None, "In 2012 and 2013, Goldman helped the fund raise six and a half billion dollars in bonds.", 0, C(0, 6500000000, '$', 'gold'), ['S5', 'S10'],
  "a stack of bond certificates slams on a desk (metaphor 3: the IOU); counter $ gold on the top bond"),
 ('CH2', N, None, "A bond is basically an IOU. Investors hand over cash. The fund promises to pay it back with interest.", 0, None, ['S5'],
  "IOU passes one way, cash passes the other, an interest arrow loops back"),
 ('CH2', N, None, "For that, Goldman made about six hundred million dollars in fees.", 0, None, ['S5'],
  "fee check slides out of the bond stack, tag on it: $600M FEES"),
 ('CH2', 'INVESTOR', 'investor', "Six hundred million? For paperwork?", 0, None, [],
  "investor holds the check up to the light; tag THE INVESTOR"),
 ('CH2', 'BANKER', 'banker', "Very important paperwork.", 0, None, [],
  "banker straightens his tie (sting)"),
 ('CH2', N, None, "Two Goldman bankers were deep in it. Tim Leissner later pleaded guilty. Roger Ng was convicted by a jury.", 0, None, ['S10', 'S11'],
  "two banker figures, lower-thirds 'Tim Leissner' / 'ex-Goldman banker, pleaded guilty' and 'Roger Ng' / 'ex-Goldman banker, convicted'"),
 ('CH2', N, None, "Prosecutors say bribes went to officials in Malaysia and Abu Dhabi to keep the deals moving.", 0, None, ['S1', 'S5'],
  "map: envelopes fly from New York to Kuala Lumpur and Abu Dhabi"),
 ('CH2', N, None, "And once the money landed, a lot of it didn't stay put.", 0, None, ['S1'],
  "bond cash lands in a bank tray, then the tray tips toward a pipe"),
 ('CH2', N, None, "One shell company even copied the name of a real Abu Dhabi fund. Same name. Different owner.", 1, None, ['S1'],
  "two identical name plates side by side; one flips around: owner box reads 'NOT THE FUND'"),
 ('CH2', 'ANALYST', 'analyst', "So the money went to their partner?", 0, None, [],
  "analyst points at the name plate"),
 ('CH2', 'AGENT', 'agent', "To a company with their partner's name. Not the same thing.", 0, None, [],
  "agent taps the 'NOT THE FUND' box (sting)"),
 ('CH2', N, None, "From there, prosecutors say, the money went wherever Jho Low wanted to go.", 0, None, ['S1'],
  "cliffhanger: the pipe ends at a glowing Las Vegas sign"),
 # ---------------- CH3 ----------------
 ('CH3', N, None, "Billions borrowed in Malaysia's name. Prosecutors say it was time to spend it.", 1, None, ['S1'],
  "re-hook card over the bond stack; the top bond peels off and becomes a party invitation"),
 ('CH3', N, None, "November 2012. Las Vegas. The Palazzo hotel.", 0, None, ['S15'],
  "flat Las Vegas Strip at night, neon, date tag NOV 2012"),
 ('CH3', N, None, "It's Jho Low's thirty-first birthday.", 0, None, ['S15'],
  "ballroom, a banner HAPPY BIRTHDAY JHO, Low at the center table (callback: he always pays)"),
 ('CH3', N, None, "A giant cake rolls onto the stage. And Britney Spears pops out of it.", 1, None, ['S15'],
  "card; giant cake on stage, the top bursts, confetti and a spotlight (performer drawn as a generic singer silhouette)"),
 ('CH3', N, None, "Just like in the movie. Except prosecutors say this party was paid for with a country's money.", 0, None, ['S1', 'S15'],
  "motif: the party shot shrinks into a frame on the film reel, the vault behind it"),
 ('CH3', N, None, "Kanye West and Jamie Foxx perform. Leonardo DiCaprio is in the crowd.", 0, None, ['S15'],
  "stage lights sweep a crowd of silhouettes; small name tags on three of them"),
 ('CH3', 'GUEST', 'saver', "Who is this guy?", 0, None, [],
  "guest at the bar; tag THE GUEST"),
 ('CH3', 'BARTENDER', 'worker', "No idea. But the drinks are free.", 0, None, [],
  "bartender slides a drink (sting); tag THE BARTENDER"),
 ('CH3', N, None, "Prosecutors say fund money also bought mansions in Beverly Hills and New York. A private jet. Paintings by Monet and Van Gogh.", 0, None, ['S1', 'S2'],
  "shopping list pins on the cork board one by one: mansion, jet, two framed paintings"),
 ('CH3', N, None, "And a three-hundred-foot superyacht. Its name was Equanimity. It means calm.", 0, None, ['S12'],
  "the yacht glides across a night sea, name on the hull (metaphor 4: the yacht, PLANT)"),
 ('CH3', N, None, "He gave gifts, too. DiCaprio got a Picasso, a Basquiat, and an Oscar that once belonged to Marlon Brando.", 0, None, ['S14'],
  "gift boxes open: a painting, a second painting, a gold statuette"),
 ('CH3', N, None, "He later handed all of it over to the government.", 0, None, ['S14'],
  "boxes close and slide onto an FBI evidence cart"),
 ('CH3', N, None, "Model Miranda Kerr got about eight million dollars in diamonds. She turned them over, too. Neither was accused of anything.", 0, C(0, 8000000, '$', 'gold'), ['S13'],
  "jewelry case opens, diamond pendant sparkles; counter $ gold on the case's price tag; then the case goes on the evidence cart"),
 ('CH3', N, None, "And then there was the movie. Red Granite Pictures made The Wolf of Wall Street.", 0, None, ['S3'],
  "back to the film reel (callback metaphor 1), Red Granite sign on a studio gate"),
 ('CH3', N, None, "It was co-founded by the Prime Minister's stepson. Prosecutors say 1MDB money paid for it.", 0, None, ['S3'],
  "family-tree card: Najib -> stepson -> studio, a money line runs from the vault to the reel"),
 ('CH3', 'ANALYST', 'analyst', "So the movie about a fraud...", 0, None, [],
  "analyst at the cork board"),
 ('CH3', 'AGENT', 'agent', "If we're right? Was paid for by one.", 0, None, [],
  "agent pins the reel next to the vault (sting)"),
 ('CH3', N, None, "But some of that money ended up in the last place anyone expected.", 0, None, [],
  "cliffhanger: the money line keeps going, off the board, toward a government building"),
 # ---------------- TWIST ----------------
 ('TWIST', N, None, "July 2015. The Wall Street Journal runs a story.", 0, None, ['S4'],
  "newspaper spins in, headline area blurred, date tag JUL 2015"),
 ('TWIST', N, None, "Investigators had traced six hundred eighty-one million dollars into one personal bank account.", 0, C(0, 681000000, '$', 'orange'), ['S4'],
  "bank statement on a desk, a long deposit line highlighted; counter $ orange on the statement's balance box"),
 ('TWIST', N, None, "The account belonged to the Prime Minister of Malaysia.", 1, None, ['S4'],
  "card; HOLD + music drop; the statement's name box reveals 'NAJIB RAZAK'"),
 ('TWIST', N, None, "His explanation? It was a gift. From a Saudi royal. And most of it was sent back.", 0, None, ['S4', 'S22'],
  "a gift box with a bow appears on the statement, then a smaller box goes back"),
 ('TWIST', 'REPORTER', 'reporter', "A gift? Of six hundred eighty-one million dollars?", 0, None, [],
  "reporter with a mic; tag THE REPORTER"),
 ('TWIST', 'SPOKESMAN', 'ceo', "Very generous people.", 0, None, [],
  "spokesman at a podium, deadpan (sting); tag THE SPOKESMAN"),
 ('TWIST', N, None, "Malaysia's attorney general cleared him. Case closed.", 0, None, ['S22'],
  "a CLOSED stamp hits a case file (gold stamp)"),
 ('TWIST', N, None, "But in America, the FBI was already reading the bank records.", 0, None, ['S1'],
  "the same file, now on an FBI desk, a hand flips it back open"),
 # ---------------- CH4 ----------------
 ('CH4', N, None, "At home, the Prime Minister was in the clear. But the money had moved through American banks. In US dollars.", 0, None, ['S17'],
  "re-hook: the money line on the map passes through a New York bank, a US dollar sign lights up on it"),
 ('CH4', N, None, "And that made it America's case.", 1, None, ['S17'],
  "card; an FBI case folder slams shut with a US seal (gold stamp)"),
 ('CH4', N, None, "In 2016, the Justice Department filed its biggest case ever to seize things bought with stolen money.", 0, None, ['S17'],
  "DOJ building, a thick lawsuit lands on a desk, date tag 2016"),
 ('CH4', N, None, "It went after the stuff, not just the people. The mansions. The paintings. The jet. Even the movie.", 0, None, ['S17'],
  "the cork-board pins get red SEIZED tags one by one: mansion, painting, jet, film reel"),
 ('CH4', N, None, "In 2018, Red Granite agreed to pay sixty million dollars. It didn't admit to doing anything wrong.", 0, C(0, 60000000, '$', 'gold'), ['S3'],
  "studio gate, a settlement check slides under it; counter $ gold on the check"),
 ('CH4', N, None, "February 2018. Police in Bali board the Equanimity.", 0, None, ['S12'],
  "callback metaphor 4: the yacht docked, police boats around it, date tag FEB 2018"),
 ('CH4', N, None, "Calm, it turns out, was a bad name.", 1, None, [],
  "close on the hull name, a police tape flaps across it (dry joke)"),
 ('CH4', N, None, "Malaysia later sold it to a casino company for a hundred twenty-six million dollars. About half what it cost.", 0, None, ['S12'],
  "price tag on the yacht: $250M crossed out, $126M written under it"),
 ('CH4', N, None, "May 2018. Malaysians vote. And for the first time since independence, Najib's side loses.", 0, None, ['S20'],
  "day look: voting line outside a school, ballot box, results board flips"),
 ('CH4', N, None, "Police raid homes linked to his family. They find hundreds of designer handbags, boxes of jewelry, and piles of cash.", 0, None, ['S20'],
  "police open closets: rows of handbags, jewelry trays, cash stacks on a bed"),
 ('CH4', 'COP', 'worker', "How many handbags?", 0, None, [],
  "cop with a clipboard; tag THE OFFICER"),
 ('CH4', 'COP 2', 'retiree', "We're still counting.", 0, None, [],
  "second cop buried behind a wall of boxes (sting)"),
 ('CH4', N, None, "November 2018. The US charges Jho Low. Just like in the movie, the feds come knocking. But this time, nobody's home.", 1, None, ['S1', 'S16'],
  "card; indictment lands on the desk, the chair behind it is empty, a passport is missing from a drawer"),
 ('CH4', N, None, "In 2019, Jho Low agreed to give up more than seven hundred million dollars in assets. He didn't admit to anything.", 0, None, ['S2'],
  "a long list of assets on a DOJ form, signature box signed by a lawyer, tag on the list: $700M+ ASSETS"),
 ('CH4', N, None, "Then Goldman got its bill. In 2020, it agreed to pay the US more than two point nine billion dollars.", 0, C(0, 2900000000, '$', 'orange'), ['S5'],
  "Goldman tower, a giant invoice rolls down its front; counter $ orange on the invoice total"),
 ('CH4', N, None, "Its Malaysian arm pleaded guilty. And Goldman settled with Malaysia for three point nine billion more.", 0, None, ['S5', 'S6'],
  "second invoice under the first, a 'GUILTY PLEA' stamp on a smaller office sign"),
 ('CH4', 'BANKER', 'banker', "Remember those fees?", 0, None, [],
  "banker staring at the old $600M fee check"),
 ('CH4', 'INVESTOR', 'investor', "Worst six hundred million you ever made.", 0, None, [],
  "investor drops the check into a shredder (sting)"),
 ('CH4', N, None, "Roger Ng got ten years. Tim Leissner got two. He'd helped prosecutors.", 0, None, ['S10', 'S11'],
  "two prison doors close, timers above them read 10 YRS and 2 YRS"),
 ('CH4', N, None, "Pras Michel from the Fugees got fourteen years, for a scheme that funneled Jho Low's money into US politics.", 0, None, ['S9'],
  "lower-third 'Pras Michel' / 'rapper, Fugees - convicted'; Capitol in the back, a door closes, date tag NOV 2025"),
 ('CH4', N, None, "And Najib? December 2025. Guilty. Abuse of power. Money laundering.", 1, None, ['S7'],
  "card; courtroom, judge's gavel (gold stamp sound), Najib in the dock, date tag DEC 2025"),
 ('CH4', N, None, "Fifteen more years in prison. And about two point eight billion dollars in fines.", 0, C(0, 2800000000, '$', 'orange'), ['S7'],
  "a fine notice handed across the bench; counter $ orange on the notice"),
 ('CH4', N, None, "He was already serving time from an earlier 1MDB case.", 0, None, ['S8'],
  "prison calendar: an earlier sentence bar, the new one stacks after it"),
 ('CH4', N, None, "Back home, Malaysia's government took on the fund's debts. Taxpayers are still paying off those IOUs.", 0, None, ['S6', 'S23'],
  "callback metaphor 3: the bond IOUs now land on a Malaysian family's kitchen table, DUE stamps hit them"),
 ('CH4', N, None, "And Goldman's bill? That came out of its shareholders. If you've got a 401(k) or an index fund, that might include you.", 0, None, ['S5'],
  "the invoice shrinks onto a 401(k) statement in a US kitchen, a tiny Goldman line on it"),
 ('CH4', 'SAVER', 'saver', "Wait. I helped pay Goldman's fine?", 0, None, [],
  "saver holding her 401(k) statement; tag THE SAVER"),
 ('CH4', 'ANALYST', 'analyst', "A very, very small piece of it.", 0, None, [],
  "analyst holds up a coin the size of a crumb (sting)"),
 ('CH4', N, None, "So almost everyone paid. Except one guy.", 1, None, [],
  "row of figures each holding a bill; one empty spot at the end"),
 ('END', N, None, "Prosecutors say a fund meant to build up Malaysia ended up paying for a movie, a yacht, and a birthday party.", 1, None, ['S1'],
  "callback metaphor 2: the old blueprint unrolls, but the drawings turn into a film reel, a yacht and a cake"),
 # ---------------- END ----------------
 ('END', N, None, "So where is Jho Low?", 0, None, ['S16'],
  "callback: the WANTED poster from the hook, wind flaps it"),
 ('END', N, None, "Nobody can say for sure. Reports have placed him in China. China has denied it.", 0, None, ['S16'],
  "map: question marks over Shanghai and Macau, a 'DENIED' stamp"),
 ('END', N, None, "In 2026, he asked the US for a pardon. As of November, it's still listed as pending.", 0, None, ['S16'],
  "pardon form on a desk, status box 'PENDING' blinks, date tag NOV 2026"),
 ('END', N, None, "He's always said he did nothing wrong.", 0, None, ['S16'],
  "Low's empty chair, a statement sheet on it"),
 ('END', N, None, "The wolf in the movie went to prison.", 1, None, ['S24'],
  "callback metaphor 1: the film reel's last frame, a cell door closes on the movie character silhouette"),
 ('END', N, None, "The man accused of paying for it has never spent a day in court.", 1, None, ['S1', 'S16'],
  "final card over the film reel and the empty chair; hold; end screen"),
 ('END', N, None, "Want to see where this kind of con got its name? Watch how Charles Ponzi fooled all of Boston, right here.", 0, None, [],
  "END SCREEN (style A 'The Coin', 10 s): the Ponzi video tile on the left lights up as it's named"),
]

CH = {'CH1': 'The Kid From Penang', 'CH2': 'Borrowed Billions', 'CH3': 'Party Money', 'TWIST': 'The Gift', 'CH4': 'Nobody Can Find Him'}
lines = []
for i, (beat, spk, voice, text, card, counter, src, hint) in enumerate(L, 1):
    d = {'id': f'n{i:03d}', 'beat': beat, 'chapter': CH.get(beat), 'speaker': spk}
    if voice: d['voice'] = voice
    d.update({'text': text, 'card': bool(card), 'counter': counter, 'dramatised': spk != N, 'sources': src, 'shot_hint': hint})
    lines.append(d)
TITLE = "The $4.5 Billion Heist That Paid for The Wolf of Wall Street"
title_after = [l['id'] for l in lines if l['beat'] == 'HOOK'][-1]
doc = {'title': TITLE, 'working_title': "Who Is Jho Low?", 'title_after': title_after, 'end_screen': 10.0, 'narrator_gain': 1.26,
       'metaphors': {'movie': 'the film reel + premiere ticket (new prop)', 'fund': 'the empty 1MDB vault + blueprint of what was never built (new prop)',
                     'bonds': 'the Goldman IOU bond stack, later DUE on a family table (paper.py)', 'yacht': 'the Equanimity yacht, later seized + half-price tag (new prop)'},
       'lines': lines}
OUT.joinpath('script.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')

wc = lambda s: len(re.findall(r"[A-Za-z0-9'\-]+", s))
words = sum(wc(l['text']) for l in lines)
nd = sum(l['dramatised'] for l in lines)
nar = [l for l in lines if not l['dramatised']]
speech_min = words / 155
assert len({l['id'] for l in lines}) == len(lines) and all(l['sources'] or l['dramatised'] or not l['counter'] for l in lines)
print('lines', len(lines), 'words', words, 'dialogue', nd, f'{nd/len(lines):.0%}', 'cards', sum(l['card'] for l in lines),
      'counters', sum(1 for l in lines if l['counter']), f'speech {speech_min:.2f} min')

def ctr(c):
    return f" [COUNTER {c['from']:,}->{c['to']:,} {c['unit']} {c['colour']}]"
md = [f"# {TITLE}  [LOCKED by the owner, 3 Dec 2026]", "",
      "**Angle:** Outline A \"Follow the money\" (owner pick, 3 Dec 2026). One continuous story, no wallet chapter.",
      "**Viewer promise:** you'll see how $4.5 billion left a country, how it paid for a Hollywood movie, a yacht and a party, who paid the price - and who never did.",
      "**Opening image:** the Wolf of Wall Street premiere and a ticket stamped STOLEN FUNDS - ALLEGED. **Ending:** the same film reel, a cell door for the movie's wolf, an empty chair for Jho Low.",
      "**Motif:** the movie (hook, Ch3, Ch4 seizure, end). **Metaphor objects:** film reel, empty 1MDB vault, the IOU bond stack, the Equanimity yacht (each comes back changed).",
      "**Plants -> payoffs:** 'he always pays' (Ch1 -> Ch3 party -> Ch4 'everyone paid except one guy'); Equanimity = calm (Ch3 -> Ch4 'bad name'); $600M fees (Ch2 -> Ch4 shredder); the IOU (Ch2 -> Ch4 DUE on a family table); WANTED poster (hook -> end).",
      f"**Length:** {words} words = {speech_min:.1f} min of speech; with the title card, 5 chapter cards, reveal holds and the 10 s end screen about 9:45-10:00. Dialogue {nd} of {len(lines)} lines ({nd/len(lines):.0%}, all dramatised generic roles).",
      "**Title alternatives:** Who Is Jho Low? The Fugitive Behind a $4.5 Billion Scandal · The Wolf of Wall Street Was Paid for With Stolen Money · How $4.5 Billion Vanished From a Country",
      "**Title card:** \"WHO IS JHO LOW?\" (gold on JHO LOW). End screen: YES, 10 s, style A 'The Coin' (owner, 3 Dec 2026).",
      "**Legal handling:** Jho Low is charged, never tried, and denies wrongdoing - always 'prosecutors say' / 'accused'. Proven: Najib (convicted 2020 + Dec 2025), Ng (convicted), Leissner (pleaded guilty), Goldman's Malaysian arm (pleaded guilty), Pras Michel (convicted). Red Granite, DiCaprio and Kerr: no admission / not accused. Real people never speak; all dialogue is generic dramatised roles.", ""]
cur = None
for l in lines:
    if l['beat'] != cur:
        if cur == 'HOOK':
            md += ["", "**[TITLE CARD: \"WHO IS JHO LOW?\"]**"]
        cur = l['beat']
        head = {'HOOK': 'HOOK', 'TWIST': 'MIDPOINT TWIST - The Gift', 'END': 'CALLBACK ENDING'}.get(cur, f"{cur} - {l['chapter']}")
        md += ["", f"## {head}", ""]
    s = f"- `{l['id']}` **{l['speaker']}:** {l['text']}"
    if l['card']: s += " [CARD]"
    if l['counter']: s += ctr(l['counter'])
    if l['dramatised']: s += " (dramatised)"
    md.append(s)
OUT.joinpath('script.md').write_text('\n'.join(md) + '\n', encoding='utf-8')

vs = [f"# Voice script - {TITLE}", "",
      "Narrator = ElevenLabs (the owner records). Calm true-crime storyteller, a little dry humor on the stings (Good Star, bad name).",
      "Short pause after each sentence. Numbers are written the way they're spoken. Characters = Kokoro (engine).",
      "PAUSE marks: leave about one second of silence - the reveal needs room.", "",
      "## NARRATOR (record in this order, one paragraph per line id)", ""]
ID = lambda frag: next(l['id'] for l in lines if l['text'].startswith(frag))
pause_before = {ID('The account belonged'), ID('The man accused')}
pause_after = {ID('And today, nobody'), ID('The account belonged'), ID('November 2018.'), ID('The wolf in the movie'), ID('The man accused')}
for l in nar:
    pre = '[PAUSE] ' if l['id'] in pause_before else ''
    post = ' [PAUSE]' if l['id'] in pause_after else ''
    vs.append(f"{l['id']}  {pre}{l['text']}{post}")
vs += ["", "## CHARACTERS (Kokoro, generated by the engine - nothing to record)", ""]
for l in lines:
    if l['dramatised']:
        vs.append(f"{l['id']}  {l['speaker']} ({l['voice']}): {l['text']}")
OUT.joinpath('voice_script.md').write_text('\n'.join(vs) + '\n', encoding='utf-8')
OUT.joinpath('narrator_clean.txt').write_text('\n\n'.join(l['text'] for l in nar) + '\n', encoding='utf-8')
