"""Builds script.json / script.md / voice_script.md / narrator_clean.txt for videos/national-debt
(the first full test video in the flat-vector style, branch style/flat-vector).
Run: python videos/national-debt/build_script.py videos/national-debt"""
import json, re, sys, pathlib
OUT = pathlib.Path(sys.argv[1])
N = 'NARRATOR'
REAL = {'TRUMP'}   # real people: verbatim documented quotes only (not dramatised)
C = lambda f, t, u, col: {'from': f, 'to': t, 'unit': u, 'colour': col}
# (beat, speaker, voice, text, card, counter, sources, hint)
L = [
 # ---------------- HOOK ----------------
 ('HOOK', N, None, "August 18, 2026. America's debt rolls past forty trillion dollars.", 0, C(0, 40000000000000, '$', 'orange'), ['S1', 'S2'],
  "OPENING IMAGE: the Treasury building at night, a giant water tower beside it fills past the 40T mark (metaphor 1: debt tower); date tag AUG 18, 2026; counter on the tower gauge"),
 ('HOOK', N, None, "That's about a hundred and seventeen thousand dollars for every person in the country.", 0, None, ['S1', 'S28'],
  "a long line of people at a crosswalk, each gets a $117K tag (day street)"),
 ('HOOK', N, None, "And here's the part most people miss. Washington doesn't just owe it. It has to keep borrowing it again.", 0, None, ['S5'],
  "a revolving door on the Treasury steps starts turning (metaphor 2: the lender door)"),
 ('HOOK', N, None, "About ten trillion dollars of it comes due within a year.", 0, C(0, 10000000000000, '$', 'orange'), ['S5'],
  "IOU envelopes stacked by the door, counter on a lobby screen"),
 ('HOOK', N, None, "So every week, someone new has to walk in and lend America the money.", 0, None, ['S5', 'S6'],
  "lenders in coats push through the revolving door, each drops an envelope in a slot"),
 ('HOOK', N, None, "This year, those lenders started asking for more. The thirty-year rate hit its highest since 2007.", 0, None, ['S18'],
  "rate chart on a trading screen climbs; tag 30-YEAR RATE; date tag MAY 2026"),
 ('HOOK', N, None, "So in August, reporters asked the President what Washington would do about it.", 0, None, ['S4'],
  "tarmac at dusk, Air Force One-style jet, reporters with mics (no real faces; generic)"),
 ('HOOK', 'TRUMP', 'trump', "The ultimate intervention is our military. And if we have to use that, we will.", 0, None, ['S4'],
  "REAL QUOTE (verbatim, Aug 2026): Trump character at the mics; lower third 'Donald Trump, President'"),
 ('HOOK', 'TRADER', 'grad', "The military. For bond rates.", 0, None, [],
  "trader at a desk stares at a TV with the clip; tag THE TRADER"),
 ('HOOK', 'ANALYST', 'analyst', "Tanks don't buy Treasuries.", 0, None, [],
  "analyst sips coffee, deadpan (sting)"),
 ('HOOK', N, None, "Nobody's sure what he meant. But the question behind it is real.", 0, None, [],
  "revolving door slows down, nobody in the next slot"),
 ('HOOK', N, None, "Who's still willing to lend America money?", 1, None, [],
  "card over the empty revolving door; then TITLE CARD"),
 # ---------------- CH1 ----------------
 ('CH1', N, None, "To see why that matters, go back to a Thursday in June 2023.", 0, None, ['S7'],
  "re-hook: calendar flips back to THU JUNE 1, 2023 (date tag)"),
 ('CH1', N, None, "Most people picture the Treasury as a giant vault. It works more like a checking account.", 0, None, ['S7'],
  "a big vault door swings open: inside, just a plain checkbook and a bank statement"),
 ('CH1', N, None, "Taxes come in. Paychecks, Social Security and interest go out.", 0, None, ['S7'],
  "labelled pipes: TAXES in; PAYCHECKS, SOCIAL SECURITY, INTEREST out"),
 ('CH1', N, None, "That spring, Congress wouldn't raise the borrowing limit. So the account kept draining.", 0, None, ['S7'],
  "Capitol at night, a red DEBT LIMIT bar; the statement balance ticks down"),
 ('CH1', N, None, "On June 1, it was down to twenty-two point nine billion dollars.", 0, C(300000000000, 22900000000, '$', 'orange'), ['S7'],
  "counter on the bank statement screen, red, falling"),
 ('CH1', 'CLERK', 'grad', "Billion with a B. That's plenty, right?", 0, None, [],
  "young clerk at a Treasury desk, hopeful; tag THE CLERK"),
 ('CH1', 'ACCOUNTANT', 'analyst', "For a government that spends seven trillion a year? That's about one day.", 0, None, ['S7', 'S26'],
  "accountant turns a desk calendar: one page left (sting); tag THE ACCOUNTANT"),
 ('CH1', N, None, "Congress made a deal with days to spare. The checks kept clearing.", 0, None, ['S7'],
  "a pen signs; the balance stops falling"),
 ('CH1', N, None, "But that close call showed how it really works. Washington runs on borrowed money. Every single week.", 1, None, ['S6'],
  "card; the revolving door turns again"),
 ('CH1', N, None, "In 2025 alone, the Treasury held four hundred forty-four auctions.", 0, C(0, 444, 'auctions', 'gold'), ['S6'],
  "auction room: a gavel bangs again and again, a tally board counts up"),
 ('CH1', N, None, "About two trillion was new borrowing. More than nine trillion went to pay off old loans.", 0, None, ['S6'],
  "two piles of IOUs: a small NEW one and a huge OLD LOANS one (tags)"),
 ('CH1', 'TRAINEE', 'grad', "Wait. We borrow money to pay back money we borrowed?", 0, None, [],
  "trainee with a clipboard at the auction room door; tag THE TRAINEE"),
 ('CH1', 'OFFICIAL', 'banker', "Every week. It's called rolling it over.", 0, None, ['S6'],
  "Treasury official waves the next lender through; tag THE OFFICIAL"),
 ('CH1', 'TRAINEE', 'grad', "And if nobody shows up?", 0, None, [],
  "trainee looks at the empty door"),
 ('CH1', 'OFFICIAL', 'banker', "Somebody always shows up.", 0, None, [],
  "official smiles, too confident (PLANT: 'somebody always shows up' -> pays off in the twist)"),
 ('CH1', N, None, "Those loans come in three sizes. Bills last up to a year. Notes, two to ten. Bonds, twenty or thirty.", 0, None, ['S29'],
  "three envelopes slide out with tags BILLS <1 YR, NOTES 2-10 YRS, BONDS 20-30 YRS"),
 ('CH1', N, None, "And the shorter the loan, the faster it comes back through the door.", 0, None, [],
  "a BILLS envelope goes round the revolving door and comes right back"),
 ('CH1', N, None, "For decades, the same big lenders kept walking in.", 0, None, [],
  "four silhouettes queue at the door: FED, BANKS, CHINA, TRUST FUND (labels)"),
 ('CH1', N, None, "Then, one by one, they started walking out.", 1, None, [],
  "cliffhanger card; the first silhouette turns away"),
 # ---------------- CH2 ----------------
 ('CH2', N, None, "The biggest lender wasn't a country. It was America's own central bank.", 0, None, ['S8'],
  "re-hook: the Federal Reserve building at night; tag LENDER #1: THE FED"),
 ('CH2', N, None, "During the pandemic, the Federal Reserve bought trillions of dollars in Treasuries.", 0, None, ['S8'],
  "Fed vault fills with Treasury envelopes; date tag 2020"),
 ('CH2', N, None, "Then in June 2022, it stopped replacing them. As old bonds came due, it just let them go.", 0, None, ['S8'],
  "envelopes slide out of the Fed vault and are not replaced; date tag JUNE 2022"),
 ('CH2', N, None, "Lender number one, out the door.", 1, None, ['S8'],
  "the FED silhouette exits the revolving door (callback, metaphor 2)"),
 ('CH2', N, None, "So banks were left holding more of the load. Until one bank in California showed what that can cost.", 0, None, ['S9'],
  "California office street, a glass bank tower; date tag MARCH 2023"),
 ('CH2', N, None, "Silicon Valley Bank had put billions of its customers' deposits into long-term government bonds.", 0, None, ['S9'],
  "bank vault: deposit bags turn into long bond envelopes; logo: rough SVB mark in its real colors"),
 ('CH2', N, None, "About the safest thing you can own. With one catch.", 0, None, [],
  "a bond envelope glows under a SAFE tag... then a small crack"),
 ('CH2', N, None, "Say you hold a thousand-dollar bond paying two percent. Then rates jump, and new bonds pay five.", 0, None, ['S30'],
  "two price tags on a scale: 2% (old) vs 5% (new); the old one sinks"),
 ('CH2', 'BUYER', 'investor', "Why would I want your two percent?", 0, None, [],
  "buyer at a trading counter, arms crossed; tag THE BUYER"),
 ('CH2', 'SELLER', 'banker', "Because I'll sell it to you cheap.", 0, None, [],
  "seller slides the bond across; tag THE SELLER"),
 ('CH2', 'BUYER', 'investor', "How cheap?", 0, None, [],
  "buyer raises an eyebrow"),
 ('CH2', 'SELLER', 'banker', "...Cheaper than I'd like.", 0, None, [],
  "seller sweats (sting)"),
 ('CH2', N, None, "That's what SVB faced. On March 8, 2023, it said it had sold twenty-one billion dollars of bonds at a one point eight billion dollar loss.", 0, C(0, 1800000000, '$', 'orange'), ['S9'],
  "bank press release on a phone screen; counter on the screen"),
 ('CH2', N, None, "The next day, customers tried to pull out forty-two billion dollars.", 0, None, ['S9'],
  "phones buzzing on desks, a line of founders out the door"),
 ('CH2', N, None, "By Friday morning, regulators had shut it down.", 0, None, ['S9'],
  "gold stamp CLOSED BY REGULATORS slams on the bank door; date tag MARCH 10, 2023"),
 ('CH2', N, None, "The bonds never defaulted. The bank still died.", 1, None, ['S9'],
  "card; hold"),
 ('CH2', N, None, "Every bank watching learned the same lesson. Long-term bonds can blow up in your face when rates rise.", 0, None, [],
  "bankers at windows across the street close their blinds"),
 ('CH2', N, None, "Lender number two got a lot more careful.", 0, None, [],
  "the BANKS silhouette hesitates at the revolving door; tag LENDER #2: BANKS"),
 ('CH2', N, None, "And overseas, America's biggest foreign buyer was already heading for the exit.", 1, None, [],
  "cliffhanger card; a red flag with yellow stars by an airport gate"),
 # ---------------- CH3 ----------------
 ('CH3', N, None, "For years, China was America's top foreign lender.", 0, None, ['S25'],
  "re-hook: Beijing skyline at night; a tall stack of Treasury envelopes; tag LENDER #3: FOREIGN BUYERS"),
 ('CH3', N, None, "By September 2026, its pile was down to five hundred sixty-four billion dollars. The lowest since 2008.", 0, C(1300000000000, 563900000000, '$', 'orange'), ['S10', 'S25'],
  "the stack shrinks beside a small China flag; counter on a ticker board; date tag SEPT 2026"),
 ('CH3', N, None, "Part of the reason goes back to 2022, when Western countries froze about three hundred billion dollars of Russia's reserves.", 0, None, ['S12'],
  "a vault door with a Russia flag gets padlocked; date tag FEB 2022"),
 ('CH3', 'DIPLOMAT', 'agent', "So if Washington gets angry, our savings get frozen?", 0, None, [],
  "diplomat at a long table, worried; tag THE DIPLOMAT"),
 ('CH3', 'ADVISER', 'analyst', "Moscow found out in a matter of days.", 0, None, ['S12'],
  "adviser slides a newspaper: RESERVES FROZEN"),
 ('CH3', 'DIPLOMAT', 'agent', "Then let's own things they can't freeze.", 0, None, [],
  "diplomat looks at a gold bar on the table (sting)"),
 ('CH3', N, None, "Since then, China's central bank has been piling up gold.", 0, None, ['S27'],
  "gold bars stack up in a vault as the Treasury stack shrinks beside it"),
 ('CH3', N, None, "Japan is still the biggest foreign holder, at about one point oh six trillion dollars.", 0, None, ['S11'],
  "Tokyo street at night, a Japan flag; a big stack with tag $1.06T"),
 ('CH3', N, None, "But it trimmed that pile five months in a row while it fought to prop up the yen.", 0, None, ['S11', 'S17'],
  "a yen coin slips on a seesaw-free slope; stack shrinks a little each month (calendar tags)"),
 ('CH3', N, None, "Lender number four sits much closer to home. Social Security's trust fund keeps its savings in Treasuries.", 0, None, ['S13'],
  "Social Security office; a trust-fund jar full of Treasury envelopes; tag LENDER #4: TRUST FUND"),
 ('CH3', N, None, "But retirees now take out more than workers pay in. The main fund is on track to run dry in late 2032.", 0, None, ['S13'],
  "the jar drains; calendar tag Q4 2032 on the jar"),
 ('CH3', 'RETIREE', 'retiree', "Run dry? What happens to my check?", 0, None, [],
  "retiree in a kitchen holding an envelope; tag THE RETIREE"),
 ('CH3', 'ANALYST', 'analyst', "Under current law, about seventy-eight cents on the dollar.", 0, None, ['S13'],
  "analyst on a video call cuts a paper check, 78% stays (sting)"),
 ('CH3', N, None, "And now every lender has a new rival for its cash. Big Tech.", 0, None, ['S14'],
  "data center at night, glowing racks; tag THE NEW BORROWER"),
 ('CH3', N, None, "To build AI data centers, the biggest cloud companies were expected to borrow about four hundred billion dollars this year.", 0, C(0, 400000000000, '$', 'gold'), ['S14'],
  "server racks fill with money bags; counter on a server screen; tag 'Morgan Stanley estimate'"),
 ('CH3', N, None, "Google's parent even sold a bond that won't be paid back for a hundred years.", 1, None, ['S14'],
  "card; a bond certificate with '2126' stamped on it (rough Alphabet mark in its real colors)"),
 ('CH3', N, None, "More borrowers. Fewer lenders. Somebody had to fill the gap.", 0, None, [],
  "the revolving door: four silhouettes gone, the slot empty"),
 ('CH3', N, None, "So who did?", 1, None, [],
  "cliffhanger card"),
 # ---------------- TWIST ----------------
 ('TWIST', N, None, "Economists at the French bank BNP Paribas went through the Fed's own data to find out.", 0, None, ['S15'],
  "an economist's desk at night, a printout of Fed tables, a highlighter"),
 ('TWIST', N, None, "Since the Fed began backing away, the gap was filled mainly by two groups.", 0, None, ['S15'],
  "two empty name cards on the desk"),
 ('TWIST', N, None, "Money market funds. And American households.", 1, None, ['S15'],
  "the name cards flip: MONEY MARKET FUNDS, HOUSEHOLDS"),
 ('TWIST', N, None, "Remember, somebody always shows up.", 0, None, [],
  "PAYOFF of the plant: the official's line, the revolving door turns"),
 ('TWIST', N, None, "Turns out, that somebody is your savings.", 1, None, ['S15'],
  "MIDPOINT REVEAL: hold + music drop; card; an ordinary saver walks through the revolving door with a piggy bank"),
 ('TWIST', 'SAVER', 'saver', "Me? I've never bought a bond in my life.", 0, None, [],
  "saver at a living-room table with a laptop; tag THE SAVER"),
 ('TWIST', 'ADVISER', 'analyst', "Got a money market fund? A 401(k)? A bank account?", 0, None, [],
  "adviser counts on fingers; tag THE ADVISER"),
 ('TWIST', 'SAVER', 'saver', "...Yeah.", 0, None, [],
  "saver freezes"),
 ('TWIST', 'ADVISER', 'analyst', "Then you're probably lending to Washington already.", 0, None, ['S15'],
  "a laptop screen shows 'T-BILLS' inside the fund (sting)"),
 ('TWIST', N, None, "And the Fed quietly came back too. Since December 2025, it's been buying short-term bills again.", 0, None, ['S8'],
  "the FED silhouette slips back in through a side door; date tag DEC 2025; tag '$40B a month' on a bag"),
 # ---------------- CH4 ----------------
 ('CH4', N, None, "By August 2026, Washington had a problem. Lenders wanted more interest to lock money up for long.", 0, None, ['S18'],
  "re-hook: Treasury building at dusk, a rate gauge in the red; date tag AUG 2026"),
 ('CH4', N, None, "So Treasury Secretary Scott Bessent pulled two levers.", 0, None, ['S16'],
  "Bessent character in a Treasury office with two big levers; lower third 'Scott Bessent, Treasury Secretary'"),
 ('CH4', N, None, "Lever one. Buybacks. Treasury doubled how much of its own long-term debt it would buy back.", 0, None, ['S16'],
  "lever 1 pulls: a crane lifts a stack of long bonds back into the Treasury"),
 ('CH4', 'TRADER', 'grad', "Hold on. The government is buying its own debt?", 0, None, [],
  "trading floor, trader spins his chair; tag THE TRADER"),
 ('CH4', 'DESK HEAD', 'reporter2', "Officially, it's 'liquidity support.'", 0, None, ['S16'],
  "desk head with air quotes; tag THE DESK HEAD"),
 ('CH4', 'TRADER', 'grad', "And unofficially?", 0, None, [],
  "trader leans in"),
 ('CH4', 'DESK HEAD', 'reporter2', "It's bidding at its own auction.", 0, None, [],
  "desk head shrugs (sting)"),
 ('CH4', N, None, "Lever two. Japan. The two countries stepped in together to prop up the sinking yen. The first joint move like that in fifteen years.", 0, None, ['S17'],
  "lever 2 pulls: US and Japan flags lift a heavy yen coin; date tag JULY-AUG 2026"),
 ('CH4', N, None, "The logic: if Japan doesn't have to sell Treasuries to defend its currency, US rates stay calmer.", 0, None, ['S17'],
  "the Japan Treasury stack stays put instead of being sold (tag 'analysts' view')"),
 ('CH4', N, None, "For a few weeks, it worked. Then rates climbed right back.", 1, None, ['S17', 'S18'],
  "the rate gauge dips, then swings back into the red"),
 ('CH4', N, None, "Across town, the new Fed Chair, Kevin Warsh, was pulling the other way.", 0, None, ['S19'],
  "tug-of-war rope between the Treasury and the Fed (metaphor 3); lower third 'Kevin Warsh, Fed Chair'"),
 ('CH4', N, None, "Inflation was running hot. Markets expected the Fed to raise rates, not cut them.", 0, None, ['S19'],
  "a thermometer with a gas price tag climbs on the Fed side"),
 ('CH4', 'OFFICIAL', 'banker', "Lower rates would help the budget.", 0, None, [],
  "official pulls the rope (Treasury side)"),
 ('CH4', 'ECONOMIST', 'reporter', "And higher prices would hurt everybody else.", 0, None, [],
  "economist pulls back (Fed side); tag THE ECONOMIST"),
 ('CH4', N, None, "And if Washington pushes lenders too hard, they can just stop showing up.", 1, None, [],
  "card; the revolving door locks"),
 ('CH4', N, None, "Britain found that out in 2022.", 0, None, ['S20'],
  "London street at night, red bus, Big Ben-like clock silhouette (generic); date tag SEPT 23, 2022"),
 ('CH4', N, None, "Prime Minister Liz Truss announced forty-five billion pounds of tax cuts, with no plan to pay for them.", 0, None, ['S20'],
  "Truss character at a podium; lower third 'Liz Truss, UK Prime Minister'"),
 ('CH4', 'LONDON TRADER', 'worker', "Tax cuts. Paid for with what?", 0, None, [],
  "London trader at a screen; tag THE LONDON TRADER"),
 ('CH4', 'SECOND TRADER', 'investor', "With money they want to borrow from us.", 0, None, [],
  "second trader hits SELL (sting)"),
 ('CH4', N, None, "Lenders dumped British bonds. Rates shot up so fast that pension funds nearly went under.", 0, None, ['S20'],
  "rate chart spikes; a pension building cracks"),
 ('CH4', N, None, "The Bank of England had to rush in. Truss resigned after forty-five days.", 0, None, ['S20'],
  "emergency stamp; podium empty; date tag OCT 20, 2022"),
 ('CH4', N, None, "That's the real danger for America. Not that it can't pay. That lenders want more and more to keep coming back.", 0, None, [],
  "back to the US revolving door, lenders holding out their hands"),
 ('CH4', N, None, "And that reaches your kitchen table, because mortgage rates move with the ten-year Treasury.", 0, None, ['S22'],
  "kitchen at night (day look ok), a mortgage bill on the table next to a Treasury chart"),
 ('CH4', N, None, "In January 2021, a thirty-year mortgage averaged two point six five percent. By October 2023, seven point seven nine.", 0, None, ['S22'],
  "calendar tags JAN 2021 / OCT 2023, rate tags 2.65% -> 7.79%"),
 ('CH4', N, None, "On a four-hundred-thousand-dollar loan, that's about twelve hundred sixty-five dollars more. Every month.", 0, C(0, 1265, '$/month', 'orange'), ['S22', 'S31'],
  "counter on the mortgage bill"),
 ('CH4', 'HOME BUYER', 'saver', "Same house?", 0, None, [],
  "home buyer at an open house; tag THE HOME BUYER"),
 ('CH4', 'REALTOR', 'agent', "Same house. Different lenders.", 0, None, [],
  "realtor hands over the keys (sting); tag THE REALTOR"),
 ('CH4', N, None, "So is there a way out? America found one once before.", 0, None, ['S21'],
  "SEPIA FLASHBACK starts: 1946 street with a victory parade; date tag 1946"),
 ('CH4', N, None, "After World War Two, the debt was bigger than the whole economy.", 0, None, ['S21'],
  "sepia water tower over a 1940s town, gauge over 100% OF GDP"),
 ('CH4', N, None, "Within about fifteen years, that ratio was cut in half.", 0, None, ['S21'],
  "sepia: the tower gauge drains to half; calendar 1946 -> 1961"),
 ('CH4', N, None, "Growth helped. But so did a trick. For nine years, the Fed kept long-term rates pinned near two and a half percent.", 0, None, ['S21'],
  "sepia: a rate needle nailed at 2.5%; date tag 1942-1951"),
 ('CH4', N, None, "Even when prices jumped. Savers got paid back in dollars that bought less.", 1, None, ['S21'],
  "card; sepia grocery receipt gets longer (metaphor 4 first appearance)"),
 ('CH4', N, None, "That's the quiet way out. And in October 2026, the President said it out loud.", 0, None, ['S23'],
  "back to color: Oval-office-style office; date tag OCT 2026"),
 ('CH4', 'TRUMP', 'trump', "Certain levels of inflation will also pay off that debt very rapidly.", 0, None, ['S23'],
  "REAL QUOTE (verbatim, TIME, Oct 1, 2026): Trump character; lower third 'Donald Trump, TIME interview'"),
 ('CH4', N, None, "Lenders still get every dollar back. Those dollars just buy less.", 1, None, ['S21', 'S23'],
  "a dollar bill shrinks while a grocery receipt grows (metaphor 4)"),
 # ---------------- END ----------------
 ('END', N, None, "So go back to that revolving door at the Treasury.", 0, None, [],
  "CALLBACK: the revolving door from the hook, same angle"),
 ('END', N, None, "Ten trillion dollars a year has to come back through it.", 0, None, ['S5'],
  "IOU envelopes pile up by the door; the debt tower behind keeps filling"),
 ('END', N, None, "The Fed stepped back. The banks got scared. China walked out.", 0, None, ['S8', 'S9', 'S10'],
  "three silhouettes walk away one by one"),
 ('END', N, None, "And the lender who keeps showing up is the one who never signed up for it.", 0, None, ['S15'],
  "the saver with the piggy bank pushes through the door"),
 ('END', N, None, "Your savings. Your 401(k). Your grocery bill.", 0, None, [],
  "piggy bank, a 401(k) statement, the long grocery receipt (metaphor 4 callback)"),
 ('END', N, None, "America will pay back every dollar it owes. The question is what a dollar will still buy.", 1, None, [],
  "final card over the revolving door; hold"),
 ('END', N, None, "So who do you think should pay? Tell us in the comments.", 0, None, [],
  "door keeps turning, fade"),
]

SAY = {'n075': 'Got a money market fund? A four oh one K? A bank account?', 'n083': "Officially, it's liquidity support."}
CH = {'CH1': 'The Revolving Door', 'CH2': 'The First to Leave', 'CH3': 'Walking Out', 'TWIST': 'The Last Lender', 'CH4': 'Bidding on Itself'}
lines = []
for i, (beat, spk, voice, text, card, counter, src, hint) in enumerate(L, 1):
    d = {'id': f'n{i:03d}', 'beat': beat, 'chapter': CH.get(beat), 'speaker': spk}
    if voice: d['voice'] = voice
    d.update({'text': text, 'card': bool(card), 'counter': counter, 'dramatised': spk not in REAL and spk != N, 'sources': src, 'shot_hint': hint})
    if spk in REAL: d['real_quote'] = True
    if d['id'] in SAY: d['say'] = SAY[d['id']]   # spoken form for Kokoro (captions keep 'text')
    lines.append(d)
title_after = [l['id'] for l in lines if l['beat'] == 'HOOK'][-1]
doc = {'title': "Who's Still Lending America $40 Trillion?", 'working_title': "The Last Lender", 'style': 'flat-vector (test video)',
       'title_after': title_after, 'end_screen': 10.0, 'narrator_gain': 1.26,
       'metaphors': {'trillion': 'debt water tower that fills (props: debt_tower)', 'debt': 'debt water tower (props: debt_tower)',
                     'lender': 'revolving door at the Treasury (props: revolving_door)', 'door': 'revolving door at the Treasury (props: revolving_door)',
                     'Fed': 'tug-of-war rope Treasury vs Fed (props: tug_rope)', 'inflation': 'grocery receipt that keeps growing (props: receipt)',
                     'buy less': 'grocery receipt that keeps growing (props: receipt)'},
       'lines': lines}
OUT.joinpath('script.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')

wc = lambda s: len(re.findall(r"[A-Za-z0-9'\-]+", s))
words = sum(wc(l['text']) for l in lines)
nd = sum(l['dramatised'] for l in lines)
nar = [l for l in lines if l['speaker'] == N]
speech_min = words / 155
print('lines', len(lines), 'words', words, 'dialogue', nd, f'{nd/len(lines):.0%}', 'cards', sum(l['card'] for l in lines),
      'counters', sum(1 for l in lines if l['counter']), f'speech {speech_min:.2f} min')

def ctr(c): return f" [COUNTER {c['from']:,}->{c['to']:,} {c['unit']} {c['colour']}]"
md = [f"# {doc['title']}  [LOCKED by the owner, 1 Dec 2026]", "",
      "**Style:** first full test video in the flat-vector + soft shading look (branch `style/flat-vector`).",
      "**Angle:** Outline B \"Who Is Still Lending America Money?\" (owner pick, 1 Dec). A detective story: each chapter, one big lender leaves; the twist names the lender who stayed.",
      "**Viewer promise:** you'll understand how America keeps borrowing, which lenders backed away, who quietly replaced them, and how that reaches your savings, mortgage and groceries.",
      "**Opening image:** the Treasury at night, a debt water tower filling past $40T, a revolving door where lenders walk in. **Ending:** the same door - the saver with a piggy bank is the one walking in.",
      "**Motif:** the revolving door / 'somebody always shows up' (n003, n005, n027 plant, n072-n073 payoff, n114 callback). **Plants -> payoffs:** 'somebody always shows up' (Ch1 -> TWIST); the Fed leaves (Ch2) -> sneaks back (TWIST); 1946 savers paid in cheaper dollars (Ch4) -> grocery receipt (END); ten trillion a year (HOOK -> END).",
      f"**Length:** {words} words = {speech_min:.1f} min of speech; about 10:00-10:30 with the title card, 5 chapter cards and reveal holds. Dialogue {nd} of {len(lines)} lines ({nd/len(lines):.0%}, dramatised) + 2 verbatim Trump quotes.",
      "**Title alternatives:** Who's Actually Paying for America's $40 Trillion Debt? · Nobody Wants to Lend America Money Anymore. So Who Is? · The $40 Trillion Debt Has a New Lender: You",
      "**Title card:** \"WHO'S STILL LENDING?\" End screen: YES, 10 s (owner, 1 Dec 2026).", ""]
cur = None
for l in lines:
    if l['beat'] != cur:
        if cur == 'HOOK': md += ["", "**[TITLE CARD: \"WHO'S STILL LENDING?\"]**"]
        cur = l['beat']
        head = {'HOOK': 'HOOK', 'TWIST': 'MIDPOINT TWIST - The Last Lender', 'END': 'CALLBACK ENDING'}.get(cur, f"{cur} - {l['chapter']}")
        md += ["", f"## {head}", ""]
    s = f"- `{l['id']}` **{l['speaker']}:** {l['text']}"
    if l['card']: s += " [CARD]"
    if l['counter']: s += ctr(l['counter'])
    if l['dramatised']: s += " (dramatised)"
    if l.get('real_quote'): s += " (real quote, verbatim)"
    md.append(s)
OUT.joinpath('script.md').write_text('\n'.join(md) + '\n', encoding='utf-8')

vs = ["# Voice script - Who's Still Lending America $40 Trillion?", "",
      "Narrator = ElevenLabs (the owner records). Calm, curious detective tone; a little dry humor; slow down on the twist.",
      "Short pause after each sentence. Numbers are written the way they're spoken. Characters + the two Trump quotes = Kokoro (engine).",
      "PAUSE marks: leave about one second of silence - the reveal needs room.", "",
      "## NARRATOR (record in this order, one paragraph per line id)", ""]
ID = lambda frag: next(l['id'] for l in lines if l['text'].startswith(frag))
pause_before = {ID('Turns out')}
pause_after = {ID("Who's still"), ID('Then, one by one'), ID('The bonds never'), ID('So who did'), ID('Turns out'), ID('America will pay')}
for l in nar:
    vs.append(f"{l['id']}  {'[PAUSE] ' if l['id'] in pause_before else ''}{l['text']}{' [PAUSE]' if l['id'] in pause_after else ''}")
vs += ["", "## CHARACTERS (Kokoro, generated by the engine - nothing to record)", ""]
for l in lines:
    if l['speaker'] != N: vs.append(f"{l['id']}  {l['speaker']} ({l['voice']}): {l['text']}")
OUT.joinpath('voice_script.md').write_text('\n'.join(vs) + '\n', encoding='utf-8')
OUT.joinpath('narrator_clean.txt').write_text('\n\n'.join(l['text'] for l in nar) + '\n', encoding='utf-8')
