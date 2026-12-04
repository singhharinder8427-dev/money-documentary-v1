# Full study: "MEGASPEED: Nvidia's $4.8 Billion Customer Has 2 Employees" (Paper Billions, made with Overnight)

Owner's request (4 Dec 2026): "see the full video, extract every frame, strip every technique". Method: all **19,151 frames**
measured by code (cuts, optical-flow camera motion, pixel change, brightness, colour), all **193 shots** viewed (first /
middle / last frame), **192 transitions** checked (frame strips + per-frame change curve), the narration transcribed with
word timings (1,820 words) and the sound measured. Video: 10:38, 30 fps, 854x480 copy. Study only - nothing in our engine
changed from this file yet; every "BUILD" line below waits for the owner.
Related: the earlier, partial studies of four other Paper Billions videos (`spy_video_analysis.md`, `CROSS_VIDEO_COMPARISON.md`,
`EFFECTS_CATALOG.md`, `STYLE_BIBLE.md`) - this is the first COMPLETE shot-by-shot log of one of their videos, and it confirms their
findings (one dominant object, a late callback, information shown on objects).

## 1. The numbers
| What | Their video | Meaning |
|---|---|---|
| Shots | 193 in 10:38 - average 3.3 s, median 2.8 s, 10% under 1.1 s, 10% over 6.5 s, longest 13.9 s | one picture per sentence |
| Sentences | 188, ~9.7 words each | **1.02 shots per sentence**; 66% of cuts land within 0.35 s of a sentence end |
| Something changes on screen | every **0.7 s** on average (694 in-shot changes + 192 cuts); median gap 0.4 s; longest gap 7.1 s | constant small animation inside each shot |
| Camera | **128 shots push in, 49 pull out**, 4 pan, 2 crane, only 1 locked-off; median zoom speed slow, the big moves are rare (top 14 listed in section 3) | nearly every shot breathes in or out |
| Fully still frames | 21% of frames; longest still stretch 2.2 s; only 1 still stretch over 2 s in the whole video | the picture is never frozen |
| Transitions | **177 of 192 (92%) are plain hard cuts**; 0 crossfades; the 15 special ones are lightning flashes, comic impact frames, one whip blur, one glare wipe, one glass crack | flow comes from what happens INSIDE shots, not from transition effects |
| Narration | 171 words/min, nearly non-stop: only **10 pauses longer than 0.35 s** in 10.6 min (4.7 s total, longest 0.76 s) | no breathing gaps between lines |
| Sound | voice about -17 dB, the music / effects bed about -26 dB (~9 dB under the voice, never silent); loudness within +/-1 dB from start to end; mastered -14 LUFS | a steady wall of sound |
| Look | mean brightness 132/255, only 7% dark frames, 25% bright frames, moderate saturation | mostly light, warm, cream daytime rooms; night only for mood scenes |

## 2. Every technique, grouped
### A. Story structure
1. **One hero object carries the whole video: the glass door on floor 7.** It opens the video (0:00) and comes back in about
   20 shots (shots 1, 4, 6-10, 18, 44, 71, 89, 96-97, 108, 121-125, 141-142, 164, 171, 189-193), each time changed: the money
   sign above it counts up, reporters knock, then government arms knock, one more country each time (US -> + Singapore ->
   + Malaysia -> everyone), the glass cracks, and the last shot is everyone at the door.
2. **An escalation badge on the hero object**: a yellow circle with a number (2 people, 3 countries) - the viewer reads the
   story's progress on the door itself.
3. **Callback scenes**: the classroom explainer (shots 33-37, back at 175-176), the cork board (13, 98-99, then the FULL board
   at 160 as a summary), the chat "1,000 GPUs" and the service desk (23-24, back at 181), the first reporter's knock (6, back at 190).
4. **The ending mirrors the opening**: lift 3 -> 7, doors open, the same door, the same reporter knocking (189-193).
5. **Title card built on the hero object**: the logo on the door grows into the title (shot 10).
6. **Dialogue moments are tiny and real-sounding**: "Hello? Megaspeed?", "Is this everyone?" - 1-line scenes inside the story.

### B. How each fact is shown (the "watch on mute" toolkit)
7. **Numbers always sit on a real object**: the sign above the door ($ BILLION), an LED "HOUR 1 -> 4" counter, the miles
   counter on a map route line, a sticky note "ABOUT 136,000 NVIDIA CHIPS", a pie chart inside a printed report, a price tag
   "$17 / DAY", a balance-sheet bar that turns into a building, a chat message typing "998 -> 1,000 GPUs".
8. **Dates are calendars on desks and walls that flip or get torn off** (JAN 1, OCT 2022 -> MAR 2023, NOV 13...), never a
   date card; "2 YEARS / 5 MONTHS" written by hand next to them.
9. **Sources are on screen as small tags**: "BLOOMBERG REPORTED", "ACCORDING TO", "NYT REPORTS", "CBS NEWS REPORTS",
   "AXIOS REPORTS", "US OFFICIALS SAY" - plus "NOT PROVEN IN COURT" and "DENIES ALL ALLEGATIONS" placards (legal safety, trust).
10. **Quotes are cards that type on** with the speaker's name plate (Chris McGuire, Bloomberg's "corporate twin" line).
11. **Documents do the explaining**: certificate of incorporation, company record (age circled), shipping label (BILL TO
    filled, SHIP TO blank), permit form with an empty box, export blacklist scroll, emails on a monitor with a highlighter sweep.
12. **Stamps and pens act on paper**: "NO", "HALTED", "SHIPPED", "NONE", "CLEARED", "INACCURATE" circled by a pen.
13. **Comparisons side by side**: trade records vs the letter to Washington, two shopfronts (Megaspeed | Shanghai twin).

### C. Metaphors and gags (abstract idea -> physical scene)
14. Renting chips = a gym treadmill tagged "PROPERTY OF THE GYM" (25).
15. Shell company = a real sea shell on a Caribbean island with a "SOLD" sign (47-48).
16. Huge demand = a queue that wraps around the planet (27-28).
17. Export rule + loophole = a teacher drawing on a chalkboard (33-37).
18. Trade war = a storm with flying debris outside the office window (112-119).
19. Not enough evidence = scales of justice: STATEMENT vs PROOF (131).
20. Collateral = a server rack in chains with a padlock (40).
21. Registered address = a wall of mailboxes, one bursts with cash (45, 57).
22. Corporate structure = a family tree of picture frames with a mascot bird (52); org chart with the boss's photo vanishing (51, 167).
23. Box gag: the "SERVER" box holds a red sports car (83). "WILL GET BACK" sticky notes pile up (140). "DAILY LOCAL NEWS" (70).

### D. Characters
24. Simple bean bodies, stick limbs, dot eyes; hair often hides the eyes; emotions by mouth + brows + sweat drops.
25. **Seen from behind / over the shoulder** a lot (reporters, crowds, officials) - cheap, cinematic, and no face to animate.
26. **Hands-only inserts**: a reporter's arm with a mic, a hand with a keycard, **government arms with flag-coloured sleeves**
    knocking on the door (US blue with stars, Singapore red, Malaysia stripes) - a country = an arm.
27. **Companies personified**: Alibaba as an orange robot, a company as a walking building with a money bag, SwiftData as a
    purple bird, AIVRES / INSPUR as robots with flag sleeves.
28. Real people (Jensen Huang, officials) as caricatures only at key moments; unknown people (Alice Huang) as a **faceless
    black silhouette with a name tag**.

### E. Camera and editing
29. **Every shot moves**: a slow push in (66%) or pull out (25%) under everything.
30. **Hard cuts on sentence ends**; the next shot is already moving. No dissolves.
31. **Cut-ins inside one place**: wide -> medium -> close -> reaction (shot / reverse-shot) instead of jumping to a new place.
32. **Through-object moves happen INSIDE long shots** (3-14 s), not as transition effects: through the door into the corridor
    (1), into the crate maze (18), magnifier into an office (44), laptop -> map -> tilted 3D map floor where reporters walk (59),
    through the door into the data hall with motion blur (71), photo tossed aside -> corridor -> door -> dark warehouse (80-81),
    door opening onto Shanghai (89), pull back from the door to a dot on the map (171).
33. **The map becomes a floor**: the camera tilts the flat map into 3D and characters walk across countries (59).
34. **Split screen** for a phone call between two countries (139); a panel montage for callbacks (181).
35. **Rack focus** from a blurred foreground to the speaker (16); **match cut** on the key fob (16 -> 17).
36. **Special transitions, used rarely**: comic impact frames (1 inverted black/white frame with speed lines) on each knock
    (121-125), lightning flash frames (113-118), one whip blur (141), one glare wipe (2-3), a glass crack (142).

### F. Places
37. Real local places, specific and detailed: a Singapore hawker centre (KOPI / CHICKEN RICE / LAKSA), shophouse shutters
    (TYRES / TRADING / LAUNDRY), a building tenant board, a co-working "HOT DESKS" room, a customs checkpoint, the Shanghai
    skyline with the Oriental Pearl Tower, a Senate hearing room, a Malaysian minister's podium, a hot-desk price tag.
38. Mostly light, warm daytime rooms (cream walls, wood desks, soft vignette); night for data halls, newsroom, storm, TV.

### G. Text and labels
39. One handwritten marker font for every label (tags on strings, place names in a corner, handwritten "2 YEARS").
40. Tags are small white cards on strings or pinned paper; red stamps; yellow sticky notes; never a big text slide.

## 3. The 14 biggest camera moves (from the optical-flow measurement)
71 (3:58, door -> data hall), 1 (0:00, door -> corridor), 73 (4:04, robots), 18 (0:46, door -> crate maze -> storefront),
44 (2:11, door -> magnifier -> office), 45 (2:22, mailboxes), 28 (1:27, queue around the globe), 11 (0:24, Nvidia trucks),
59 (3:14, laptop -> map -> map floor), 91 (5:16, Shanghai data hall), 2 (0:03, facade whip), 187 (10:21, hearing),
94 (5:35, courtroom), 83 (4:44, box opens).

## 4. What this means for us (to discuss - nothing built yet)
| # | Their way | Ours today | Proposal for our engine |
|---|---|---|---|
| 1 | Narration almost non-stop (10 pauses > 0.35 s) | 0.26 s gap after every line + 0.3 s lead per shot + holds | Shorter gaps (about 0.1 s) inside a chapter; holds only at reveals |
| 2 | One shot per sentence, cut at the sentence end | shots per line, many transition effects | Plan 1 shot per sentence; hard cut on the sentence end |
| 3 | 92% hard cuts, 0 crossfades; through-object moves inside long shots | `transitions.auto` with many types; engine3d hand-overs use blur dissolves | Make hard cuts the default; keep through-object moves as in-shot camera paths; keep 1-2 special effects (impact frame, whip) for real hits |
| 4 | Every shot pushes in or pulls out slowly | most shots move, some locked | Default slow push on every shot in both engines |
| 5 | Something changes every ~0.7 s inside a shot | about every 3 s (our beat rule) | Many micro-actions per shot (tags pop, stamps, pens write, calendars flip) - cheap motion, not new places |
| 6 | Hero object returns ~20 times with an escalation badge | callbacks 1-2 times | Pick the hero object in the script step; plan 10+ returns, each changed, with a count badge |
| 7 | Source tags + "NOT PROVEN" placards on screen | sources only in the description | Add small source tags ("DOJ SAYS", "WSJ REPORTED") - fits our allegation rules |
| 8 | Countries = arms with flag sleeves; companies = robots / mascots; unknown people = silhouettes | locked cast + roles only | New asset types: flag-sleeve arms, company mascots (in our style) |
| 9 | Explainers happen in a scene (classroom chalkboard) and come back | stages / cards | A recurring explainer scene per video (chalkboard, whiteboard) instead of text stages |
| 10 | Light daytime palette, night only for mood | navy night is our brand default | Owner's call: keep navy brand, but use more day scenes for ordinary life |
| 11 | Map turns into a 3D floor characters walk on | flat 2D maps | engine3d: map plane + walking cast (easy in 3D) |
| 12 | Sound bed ~9 dB under the voice, steady +/-1 dB | music ducks, quieter beds | Raise the bed a little, keep it constant (our -14 LUFS stays) |

## 5. Shot-by-shot log (all 193 shots; camera = measured by optical flow; "said" = the narration during the shot)
| # | Time | Sec | Camera | What is shown / technique | Said |
|---|---|---|---|---|---|
| 1 | 0:00.0 | 3.0 | pull out | HERO DOOR (floor 7) close-up, then the camera travels back through it into the long corridor (through-object, in-shot) | This is an office, seventh floor, a glass |
| 2 | 0:03.0 | 0.5 | pull out | whip into the glass facade of the tower, lit windows (0.5 s bridge shot) | tower |
| 3 | 0:03.5 | 1.6 | pull out | Singapore skyline at sunset, the tower highlighted, light glare sweeps across; place name handwritten in the corner | in the middle of Singapore. The |
| 4 | 0:05.1 | 5.8 | push in | HERO DOOR: sign above it counts $0.5 -> $4.8 BILLION while boxes fill the glass behind it; calendar JAN 1 on the side table (number + date ON objects) | company behind this door bought more than $4.8 billion of NVIDIA's best AI equipment in about |
| 5 | 0:10.9 | 1.1 | push in | insert: desk calendar flips month by month, white tag '2 YEARS' | two years. When |
| 6 | 0:11.9 | 3.2 | pull out | reporter with a PRESS / STRAITS TIMES tag walks to the door and knocks (dialogue line 'Hello? Megaspeed?') | the Straits Times came to visit, the door was locked. |
| 7 | 0:15.2 | 1.8 | push in | over-the-shoulder close-up of the knock, from behind | Hello? Megaspeed? When |
| 8 | 0:17.0 | 3.4 | push in | second reporter (NEW YORK TIMES tag) knocks -> cut inside: office floor with a yellow '2' count badge (2 people) | the New York Times came on a workday, it found two people. |
| 9 | 0:20.4 | 1.3 | push in | cut-in: reporter looks around the near-empty office (dialogue 'Is this everyone?') | Is this everyone? The |
| 10 | 0:21.7 | 2.5 | push in | HERO DOOR glows teal, the logo grows into the MEGASPEED title (title card built ON the hero object) | company is called Mega Speed. It's one of NVIDIA's |
| 11 | 0:24.1 | 2.8 | pull out | NVIDIA building with a giant chip screen, trucks loading boxes, world map with a red X on the wall | NVIDIA's biggest customers outside America. |
| 12 | 0:27.0 | 2.6 | push in | map: magnifying glass searches, yellow count badge 1 -> 3 countries | under investigation in three countries. |
| 13 | 0:29.6 | 5.1 | push in | cork board: Nvidia chip, CEO photo, three flags, red strings converge on the MEGASPEED card; slow push in | And it sits at the center of the scandal that just ended Jensen Huang's time running Nvidia. |
| 14 | 0:34.7 | 5.4 | pull out | scale gag: pyramid of boxes with two tiny people, pull back to the '$5 BILLION' tag on top | So, what does a company with two people in the office do with $5 billion of chips? |
| 15 | 0:40.1 | 1.8 | push in | real local place: Singapore hawker centre (KOPI / CHICKEN RICE / LAKSA stalls), two characters at a table | Sell them? |
| 16 | 0:41.9 | 1.3 | pull out | rack focus from a blurred foreground to the speaker; a Megaspeed key fob lies on the table | Rent them. Rent |
| 17 | 0:43.2 | 2.7 | push in | MATCH CUT on the key fob: top-down desk, keys + luggage tag 'TO: ___', a pen writes | them to who? That's the whole story. So, |
| 18 | 0:45.9 | 8.0 | pull out | HERO DOOR opens, the camera goes through into a top-down maze of crates, then to the MEGASPEED CLOUD storefront with $/hr price tags (8 s, one move) | So let's knock knock every on every door Megaspeed has. There are a lot of them, and almos... |
| 19 | 0:53.9 | 2.6 | push in | certificate of incorporation slides onto a wooden desk, a rubber stamp, a cloud icon pops (company's birth on paper) | paper, Megaspeed is a cloud company. It |
| 20 | 0:56.4 | 3.8 | pull out | data-centre aisle, technician walks, hanging tag 'SOUTHEAST ASIA' | buys AI chips, racks them up in data centers in Southeast Asia, and |
| 21 | 1:00.3 | 2.2 | push in | red LED counter 'HOUR 1 -> 4' with 'HIRED / PER HOUR' (renting by the hour, counter on an object) | out the computing power by the hour. The |
| 22 | 1:02.5 | 4.4 | pull out | exclusive laptop on a pedestal behind a velvet rope; log-in -> dashboard; map strip with pins below | customer never touches the hardware. They log in from wherever they are. I |
| 23 | 1:06.9 | 2.2 | push in | dark room, silhouette customer at a laptop; chat 'I need 998 -> 1,000 GPUs' (number types up in the chat) | need a thousand GPUs. |
| 24 | 1:09.1 | 2.9 | push in | customer-service desk; through the window day turns to night (time passing shown in the window) | Starting Starting tonight. tonight, you won't even see them. Think |
| 25 | 1:12.0 | 4.6 | push in | METAPHOR: 24/7 gym, a guy walks on a treadmill holding a chip tagged 'PROPERTY OF THE GYM' (renting, not owning) | of a gym membership. You never own the treadmill, you just show up and run. Plenty |
| 26 | 1:16.5 | 3.5 | pull out | street of fictional cloud shops (STRATO CLOUD, CIRRUS COMPUTE, NIMBUS, CUMULUS) + green 'LEGAL' check sign | Plenty of companies rent chips this way, and it's perfectly legal. Megaspeed |
| 27 | 1:20.0 | 6.6 | push in | queue of people and a robot outside NVIDIA; camera pulls back to show how long it is | just had a better spot in line than most. It was an official NVIDIA cloud partner, near th... |
| 28 | 1:26.6 | 2.2 | pull out | scale exaggeration: the queue wraps around the whole globe | AI lab on Earth is standing in. |
| 29 | 1:28.8 | 0.6 | push in | queue close-up (0.6 s) | And who was renting |
| 30 | 1:29.4 | 1.3 | push in | spotlight from above picks people out of the queue | mattered. |
| 31 | 1:30.8 | 5.3 | push in | map: red 'OCT 2022' stamp, a striped EXPORT BAN boom barrier between US and China, China fills red, sticky note 'BEST AI CHIPS: NO SALE' | October 2022, America America has banned sales of its best AI chips to China. The |
| 32 | 1:36.1 | 4.1 | push in | chip locked in a glass case on a plinth, calendar 2022 -> 2024, dotted line from the chip to a remote laptop (the loophole) | ban covers the chip. For years, it didn't cover the login. |
| 33 | 1:40.2 | 2.3 | push in | EXPLAINER AS A SCENE: classroom, teacher draws chip -> X -> CHINA on a chalkboard, student raises a hand | So China can't buy the chip. |
| 34 | 1:42.5 | 1.2 | push in | cut-in on the teacher at the board | Right. But it |
| 35 | 1:43.7 | 2.3 | push in | teacher draws the dotted loophole around the X | can rent it? |
| 36 | 1:46.0 | 2.8 | push in | teacher writes 'FOR YEARS' | From next door. For years, yes. |
| 37 | 1:48.8 | 0.9 | push in | close-up teacher reaction (0.9 s) | Megaspeed's |
| 38 | 1:49.6 | 5.7 | pull out | COMPANY PERSONIFIED: Alibaba = orange robot at the Megaspeed desk, logs in, papers pile up | biggest customer, according to several reports, was Alibaba, the Chinese tech giant. It. And |
| 39 | 1:55.4 | 6.5 | push in | company as a walking building character with a money bag at a bank; calendar MAY -> JUNE 2024; SPEEDMATRIX logo appears | June in June 2024, an Alibaba company in Singapore lent money to Megaspeed's Malaysian arm... |
| 40 | 2:01.9 | 3.4 | pull out | server rack wrapped in a chain + padlock, an orange hand reaches for it (collateral) | Speed Matrix put up its entire business as security. |
| 41 | 2:05.3 | 2.7 | push in | loans desk: card handed over, banker stamps it | Who's your biggest customer? Alibaba. |
| 42 | 2:08.0 | 1.7 | push in | banker reading a ledger | And who lent you the money? |
| 43 | 2:09.7 | 1.5 | push in | loan paper slid across the desk | Also, Alibaba. |
| 44 | 2:11.3 | 11.0 | push in | HERO DOOR (floor 7) -> a magnifying glass pushes in on the office '7ROAD INTERNATIONAL' -> wall map with the location (11 s, one move) | 2 is the family tree. Megaspeed didn't start out renting chips. In 2015, it was 7-Road Int... |
| 45 | 2:22.2 | 1.9 | push in | wall of mailboxes, push in to the '7ROAD INTL' box (registered address) | a game studio's mailbox. |
| 46 | 2:24.1 | 3.5 | pull out | calendar OCT 2022 torn off -> MAR 2023, handwritten '1 MONTH', '5 MONTHS' | In March 2023, five months after the chip ban, a |
| 47 | 2:27.6 | 3.4 | push in | PUN: island beach (British Virgin Islands), a SEA SHELL with a 'SOLD 7ROAD INTL' sign (shell company) | shell company in the British Virgin Islands bought that mailbox. |
| 48 | 2:31.0 | 5.8 | push in | the shell plaque 'HUANG LE LIMITED' -> the name fades -> faceless silhouette tagged 'ALICE HUANG' | The shell was called Huang Le Limited. Huang Le is the Chinese name of a woman called Alic... |
| 49 | 2:36.8 | 3.4 | push in | same office front, the sign swaps 7ROAD INTERNATIONAL -> MEGASPEED (rename shown ON the object), 'MANAGING DIRECTOR' plate on an empty chair | The game branch became Mega Speed, and she became its managing director. |
| 50 | 2:40.2 | 0.7 | pull out | oval frame on wires spins like a coin: 7Road logo -> Megaspeed logo (0.7 s flip) | By |
| 51 | 2:40.9 | 3.9 | pull out | org chart 'TOP JOB' on a cork board, the boss's photo disappears, calendar NOV -> DEC 2023, 'ON PAPER' | By end end that that year, she'd stepped away from the top job, on paper. Mega |
| 52 | 2:44.8 | 4.8 | push in | corporate family tree of picture frames, a purple bird mascot (SwiftData) lands, 'INCORPORATED' checklist | Speed was sold to a company called Swift Data, which had existed for only a few weeks. Its |
| 53 | 2:49.6 | 3.6 | tilt/crane up | map: SwiftData pin -> Shanghai turns purple, building grid with '?', 'REPORTED' tag | owner and only director reportedly lives in Shanghai, and |
| 54 | 2:53.2 | 5.6 | pull out | office: door -> SwiftData desk, 'SENIOR MANAGER' plate, desks 'BUYING / RAISING', cart with chips and a money bag | Alice Huang stayed on at Swift Data as a senior manager in charge of buying chips and rais... |
| 55 | 2:58.8 | 4.2 | push in | COMPANY REGISTRY counter with book shelves, clerk holds a 'SOLD' paper | So she sold the company, then went to work for the buyer? |
| 56 | 3:03.0 | 1.4 | push in | man at the registry with an invoice | Buying the chips. Then |
| 57 | 3:04.4 | 1.6 | push in | the Megaspeed mailbox bursts open with cash | the the money showed up. |
| 58 | 3:06.0 | 8.4 | pull out | BALANCE SHEET: $33 MILLION bar is drawn, then the chart becomes a building growing '90x' in '1 YEAR' | In 2024, Megaspeed's balance sheet went from $33 million to $3 billion. That's 90 times bi... |
| 59 | 3:14.3 | 13.9 | pull out | LinkedIn-style profile 'EMPLOYEES 2-10' on a laptop -> camera flies into the map -> the map tilts into a 3D floor and reporters with PRESS badges walk across Southeast Asia (13.9 s, one move) | LinkedIn, it went from two to 10 employees to somewhere between 200 and 500. It opened com... |
| 60 | 3:28.2 | 3.6 | push in | shipping record over the map, a highlighter marks the ADDRESS line | In Malaysia, the address on Speed Matrix's shipping records led to a rundown |
| 61 | 3:31.8 | 3.2 | pull out | row of shuttered shops TYRES / TRADING / LAUNDRY, reporter walks past | storefront outside Kuala Lumpur. |
| 62 | 3:35.0 | 1.6 | push in | the TRADING sign hangs crooked, a letter drops off (gag) | Hello? Megaspeed? |
| 63 | 3:36.6 | 4.6 | push in | building tenant board 'TENANTS LEVEL 1, SYDNEY' fills with names, MEGASPEED highlighted | In Sydney, the Australian company shares a floor with about 40 other businesses. ABC |
| 64 | 3:41.2 | 3.9 | push in | HOT DESKS co-working room, reporter (ABC NEWS) at a desk with a '$17 / DAY' price tag | News found desks in that building for $17 a day. Its |
| 65 | 3:45.1 | 2.6 | push in | COMPANY RECORD card on a desk, pen writes 'AGE 29' in a red circle, name redacted | listed director is 29 years old, and he runs |
| 66 | 3:47.7 | 1.0 | push in | newsstand (1 s establishing) | a newsstand more |
| 67 | 3:48.7 | 1.8 | still/locked | Australia map: dotted route with a miles counter on it 0 -> 389 -> 400+ MILES | than 400 miles away. His |
| 68 | 3:50.5 | 3.1 | pull out | door-step interview: only the reporter's arm + ABC mic enters the frame | father father told ABC he'd never heard of Megaspeed. The |
| 69 | 3:53.6 | 2.9 | push in | newsroom at night, editor holds a 'BILLION-DOLLAR CHIP COMPANY' paper, reporter from behind | director of a billion-dollar chip company sells |
| 70 | 3:56.4 | 1.5 | push in | reporter + editor, paper 'DAILY LOCAL NEWS' (headline joke) | sells newspapers. Door |
| 71 | 3:57.9 | 3.2 | push in | HERO DOOR opens, motion-blurred push straight through into a data hall (3.2 s) | 4 is the one that matters: the data hall. Most |
| 72 | 4:01.1 | 3.1 | pull out | NVIDIA chip -> dashed line -> MEGASPEED box, red X, a cable snakes around it | of Mega Speed's chips didn't come straight from NVIDIA, |
| 73 | 4:04.2 | 6.6 | pull out | companies as robots: arm with a US-flag sleeve (AIVRES) lifts a server, blue robot with a China flag (INSPUR) takes it | they came already packed inside finished servers sold through Avris, the American arm of t... |
| 74 | 4:10.8 | 5.9 | push in | customs records on a desk + map, sticky note 'ABOUT 136,000 NVIDIA CHIPS', chip pile | Reporting on customs records in Malaysia and Indonesia Indonesia counts about about 136,00... |
| 75 | 4:16.8 | 2.4 | push in | chips line up in a grid, progress bar to 'HALF', 'NEW BLACKWELL' badge | more than half of them the newest Blackwell kind. |
| 76 | 4:19.2 | 4.5 | push in | customs checkpoint at night: truck with boxes passes a boom barrier, week calendars 1-6 flip, 'SPRING 2025' tag | Most of them landed in a six-week rush in the spring of 2025. |
| 77 | 4:23.7 | 1.5 | pull out | customs officer with a tally board 'LORRIES IN', stamps 'CLEARED' | Another truck? |
| 78 | 4:25.2 | 1.5 | push in | truck driver waves, tally '3RD TODAY' | Third one today. Those |
| 79 | 4:26.7 | 3.7 | pull out | instant photo of a data hall on a desk, tag 'MALAYSIA + INDONESIA' | chips are supposed to be humming away in Malaysia and Indonesia. |
| 80 | 4:30.4 | 7.1 | pull out | the photo is tossed aside -> corridor, inspector walks, wall calendar AUG -> SEP, he opens the MEGASPEED door, push into the dark (7.1 s) | But back in September 2024, an official from the U.S. Commerce Department walked into a me... |
| 81 | 4:37.4 | 4.0 | pull out | dark warehouse, the lights switch on row by row, crane up to a bird's-eye view of the boxes | found a lot of very expensive servers that weren't humming at all. They're |
| 82 | 4:41.4 | 2.2 | push in | inspector next to a box '$$$ SERVER THIS SIDE UP' | still in the crates. Not |
| 83 | 4:43.6 | 4.6 | push in | tape cut, box opens: a red sports car inside (gag), then 'SHIPPED' stamp + a dust puff (empty) | plugged in yet. That's a sports car that never leaves the box it was shipped in. Later, |
| 84 | 4:48.2 | 6.5 | pan/track right | aisle of boxes, hanging tag 'BLOOMBERG REPORTED', sign 'AUDIT COUNT: A FEW THOUSAND', door 'LATEST CHIPS' | Bloomberg reported: NVIDIA's own auditors came to look and found only a few thousand of th... |
| 85 | 4:54.7 | 7.9 | push in | two documents side by side: TRADE RECORDS book vs letter 'TO WASHINGTON ~50,000', red dotted 'UNDERCOUNTED' line | by Bloomberg's reading of trade records, the numbers NVIDIA gave Washington undercounted i... |
| 86 | 5:02.6 | 1.5 | push in | inspector counts with a clicker, speech bubbles 41, 42 | 42. |
| 87 | 5:04.0 | 1.6 | push in | inspector and the Megaspeed rep, bubble '42' | Is that all of them? |
| 88 | 5:05.6 | 1.2 | push in | over-the-shoulder reaction close-up | You tell me. |
| 89 | 5:06.9 | 2.0 | push in | HERO DOOR opens onto the Shanghai skyline at night (Oriental Pearl Tower), 'SHANGHAI' (door to another city) | 5 is in Shanghai. According |
| 90 | 5:08.9 | 7.4 | push in | night street: truck + glowing storefront, silhouette 'FOUNDER: ALICE HUANG', tags 'BLOOMBERG / ACCORDING TO', sign 'ABOUT ~$100 MILLION' | to Bloomberg, a company Alice Huang founded installed servers worth more than 700 million ... |
| 91 | 5:16.3 | 3.1 | push in | data hall with a calendar 2023 -> 2024, hanging tag 'SHANGHAI' | an AI data center in Shanghai in 2024. Bloomberg |
| 92 | 5:19.4 | 6.2 | pull out | two shopfronts side by side MEGASPEED | SHANGHAI, a quote sign above: 'something of Megaspeed's Chinese corporate twin' (Bloomberg) | called another Shanghai firm with top NVIDIA chips Chips, something. something of Mega Spe... |
| 93 | 5:25.6 | 9.3 | pull out | map: chains of green chips flow from Singapore to China, '240,000 CHIPS', SHELL CO boxes, 'CBS NEWS REPORTS / AMERICAN INVESTIGATORS SAY' tags | CBS News reports that American investigators say Alice Huang used industry contacts and sh... |
| 94 | 5:34.9 | 4.1 | push in | empty courtroom, placard 'NOT PROVEN IN COURT', statement 'DENIES ALL ALLEGATIONS' | None of that has been proven in court. Megaspeed denies all of it. |
| 95 | 5:39.0 | 6.7 | push in | press conference: podium with Megaspeed logo wall, crowd heads from behind, push in | There has been no evidence of any violations concerning the illicit transfer of chips or a... |
| 96 | 5:45.7 | 4.8 | push in | HERO DOOR: yellow badge '3', two arms with US-flag sleeves reach in and knock | So who's knocking now? Three countries, and they didn't all knock at once. America |
| 97 | 5:50.5 | 3.0 | push in | close-up of the fists knocking | knocked first, and quietly. Commerce's |
| 98 | 5:53.5 | 5.4 | push in | US COMMERCE door -> 'BUREAU OF INDUSTRY AND SECURITY / EXPORT POLICE' badge -> investigator at a cork board '2024' | export police, the Bureau of Industry and Security, started looking in 2024. |
| 99 | 5:58.9 | 1.7 | push in | cork-board photo of the boxes, note 'SEPT 2024' pinned | That's the visit with the crates. |
| 100 | 6:00.6 | 8.8 | push in | monitor 'CASE INBOX', email from NVIDIA's top lawyer, 'NYT REPORTS' tag, highlighted 'MEETING ABOUT THE CASE', calendar JUL -> AUG 2025 | Then, in August 2025, the New York Times reports, NVIDIA's top lawyer, Tim Teeter, emailed... |
| 101 | 6:09.4 | 2.8 | push in | the email fills the screen, text types on, a highlighter sweeps 'a senior Commerce official has agreed to it' | wrote that a senior commerce official had agreed to it. NVIDIA's |
| 102 | 6:12.2 | 2.5 | push in | two officials at a desk, one on the phone, coffee steam | lawyer wants a meeting. |
| 103 | 6:14.8 | 1.9 | push in | close-up official on the phone, reaction | our case? Then |
| 104 | 6:16.7 | 2.6 | push in | wide two-shot again | the boss can tell us. Send it upstairs. The |
| 105 | 6:19.3 | 1.8 | push in | printed mail, a rubber stamp slams 'NO' | investigators said no. |
| 106 | 6:21.1 | 6.8 | push in | case folder NOV -> DEC 2025, 'TIMES REPORTS', investigator walks into the bright JUSTICE DEPARTMENT doorway | But by the end of 2025, the Times reports, the commerce inquiry had been halted and the ca... |
| 107 | 6:27.9 | 2.2 | push in | folder stamped 'HALTED' + red tag 'CRIMINAL INVESTIGATION' | where it's now a criminal investigation. NVIDIA |
| 108 | 6:30.1 | 6.6 | push in | 'NVIDIA SAYS' statement card on the glass -> HERO DOOR, the US arm still knocking (callback) | says it routinely Routinely talks to talks to officials, and its lawyer knew nothing about... |
| 109 | 6:36.7 | 3.6 | push in | EXPORT BLACKLIST scroll of (fictional) names, a pen moves down, MEGASPEED entry highlighted | Megaspeed has never been put on America's export blacklist. Axios |
| 110 | 6:40.4 | 3.1 | pull out | 'AXIOS REPORTS': an official seen from behind signs at a desk, sticky-note tally | reports that President Trump approved action on the case |
| 111 | 6:43.5 | 2.8 | push in | 'ACTION: MEGASPEED CASE' folder signed APPROVED, tally 1 -> 3, red 'NOV 5' stamp | three times, most recently on November 5th, and |
| 112 | 6:46.2 | 4.0 | push in | officials at a desk; outside the window a storm full of flying debris labelled 'TRADE WAR' (weather metaphor through the window) | that senior commerce officials held back because they feared a new trade war with China. |
| 113 | 6:50.3 | 0.1 | too short | lightning flash frames on the 'TRADE WAR / CHINA' window |  |
| 114 | 6:50.3 | 0.1 | too short | lightning flash |  |
| 115 | 6:50.4 | 0.5 | pull out | storm window |  |
| 116 | 6:50.9 | 3.7 | push in | aide brings a paper to the official, the storm outside | The president signed it again. And if Beijing Beijing hits |
| 117 | 6:54.6 | 1.0 | locked + things move | close-up official sweating, lightning flashes | hits back? |
| 118 | 6:55.5 | 0.1 | too short | flash frame |  |
| 119 | 6:55.6 | 0.7 | pull out | official sweating (reaction) |  |
| 120 | 6:56.3 | 2.7 | push in | aide files the folder, the drawer closes, label 'SIGNED: 3' | Then it waits. Then it waits. |
| 121 | 6:59.0 | 0.7 | pull out | HERO DOOR: US arm + SINGAPORE arm knock -> IMPACT FRAME (one inverted black/white frame with speed lines) + dust from the frame | Singapore knocked |
| 122 | 6:59.7 | 0.1 | too short | impact frame |  |
| 123 | 6:59.8 | 0.4 | push in | knock + dust | louder. |
| 124 | 7:00.2 | 0.1 | too short | impact frame |  |
| 125 | 7:00.3 | 0.5 | pull out | knock, dust settles | In |
| 126 | 7:00.8 | 4.5 | push in | desk with a Singapore flag, folders pile up, calendar JAN -> FEB 2025, tag 'INVESTIGATIONS' | February 2025, it opened investigations into several companies over servers |
| 127 | 7:05.2 | 3.7 | pull out | map of the Malay peninsula, boxes with '?', 'NVIDIA CHIPS?', the region fills yellow | that may have held NVIDIA chips and were shipped on to Malaysia. Megaspeed |
| 128 | 7:08.9 | 1.5 | push in | folders fanned out, a hand picks the Megaspeed one | was one of them. |
| 129 | 7:10.4 | 2.9 | push in | POLICE counter: faceless silhouette with an 'ALICE HUANG' desk tag hands over a passport | That summer, police took Alice Huang's passport and |
| 130 | 7:13.4 | 1.3 | push in | evidence shelf, calendar pages fly JUL -> OCT -> JAN (time passing) | it for months. In |
| 131 | 7:14.7 | 6.5 | push in | scales of justice 'THE LAW': 'STATEMENT' vs 'PROOF', 'NOT ENOUGH EVIDENCE' | February 2026, Singapore Singapore said it hadn't. it hadn't found enough evidence that sh... |
| 132 | 7:21.2 | 2.9 | push in | police counter again, passport handed back | passport and a stern warning. |
| 133 | 7:24.2 | 2.9 | push in | airport gate, departures board 'GATE OPEN / DEPARTED', silhouette with a suitcase, plane outside at sunset | left the country the same day. Singapore has since barred |
| 134 | 7:27.1 | 1.4 | locked + things move | ARRIVALS e-gates, a red light 'NO ENTRY', barrier | her from coming back, |
| 135 | 7:28.5 | 3.5 | push in | DECLARATION form, a pen circles 'ROLE AT MEGASPEED' and writes 'INACCURATE' | saying she gave inaccurate information about her role at Megaspeed. |
| 136 | 7:32.1 | 6.6 | push in | the 'DEAL' paper drops into a 'WIDER CASE' bin, the pile grows 'ABOUT $390 MILLION' | the wider fraud case, five people have been charged over deals worth about $390 million. S... |
| 137 | 7:38.6 | 4.5 | push in | map: red dotted flight line Singapore -> Washington, card 'US SERVER MAKER' | Singapore also asked Washington Washington for help for with. with an American server make... |
| 138 | 7:43.2 | 5.4 | push in | mail slots 'REPLIES / OUT', a Singapore letter quote 'received limited information or assistance' | says that despite repeated requests, it received limited information or assistance. It's |
| 139 | 7:48.6 | 3.8 | push in | SPLIT SCREEN phone call: Singapore officer | Washington official, flags | Singapore. About the servers. We'll get back to you. They |
| 140 | 7:52.4 | 1.8 | push in | officer pins 'WILL GET BACK' sticky notes again and again (gag) | said that last year, too. Malaysia |
| 141 | 7:54.1 | 1.2 | pull out | whip blur -> HERO DOOR, a third arm (MALAYSIA) joins the knocking | Malaysia is the newest |
| 142 | 7:55.3 | 4.2 | push in | knock cracks the glass (star crack), calendar NOV 13 -> CUSTOMS office, Malaysian trade-ministry officer with a letter | knock. On November 13th, its trade ministry said it's working with customs to |
| 143 | 7:59.5 | 3.8 | pan/track right | customs warehouse, boxes 'CHIPS', officer walks to a wall map | check whether chips brought in by Speed Matrix were sent on to another country Country |
| 144 | 8:03.3 | 1.1 | pull out | permit form: GOODS CHIPS, FROM SPEEDMATRIX, TO ?, PERMIT [ empty ] | a permit. a permit. A |
| 145 | 8:04.4 | 2.2 | push in | Malaysian minister at a podium, flag + crest, calendar 'NOV / EARLIER', audience heads | few days earlier, a minister said the government |
| 146 | 8:06.6 | 3.6 | pull out | official beside the book 'LAWS OF MALAYSIA' on an evidence table | hadn't yet seen evidence that Speedmatrix broke Malaysian law. |
| 147 | 8:10.3 | 2.0 | push in | hand taps a Megaspeed keycard -> red light, finger presses the intercom (access denied) | the landlord stopped answering. Bridge |
| 148 | 8:12.3 | 5.3 | pull out | BRIDGE DATA CENTERS building, 'BAIN CAPITAL' on the tower behind, Malaysian flag; the facade opens to show racks | Data Centers, owned by the investment firm Bain Capital, had hosted Megaspeed in Malaysia. In |
| 149 | 8:17.5 | 1.0 | push in | teal data hall, calendar JAN -> FEB, worker by a rack | In February, it |
| 150 | 8:18.6 | 0.7 | pull out | three executives at a table | its lenders that |
| 151 | 8:19.3 | 4.1 | push in | the data hall goes dark rack by rack as the worker pulls the plug | Megaspeed wouldn't be using its space anymore and handed the power to an American |
| 152 | 8:23.4 | 1.5 | pull out | hall lit again, calendar FEB 1 | cloud company instead. |
| 153 | 8:24.9 | 1.3 | push in | lending office, banker hands over a document 'LENDING' | Where's Megaspeed? Gone. |
| 154 | 8:26.2 | 1.8 | push in | executive at a whiteboard, the logo swaps | We have a new tenant. |
| 155 | 8:28.1 | 6.4 | push in | library office, two people at a table, calendar JAN -> SEP, '29', New York Times on the table | For two years, this was a story for trade lawyers. Then, on October 29th, the New York Tim... |
| 156 | 8:34.5 | 7.6 | pull out | New York Times page: 'U.S. intelligence agencies BELIEVED Alice Huang was working for China', photos, two 'HUANG' family trees | intelligence agencies believed Alice Huang was working for China and that she'd grown clos... |
| 157 | 8:42.1 | 2.9 | push in | monitor: email from Jensen Huang to staff -> SENT check | November 8th, Jensen sent a note to his staff: |
| 158 | 8:45.0 | 7.1 | push in | Jensen Huang caricature close-up in the dark, slow push, reaction | I was unfaithful to my wife. My actions hurt her and our children. There is no no excuse f... |
| 159 | 8:52.1 | 3.7 | push in | empty chair with a name plate, a box, tally '1 DAY -> 4 DAYS', NOV 8 | Four days later, he resigned as NVIDIA's chief executive. The |
| 160 | 8:55.8 | 2.4 | push in | the FULL cork board (every photo + string from the video), pan to a '?' note on China (summary callback) | spy part is still unproven. The |
| 161 | 8:58.2 | 2.3 | push in | Attorney General podium 'JUSTICE', a hand takes the paper away | Attorney General said the Justice Department had reached |
| 162 | 9:00.5 | 1.5 | push in | DOJ 'CONCLUSIONS' folder opens: the pages are empty | no conclusions. CNN |
| 163 | 9:02.0 | 4.1 | push in | CNN news desk 'REPORTED', push into the screen with 'intelligence officials', a red laser pointer | reported that some intelligence officials thought the claim went too far, and |
| 164 | 9:06.1 | 8.4 | push in | China foreign-ministry podium (blue wall, flag), then the empty HERO hallway (callback) | China's foreign ministry had a short answer: Pure fabrication out of thin air. Mega Speed ... |
| 165 | 9:14.5 | 2.3 | push in | Megaspeed statement desk, org chart with Alice Huang | She officially left Megaspeed effective August |
| 166 | 9:16.8 | 2.1 | locked + things move | MEGASPEED STATEMENT paper, red marker 'AUG 30, 2025' | 30th, 2025, |
| 167 | 9:18.9 | 2.6 | push in | org chart: Alice Huang's box turns into an empty dashed box | and currently has no role with the company. |
| 168 | 9:21.5 | 3.3 | push in | hand on a document, quote card 'personal and private matters' | It won't comment on her personal and private matters. It's |
| 169 | 9:24.9 | 1.4 | push in | two people with briefcases step into the lift (hero hallway) | hired outside lawyers to |
| 170 | 9:26.3 | 6.1 | push in | three boxes on a dark wall -> newspapers (Straits Times, NYT, Bloomberg, CBS News) -> 'MEGASPEED SAYS: are not supported by verifiable evidence' | run its own investigation and says the reports about its business are not supported by ver... |
| 171 | 9:32.4 | 2.2 | pull out | the HERO DOOR, tiny in an empty white space, the camera pulls back with speed lines until it is a dot on the map of Singapore | the part that's bigger than one company. |
| 172 | 9:34.6 | 2.5 | push in | green NVIDIA QUARTERLY REPORT book, calendar JUNE -> JULY 2025 'QUARTER ENDED' | In the quarter that ended That ended July. in July 2025, |
| 173 | 9:37.1 | 4.2 | push in | report pages: pie chart 'NVIDIA REVENUE 13% -> 22%', a wedge pops out, an invoice 'BILL TO SINGAPORE' goes into a POST box | 22% of NVIDIA's revenue was billed to customers in Singapore. Singapore's |
| 174 | 9:41.3 | 5.2 | tilt/crane down | a tower of invoices 'SINGAPORE' beside a city under construction, clipboard 'TRADE MINISTRY: BILLED ✓ / DELIVERED ☐', stamp '<1% DELIVERED' | own trade ministry says chips actually delivered there were less than 1%. |
| 175 | 9:46.5 | 3.3 | push in | CALLBACK: the classroom again, chalkboard chip -> SINGAPORE -> ? | So the bill goes to Singapore. And the chips? |
| 176 | 9:49.8 | 2.1 | push in | student asks, the teacher holds a 'FRAGILE' parcel | Read the shipping label. |
| 177 | 9:51.9 | 2.7 | push in | SHIPPING LABEL 'BILL TO: SINGAPORE / SHIP TO: (blank)', a gauge needle swings, check mark | Usually, that label points somewhere legal. |
| 178 | 9:54.6 | 3.3 | push in | the label on the map, sticky 'US OFFICIALS SAY', dotted line to China | Sometimes, U.S. officials say it points to China. Chris |
| 179 | 9:57.9 | 2.3 | push in | hearing desk, name plate 'CHRIS McGUIRE, Council on Foreign Relations', empty chair, quote card | Chris McGuire of the Council of the Council on Foreign Relations |
| 180 | 10:00.2 | 5.9 | push in | quote card types on 'A major hub for chip smuggling and export control circumvention' + map with a glowing Southeast-Asia hub | calls Southeast Asia a major hub for chip smuggling and export control circumvention. I |
| 181 | 10:06.1 | 5.1 | push in | CALLBACK montage in panels: the chat '1,000 GPUs', the service desk, the inspector at the door | need a thousand GPUs. Starting tonight, where are you logging in from? |
| 182 | 10:11.2 | 2.6 | pull out | folders slide in one by one: U.S. JUSTICE CRIMINAL, CUSTOMS PERMIT, MEGASPEED REVIEW | Right now, every case is still open. The |
| 183 | 10:13.8 | 2.5 | pull out | arm knocks on the U.S. JUSTICE folder 'CRIMINAL' | Justice Department's criminal investigation, Malaysia's |
| 184 | 10:16.3 | 1.6 | pan/track right | CUSTOMS folder: GPU box with a wax seal | customs check, Megaspeed's |
| 185 | 10:17.9 | 1.6 | pan/track right | REVIEW checklist, a pen ticks boxes, tag 'OPEN' | own review. |
| 186 | 10:19.5 | 1.5 | push in | SENATE BANKING COMMITTEE hearing room | The Senate Banking Committee has asked |
| 187 | 10:21.0 | 5.7 | pull out | name plates 'JENSEN HUANG', hearing card DEC 1 -> DEC 3 -> DEC 10, 'HOWARD LUTNICK, Commerce Secretary' | Jensen Jensen Huang Huang to. to testify on December 3rd and Commerce Secretary Howard Lut... |
| 188 | 10:26.7 | 2.8 | push in | Megaspeed folder 'CHARGES: ____' -> stamp 'NONE' | itself hasn't been charged with anything, |
| 189 | 10:29.6 | 2.6 | push in | ENDING CALLBACK: lift indicator 3 -> 7, the doors open on the HERO DOOR (same as the opening) | brings us back to the seventh floor. |
| 190 | 10:32.1 | 1.8 | push in | the first reporter knocks again (callback of shot 6) | Hello, Megaspeed? |
| 191 | 10:33.9 | 1.5 | locked + things move | door close-up | Nobody's answering yet, but |
| 192 | 10:35.5 | 1.3 | pull out | arms from every side knock | for the first time, everybody's |
| 193 | 10:36.7 | 1.6 | pull out | final frame: everyone at the door (reporters, government arms, a gavel), dims to the end | knocking. |