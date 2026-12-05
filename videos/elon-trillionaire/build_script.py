"""Builds script.json / script.md / voice_script.md for "How Elon Musk Became the First Trillionaire" (4 Dec 2026)."""
import json, re
N, B, SH, ST = 'NARRATOR', 'BANKER', 'SHAREHOLDER', 'TELLER'
L = []  # (beat, chapter, speaker, text, opts)
def a(beat, ch, sp, text, **o): L.append((beat, ch, sp, text, o))
H, C1, C2, C3, TW, C4, E = 'HOOK', 'CH1', 'CH2', 'CH3', 'TWIST', 'CH4', 'END'
c1, c2, c3, tw, c4 = 'The Kid From Pretoria', 'One-Way Ticket', 'All In', 'Christmas 2008', 'Paid in Stock'
# ---------------- HOOK
a(H, None, N, "June 12, 2026. A rocket company rings the opening bell at the Nasdaq in New York.", src=['S1'], hint="OPENING: Nasdaq tower at dawn, the SPCX ticker lights up; date on a desk calendar")
a(H, None, N, "By the closing bell, one man is worth more than a trillion dollars.", src=['S1', 'S2'], counter=(0, 1_100_000_000_000, 'gold'), hint="the HERO SCOREBOARD (richest-people split-flap board in a bank lobby) flips: MUSK climbs past $1,000,000,000,000")
a(H, None, N, "Nobody in history has ever been worth that much.", card=True, src=['S2'], hint="board holds; every other name tiny below")
a(H, None, ST, "Is that a typo?", dram=True, hint="teller at her window looks up at the lobby board, pen frozen mid-stamp")
a(H, None, B, "Count the zeros.", dram=True, hint="banker walking past with a coffee, taps the glass of the board")
a(H, None, N, "Forty-five years earlier, he was the skinny kid other kids loved to pick on.", src=['S5'], hint="through-object: the board's flap flips to a 1980s school photo, camera pushes into it")
a(H, None, N, "This is how he got from there to here.", hint="title card: THE FIRST TRILLIONAIRE (on the scoreboard itself)")
# ---------------- CH1
a(C1, c1, N, "Pretoria, South Africa. Elon Musk is born in 1971.", src=['S5'], hint="Pretoria street, jacaranda trees, a 1970s house; date tag 1971 on a wall calendar")
a(C1, c1, N, "He reads all the time. Science fiction. Comic books. Even the encyclopedia.", src=['S5'], hint="kid's bedroom, a stack of books and an encyclopedia volume, flashlight under the covers")
a(C1, c1, N, "When he's about nine, his parents split up.", src=['S5'], hint="the house: one suitcase at the door, a car pulling away")
a(C1, c1, N, "He chooses to live with his father, Errol.", src=['S5'], hint="boy walks to the other house with a small bag")
a(C1, c1, N, "Years later, he'd call his father \"a terrible human being.\" His father tells it differently.", card=True, src=['S6', 'S7'], hint="quote card types on (Rolling Stone, 2017); small tag ERROL MUSK DISPUTES IT")
a(C1, c1, N, "School isn't any better.", src=['S5'], hint="school corridor, big boys by the stairs")
a(C1, c1, N, "One day, a group of boys throws him down a concrete staircase and beats him until he blacks out.", src=['S5', 'S8'], hint="from the top of the stairs, a dropped school bag tumbles down (no violence shown, only the bag and the boys' shadows)")
a(C1, c1, N, "He ends up in the hospital.", src=['S5'], hint="hospital bed, a bandage, the school bag on the chair")
a(C1, c1, N, "According to his biographer, his father took the other boy's side and called Elon worthless. Errol denies it.", src=['S8', 'S9'], hint="tags BIOGRAPHER SAYS / ERROL DENIES IT on a closed bedroom door")
a(C1, c1, N, "So he hides in code.", src=['S5'], hint="push into a glowing early home computer screen")
a(C1, c1, N, "At twelve, he writes a space game called Blastar. A magazine buys it for about five hundred dollars.", src=['S10'], counter=(0, 500, 'gold'), hint="the computer screen shows the game; a magazine check for $500 slides out of an envelope")
a(C1, c1, N, "His first paycheck came from blowing up spaceships.", hint="the tiny ship on screen explodes; dry joke beat")
a(C1, c1, N, "And he already knows he isn't staying.", hint="a world map on the bedroom wall, a pin pushed into North America")
# ---------------- CH2
a(C2, c2, N, "June 1989. He's seventeen, and he gets on a plane to Canada, mostly on his own.", src=['S10', 'S11'], hint="through-object: through the map into an airplane window; date tag JUNE 1989")
a(C2, c2, N, "He works on a farm. He works at a lumber mill.", src=['S11'], hint="Canadian farm at dawn, then a lumber mill, sawdust in the light")
a(C2, c2, N, "Then college. First in Canada, then the University of Pennsylvania.", src=['S10'], hint="college dorm, a desk lamp, physics and business books")
a(C2, c2, N, "1995. He starts a Ph.D. at Stanford. He quits after two days.", src=['S10'], hint="Stanford-style campus gate; a student ID card dropped in a trash can; date tag 1995")
a(C2, c2, N, "He and his brother Kimbal start a company called Zip2. Online maps and business listings for newspapers.", src=['S10', 'S12'], hint="a tiny rented office, two desks, an old monitor showing a city map")
a(C2, c2, N, "They can't afford an apartment.", src=['S11'], hint="same office at night, lights off except one lamp")
a(C2, c2, N, "So he sleeps on a couch in the office and showers at the Y.", src=['S11'], hint="a couch with a pillow under the desk lamp, a YMCA towel on the chair")
a(C2, c2, N, "1999. Compaq buys Zip2 for about three hundred seven million dollars.", src=['S12', 'S13'], hint="the office door gets a new COMPAQ sign; date tag 1999")
a(C2, c2, N, "His share is about twenty-two million. He's twenty-eight.", src=['S12', 'S13'], counter=(0, 22_000_000, 'gold'), hint="a check for $22,000,000 slides across the BANK counter (introduces the bank = recurring place)")
a(C2, c2, B, "Want to put that somewhere safe?", dram=True, hint="banker behind the desk, holding the check up to the light")
a(C2, c2, ST, "He wants to start a bank.", dram=True, hint="teller at the next window reads a business card: X.COM - ONLINE BANK")
a(C2, c2, N, "That online bank, X.com, turns into PayPal.", src=['S13'], hint="the business card flips: X.COM becomes a rough PayPal-style logo")
a(C2, c2, N, "In 2002, eBay buys PayPal for one and a half billion dollars. Musk walks away with more than a hundred sixty million.", src=['S13', 'S14'], counter=(0, 165_000_000, 'gold'), hint="a stack of cash pallets rolls into the bank vault")
a(C2, c2, N, "That same year, his first son dies. He was ten weeks old.", src=['S15'], hint="quiet hold: a small empty crib in a dark room, a night light; music drops (no words on screen)")
# ---------------- CH3
a(C3, c3, N, "Most people with a hundred sixty million dollars would stop working.", hint="the bank vault full of cash, door half open")
a(C3, c3, N, "Musk goes all in.", card=True, hint="the vault door swings wide: the cash is wheeled OUT")
a(C3, c3, N, "Rockets. Electric cars. Solar panels.", src=['S16'], hint="three doors in a corridor: SPACEX, TESLA, SOLARCITY; the cash carts split three ways")
a(C3, c3, B, "How much is he keeping?", dram=True, hint="banker at the vault door, clipboard")
a(C3, c3, ST, "Almost none.", dram=True, hint="teller wheels out the last cart")
a(C3, c3, N, "2006. SpaceX launches its first rocket. It blows up.", src=['S17'], hint="tiny island launch pad, rocket lifts, a puff and debris; date tag 2006")
a(C3, c3, N, "2007. Another failure.", src=['S17'], hint="same pad, second rocket wobbles and falls")
a(C3, c3, N, "August 2008. Number three fails too.", src=['S17'], hint="third rocket, red flash; scoreboard-style tally on the pad wall: 0 FOR 3")
a(C3, c3, N, "Meanwhile, Tesla is burning through cash, and the whole economy is falling apart.", src=['S18'], hint="Tesla workshop, half-built cars; a TV on the wall shows a falling stock chart (2008 crash)")
a(C3, c3, N, "That same year, his marriage ends.", src=['S18'], hint="a wedding photo turned face down on a desk")
# ---------------- TWIST
a(TW, tw, N, "By Christmas 2008, both companies are weeks from running out of money.", src=['S18'], hint="Tesla factory at night, Christmas lights on one desk; calendar flips to DEC 2008")
a(TW, tw, N, "He goes all in again, with almost the last money he has.", src=['S18'], hint="a personal checkbook, the last checks torn out")
a(TW, tw, B, "Another loan?", dram=True, hint="banker at his desk, a LOAN APPLICATION in front of him")
a(TW, tw, ST, "Not in this economy.", dram=True, hint="teller stamps it DENIED (gold stamp)")
a(TW, tw, N, "Then, on December 23rd, the phone rings.", src=['S19', 'S20'], hint="a desk phone ringing in a dark SpaceX office; calendar DEC 23")
a(TW, tw, 'NASA OFFICIAL', "You've got the contract.", dram=True, src=['S19', 'S20'], hint="NASA office, official on the phone, a space-station model on the shelf")
a(TW, tw, N, "NASA hires SpaceX to fly supplies to the International Space Station. One point six billion dollars.", src=['S19'], counter=(0, 1_600_000_000, 'gold'), hint="the contract slides out of a NASA folder: 12 FLIGHTS - $1.6 BILLION")
a(TW, tw, N, "The money that saved SpaceX came from American taxpayers.", card=True, src=['S19', 'S20'], hint="HOLD + music drop: a single tax form on a kitchen table, a gold line runs from it to the rocket pad")
a(TW, tw, N, "The next day, Christmas Eve, Tesla's investors close a rescue deal at the last possible moment.", src=['S18'], hint="Tesla office: a fax machine prints FUNDING CLOSED; Christmas Eve clock near midnight")
a(TW, tw, N, "He was days from losing it all. Instead, he got to keep going.", hint="the factory lights come on, row by row")
# ---------------- CH4
a(C4, c4, N, "Here's the strange part. At Tesla, he doesn't take a salary.", src=['S21'], hint="a payroll envelope with $0 on the desk")
a(C4, c4, N, "In 2018, the board offers him a deal with no salary at all. Only stock, if the company grows like crazy.", src=['S21', 'S22'], hint="contract with 12 boxes (tranches), a pen ticks the first one")
a(C4, c4, N, "It does. In January 2021, he passes Jeff Bezos. Richest person on Earth.", src=['S23'], hint="BACK TO THE HERO SCOREBOARD: BEZOS flips down, MUSK flips to #1; date tag JAN 2021")
a(C4, c4, SH, "My 401(k) owns Tesla.", dram=True, src=['S24'], hint="shareholder at the bank counter, phone showing her 401(k) app")
a(C4, c4, B, "So you helped.", dram=True, hint="banker hands her a pen, smiles")
a(C4, c4, N, "In 2022, he buys Twitter for forty-four billion dollars.", src=['S23', 'S27'], hint="a giant blue bird-shaped sign (generic, no logo copy) is hoisted onto an office tower")
a(C4, c4, SH, "He sold Tesla stock?", dram=True, src=['S27'], hint="shareholder at the bank counter, phone shows TSLA falling")
a(C4, c4, B, "Billions of it.", dram=True, src=['S27'], hint="banker stacks sold stock certificates into a box marked TWITTER")
a(C4, c4, N, "Tesla's stock drops. He loses the top spot.", src=['S23'], hint="scoreboard: MUSK slides to #2, ARNAULT flips to #1")
a(C4, c4, N, "Then a Delaware judge cancels his 2018 pay deal.", src=['S22'], hint="the 12-box contract gets a red CANCELED stamp (orange = loss)")
a(C4, c4, N, "In November 2025, Tesla shareholders approve a new one, worth up to a trillion dollars, if he hits some wild targets.", src=['S25'], hint="shareholder raises her voting card in a big meeting hall")
a(C4, c4, N, "And a month later, Delaware's Supreme Court gives him the old one back. By then, it's worth about a hundred thirty-nine billion.", src=['S22'], hint="the CANCELED stamp is crossed out, RESTORED stamp in gold")
a(C4, c4, N, "But the biggest jump comes from rockets.", hint="through-object: push through the meeting-hall window to a rocket on the pad")
a(C4, c4, N, "June 2026. SpaceX goes public. The biggest stock debut in history.", src=['S1'], hint="Nasdaq again (callback to the opening), the SPCX ticker")
a(C4, c4, N, "He owns about forty-two percent. On paper, that makes him the first trillionaire.", src=['S1', 'S2'], counter=(0, 1_100_000_000_000, 'gold'), hint="SCOREBOARD: MUSK crosses $1,000,000,000,000")
a(C4, c4, SH, "Can he spend it?", dram=True, hint="shareholder at the bank counter again, looking at the board")
a(C4, c4, B, "Only if he sells.", dram=True, hint="banker taps a stock certificate, not cash")
a(C4, c4, N, "Because almost none of it is cash. It's stock. And stock moves.", src=['S3'], hint="the board's digits shiver")
a(C4, c4, N, "November 5, 2026. Tesla and SpaceX shares tumble. He loses almost eighty billion dollars in one day.", src=['S3'], counter=(0, 79_700_000_000, 'orange'), hint="SCOREBOARD drops; orange counter on the board itself")
a(C4, c4, N, "That's about two hundred thirty dollars for every person in America. Gone by dinner.", src=['S3', 'S26'], hint="a dinner plate with $234 on it, then empty")
# ---------------- END
a(E, None, N, "Today, the board says about eight hundred eighty-seven billion dollars. Still number one, by more than half a trillion.", src=['S4'], hint="HERO SCOREBOARD, December 2026: MUSK $887B, BEZOS far below")
a(E, None, N, "The kid they threw down the stairs in Pretoria now has more money, on paper, than anyone who's ever lived.", card=True, hint="callback: the school bag at the bottom of the staircase, push in on it")
a(E, None, N, "He got there the same way every time. All in.", hint="the scoreboard lights go out one by one except his row")
a(E, None, N, "Whether he stays the first trillionaire is up to the stock market.", hint="last frame: the board's top row flickers between $887,000,000,000 and $1,000,000,000,000")
# ---------------- write files
lines = []
for i, (beat, ch, sp, text, o) in enumerate(L, 1):
    c = o.get('counter'); ln = dict(id=f"n{i:03d}", beat=beat, chapter=ch, speaker=sp, text=text, card=o.get('card', False),
        counter=dict(**{'from': c[0], 'to': c[1]}, unit='$', colour=c[2]) if c else None, dramatised=o.get('dram', False),
        sources=o.get('src', []), shot_hint=o.get('hint', ''))
    if sp != N: ln['voice'] = sp.lower().replace(' ', '_')
    lines.append(ln)
title_after = next(l['id'] for l in lines if 'title card' in l['shot_hint'])
cast = {"banker": "works at the bank where Musk's money comes and goes: takes the Zip2 check, watches the cash roll out, turns down the 2008 loan, explains paper wealth",
        "teller": "the banker's colleague at the next window; says out loud what the money is doing",
        "shareholder": "a regular saver with Tesla in her 401(k); watches the board, votes on his pay",
        "nasa_official": "makes the December 23, 2008 call"}
doc = dict(title="How Elon Musk Became the First Trillionaire", working_title="The First Trillionaire", title_after=title_after,
           end_screen=10.0, cast=cast, hero_object="the richest-people scoreboard (split-flap board in the bank lobby)",
           metaphors={"scoreboard": "the richest-people board (hero object, returns 8+ times)", "all_in": "cash carts wheeled out of the vault into three doors",
                      "stairs": "the school bag at the bottom of the stairs (opening of CH1, last image)", "paper": "stock certificate vs cash"},
           lines=lines)
json.dump(doc, open('script.json', 'w'), indent=1, ensure_ascii=False)
words = sum(len(re.findall(r"[A-Za-z0-9'$.,-]+", l['text'])) for l in lines)
print(len(lines), 'lines', words, 'words', round(words / 155, 2), 'min of speech at 155 wpm', 'dialogue lines', sum(l['speaker'] != N for l in lines), 'title after', title_after)
