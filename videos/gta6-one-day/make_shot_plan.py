"""Builds shot_plan.md for "How GTA 6 Sold $3.79 Billion in One Day" (7 Dec 2026, flat 2.5D, no characters, no dialogue) and checks
that every script line is covered. Rules: CLAUDE.md 3f / 4 / 4a / 4c (watch on mute) / 4e (flow: hand-overs THROUGH objects, hero object,
the camera does the work), visual_plan.md (Vice City palette, places P1-P22), FIXES 72 (jointless crowds). Places = `places_hook` /
`places_all` keys. Times are estimates from 155 wpm (the real narration moves them).  python3 make_shot_plan.py"""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
L = json.load(open(HERE / 'script.json'))['lines']; IDX = {l['id']: i for i, l in enumerate(L)}
T = {}; t = 0.6
for l in L:
    w = len(re.findall(r"[A-Za-z0-9'$.,-]+", l['text'])); d = round(w / 2.58 + .35, 1); T[l['id']] = (round(t, 1), d); t += d + .15
# (first line, last line, place, camera + hand-over, beats [NEW thing, on which word], mute line)
S = [
 # ---------------- HOOK (fast: something new every 1-1.5 s, no place over 3 s until 0:20)
 ('n001', 'n001', 'STORE (P1), counter close', 'macro on the printer slot, slow pull up as the paper rises',
  'date tag NOV 19 2026 on "November" | wall clock 12:00 on "Midnight" | receipt rises out of PRINT_SLOT on "prints" | GRAND THEFT AUTO VI line types on "Grand Theft" | $79.99 in pink on "Seventy-nine"',
  'a game store at midnight on Nov 19, 2026 prints a $79.99 receipt for GTA VI'),
 ('n002', 'n002', 'STORE -> STORE_FRONT -> MIAMI_NIGHT', 'THROUGH-OBJECT: pull back off the receipt, out through the shop window, up into the night skyline (helicopter glide)',
  'the line outside cheers (silhouettes) on "same minute" | hotel windows light one by one in console blue on "unlocks" | dozens more across the bay on "millions"',
  'at that minute the game switches on in windows all over the city'),
 ('n003', 'n003', 'MIAMI_NIGHT window -> LIVING (TV_RECT)', 'THROUGH-OBJECT: push into one lit window; it opens on a living room; push to the TV',
  'scr_download 100% on "downloaded" | tag DOWNLOADED A WEEK EARLY on the console | scr_countdown 00:00:03 -> 00:00:00 on "clock" | screen flips to PLAY',
  'the game was already downloaded; people only waited for the countdown'),
 ('n004', 'n004', 'STORE, register display', 'MATCH CUT: the PLAY button becomes the store register display; slow push',
  'Take-Two logo plate on the display frame on "Take-Two" | counter $0 -> $3,790,000,000 yellow ON the display on "three point seven nine" | date tag NOV 19 2026 stays',
  'the store display counts up to $3.79 billion in a day'),
 ('n005', 'n005', 'STORE, display', 'hard push in on the number', 'typed card IN ONE DAY on the display glass (the counter dims behind it)', 'all of that in one single day'),
 ('n006', 'n006', 'CINEMA (P5)', 'whip pan from the display to the cinema across the street; push in on the board',
  'NOW SHOWING marquee flickers on | ENDGAME bar $2.80B rises on "Avengers" | WHOLE THEATER RUN label on "whole run" | GTA VI bar $3.79B rises taller',
  'one day of GTA VI beat the whole cinema run of the biggest movie'),
 ('n007', 'n007', 'WAREHOUSE (P4)', 'THROUGH-OBJECT: the cinema ticket window slides open onto the warehouse aisle; dolly down the aisle',
  'pallets of GTA VI boxes stack up on the racks on "copies" | wh_display counter 0 -> 32,500,000 on "thirty-two" | tag BEFORE LAUNCH on "even came out"',
  '32.5 million copies were sold before release day'),
 ('n008', 'n008', 'desk with PRESS RELEASE (new prop)', 'top-down push on the paper', 'Take-Two letterhead (rough logo) | pink highlighter sweeps BIGGEST LAUNCH IN ENTERTAINMENT HISTORY on "biggest" | tag TAKE-TWO SAYS',
  'the company itself calls it the biggest launch ever'),
 ('n009', 'n009', 'STORE, the HERO RECEIPT on the counter', 'pull back to the receipt; slow push', 'question card types HOW? on the receipt on "how" | the receipt\'s edges start to crack into slices on "keeps the money"',
  'how did a game make this much, and who keeps it? the receipt will be split'),
 # ---------------- CH1  The $800 Million Day
 ('n010', 'n010', 'chapter card -> CALENDAR wall in STORE2013', 'chapter card THE $800 MILLION DAY (next place blurred); calendar pages fly backward',
  'pages 2026 -> 2013 on "thirteen years" | flashback tint fades in', 'we go back 13 years'),
 ('n011', 'n011', 'STORE2013 (P6), flashback', 'push across the store to the pyramid', 'date tag SEP 17 2013 | GTA V pyramid lights on "Grand Theft Auto 5" | LAUNCH TONIGHT banner', 'Sept 17, 2013: GTA V comes out'),
 ('n012', 'n012', 'BUDGET (P7)', 'MATCH CUT: a GTA V box becomes the clipboard; push to the ledger',
  'ledger lines Development / Marketing type on "make and market" | TOTAL $265,000,000 on "two hundred sixty-five" | tag REPORTED | tag MOST EXPENSIVE, 2013 on "at the time"',
  'GTA V reportedly cost $265M, a record back then'),
 ('n013', 'n013', 'STORE2013, box close', 'push on one box', '$59.99 sticker slaps on on "fifty-nine ninety-nine"', 'a new game cost $59.99 in 2013'),
 ('n014', 'n014', 'STORE2013, CRT_SALES', 'pan to the CRT sales screen', 'old 2013 receipt prints (callback to the hero) | counter $0 -> $800,000,000 ON the CRT on "eight hundred" | tag FIRST 24 HOURS', '$800M in the first 24 hours'),
 ('n015', 'n015', 'STORE2013 counter + CERTIFICATE (new prop)', 'push on the counter', 'day tiles DAY 1-2-3 on "three days" | certificate FASTEST TO $1 BILLION - 3 DAYS slides on, stamp on "Guinness" | tag GUINNESS WORLD RECORDS',
  'it hit $1 billion in 3 days, a world record'),
 ('n016', 'n016', 'STORE2013 CRT -> sales line', 'push into the CRT; the screen fills the frame', 'a generic game line falls after year 1 on "fade" | the GTA V line keeps climbing on "didn\'t" | year ticks 2014, 2015...', 'other games fade; this one kept selling'),
 ('n017', 'n017', 'CONSOLES (P8)', 'crane down the three shelves', 'gen-1 console + box lights 2013 on "one generation" | gen-2 lights 2014 on "next one" | gen-3 lights 2022 on "one after that"', 'the same game came out on three console generations'),
 ('n018', 'n018', 'CONSOLES, receipts', 'push in', 'three receipts print with 2013 / 2014 / 2022 on "again and again"', 'people paid for it again each time'),
 ('n019', 'n019', 'LIVING, TV', 'THROUGH-OBJECT: the gen-3 console\'s TV becomes the living-room TV; push', 'scr_topdown city with many glowing player dots on "with other people" | tag GTA ONLINE', 'an online version with many players'),
 ('n020', 'n020', 'LIVING, TV = scr_online_shop', 'push into the screen', 'real bills slide into a card slot on "real money" | glowing fake cash pops out | car on "cars" | yacht on "yachts" | penthouse on "penthouses"', 'players paid real dollars for fake cash, cars, yachts and homes'),
 ('n021', 'n021', 'LIVING, TV', 'tiny push', 'the slot jams, bills stuck sticking out on "did"', 'lots of people paid'),
 ('n022', 'n022', 'KITCHEN table + NEWSPAPER (new prop)', 'top-down on the paper', 'headline + chart; counter $0 -> $6,000,000,000 ON the chart on "six billion" | tag MARKETWATCH ESTIMATE | MORE THAN ANY MOVIE line underlined', 'by 2018 GTA V made about $6B, more than any movie'),
 ('n023', 'n023', 'CALENDAR wall', 'push', 'pages fly 2018 -> 2026 on "eight more years"', 'it kept selling for 8 more years'),
 ('n024', 'n024', 'BOX MOUNTAIN (new place, sunset)', 'crane up the mountain of GTA V boxes', 'sign on top counts 0 -> 230,000,000 COPIES on "two hundred thirty" | tag TAKE-TWO, SEPT 2026', 'more than 230 million copies sold'),
 ('n025', 'n025', 'US MAP (new prop) on a store floor mat', 'top-down tilt', 'tiny box icons fill the states on "every adult" | tag ~ 1 COPY PER US ADULT', 'nearly one copy for every adult in America'),
 ('n026', 'n026', 'BOX MOUNTAIN, top', 'push on the peak', 'typed card ONE GAME. ONE STUDIO. | rough Rockstar mark glows on "Rockstar"', 'one game, one studio: Rockstar'),
 ('n027', 'n027', 'BOX MOUNTAIN', 'big pull out: the mountain dwarfs everything (tiny other boxes on the floor)', 'small rival boxes appear at its foot on "nobody else"', 'nobody else comes close'),
 # ---------------- CH2  Nobody Comes Close
 ('n028', 'n028', 'chapter card -> ARENA (P10), night', 'chapter card NOBODY COMES CLOSE; crane up the empty seats to the jumbotron', 'jumbotron powers on, rows empty on "scoreboard"', 'a scoreboard of the best-selling games ever'),
 ('n029', 'n029', 'ARENA jumbotron', 'push on row 1', 'row 1 flips MINECRAFT 300M+ (rough block cube) on "Minecraft"', 'Minecraft is #1 with 300M+'),
 ('n030', 'n030', 'ARENA jumbotron', 'tilt to row 2', 'row 2 flips GTA V 230M+ in yellow on "GTA 5"', 'GTA V is #2'),
 ('n031', 'n031', 'ARENA jumbotron', 'tilt down', 'row flips RED DEAD REDEMPTION 2 85M+ on "Red Dead" | cowboy hat sits on the board edge on "cowboy"', 'Red Dead Redemption 2 sold 85M+'),
 ('n032', 'n032', 'ARENA jumbotron', 'pull back a little', 'both Rockstar rows glow | bracket + Rockstar mark joins them on "same studio"', 'two of the best-sellers come from the same studio'),
 ('n033', 'n033', 'ARENA jumbotron', 'slide down the board', 'rival rows scroll past on "everybody else"', 'now the other open-world games'),
 ('n034', 'n034', 'ARENA jumbotron', 'push', 'row CYBERPUNK 2077 40M on "forty million"', 'Cyberpunk 2077 sold 40M'),
 ('n035', 'n035', 'ARENA floor: box stacks', 'drop to the arena floor', 'tall GTA V stack | Cyberpunk stack under one fifth as tall on "a fifth" | tag 1/5', 'a big hit is still under a fifth of GTA V'),
 ('n036', 'n036', 'DUNDEE (P11), flashback', 'THROUGH-OBJECT: the stack top becomes the CRT; pull back into the 1997 office',
  'date tag 1997 on "1997" | tag DUNDEE, SCOTLAND on "Dundee" | DMA DESIGN plate on the door on "DMA" | top-down tiny cars on the CRT on "from above"', 'the first GTA, 1997, made in a small Scottish office'),
 ('n037', 'n037', 'LOFT (P12), flashback', 'THROUGH-OBJECT: through the Dundee window to the New York loft', 'date tag 1998 | TAKE-TWO deed slides on a box on "bought" | Rockstar mark painted on the door on "Rockstar Games" | tag NEW YORK', 'Take-Two buys it; Rockstar starts in New York'),
 ('n038', 'n038', 'CITY MODEL table (new prop) in STUDIO', 'orbit around the table', 'tiny cranes build blocks on "go anywhere" | price tag $$$ on "most expensive"', 'open worlds are huge and costly to build'),
 ('n039', 'n039', 'CITY MODEL', 'push', 'date tag 2001 | the city grows 2001 -> 2013 -> 2018 on "building them"', 'Rockstar has built them since 2001'),
 ('n040', 'n040', 'STORE2013 retinted as 2008 (GTA IV boxes)', 'push to the sales screen', 'date tag 2008 | counter $0 -> $500,000,000 ON the screen on "five hundred" | RECORD ribbon on "record"', 'GTA IV made $500M in a week in 2008, a record'),
 ('n041', 'n041', 'RELEASE_ROW (P13)', 'track along the shelf', 'III -> IV -> V bars rise in turn on "broke it" / "bigger" | empty slot glows', 'each new GTA opened bigger'),
 ('n042', 'n042', 'RELEASE_ROW', 'push on the empty slot', 'GTA VI box drops in on "GTA 6" | gap tag 2013 -> 2026 on "thirteen years"', 'GTA VI is the first new one in 13 years'),
 ('n043', 'n043', 'MIAMI_SUNSET (P2)', 'THROUGH-OBJECT: push into the GTA VI cover art; it becomes the real sunset skyline (helicopter glide)', 'neon hotel signs switch on on "Vice City" | tag VICE CITY = MIAMI on "Miami"', 'this time the game is set in a version of Miami'),
 ('n044', 'n044', 'BILLBOARDS (P14), night', 'MATCH CUT: the sunset becomes the billboard square; push on BIG_SCREEN', 'date tag DEC 2023 | scr_trailer plays on "trailer" | counter 0 -> 90,000,000 views ON the screen on "ninety million"', 'the first trailer got 90M views in a day'),
 ('n045', 'n045', 'BILLBOARDS', 'push', 'RECORD ribbon pins to the screen on "record" | tag NOT A MUSIC VIDEO', 'a record for anything but a music video'),
 ('n046', 'n046', 'BILLBOARDS', 'tilt to a street clock', 'clock hands jump forward on "half a day early" | screen flips on early | tag LEAKED on "leaked"', 'it leaked, so it came out early'),
 ('n047', 'n047', 'BILLBOARDS', 'pull out wide', 'every screen lights at once on "every platform" | counter 475,000,000 on the biggest on "four hundred seventy-five" | tag ROCKSTAR SAYS', 'the second trailer got 475M views'),
 ('n048', 'n048', 'ARENA jumbotron', 'THROUGH-OBJECT: the billboard screen becomes the jumbotron; push', 'top row GTA VI - ? on "sell" | ? blinks on "cost"', 'everyone knew it would sell; what did it cost?'),
 # ---------------- CH3  The Billion-Dollar Bet
 ('n049', 'n049', 'chapter card -> BUDGET office', 'chapter card THE BILLION-DOLLAR BET; push on the locked cabinet', 'padlock clicks on "never said"', 'the real cost is locked away'),
 ('n050', 'n050', 'BUDGET cabinet', 'push', 'tags $1B and $2B swing on the drawer on "one and two billion" | ? stamp on $2B on "pushed back" | tag REPORTS SAY', 'reports say $1-2B; Rockstar disputes the highest'),
 ('n051', 'n051', 'BUDGET desk', 'pull back to include the 2013 ledger', '$265M ledger beside the cabinet labelled $1-2B? on "several times"', 'several times what GTA V cost'),
 ('n052', 'n052', 'STUDIO (P15), night', 'whip pan into the studio', 'date tag SEP 2022 | every monitor flickers red ALERT on "hacked"', 'Sept 2022: the studio is hacked'),
 ('n053', 'n053', 'STUDIO server room', 'push to server_alert', 'BREACH on "broke into" | 90 small clip tiles fly out of the servers on "ninety clips" | tag TEEN HACKER (no figure)', 'a teen hacker leaked 90+ clips'),
 ('n054', 'n054', 'COURTROOM (P16)', 'THROUGH-OBJECT: a flying clip tile lands as the paper on the clerk\'s desk; push on court_paper', 'tag LONDON COURT on "London" | counter -$5,000,000 red-orange ON the paper on "five million" | stopwatch "THOUSANDS OF HOURS" on "staff time" | tag ROCKSTAR TOLD THE COURT', 'Rockstar said the hack cost $5M plus thousands of hours'),
 ('n055', 'n055', 'CALENDAR (P17)', 'push', 'big empty red circle draws on "waiting"', 'then the waiting started'),
 ('n056', 'n056', 'CALENDAR', 'push', 'circle on FALL 2025 on "fall of 2025"', 'it was due in fall 2025'),
 ('n057', 'n057', 'CALENDAR', 'pan', 'cross on fall 2025 | circle MAY 26 2026 on "May"', 'then moved to May 2026'),
 ('n058', 'n058', 'CALENDAR', 'pan', 'date tag NOV 2025 | cross again | final circle NOV 19 2026 on "November 19" | DELAYED stamp', 'moved again, to Nov 19, 2026'),
 ('n059', 'n059', 'KITCHEN phone = scr_stock', 'THROUGH-OBJECT: the DELAYED stamp falls onto the phone screen; push', 'TTWO line drops on "fell" | -8% red-orange label on "eight percent"', 'Take-Two stock fell 8%'),
 ('n060', 'n060', 'KITCHEN table, 401(k) statement', 'tilt from the phone to the statement', 'S&P 500 INDEX FUND highlighted on "index fund" | small TAKE-TWO dip on the statement on "401(k)"', 'ordinary retirement savings dipped a little'),
 ('n061', 'n061', 'STUDIO_FIRED (P19)', 'slow dolly down the empty desks', 'cardboard boxes on chairs | badges on desks on "fired" | tag 30+ FIRED', 'more than 30 workers were fired'),
 ('n062', 'n062', 'STUDIO_FIRED desk', 'top-down', 'paper ROCKSTAR SAYS: LEAKED SECRETS on "Rockstar says" | paper UNION SAYS: ORGANIZING on "union" | tag ROCKSTAR DENIES IT', 'the company and the union tell different stories'),
 ('n063', 'n063', 'STUDIO payroll desk', 'split push', 'payroll envelopes pile up on "salaries" | empty COMING SOON shelf on "no new game"', 'each delay cost salaries with no sales'),
 ('n064', 'n064', 'STORE, midnight', 'whip back to the opening store; push on the printer', 'clock 12:00 | printer lights on "monster day" | receipt starts to print on "got one"', 'back to launch night: it worked'),
 # ---------------- CH4  Where the $80 Goes
 ('n065', 'n065', 'chapter card -> STORE, HERO RECEIPT close', 'chapter card WHERE THE $80 GOES; macro on the receipt', '$79.99 glows on "seventy-nine"', 'remember the $79.99 receipt'),
 ('n066', 'n066', 'STORE shelf', 'push on the price strip', '$69.99 tag (older games) | $79.99 tag slides next to it on "ten dollars more"', '$10 more than usual'),
 ('n067', 'n067', 'STORE shelf', 'pan along the shelf', 'generic $79.99 tag on another box on "Nintendo" | tag 2025 FIRST $80 GAME | red $79.99 sticker lands on the GTA VI box on "biggest game"', 'GTA VI is the biggest game at the new $80 price'),
 ('n068', 'n068', 'HERO RECEIPT', 'push into the receipt', 'paper fills the frame', 'here is what headlines skip'),
 ('n069', 'n069', 'HERO RECEIPT', 'hold', 'typed card TAKE-TWO DOESN\'T GET $3.79B ON the receipt (midpoint twist)', 'Take-Two does not keep $3.79B'),
 ('n070', 'n070', 'STORE display', 'pull out to the display', '$3.79B display (callback) | tag WHAT BUYERS PAID, INCL. PRE-ORDERS on "pre-orders"', 'that number is what buyers paid'),
 ('n071', 'n071', 'desk + RESEARCH REPORT (new prop)', 'top-down', 'chart on the report; counter $2,360,000,000 ON it on "two point three six" | tag SENSOR TOWER ESTIMATE', 'digital pre-orders alone were about $2.36B'),
 ('n072', 'n072', 'LIVING TV = scr_editions', 'THROUGH-OBJECT: the report chart becomes the store screen', 'STANDARD $79.99 | ULTIMATE $99.99 on "hundred-dollar" | Ultimate bar fills to 82% on "eight in ten"', 'most buyers paid $100'),
 ('n073', 'n073', 'LIVING TV stand', 'pull back', 'two consoles with rough PlayStation / Xbox marks on "PlayStation" | empty PC spot + tag NOT YET on "No PC"', 'only on PlayStation 5 and Xbox'),
 ('n074', 'n074', 'LIVING TV = scr_store_checkout', 'push into the checkout', 'checkout $79.99 | the receipt slice 30% slides off toward the console store on "thirty percent"', 'console stores take about 30%'),
 ('n075', 'n075', 'HERO RECEIPT on the counter', 'MATCH CUT: the slice lands on the counter; push', 'counter -$24 red-orange ON the slice on "twenty-four" | tag BEFORE ROCKSTAR GETS A CENT', 'about $24 gone before Rockstar is paid'),
 ('n076', 'n076', 'STORE shelf -> gta_box(open)', 'push on the box; it opens', 'empty disc tray on "no disc" | tag NO DISC', 'the box has no disc'),
 ('n077', 'n077', 'gta_box -> LIVING TV scr_code', 'THROUGH-OBJECT: follow the code card out of the case into the TV', 'code_card slides out on "download code" | ENTER CODE -> DOWNLOADING on the TV | tag ROCKSTAR CONFIRMED', 'the box is just a download code'),
 ('n078', 'n078', 'INVESTOR room handout (new pie prop)', 'top-down', 'pie DIGITAL 90%+ fills on "ninety percent" | thin DISC sliver | tag TAKE-TWO CEO', 'over 90% of games are bought digitally'),
 ('n079', 'n079', 'STORE used_bin', 'push', 'GTA VI case drops into the bin on "used" | opens empty | PRE-OWNED sticker peels off on "sell used"', 'no disc means no reselling or lending'),
 ('n080', 'n080', 'STORE counter: code cards', 'top-down', 'code_card(blank) on "no code" | code_card(redeemed) stamp ALREADY USED on "already used" | SUPPORT TICKET CLOSED card (new prop)', 'some boxes had no code or a used one'),
 ('n081', 'n081', 'HERO RECEIPT', 'push', 'STORE slice cut off the bottom on "store" | tag STORE SHARE', 'the store still takes its share'),
 ('n082', 'n082', 'HACKER (P21)', 'THROUGH-OBJECT: the receipt\'s barcode becomes the scanlines of the hacker monitor; pull back into the dark room', 'scr_handle types CYBERLEEK on "Cyberleek"', 'a hacker called Cyberleek joins in'),
 ('n083', 'n083', 'HACKER monitor 1', 'push', 'blurred clip thumbnails with LEAKED stamps fill the screen on "leaked clips" | FULL GAME bar on "whole thing"', 'it threatened to leak the whole game'),
 ('n084', 'n084', 'HACKER monitor 2 = scr_ransom', 'pan', '1. RELEASE A DISC on "real disc" | 2. APOLOGIZE on "apologize" | empty disc tray photo pinned beside it (callback)', 'it demanded a disc and an apology'),
 ('n085', 'n085', 'HACKER phone = scr_crypto', 'push on the phone', 'coin chart | target line $30,000,000 high above on "thirty million"', 'the leak depended on its coin reaching $30M'),
 ('n086', 'n086', 'HACKER phone', 'push', 'line spikes then crashes on "never got there" | wallet -$250,000 moving OUT on "cashed out" | tag COINDESK', 'the coin crashed; the operator cashed out about $250K'),
 ('n087', 'n087', 'HACKER monitor 3 = scr_download', 'pan', 'GTA6_XBOX_BUILD - 209 GB on "Xbox build" | date tag NOV 19 2026', 'on launch day it posted a huge Xbox build'),
 ('n088', 'n088', 'HACKER monitor 3', 'push', 'tag FILES LOOK REAL | CANNOT RUN on "nobody could actually play" | fake installer icon cracks, keys fly out on "passwords" | tag MALWARE', 'it could not be played; fake copies stole passwords'),
 ('n089', 'n089', 'STORE display', 'whip back to the store; push', 'tag ROCKSTAR: NO COMMENT | $3,790,000,000 lands again on "three point seven nine" (callback)', 'the sales number came in anyway'),
 ('n090', 'n090', 'HERO RECEIPT -> BUDGET cabinet', 'follow the last slice into a Take-Two envelope and across to the cabinet (THROUGH-OBJECT)', 'Sony / Microsoft / store slices peel off on "take their cut" | TAKE-TWO envelope on "Take-Two" | cabinet opens on "pay back"', 'what is left goes to Take-Two to repay the cost'),
 ('n091', 'n091', 'BUDGET cabinet', 'push', 'drawer overflows with envelopes on "paid off" | tag 32.5M PRE-ORDERS', 'the bet looks like it paid off'),
 ('n092', 'n092', 'INVESTOR (P22)', 'push on INVESTOR_SCREEN', 'date tag MAY 2026 | bar for this year jumps; counter $0 -> $8,000,000,000 ON the bar on "eight billion" | tag TAKE-TWO FORECAST', 'Take-Two expects about $8B in sales this year'),
 ('n093', 'n093', 'TAKE-TWO TOWER (new place)', 'tilt up the tower', 'the GTA VI box holds up the whole tower on "carrying"', 'one game holds up the whole company'),
 # ---------------- CH5  24 Hours (recap, one continuous glide)
 ('n094', 'n094', 'chapter card -> STORE counter', 'chapter card 24 HOURS; push on the split receipt', 'receipt in its coloured slices | question HOW? on "how"', 'so how did it happen?'),
 ('n095', 'n095', 'HERO RECEIPT', 'the paper rolls back up like a film strip', 'frames on the strip on "wasn\'t really one day"', 'it was not really one day'),
 ('n096', 'n096', 'BOX MOUNTAIN (callback)', 'THROUGH-OBJECT: through a strip frame', 'the mountain on "2013"', 'a 2013 game that never stopped selling'),
 ('n097', 'n097', 'ARENA jumbotron (callback)', 'through the next frame', 'GTA VI now fills the top row on "nobody could catch"', 'a studio nobody can catch'),
 ('n098', 'n098', 'montage on the strip', 'four quick frames', 'BREACH on "hack" | crossed calendar on "two delays" | empty disc tray on "no disc" | 13 YEARS on "wait"', 'a hack, delays, no disc, a long wait'),
 ('n099', 'n099', 'MIAMI_NIGHT (callback)', 'helicopter glide', 'all windows light at once on "same midnight"', 'millions bought at the same midnight'),
 ('n100', 'n100', 'STORE printer', 'MATCH CUT into one window -> the printer', 'typed card ONE RECEIPT AT A TIME | the receipt prints one last time', 'one receipt at a time'),
 ('n101', 'n101', 'STORE display -> sales line', 'pull back', '$3.79B display | the GTA V line behind it climbs off the top of the frame on "smallest number"', 'this first day will be its smallest'),
]

def chk():
    cov = []
    for a, b, *_ in S: cov += [l['id'] for l in L[IDX[a]:IDX[b] + 1]]
    miss = [l['id'] for l in L if l['id'] not in cov]; dup = {x for x in cov if cov.count(x) > 1}
    assert not miss and not dup, (miss, dup)

NEW = [('PRESS RELEASE', 'n008', 'paper.py letter with rough Take-Two letterhead + highlighter'),
       ('CERTIFICATE', 'n015', 'record certificate, our own seal (no Guinness logo)'),
       ('NEWSPAPER', 'n022', 'business page with an estimate chart'),
       ('BOX MOUNTAIN', 'n024 n026 n027 n096', 'sunset place: a hill of GTA V boxes with a counter sign on top'),
       ('US MAP', 'n025', 'flat US map with box icons filling the states'),
       ('CITY MODEL table', 'n038 n039', 'architect table with a growing block city + tiny cranes (3 growth states)'),
       ('2008 store variant', 'n040', 'STORE2013 with GTA IV boxes + weekly sales screen'),
       ('RESEARCH REPORT', 'n071', 'paper report with a bar chart'),
       ('PIE HANDOUT', 'n078', 'investor handout with a 90%+ digital pie'),
       ('SUPPORT TICKET', 'n080', 'paper ticket with CLOSED stamp'),
       ('PRICE STRIP', 'n066 n067', 'shelf price strip $69.99 / $79.99 + red sticker'),
       ('PAYROLL + COMING SOON shelf', 'n063', 'envelope pile + empty shelf'),
       ('TAKE-TWO TOWER', 'n093', 'night office tower balanced on a GTA VI box'),
       ('CASH SLOT', 'n020 n021', 'card slot that takes bills and pops in-game cash')]

if __name__ == '__main__':
    chk(); tot = T[L[-1]['id']][0] + T[L[-1]['id']][1]
    o = ['# Shot plan - How GTA 6 Sold $3.79 Billion in One Day (7 Dec 2026, flat 2.5D, Vice City palette)', '',
         f'{len(S)} shots for {len(L)} lines; narration about {tot / 60:.1f} min at 155 wpm (+ cards + 10 s end screen). No characters, no dialogue: the narrator only, '
         'the places and objects act. Mute line = what a viewer understands with the sound off (rule 4c).', '',
         '## Rules applied',
         '- One continuous camera per chapter; hand-overs THROUGH objects (receipt -> window -> TV, cover art -> skyline, billboard -> jumbotron, stamp -> phone, barcode -> hacker screen).',
         '- Hero object = the **$79.99 receipt**: prints (n001), becomes the display (n004), cracks (n009), 2013 receipt (n014), three receipts (n018), prints again (n064), slices (n074-n081, n090), film strip (n095), last print (n100).',
         '- Callbacks: box mountain (n024 -> n096), scoreboard (n028 -> n048 -> n097), calendar (n055 -> n098), BUDGET cabinet (n049 -> n090-n091), store display (n004 -> n070 -> n089 -> n101).',
         '- Numbers ON objects (display, CRT, jumbotron, paper, phone, slice); a date tag on every time jump; tags in cyan, money in yellow, losses red-orange.',
         '- Crowds = jointless silhouettes, far only (FIXES 72). No name tags (no real person on screen).',
         '- Sound never stops: synth-wave bed + neon hum / city / store / server / courtroom beds; SFX on every move (printer, whoosh, stamp, flip, coin, alarm).',
         '- Cards: IN ONE DAY (n005), title $3.79 BILLION IN ONE DAY after the hook, chapter cards (next place blurred), typed cards n026 / n069 / n100, end screen "The Coin" 10 s.', '',
         '## Shots', '| # | Lines | Est. start | Place | Camera + hand-over | New things (on which word) | Mute line |', '|---|---|---|---|---|---|---|']
    for i, (a, b, pl, cam, beats, mute) in enumerate(S, 1):
        o.append(f'| {i} | {a}{"-" + b if b != a else ""} | {T[a][0]:.0f}s | {pl} | {cam} | {beats} | {mute} |')
    o += ['', '## New assets this plan needs (next asset generation)', '| Asset | Lines | What |', '|---|---|---|']
    o += [f'| {n} | {ln} | {w} |' for n, ln, w in NEW]
    (HERE / 'shot_plan.md').write_text('\n'.join(o) + '\n'); print(f'{len(S)} shots, {len(L)} lines covered, ~{tot / 60:.1f} min narration')
