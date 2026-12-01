"""Builds script.json / script.md / voice_script.md / narrator_clean.txt for videos/ocean-floor."""
import json, re, sys, pathlib
OUT = pathlib.Path(sys.argv[1])
N = 'NARRATOR'
C = lambda f, t, u, col: {'from': f, 'to': t, 'unit': u, 'colour': col}
# (beat, speaker, voice, text, card, counter, sources, hint)
L = [
 # ---------------- HOOK ----------------
 ('HOOK', N, None, "Imagine you're holding a black rock. About the size of a potato.", 0, None, ['S3'],
  "OPENING IMAGE: close-up, a hand turns a lumpy black nodule in torchlight (metaphor 1: the rock)"),
 ('HOOK', N, None, "It looks like nothing. But crack it open, and there's a battery inside.", 0, None, ['S2'],
  "rock splits open, a glowing battery cell inside (metaphor 1)"),
 ('HOOK', N, None, "Nickel. Cobalt. Manganese. Copper. The metals in your phone and your car.", 0, None, ['S2', 'S8'],
  "four metal chips pop out one by one with labels; phone + EV icons"),
 ('HOOK', N, None, "More than twenty-one billion tons of these rocks lie three miles down, on the floor of the Pacific.", 0, C(0, 21100000000, 'tons', 'gold'), ['S1'],
  "seabed carpet of nodules, camera pulls back as a depth gauge drops past 15,000 ft (metaphor 2); counter tons gold on a sonar screen"),
 ('HOOK', N, None, "In November, a Chinese robot went down there. Seventeen thousand five hundred feet.", 0, C(0, 17500, 'ft', 'orange'), ['S4', 'S5'],
  "Kunpeng robot sinks past the gauge; counter ft orange on the gauge; date tag NOV 2026"),
 ('HOOK', 'ANALYST', 'analyst', "Who gave them permission?", 0, None, [],
  "analyst at a screen showing the robot; tag THE ANALYST"),
 ('HOOK', 'DIPLOMAT', 'banker', "Technically? A UN-backed office in Jamaica.", 0, None, ['S23', 'S7'],
  "diplomat shrugs; small ISA sign 'Kingston, Jamaica'; tag THE DIPLOMAT"),
 ('HOOK', 'ANALYST', 'analyst', "So... that's a yes?", 0, None, [],
  "analyst squints at the camera (sting)"),
 ('HOOK', N, None, "America has its own plan to get there. It skips the UN entirely.", 0, None, ['S9'],
  "US flag on a ship deck, a UN stamp slides off the table"),
 ('HOOK', N, None, "And scientists say these rocks might be doing something no rock should do.", 0, None, ['S15'],
  "nodule on the seabed, one bubble rises (metaphor 4 teaser)"),
 ('HOOK', N, None, "So who gets to pick it up?", 1, None, [],
  "typed card over the rock in the hand; then TITLE CARD"),
 # ---------------- CH1 ----------------
 ('CH1', N, None, "The Clarion-Clipperton Zone. Pacific seafloor between Hawaii and Mexico.", 0, None, ['S2'],
  "map: Pacific, the zone shades in between Hawaii and Mexico; place tag"),
 ('CH1', N, None, "More than half the size of the lower forty-eight.", 0, None, ['S2'],
  "zone outline slides over a US map and covers more than half of it"),
 ('CH1', N, None, "Pitch black. Near freezing. Crushing pressure.", 0, None, ['S2'],
  "split: a beach day vs the black seabed; a pressure gauge needle swings"),
 ('CH1', N, None, "And the floor is covered in these rocks. Just lying there.", 0, None, ['S1', 'S2'],
  "slow push across the nodule field, a ghost hand tips a sack"),
 ('CH1', 'GEOLOGIST', 'analyst', "It's four mines in one rock.", 0, None, ['S2'],
  "geologist on a research ship holding a nodule, tag POLYMETALLIC NODULE on it; tag THE GEOLOGIST"),
 ('CH1', 'CLERK', 'grad', "And you just pick it up?", 0, None, [],
  "clerk with a clipboard, hopeful; tag THE CLERK"),
 ('CH1', 'GEOLOGIST', 'analyst', "Yeah. From three miles down.", 0, None, [],
  "geologist points over the rail at the dark water (sting)"),
 ('CH1', N, None, "Here's the strange part. They grow just millimeters every million years.", 1, None, ['S3'],
  "card; a ruler with a tiny tick and a calendar flipping millions of years (PLANT: growth rate)"),
 ('CH1', N, None, "The one in your hand is older than humans. By millions of years.", 0, None, ['S3'],
  "timeline bar: humans a sliver at the end, the rock's age a long bar"),
 ('CH1', N, None, "For decades, nobody bothered. Too deep. Too expensive.", 0, None, ['S7'],
  "old 1970s-style survey photo (sepia flashback) of a ship, then a price tag too big"),
 ('CH1', N, None, "Then came electric cars. And a fight over who controls the metals inside them.", 0, None, ['S8'],
  "EV rolls in, battery pack glows, chess pieces appear around it (metaphor 3 teaser)"),
 ('CH1', N, None, "One country saw it coming years ago.", 0, None, [],
  "cliffhanger: a red flag with yellow stars unfurls on a ship mast"),
 # ---------------- CH2 ----------------
 ('CH2', N, None, "That country is China. In November 2026, it ran what reports called its first big mining test in international waters.", 0, None, ['S4'],
  "re-hook: Chinese research ship at night in the Pacific; date tag NOV 2026"),
 ('CH2', N, None, "A winch lowers a collector called Kunpeng, named after a giant fish from Chinese legend.", 0, None, ['S4'],
  "winch drum pays out cable (depth gauge 17,500 ft callback), Kunpeng collector lands on the seabed; China hasn't said how much it collected; small sepia ink drawing of the fish-bird; tag KUNPENG / China Minmetals"),
 ('CH2', 'ENGINEER', 'worker', "Target found.", 0, None, ['S5'],
  "engineer at a sonar console on the ship; tag THE ENGINEER"),
 ('CH2', 'SECOND ENGINEER', 'grad', "Three miles down? In the dark?", 0, None, [],
  "second engineer leans in; tag THE SECOND ENGINEER"),
 ('CH2', 'ENGINEER', 'worker', "Within three feet.", 0, None, ['S5'],
  "screen zooms to a dot inside a small ring (sting)"),
 ('CH2', N, None, "And it almost didn't happen. In 2025, rough seas damaged the machine.", 0, None, ['S6'],
  "flashback: waves slam the ship, the collector swings and dents; date tag OCT 2025"),
 ('CH2', N, None, "China told the UN-backed seabed authority it'd be back next year. It was.", 0, None, ['S6'],
  "a polite letter slides across a desk, stamp POSTPONED, then a calendar flips to 2026"),
 ('CH2', N, None, "China holds five exploration contracts down there. More than any other country.", 0, C(0, 5, 'contracts', 'gold'), ['S7'],
  "seabed chessboard (metaphor 3): five red pieces placed on squares; counter on a contract board"),
 ('CH2', N, None, "It's also the biggest funder of the authority that hands them out.", 0, None, ['S7'],
  "ISA building, a stack of coins with a red ribbon on the biggest pile"),
 ('CH2', 'REPORTER', 'reporter', "So they're funding the referee?", 0, None, [],
  "reporter with a notepad; tag THE REPORTER"),
 ('CH2', 'ANALYST', 'analyst', "More than anyone else is.", 0, None, ['S7'],
  "analyst, dry face (sting)"),
 ('CH2', N, None, "And China already refines about three-quarters of the world's cobalt.", 0, C(0, 75, '%', 'orange'), ['S8'],
  "refinery at night, a pie chart on a factory screen fills to 75%"),
 ('CH2', N, None, "Control the seabed and the refineries, and you get a say in what your next phone costs.", 0, None, ['S8'],
  "price tag on a phone and an EV wobbles up"),
 ('CH2', N, None, "But the loudest push to start mining came from an island of twelve thousand people.", 0, None, ['S13', 'S14'],
  "cliffhanger: camera flies over open ocean to a tiny island"),
 # ---------------- CH3 ----------------
 ('CH3', N, None, "The deep seabed belongs to no country.", 0, None, ['S13'],
  "re-hook: the seabed chessboard with no flag on it"),
 ('CH3', N, None, "A UN treaty calls it the common heritage of mankind.", 1, None, ['S13'],
  "card typed on a treaty document on a UN desk (PLANT for the ending)"),
 ('CH3', N, None, "To mine it, a company needs a sponsor country that signed that treaty.", 0, None, ['S13'],
  "diagram: company -> sponsor country -> UN seabed authority"),
 ('CH3', N, None, "Nauru signed it.", 0, None, ['S13', 'S14'],
  "Nauru from the air (real colours, night look); place tag; counter-free"),
 ('CH3', N, None, "It sponsors a company called The Metals Company, or TMC.", 0, None, ['S14'],
  "TMC office sign with a rough 2D logo; tag 'The Metals Company (TMC)'"),
 ('CH3', N, None, "June 2021. Nauru pulls an emergency lever, called the two-year rule.", 0, None, ['S14'],
  "a big lever pulled in the ISA hall, a 2-year timer starts; date tag JUNE 2021"),
 ('CH3', 'DELEGATE', 'investor', "Finish the mining rules in two years. Or we apply anyway.", 0, None, ['S14'],
  "delegate at a UN-style podium; tag THE DELEGATE (paraphrase of Nauru's letter)"),
 ('CH3', 'CLERK', 'grad', "Two years? We've been at this for years.", 0, None, ['S14'],
  "clerk buried in a tower of draft rule books (sting)"),
 ('CH3', N, None, "Two years passed. The rules weren't done. They still aren't.", 0, None, ['S14', 'S7'],
  "timer hits zero; rule book still has blank pages; date tag JULY 2023"),
 ('CH3', N, None, "The US Senate never approved that treaty. So America found another door.", 0, None, ['S9'],
  "a second door opens in the hall wall with a US flag behind it"),
 ('CH3', N, None, "April 2025. President Trump signs an order to fast-track US mining permits. Even in international waters.", 0, None, ['S9'],
  "White House (LOCKED set) at night; pen signs the order; date tag APRIL 2025; lower third 'Donald Trump', 'President of the United States'"),
 ('CH3', N, None, "China said it broke international law.", 0, None, ['S10'],
  "red stamp VIOLATION lands on the order (stamp gold per brand rule)"),
 ('CH3', 'ANALYST', 'analyst', "So everyone says they're following the rules?", 0, None, [],
  "analyst looking at two thick books"),
 ('CH3', 'DIPLOMAT', 'banker', "Yep. Different rule books.", 0, None, [],
  "diplomat holds up a UN book and a US book (sting)"),
 ('CH3', N, None, "By January 2026, TMC had applied to the US for a commercial mining permit.", 0, None, ['S11'],
  "application folder slams on a NOAA desk; date tag JAN 2026"),
 ('CH3', N, None, "The government's expected to sign off by mid-December. The final permit could come next year.", 0, None, ['S11', 'S12'],
  "calendar with mid-December circled; second page 2027"),
 ('CH3', N, None, "But those rocks might be doing a job nobody knew about.", 0, None, ['S15'],
  "cliffhanger: the rock in the hand, a single bubble forms"),
 # ---------------- TWIST ----------------
 ('TWIST', N, None, "In 2024, a team of scientists said they'd found something weird down there.", 0, None, ['S15'],
  "lander on the seabed, sensor graph line starts rising; date tag 2024"),
 ('TWIST', N, None, "Oxygen. Rising in the dark. No sunlight. No plants.", 1, None, ['S15'],
  "REVEAL HOLD: music drops; oxygen bubble rises from a rock (metaphor 4); card"),
 ('TWIST', N, None, "The team, led by Andrew Sweetman, said the rocks might be making it.", 0, None, ['S15'],
  "lower third 'Andrew Sweetman', 'Marine scientist'; scientist at a lab bench"),
 ('TWIST', N, None, "Like tiny batteries, splitting seawater. They called it dark oxygen.", 0, None, ['S15'],
  "callback: the battery inside the rock sparks, water splits into bubbles; label DARK OXYGEN"),
 ('TWIST', N, None, "Here's the catch. Part of that research was paid for by The Metals Company.", 1, None, ['S15', 'S16'],
  "card; TMC logo on a funding letter (pause before and after)"),
 ('TWIST', 'SCIENTIST', 'reporter2', "Good news. We found oxygen.", 0, None, [],
  "scientist hands over a report; tag THE SCIENTIST"),
 ('TWIST', 'EXECUTIVE', 'ceo', "We'd like a second opinion.", 0, None, ['S16'],
  "executive pushes the report back across the desk (sting); tag THE EXECUTIVE"),
 ('TWIST', N, None, "TMC disputed it. So did other scientists. Some even asked for the paper to be pulled.", 0, None, ['S16', 'S17'],
  "three reports stamped DISPUTED; tag CALLS TO RETRACT on one"),
 ('TWIST', N, None, "Sweetman's team went back this year. No results yet.", 0, None, ['S19'],
  "lander drops toward the seabed; hourglass"),
 ('TWIST', N, None, "So nobody knows if the rocks breathe. And the permits might come first.", 0, None, [],
  "cliffhanger: bubble pauses mid-rise, a permit stamp hangs above the rock"),
 # ---------------- CH4 ----------------
 ('CH4', N, None, "So what happens when a mining machine rolls across this floor?", 0, None, ['S21'],
  "re-hook: collector tracks roll onto the nodule field"),
 ('CH4', N, None, "It vacuums up the rocks. And whatever lives on them.", 0, None, ['S21'],
  "intake sucks up nodules and a tiny sponge clinging to one"),
 ('CH4', N, None, "It kicks up clouds of mud. And it's loud.", 0, None, ['S21'],
  "brown plume billows behind the machine; sound-wave rings"),
 ('CH4', N, None, "About ninety percent of the species down there have never been named.", 0, C(0, 90, '%', 'orange'), ['S20'],
  "specimen cards with blank name lines; counter on a lab monitor"),
 ('CH4', 'SCIENTIST', 'reporter2', "What's this one called?", 0, None, [],
  "scientist holds a jar with a strange see-through creature"),
 ('CH4', 'SECOND SCIENTIST', 'grad', "Nothing yet. Maybe never.", 0, None, [],
  "second scientist looks at the plume on a screen (dark sting)"),
 ('CH4', N, None, "Remember how fast these rocks grow?", 0, None, ['S3'],
  "PAYOFF: the ruler and million-year calendar return"),
 ('CH4', N, None, "What took millions of years can be gone in seconds.", 1, None, ['S3'],
  "card; a nodule vanishes into the intake in one frame"),
 ('CH4', N, None, "TMC says mining on land is worse. It points to rainforest cleared for nickel mines.", 0, None, ['S22'],
  "split: cleared rainforest mine pit (day look) vs seabed; tag 'TMC's view'"),
 ('CH4', N, None, "Critics say ocean mining won't replace those mines. It'll add to them.", 0, None, ['S21', 'S22'],
  "the land pit stays, the seabed machine is added beside it: + sign"),
 ('CH4', N, None, "These metals end up in phones, electric cars and wind turbines.", 0, None, ['S8'],
  "items line up on a store shelf at night (day look ok if ordinary life)"),
 ('CH4', 'BUYER', 'saver', "So my next car...", 0, None, [],
  "buyer at a car dealership looking at an EV; tag THE BUYER"),
 ('CH4', 'DEALER', 'banker', "Might start three miles under the Pacific.", 0, None, ['S1', 'S8'],
  "dealer taps the battery; it shows a nodule icon (sting)"),
 ('CH4', N, None, "That's why this is a race. The prize isn't the rocks. It's who sets the price.", 0, None, ['S7', 'S8'],
  "seabed chessboard: red and blue pieces face off"),
 ('CH4', N, None, "In Jamaica, the rule book still isn't finished.", 0, None, ['S7', 'S23'],
  "ISA hall, half-written rule book, Kingston place tag"),
 ('CH4', N, None, "In Washington, a permit decision is getting close.", 0, None, ['S12'],
  "NOAA desk, a stamp hovers over the TMC application"),
 ('CH4', N, None, "And in the Pacific, a Chinese robot already knows the way down.", 0, None, ['S4'],
  "Kunpeng's lights in the dark, depth gauge reads 17,500 ft (callback)"),
 # ---------------- END ----------------
 ('END', N, None, "So picture that black rock in your hand again.", 0, None, [],
  "CALLBACK: the same hand and rock from n001"),
 ('END', N, None, "Millions of years to grow. A battery inside. Maybe even a little oxygen.", 0, None, ['S3', 'S15'],
  "rock: growth rings, battery glow, one bubble"),
 ('END', N, None, "The treaty says it belongs to all of us.", 0, None, ['S13'],
  "callback: the treaty card line, the rock passes from hand to hand"),
 ('END', N, None, "China wants it. America wants it. And a tiny island opened the door.", 0, None, [],
  "chessboard: red piece, blue piece, a small Nauru piece holding a door"),
 ('END', N, None, "So who should get to pick it up?", 1, None, [],
  "final card over the rock; hold"),
 ('END', N, None, "Let us know in the comments.", 0, None, [],
  "rock rests on the seabed, fade"),
]

CH = {'CH1': 'Three Miles Down', 'CH2': 'China Got There First', 'CH3': 'The Island Loophole', 'CH4': 'Who Pays'}
lines = []
for i, (beat, spk, voice, text, card, counter, src, hint) in enumerate(L, 1):
    d = {'id': f'n{i:03d}', 'beat': beat, 'chapter': CH.get(beat), 'speaker': spk}
    if voice: d['voice'] = voice
    d.update({'text': text, 'card': bool(card), 'counter': counter, 'dramatised': spk != N, 'sources': src, 'shot_hint': hint})
    lines.append(d)
title_after = [l['id'] for l in lines if l['beat'] == 'HOOK'][-1]
doc = {'title': "Why China and the US Are Racing to Mine the Ocean Floor", 'working_title': "The Race for the Ocean Floor",
       'title_after': title_after, 'end_screen': 20.0, 'narrator_gain': 1.26,
       'metaphors': {'rock': 'the rock with a battery inside (props_ocean.hand_rock / nodule / battery)', 'miles down': 'depth gauge (props_ocean.depth_gauge)',
                     'feet': 'depth gauge (props_ocean.depth_gauge)', 'race': 'seabed chessboard, China vs US + Nauru piece (props_ocean.chessboard)',
                     'contracts': 'seabed chessboard (props_ocean.chessboard)', 'oxygen': 'oxygen bubble rising from a rock (props_ocean.bubbles)'},
       'lines': lines}
OUT.joinpath('script.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')

wc = lambda s: len(re.findall(r"[A-Za-z0-9'\-]+", s))
words = sum(wc(l['text']) for l in lines)
nd = sum(l['dramatised'] for l in lines)
nar = [l for l in lines if not l['dramatised']]
speech_min = words / 155
print('lines', len(lines), 'words', words, 'dialogue', nd, f'{nd/len(lines):.0%}', 'cards', sum(l['card'] for l in lines),
      'counters', sum(1 for l in lines if l['counter']), f'speech {speech_min:.2f} min')

def ctr(c):
    return f" [COUNTER {c['from']:,}->{c['to']:,} {c['unit']} {c['colour']}]"
md = [f"# {doc['title']}  [LOCKED by the owner, 30 Nov 2026; fact fixes 1 Dec 2026]", "",
      "**Angle:** Outline A \"The Rock in Your Phone\" (owner-approved 30 Nov). Told as one continuous story: the hook speaks to the viewer, then the narrator tells the real story.",
      "**Viewer promise:** you'll understand what's on the Pacific floor, why China and the US are racing for it, and why nobody can say yet what it costs the ocean.",
      "**Opening image:** a hand holding a potato-sized black rock. **Ending:** the same rock, now carrying all four metaphors, and the question \"who should get to pick it up?\"",
      f"**Motif:** the rock in your hand ({', '.join(l['id'] for l in lines if 'rock in' in l['shot_hint'] or 'in your hand' in l['text'])}). **Plants -> payoffs:** growth rate (Ch1 -> Ch4), \"common heritage of mankind\" (Ch3 -> END), TMC as sponsor of Nauru (Ch3 -> TWIST funding), the 17,500 ft depth (HOOK -> Ch2 -> Ch4), battery inside the rock (HOOK -> TWIST \"like tiny batteries\").",
      f"**Length:** {words} words = {speech_min:.1f} min of speech; about 6:45-7:00 with the title card, 4 chapter cards and reveal holds (Bitcoin video: 708 words -> 5:57). Optional cuts to reach 6:00 are listed under the script. Dialogue {nd} of {len(lines)} lines ({nd/len(lines):.0%}, all dramatised).",
      "**Title alternatives:** China Just Sent a Robot 3 Miles Under the Pacific · The Rock at the Bottom of the Ocean Everyone Wants · Deep Sea Mining: The Race Nobody's Talking About",
      "**Title card:** \"THE RACE FOR THE OCEAN FLOOR\" (gold on OCEAN FLOOR). End screen: YES (owner, 30 Nov 2026), about 20 s after the last line.", ""]
cur = None
for l in lines:
    if l['beat'] != cur:
        if cur == 'HOOK':
            md += ["", "**[TITLE CARD: \"THE RACE FOR THE OCEAN FLOOR\"]**"]
        cur = l['beat']
        head = {'HOOK': 'HOOK', 'TWIST': 'MIDPOINT TWIST - The Rocks Might Breathe', 'END': 'CALLBACK ENDING'}.get(cur, f"{cur} - {l['chapter']}")
        md += ["", f"## {head}", ""]
    s = f"- `{l['id']}` **{l['speaker']}:** {l['text']}"
    if l['card']: s += " [CARD]"
    if l['counter']: s += ctr(l['counter'])
    if l['dramatised']: s += " (dramatised)"
    md.append(s)
md += ["", "## Optional cuts to reach about 6:00 (about 110 words; owner's choice)", "",
 "1. Ch2: the 'funding the referee' bit (narrator line + 2 dialogue lines).",
 "2. Ch2: the rough-seas delay (2 lines).",
 "3. Ch3: the 'different rule books' dialogue (2 lines).",
 "4. Ch4: the land-mining vs ocean-mining pair (2 lines) - NOT recommended, it's the fairness balance.",
 "5. Ch4: the Jamaica / Washington / Pacific triad (keep only the Pacific line)."]
OUT.joinpath('script.md').write_text('\n'.join(md) + '\n', encoding='utf-8')

vs = ["# Voice script - The Race for the Ocean Floor", "",
      "Narrator = ElevenLabs (the owner records). Calm, curious, a little wonder in the hook; true-crime calm in Ch3-Ch4.",
      "Short pause after each sentence. Numbers are written the way they're spoken. Characters = Kokoro (engine).",
      "PAUSE marks: leave about one second of silence before/after - the reveal needs room.", "",
      "## NARRATOR (record in this order, one paragraph per line id)", ""]
ID = lambda frag: next(l['id'] for l in lines if l['text'].startswith(frag))
pause_before = {ID('Oxygen.'), ID("Here's the catch")}
pause_after = {ID('So who gets'), ID("Here's the strange"), ID('Oxygen.'), ID("Here's the catch"), ID('What took millions'), ID('So who should')}
for l in nar:
    t = l['text']
    pre = '[PAUSE] ' if l['id'] in pause_before else ''
    post = ' [PAUSE]' if l['id'] in pause_after else ''
    vs.append(f"{l['id']}  {pre}{t}{post}")
vs += ["", "## CHARACTERS (Kokoro, generated by the engine - nothing to record)", ""]
for l in lines:
    if l['dramatised']:
        vs.append(f"{l['id']}  {l['speaker']} ({l['voice']}): {l['text']}")
OUT.joinpath('voice_script.md').write_text('\n'.join(vs) + '\n', encoding='utf-8')
OUT.joinpath('narrator_clean.txt').write_text('\n\n'.join(l['text'] for l in nar) + '\n', encoding='utf-8')
