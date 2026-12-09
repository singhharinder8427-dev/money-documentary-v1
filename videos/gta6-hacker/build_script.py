"""Full script for "The GTA 6 Hacker Cost Rockstar $5 Million. He Walked Free" (THE DIRTY DOLLAR FILES, case 002).
   python3 build_script.py   -> script.json (animation), script.md (owner), voice_script.md (ElevenLabs)
The hook n001-n007 is the owner-approved 30 s test (unchanged). One narrator = the money detective; nobody else speaks.
Real quotes only on paper props / typed cards. Paraphrases are marked in the shot hint, never shown in quote marks."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
OLD = json.loads((HERE / 'script.json').read_text(encoding='utf-8'))
HOOK = [l for l in OLD['lines'] if l['beat'] == 'HOOK']

C1, C2, C3, C4 = 'EXHIBIT 1: The Hotel Room', 'EXHIBIT 2: Ninety Clips', 'EXHIBIT 3: The Price Tag', 'EXHIBIT 4: Free to Go'
O, G = 'orange', 'gold'
def cnt(to, col, unit='$'): return dict(start=0, to=to, unit=unit, colour=col)
# (id, beat, chapter, text, card, counter, detective, sources, shot_hint)
L = [
 # ---------------------------------------------------------------- EXHIBIT 1: THE HOTEL ROOM
 ('n008', 'CH1', C1, "Rewind to 2021. Oxfordshire, England.", False, None, False, ['S11', 'S19'],
  "CHAPTER CARD (case-file tab EXHIBIT 1: THE HOTEL ROOM, 0.6 s in + 2.5 s hold + 0.4 s out, narration keeps running). Then a quiet English street at night, one lit bedroom window; date tag 2021."),
 ('n009', 'CH1', C1, "A sixteen-year-old named Arion Kurtaj.", False, None, False, ['S11'],
  "Push through the window: Kurtaj (cap + mask) at a desk, three monitors glow on his face. Name tag ARION KURTAJ / OXFORDSHIRE, 16."),
 ('n010', 'CH1', C1, "He's part of a hacking crew that calls itself Lapsus$.", False, None, False, ['S19'],
  "Monitor: chat window with the group name LAPSUS$ in plain type; little anonymous avatars pop in."),
 ('n011', 'CH1', C1, "The crew goes after giants. Samsung. Microsoft. Nvidia.", False, None, False, ['S19'],
  "Three rough company marks (Nvidia green eye, Samsung blue oval, Microsoft four squares, rule 3b) pinned to a wall one by one, red string."),
 ('n011b', 'CH1', C1, "Their tricks aren't fancy. Fake phone calls. Stolen phone numbers. Even paying insiders for their passwords.", False, None, False, ['S26'],
  "Three quick paper icons pop on the wall: a phone with a fake caller ID, a SIM card, an envelope of cash passed under a desk (no how-to detail)."),
 ('n012', 'CH1', C1, "His own target that summer? A phone company.", False, None, False, ['S11', 'S18'],
  "Whip to a phone-shop sign: BT / EE (real colours); a phone on the counter."),
 ('n013', 'CH1', C1, "He breaks into BT and its mobile network, EE.", False, None, False, ['S11', 'S18'],
  "Inside a server room: one rack light flips from gold to red; a cursor blinks."),
 ('n014', 'CH1', C1, "Weeks later, customers' phone numbers start getting hijacked.", False, None, False, ['S11'],
  "Split row of 3 phones (silhouette owners): their SIM icons fly out of the phones toward a dark phone."),
 ('n015', 'CH1', C1, "Whoever controls your number gets your texts. Including your bank codes.", False, None, False, ['S11'],
  "Close-up: a text arrives on the dark phone: YOUR BANK CODE: 4 8 1 9. A silhouette owner pats empty pockets."),
 ('n016', 'CH1', C1, "Then a ransom demand: $4 million.", False, cnt(4000000, O), False, ['S18'],
  "Typed ransom note (paper prop) slides onto a desk; orange counter ON the note runs to $4,000,000."),
 ('n017', 'CH1', C1, "Nobody pays.", True, None, False, ['S18'],
  "Typed card NOBODY PAYS. over the note; a round red UNPAID stamp (paper.round_stamp) hits the note."),
 ('n011c', 'CH1', C1, "In February 2022, the crew hits Nvidia. Logins for more than 71,000 employees end up online.", False, None, False, ['S28'],
  "Nvidia green eye mark (rule 3b) on a glass door; a long roll of employee badge cards spills out under it (blank faces)."),
 ('n011d', 'CH1', C1, "Their demand? Unlock Nvidia's graphics cards for crypto mining. One of the strangest ransom notes ever.", True, None, False, ['S28'],
  "Typed ransom note pinned to a graphics card on the desk: UNLOCK THE CARDS (paraphrase); typed card THE STRANGEST RANSOM NOTE."),
 ('n017b', 'CH1', C1, "By March 2022, rival hackers turn on him. They post his name and home address online.", False, None, False, ['S23'],
  "Date tag MARCH 2022. A forum screen fills with a blurred file; a red pin drops on a map of Oxford."),
 ('n017c', 'CH1', C1, "They claim he's sitting on 300 bitcoin. About $14 million.", False, None, False, ['S23'],
  "A small treasure chest of gold coins with a big paper tag CLAIMED - $14M? (no counter: unproven claim). Keep it on the board for later."),
 ('n017d', 'CH1', C1, "Nobody has ever proven that.", True, None, False, ['S23'],
  "Typed card NEVER PROVEN; a question-mark sticky note lands on the chest."),
 ('n017e', 'CH1', C1, "His dad tells the BBC he thought his son was just playing video games.", False, None, False, ['S23'],
  "Kitchen doorway, a silhouette dad (no face) holds a mug and looks toward a glowing bedroom door; game controller on the table."),
 ('n017f', 'CH1', C1, "That same month, police arrest seven people in the Lapsus$ case. The youngest is 16.", False, None, False, ['S23'],
  "Police van doors slam; seven blank evidence tags (16-21) on a hook board."),
 ('n018', 'CH1', C1, "The police catch up. He's charged. They take his laptop.", False, None, False, ['S8', 'S11'],
  "Police officer (silent) lifts the laptop into an evidence bag; Kurtaj's hands stay on the empty desk."),
 ('n019', 'CH1', C1, "In September 2022, they move him for his own protection.", False, None, False, ['S11', 'S8'],
  "Date tag SEPT 2022. Back seat of a police car at night, the officer drives, Kurtaj looks out the window."),
 ('n020', 'CH1', C1, "To a budget hotel in Bicester. One bed. One TV.", False, None, False, ['S3', 'S8'],
  "Hotel room set (HOTEL, 2.5D): door opens, the officer drops a bag on the bed; the TV is off. Tag BICESTER, ENGLAND."),
 ('n021', 'CH1', C1, "No laptop. Out on bail. Watched by police.", False, None, False, ['S8', 'S11'],
  "Three small paper tags pin to the room one by one: NO LAPTOP (on the empty desk), ON BAIL (on the door), POLICE PROTECTION (on the window)."),
 ('n022', 'CH1', C1, "They took his laptop. They left him a TV.", True, None, True, ['S8', 'S9'],
  "DETECTIVE in the hotel doorway, magnifier up, pointing at the TV; typed card. Evidence board after: pin EXHIBIT 1 = instant photo HOTEL ROOM."),
 # ---------------------------------------------------------------- EXHIBIT 2: NINETY CLIPS
 ('n023', 'CH2', C2, "So what can a kid with no laptop do from a hotel room? September 15, 2022. San Francisco.", False, None, False, ['S22'],
  "CHAPTER CARD EXHIBIT 2: NINETY CLIPS (full 2.5 s hold). Then the Uber office at night, black-and-white Uber wordmark (rule 3b); date tag SEPT 15, 2022."),
 ('n024', 'CH2', C2, "Uber's staff open their work chat. Someone is already inside.", False, None, False, ['S11', 'S22'],
  "Developer (silent) at a desk, the work-chat screen fills with a stranger's message (blurred); he leans back, hands up."),
 ('n025', 'CH2', C2, "Data gets copied. Accounts get deleted.", False, None, False, ['S11'],
  "Screen close-up: folders fly into a dark box, account rows vanish one by one."),
 ('n025b', 'CH2', C2, "The hacker even announces the breach himself, right in Uber's own chat.", False, None, False, ['S22'],
  "Chat screen: a new message bubble from an unknown user pops in, every reader's head turns (PARAPHRASE, no quote text on screen)."),
 ('n025c', 'CH2', C2, "Uber has to shut its own chat down to get him out.", False, None, False, ['S22'],
  "A big breaker switch on the wall flips; every screen in the office goes dark at once."),
 ('n026', 'CH2', C2, "Uber's bill: more than $2.8 million, prosecutors say.", False, cnt(2800000, O), False, ['S11'],
  "Uber invoice paper prop, orange counter on it to $2,800,000, tag PROSECUTORS SAY."),
 ('n027', 'CH2', C2, "Three days later, the same hacker gets into Rockstar.", False, None, False, ['S7', 'S20'],
  "Match cut: the dark box becomes Rockstar's yellow R mark on an office door; the door creaks open."),
 ('n028', 'CH2', C2, "Into the private Slack, where the game's developers talk.", False, None, False, ['S20'],
  "Rockstar studio at night: rows of desks, game art on the walls, a chat window on every screen."),
 ('n029', 'CH2', C2, "All with a TV streaming stick, a hotel TV and a phone.", False, None, False, ['S3', 'S9', 'S12'],
  "Hard cut back to the hotel: the stick glows in the TV, the phone on the bed. HERO OBJECT close-up."),
 ('n030', 'CH2', C2, "He leaves the staff a message.", False, None, False, ['S20'],
  "On a developer's screen a new chat message pops up (no readable text yet); the developer leans in."),
 ('n031', 'CH2', C2, "Contact him within 24 hours, or he leaks the game's source code.", True, None, False, ['S20'],
  "Typed card (PARAPHRASE of the trial evidence, no quote marks): CONTACT ME IN 24 HOURS. A 24-hour clock starts ticking on the wall."),
 ('n032', 'CH2', C2, "Rockstar doesn't call.", False, None, False, ['S20'],
  "The office phone on the developer's desk stays dark; the clock hand sweeps."),
 ('n032b', 'CH2', C2, "Fans have waited nine years for this game. Since GTA 5 in 2013.", False, None, False, ['S7'],
  "A wall calendar flips 2013 -> 2022 fast; a GTA V box gathers dust on a shelf."),
 ('n033', 'CH2', C2, "September 18. A fan forum. A new post.", False, None, False, ['S7'],
  "Forum page (hk_places.forum) on a monitor, date tag SEPT 18, 2022; a new thread title types in."),
 ('n034', 'CH2', C2, "Ninety videos of GTA 6. Unfinished. Never meant to be seen.", True, None, False, ['S7', 'S11'],
  "The 90 video tiles fill the page (counter 90 VIDEOS in the corner); typed card NINETY VIDEOS."),
 ('n034b', 'CH2', C2, "There's a robbery in a diner. A woman in the lead. A city that looks a lot like Miami.", False, None, False, ['S24'],
  "Three tiles enlarge one by one (flat, no real footage): a diner counter, a woman's silhouette with a cap, a neon palm-tree skyline."),
 ('n035', 'CH2', C2, "Signed: teapotuberhacker.", False, None, False, ['S11', 'S7'],
  "Zoom on the username under the post: teapotuberhacker, a tiny teapot avatar."),
 ('n036', 'CH2', C2, "The internet loses it. Clips spread everywhere in hours.", False, None, False, ['S7'],
  "Phones in many silhouette hands, the same clip on every screen; Take-Two takedown notices (paper) fly in and miss."),
 ('n036b', 'CH2', C2, "Rockstar's developers watch years of unfinished work get picked apart online.", False, None, False, ['S7'],
  "Developer (silent) at night scrolling a wall of comments and freeze-frames of his own work; he rubs his eyes."),
 ('n037', 'CH2', C2, "Monday morning, Take-Two stock drops more than 6% before the bell.", False, None, False, ['S16'],
  "Stock-ticker board (Wall Street): TTWO line dips; trader (silent) grabs his head. Orange -6% tag ON the dip."),
 ('n038', 'CH2', C2, "Rockstar says it's extremely disappointed. And that work goes on.", False, None, False, ['S6'],
  "Rockstar statement as a paper prop on the corkboard; the words \"extremely disappointed\" underlined (real quote, S6)."),
 ('n039', 'CH2', C2, "Four days after the leak, police arrest a 17-year-old in Oxfordshire.", False, None, False, ['S17'],
  "Night street, police car lights (blue) on a house front; date tag SEPT 22, 2022; officer leads a figure out (face hidden)."),
 ('n039b', 'CH2', C2, "He's charged with breaking his bail. And with computer crimes.", False, None, False, ['S17'],
  "Charge sheet slides in: BREACH OF BAIL x2 / COMPUTER MISUSE x2."),
 ('n039c', 'CH2', C2, "This time, he stays locked up.", False, None, False, ['S13'],
  "Cell door closes (cell door prop); date tag SEPT 2022 stays on screen."),
 ('n040', 'CH2', C2, "Ninety clips. Zero dollars paid. So who's paying for all this?", False, None, True, ['S20', 'S18'],
  "DETECTIVE at the evidence board: pins EXHIBIT 2 (forum page printout) next to the hotel photo, red string; holds up an empty envelope."),
 # ---------------------------------------------------------------- MIDPOINT TWIST
 ('n041', 'MID', C2, "December 2023. Rockstar finally drops the real GTA 6 trailer.", False, None, False, ['S15'],
  "Date tag DEC 5, 2023. A big screen in a dark room switches on: the GTA VI logo (flat_gta)."),
 ('n041b', 'MID', C2, "And yes, even that trailer leaks. Rockstar has to post it the night before.", False, None, False, ['S25'],
  "A phone screen shows a blurry trailer frame; a wall clock jumps backward from 9 AM to 6 PM; Rockstar's R mark posts early (paper notice: POSTED EARLY)."),
 ('n042', 'MID', C2, "Ninety million views in 24 hours. A world record.", True, None, False, ['S15'],
  "View counter ON the screen (white, not gold: not money) runs to 90,000,000; typed card A WORLD RECORD."),
 ('n043', 'MID', C2, "Two weeks later, he's in court to be sentenced.", False, None, False, ['S14', 'S19'],
  "Courtroom (judge's bench, dark wood): two doctors' reports (paper) on the bench, stamp UNFIT TO STAND TRIAL in the paper-stamp style."),
 ('n044', 'MID', C2, "Back in August, doctors said he wasn't fit to stand trial. So a jury decided one thing only: did he do it? They said yes.", False, None, False, ['S14', 'S19'],
  "Jury box (silhouettes, no faces); a foreperson stands; a single typed slip: PROVED."),
 ('n044b', 'MID', C2, "Twelve offenses. Including the hotel room hack.", False, None, False, ['S19', 'S8'],
  "The jury slip gets 12 tally marks; the hotel instant photo pinned to it."),
 ('n045', 'MID', C2, "And his side points to that trailer. Look how well it did. Where's the harm?", False, None, False, ['S14'],
  "The trailer screen rolls into the courtroom on a cart; the 90,000,000 count still glowing (PARAPHRASE of the defense argument)."),
 ('n046', 'MID', C2, "The leak became his defense.", True, None, False, ['S14'],
  "Typed card THE LEAK BECAME HIS DEFENSE. Hold 0.5 s."),
 ('n047', 'MID', C2, "The judge doesn't buy it. Real people and real companies got hurt, she says.", False, None, False, ['S14'],
  "Judge (silent, robes) shakes her head and slides the trailer cart away with her pen."),
 ('n047b', 'MID', C2, "His skills and his drive make him a high risk to the public, she says.", False, None, False, ['S14'],
  "Judge taps a thick case file twice; a gauge on the wall (paper) swings to HIGH."),
 ('n048', 'MID', C2, "And the doctors add one more thing. He wants to go back to hacking, as soon as possible.", True, None, False, ['S14'],
  "Medical report paper prop; the real phrase \"as soon as possible\" highlighted in gold marker (documented wording, S14)."),
 ('n048b', 'MID', C2, "His 17-year-old partner in the case can't be named. He gets an 18-month youth order.", False, None, False, ['S27'],
  "A second silhouette (no face, black bar) walks away from court with an ankle tag; tag 18 MONTHS."),
 ('n048c', 'MID', C2, "A hospital order means doctors decide when he gets out. Not a calendar.", False, None, False, ['S14'],
  "The wall calendar's pages go blank; a doctor's clipboard hangs where the date should be."),
 ('n049', 'MID', C2, "So he isn't sent to prison. He's sent to a secure hospital. With no end date.", False, None, True, ['S14', 'S19'],
  "DETECTIVE beside a locked hospital door (small window, no date on the sign); he taps his notebook: NO END DATE."),
 # ---------------------------------------------------------------- EXHIBIT 3: THE PRICE TAG
 ('n050', 'CH3', C3, "So what did ninety clips really cost?", False, None, False, [],
  "CHAPTER CARD EXHIBIT 3: THE PRICE TAG (full 2.5 s hold). Then the cost sheet (hk_props.cost_sheet) on the board."),
 ('n051', 'CH3', C3, "Rockstar's answer: about $5 million. Plus thousands of hours of staff time.", False, cnt(5000000, O), False, ['S10', 'S21'],
  "Cost sheet: orange counter ON the sheet to $5,000,000, tag ROCKSTAR SAYS; a stack of time cards drops beside it."),
 ('n052', 'CH3', C3, "That's over $55,000 for every single clip.", True, None, False, ['S10', 'S7'],
  "One video tile slides out of the forum grid with a price tag $55,000 hanging from it (5,000,000 / 90 = $55,556)."),
 ('n052b', 'CH3', C3, "That's more than a brand-new car. Per clip.", False, None, False, ['S29'],
  "A shiny new sedan rolls in next to the video tile; both carry a price tag (car ~$50,000 avg. new-car price, tile $55,000)."),
 ('n053', 'CH3', C3, "The judge's number is smaller. About $1.5 million.", False, cnt(1500000, O), False, ['S21'],
  "A second sheet (court) slides over half the first; orange counter to $1,500,000, tag THE JUDGE."),
 ('n053b', 'CH3', C3, "Even that works out to about $16,700 a clip.", False, None, False, ['S21'],
  "The $55,000 price tag on the video tile flips to $16,700 (1,500,000 / 90 = $16,667)."),
 ('n054', 'CH3', C3, "Not counting the wider damage to the business. Either way, millions.", False, None, False, ['S21'],
  "Both sheets side by side; a gold bracket joins them: MILLIONS."),
 ('n055', 'CH3', C3, "And Rockstar isn't the only one with a bill.", False, None, False, ['S11'],
  "Pull back: three more bills pinned on the board."),
 ('n056', 'CH3', C3, "Uber: more than $2.8 million.", False, None, False, ['S11'],
  "Uber bill lights up; its total already shown (no second counter)."),
 ('n057', 'CH3', C3, "Revolut: data from thousands of customers exposed.", False, None, False, ['S11'],
  "Revolut card (rough mark) with a stack of customer cards fanning out; silhouette faces, no names."),
 ('n058', 'CH3', C3, "EE customers: their phone numbers hijacked.", False, None, False, ['S11'],
  "Callback: the hijacked-phone row from n014, now with red X stamps."),
 ('n059', 'CH3', C3, "And the public pays too. The police. The courts. Years of hospital care.", False, None, False, ['S11', 'S14'],
  "Three small buildings in a row (police station, court, hospital), each with a coin dropping in from above (gold = money)."),
 ('n060', 'CH3', C3, "Meanwhile, locked up, he doesn't exactly calm down.", False, None, False, ['S14'],
  "Hospital corridor at night; a door rattles."),
 ('n061', 'CH3', C3, "The court hears about dozens of incidents of injuries and damage.", False, None, False, ['S14'],
  "Incident log (paper) with tally marks filling a column."),
 ('n064', 'CH3', C3, "Millions in damage. Not one ransom paid. So why does he walk?", False, None, True, ['S11', 'S18', 'S21'],
  "DETECTIVE at the board: pins EXHIBIT 3 (the stack of bills), circles the empty envelope again, turns to the court photo."),
 # ---------------------------------------------------------------- EXHIBIT 4: FREE TO GO
 ('n065', 'CH4', C4, "January 2026. A court rules the hospital order can be lifted.", False, None, False, ['S13'],
  "CHAPTER CARD EXHIBIT 4: FREE TO GO (full 2.5 s hold). Then the hospital door from n049 unlocks; date tag JAN 2026."),
 ('n066', 'CH4', C4, "He's fit to face the charges now.", False, None, False, ['S13'],
  "Kurtaj walks down the corridor between two officers (silent)."),
 ('n062', 'CH4', C4, "By March, he's in prison. And he's caught with a phone.", False, None, False, ['S11', 'S13'],
  "Prison cell; a guard (silent) lifts a mattress, finds a phone; date tag MARCH 2026."),
 ('n063', 'CH4', C4, "He uses it to send a mocking message to 999. That's Britain's 911.", True, None, False, ['S11'],
  "Phone screen: outgoing call screen 999 with a tiny smiley; typed card BRITAIN'S 911. The guard's face: deadpan."),
 ('n066b', 'CH4', C4, "A six-week trial is set to start on November 9.", False, None, False, ['S13'],
  "Court diary page (paper): NOV 9 - TRIAL (6 WEEKS) circled."),
 ('n066c', 'CH4', C4, "A week in, everything changes.", False, None, False, ['S11', 'S13'],
  "The diary page flips once to NOV 16."),
 ('n067', 'CH4', C4, "November 16. He pleads guilty to six charges.", False, None, False, ['S11', 'S13'],
  "Woolwich Crown Court exterior (COURT set), date tag NOV 16, 2026; inside, a charge sheet with six lines ticks off one by one."),
 ('n068', 'CH4', C4, "Fraud. Computer crimes. And that prison phone.", False, None, False, ['S11', 'S13'],
  "Charge sheet close-up: FRAUD / COMPUTER MISUSE / MOBILE PHONE IN PRISON highlighted; the phone from n062 in an evidence bag."),
 ('n068b', 'CH4', C4, "Seven more charges are left on file.", False, None, False, ['S13'],
  "The rest of the charge sheet folds under; a drawer marked ON FILE slides shut."),
 ('n069', 'CH4', C4, "Three days later, GTA 6 finally comes out.", False, None, False, ['S1'],
  "Date tag NOV 19, 2026. A store at midnight, the GTA VI box on the shelf (game_photo), a line of fans."),
 ('n069b', 'CH4', C4, "At midnight, it unlocks on millions of consoles.", False, None, False, ['S1', 'S2'],
  "A grid of living-room TVs (night) flick on one after another with the GTA VI logo."),
 ('n070', 'CH4', C4, "32.5 million copies. About $3.79 billion on day one, Take-Two says.", False, cnt(3790000000, G), False, ['S1', 'S2'],
  "Callback to the opening: the case-file photo; gold counter ON the photo to $3,790,000,000, tag TAKE-TWO SAYS."),
 ('n070b', 'CH4', C4, "Take-Two calls it the biggest launch in entertainment history.", False, None, False, ['S1'],
  "A gold trophy on the Take-Two shelf; tag TAKE-TWO SAYS."),
 ('n071', 'CH4', C4, "The most wanted game on Earth. Finally in people's hands.", False, None, False, ['S1'],
  "Silhouette hands lift the box off the shelf; the shelf empties."),
 ('n072', 'CH4', C4, "November 23. Woolwich Crown Court.", False, None, False, ['S3', 'S12'],
  "The 30 s test court shot: doors, press, date tag NOV 23, 2026."),
 ('n073', 'CH4', C4, "The judge starts at nine years. Takes two off for his time in hospital.", False, None, False, ['S13'],
  "Sentence paper: 9 YEARS typed, a pen strikes it, 2 written in the margin."),
 ('n073b', 'CH4', C4, "He has to weigh what Kurtaj did against his young age and his diagnoses, the judge says.", False, None, False, ['S12'],
  "Old brass scales on the bench (prop): a heavy stack of bills on one side, a small birth-year card 2005 + a medical folder on the other."),
 ('n074', 'CH4', C4, "Seven years.", True, None, False, ['S3', 'S13'],
  "Stamp 7 YEARS (slam_stamp, red) on the paper; typed card SEVEN YEARS."),
 ('n075', 'CH4', C4, "But he's already spent four years locked up.", False, None, False, ['S13', 'S17'],
  "A wall calendar flips from SEPT 2022 to NOV 2026 (four years of pages fly)."),
 ('n075b', 'CH4', C4, "Police say his time in custody and in hospital was counted.", False, None, False, ['S13'],
  "A tally sheet: custody + hospital blocks add up and cover the 7 YEARS bar almost completely."),
 ('n076', 'CH4', C4, "So he walks out on licence. The same day.", False, None, False, ['S3', 'S4', 'S13'],
  "Stamp RELEASED (gold); court doors open, Kurtaj walks into the light (30 s test shot, changed state)."),
 ('n076c', 'CH4', C4, "On licence is Britain's version of parole. Break the rules, and he goes back inside.", False, None, False, ['S13'],
  "Simple two-panel paper diagram: OUTSIDE (door open) / BREAK THE RULES -> BACK INSIDE (door shut)."),
 ('n076b', 'CH4', C4, "Four days after the biggest launch in history, the guy who leaked it is outside. Free.", True, None, False, ['S1', 'S3'],
  "Callback to the hook: Kurtaj on the court steps, press flashes; a billboard across the street shows the GTA VI box. Typed card FREE."),
 ('n077', 'CH4', C4, "The judge has one warning for him. Don't waste those talents.", True, None, False, ['S12', 'S13'],
  "Judge's note card (paper prop) with the real words in quote marks: \"Don't waste those talents\" (documented quote, S12)."),
 ('n077b', 'CH4', C4, "He also calls him a very talented young man.", False, None, False, ['S12', 'S13'],
  "Second line appears on the judge's note card: \"a very talented young man\" (documented, S12). Kurtaj's eyes above the mask: a small blink."),
 ('n078', 'CH4', C4, "Police want five years of tight limits on what he does online.", False, None, False, ['S13'],
  "A phone screen with app icons; two generic chat icons get padlocks (no real app logos: terms unconfirmed)."),
 # ---------------------------------------------------------------- VERDICT / CALLBACK ENDING
 ('n079', 'END', None, "So who really paid?", False, None, True, ['S11'],
  "DETECTIVE at the full evidence board, all four exhibits pinned, magnifier on the empty envelope."),
 ('n079b', 'END', None, "Start with the ransoms. As far as the record shows, nobody ever paid him a cent.", False, None, False, ['S18', 'S20'],
  "The empty ransom envelope from Exhibit 1 pinned in the center; a red line crosses it out."),
 ('n080', 'END', None, "Rockstar paid with money. And with thousands of hours its people spent cleaning up.", False, None, False, ['S10', 'S21'],
  "Board close-up: string from the cost sheet to Rockstar's R mark."),
 ('n081', 'END', None, "Uber, EE and Revolut paid. Their customers paid with their data.", False, None, False, ['S11'],
  "String runs from the bills to the hijacked phones and customer cards."),
 ('n082', 'END', None, "The public paid for the police, the courts and the hospital.", False, None, False, ['S11', 'S14'],
  "String to the three small buildings."),
 ('n083', 'END', None, "He paid with four years of his life.", True, None, False, ['S13', 'S17'],
  "String to the instant photo of the hotel room; the streaming stick photo pinned beside it (HERO OBJECT, last time). Typed card FOUR YEARS."),
 ('n083b', 'END', None, "And the $14 million in bitcoin those rivals talked about? Still just a claim.", False, None, False, ['S23'],
  "The treasure chest from Exhibit 1 opens: empty, one question-mark note inside."),
 ('n084', 'END', None, "And GTA 6 still made $3.79 billion. In one day.", False, None, False, ['S1'],
  "The gold $3.79B case-file photo swings into the middle of the board, above everything."),
 ('n084b', 'END', None, "At that pace, it made Rockstar's whole $5 million in under two minutes.", True, None, False, ['S1', 'S10'],
  "A stopwatch beside the cost sheet: second hand sweeps 0 -> 1:54 while the orange $5M bar fills gold. (3.79B / 86,400 s = $43,866 a second; $5M = 114 s.) Typed card UNDER TWO MINUTES."),
 ('n085', 'END', None, "The leak cost millions. The game made billions. Case closed.", True, None, True, ['S1', 'S10'],
  "DETECTIVE closes the case file; red CASE CLOSED stamp (round_stamp, 'case closed' emotion). Fade to the end screen (The Coin, 10 s)."),
]

lines = list(HOOK)
for (i, b, ch, tx, card, cn, det, src, hint) in L:
    d = dict(id=i, beat=b, chapter=ch, speaker='NARRATOR', text=tx, card=card, counter=None, detective=det, sources=src, shot_hint=hint)
    if cn: d['counter'] = {'from': 0, 'to': cn['to'], 'unit': cn['unit'], 'colour': cn['colour']}
    lines.append(d)

for k, l in enumerate(lines): l['id'] = f'n{k + 1:03d}'          # clean sequential ids (hook n001-n007 unchanged)
ID = {l['text'][:30]: l['id'] for l in lines}
def idof(start): return next(l['id'] for l in lines if l['text'].startswith(start))
meta = {k: v for k, v in OLD.items() if k != 'lines'}
meta.update(test=None, status='LOCKED by the owner (9 Dec 2026)', runtime_target='8-10 min', end_screen=True,
            chapters=[C1, C2, C3, C4], motif='the TV in the hotel room (streaming stick) + "Who really paid?"',
            metaphors=['the empty ransom envelope (money he never got)', 'the stack of bills on the evidence board (who paid)',
                       'the locked hospital door with no date (no end date)', 'the four-year wall calendar (time paid)'],
            cast={'judge': 'sentences him (silent)', 'officer': 'moves him, arrests him, finds the phone (silent)',
                  'developer': 'Rockstar / Uber staff reacting to the messages (silent)'})
meta.pop('test', None)
(HERE / 'script.json').write_text(json.dumps(dict(meta, lines=lines), indent=1, ensure_ascii=False), encoding='utf-8')

# ---------------------------------------------------------------- script.md + voice_script.md
words = sum(len(l['text'].split()) for l in lines); mins = words / 155
cards = sum(l['card'] for l in lines); det = [l['id'] for l in lines if l['detective']]
def money(n): return f"{n:,}"
md = [f"# {meta['title']}", '', '**STATUS: LOCKED by the owner (9 Dec 2026).**', '',
      f"**Length:** {words} words, about {mins:.1f} min of narration at 155 wpm; with the 4 chapter cards (about 3.5 s each, narration keeps running) and the 10 s end screen, about {mins + .2:.1f} min. English, US audience.",
      '**Format:** THE DIRTY DOLLAR FILES, case 002. One voice: the money detective. Nobody else speaks; they act it out silently.',
      '**Title alternatives:** Why the GTA 6 Hacker Got 7 Years and Walked Free · How a Teen Hacked GTA 6 With a TV Stick From a Hotel Room · The GTA 6 Leak Cost Millions. Who Actually Paid?',
      "**Viewer promise:** who the GTA 6 hacker was, how he leaked the game from a police-picked hotel room, what it really cost, and why he walked out of court free four days after launch.",
      '**Opening image:** a case file slides onto the detective\'s desk, CASE 002 stamp. **Ending image:** the full evidence board, every bill connected, CASE CLOSED stamp.',
      '**Hero object:** the TV streaming stick (hotel room). **Metaphors:** ' + ' · '.join(meta['metaphors']) + '.',
      f'**Motif:** "Who really paid?" ({idof("So who really paid? Let")} -> {idof("Ninety clips. Zero")} -> {idof("Millions in damage")} -> {next(l["id"] for l in lines if l["text"] == "So who really paid?")}) and the empty ransom envelope.',
      f"**Detective on screen (mouth follows the narration):** {', '.join(det)}. **Text cards:** {cards}.",
      '**Legal handling:** convictions and pleas stated as fact (2023 jury finding, Nov 16, 2026 guilty plea to six charges). Costs attributed: "Rockstar says" / "the judge" / "prosecutors say". The 24-hour ultimatum and the defense argument are paraphrased (no quote marks). Real quotes only on paper props: "extremely disappointed" (Rockstar), "as soon as possible" (medical assessment), "Don\'t waste those talents" (judge). The co-defendant (a minor) is not named. Customers are never named.', '']
cur = None
for l in lines:
    key = l['beat'] if l['beat'] in ('HOOK', 'MID', 'END') else l['chapter']
    if key != cur:
        cur = key
        md += ['', {'HOOK': '## HOOK', 'MID': '## MIDPOINT TWIST', 'END': '## THE VERDICT (callback ending)'}.get(key, f'## {key}'), '']
        if l['beat'] in ('CH1', 'CH2', 'CH3', 'CH4'): md.append(f"**[CHAPTER CARD - case-file tab: {key.upper()}]**")
    tags = (' [CARD]' if l['card'] else '') + (f" [COUNTER 0 -> {money(l['counter']['to'])} {l['counter']['unit']} {l['counter']['colour']}]" if l.get('counter') else '') + (' [DETECTIVE]' if l['detective'] else '')
    md.append(f"- `{l['id']}` **NARRATOR:** {l['text']}{tags}")
    if l['id'] == 'n007': md += ['', '**[TITLE CARD: THE DIRTY DOLLAR FILES - CASE 002]**']
md += ['', '**[END SCREEN - The Coin, 10 s]**', '', '## YouTube chapters (estimate, re-timed from the real voice)', '']
t = .4; marks = {}
for l in lines:
    k = l['chapter'] if l['beat'].startswith('CH') else l['beat']
    if k not in marks: marks[k] = t
    t += len(l['text'].split()) / 155 * 60 + .15
for k, v in marks.items():
    nm = {'HOOK': 'The case', 'MID': 'The trailer twist', 'END': 'Who really paid?'}.get(k, k.split(': ')[1] if k and ': ' in k else k)
    md.append(f"{int(v // 60)}:{int(v % 60):02d} {nm}")
(HERE / 'script.md').write_text('\n'.join(md) + '\n', encoding='utf-8')

vs = ['# Voice script - The GTA 6 Hacker (full video, ElevenLabs narrator = the money detective)', '',
      'Read it as one take, calm and dry, like a detective walking someone through a case file. Short lines land; no theatrical pauses.',
      'Save as audio/src_1.mp3 (one file, or src_1..src_3 split at the chapter breaks). Pauses are tightened to 0.12 s afterwards; the 3 marked holds keep 0.4 s.',
      'Say: "Lapsus$" = "LAP-suss". "999" = "nine nine nine". "teapotuberhacker" = "teapot uber hacker". "on licence" = "on license". "$3.79 billion" = "three point seven nine billion dollars".', '']
for l in lines:
    if l['id'] in [next(x['id'] for x in lines if x['beat'] == b) for b in ('CH1', 'CH2', 'MID', 'CH3', 'CH4', 'END')]: vs += ['', f"### {l['chapter'] or ('VERDICT' if l['beat'] == 'END' else '')}"]
    hold = '  *(hold)*' if l['text'] in ('The leak became his defense.', 'Seven years.', 'The leak cost millions. The game made billions. Case closed.') else ''
    vs.append(f"{l['id']}  {l['text']}{hold}")
(HERE / 'voice_script.md').write_text('\n'.join(vs) + '\n', encoding='utf-8')
print(words, 'words', f'{mins:.1f} min', cards, 'cards', 'detective:', det)
