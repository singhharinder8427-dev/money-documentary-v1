# Asset plan - The Race for the Ocean Floor (step 3, 30 Nov 2026)

Script locked by the owner ("great script", 30 Nov). REUSE = already LOCKED in ASSET_LIBRARY.md. NEW = to build in our style
(real-colour night look, CLAUDE.md 3d), preview with a character in front, owner approves, then lock + library row.

## 1. Characters
| On screen | Lines | Plan |
|---|---|---|
| Donald Trump (REAL) | CH3 signs the order (no speech) | REUSE `trump` |
| Andrew Sweetman (REAL) | TWIST, lower third "Andrew Sweetman", "Marine scientist" | NEW real character from reference photos (owner's choice: build him, or show only his lab + name tag) |
| THE ANALYST | hook, CH2, CH3 | REUSE `analyst` |
| THE DIPLOMAT | hook, CH3 | REUSE `director` (suit) + new UN-style lanyard - or NEW |
| THE CLERK | CH1, CH3 | REUSE `clerk` |
| THE REPORTER | CH2 | REUSE `reporter2` |
| THE GEOLOGIST | CH1, on the research ship | NEW: navy work jacket, gold hard hat, safety glasses, holds a nodule |
| THE ENGINEER + THE SECOND ENGINEER | CH2, ship control room | NEW pair: navy coveralls, headset, China Minmetals chest badge (company colours) |
| THE DELEGATE | CH3, ISA hall | NEW: dark suit, Nauru flag lapel pin, delegate badge (no costume clichés) |
| THE SCIENTIST + THE SECOND SCIENTIST | TWIST, CH4 | NEW pair: white lab coats, glasses; female voice for THE SCIENTIST |
| THE EXECUTIVE | TWIST | REUSE `ceo` with a TMC chest badge (kit `chest=`) |
| THE BUYER + THE DEALER | CH4, car showroom | REUSE `saver` (buyer) + `manager` (dealer) |

## 2. Places (all NEW unless marked)
| Place | Used in | Notes |
|---|---|---|
| Abyssal seabed - nodule field (CCZ) | hook, CH1, CH2, TWIST, CH4, END | THE key set. Night look adapted to the deep: black-navy water instead of sky, halftone dots, drifting "marine snow"; the ONLY light comes from robot / lander lamps (real colours inside their beams). Several angles: wide floor, low close-up, top-down |
| Research / mining ship at sea (night) | CH1, CH2 | side view on dark ocean, A-frame + giant winch, deck lights; China Minmetals livery for CH2 (red flag on mast) |
| Ship control room (night) | CH2 | sonar / positioning screens, headset console |
| ISA assembly hall, Kingston, Jamaica | hook, CH3, CH4 | UN-style hall: blue curved rows, delegate desks with name plates, podium, ISA emblem drawn rough (colours to verify) |
| Nauru from the air (night) | CH3 | small oval island, ring road, coral reef edge, lights of the coast |
| Cobalt refinery, China (night) | CH2 | stacks, tanks, conveyor, sodium lights |
| Marine lab (night) | TWIST, CH4 | lab bench, sample jars, monitor with an oxygen graph |
| Car showroom (DAY look - ordinary life, rule 4a) | CH4 | glass showroom, EV on display |
| Land nickel mine in rainforest (day look, "TMC's view") | CH4 | cleared red-earth pit next to green forest |
| White House north front / Oval Office | CH3 | REUSE `night/white_house`, `night/oval_office` |
| NOAA (part of the Commerce Dept) | CH3, CH4 | REUSE `night/commerce_hq` / `night/commerce_room` (NOAA sits inside Commerce - true) |
| State media TV headline | CH2 | REUSE `night/newsroom` |

## 3. Props
**Metaphor objects (script.json "metaphors") - build first:**
1. **The rock in your hand** - potato-sized black nodule held in a hand; cracks open to show a glowing battery cell; four metal chips pop out (Ni, Co, Mn, Cu with tags).
2. **Depth gauge** - vertical gauge 0 -> 17,500 ft that the camera sinks along; light fades as it drops.
3. **Seabed chessboard** - chessboard lying on the seabed; red (China) and blue (US) pieces, five red pieces placed; a small Nauru piece holding a door.
4. **Oxygen bubble** - bubbles rising from a nodule, a spark of the "battery" inside.

**Story props:**
5. Kunpeng collector (China Minmetals) - tracked seabed collector with lamps + intake; same model in TMC-style colours for the CH4 "mining machine" (sucks up nodules, sediment plume, sound rings).
6. Giant winch drum + cable (Haiwei GD11000 type).
7. Science lander - tripod frame with sensors and a lamp (dark-oxygen scenes, END).
8. Kunpeng legend ink drawing (fish that becomes a bird) - shown in sepia.
9. Two-year timer + emergency lever (CH3).
10. Rule books: UN book + US book; a tower of draft rule books; a rule book with blank pages.
11. Treaty page "common heritage of mankind" (on the `desk` stage).
12. Executive order + pen; TMC application folder; TMC funding letter; lab reports stamped DISPUTED (reuse `props_dc.prop_stamp`).
13. Specimen jar with an unnamed see-through creature + blank specimen cards.
14. Growth ruler + million-year calendar (reuse `anim` calendar).
15. Price tag on a phone and an EV (REUSE `props_ipo.price_tag`).
16. Map: Pacific with the Clarion-Clipperton Zone between Hawaii and Mexico + overlay on a lower-48 map (reuse map tools, new zone shape).
17. Flags: Nauru, Germany, USA (China LOCKED).

**Living background (ambience):** marine snow (drifting particles), sediment plume, small deep-sea animals (sea cucumber, sponge, glass octopus-like shape) - with soft underwater sounds.

## 4. Real company / org marks (rule 3b - check official colours, list in sources.md)
China Minmetals, The Metals Company (TMC), NOAA, International Seabed Authority (ISA). Rough 2D marks drawn fresh in code.

## 5. Build order (proposal)
1. Seabed set + the 4 metaphor props + Kunpeng collector (they carry the most beats).
2. Ship at sea + control room + winch + lander.
3. New characters (geologist, engineers, delegate, scientists, Sweetman if chosen).
4. ISA hall, Nauru, refinery, lab, showroom, nickel mine.
5. Logos, flags, small props, ambience + sounds.
Each batch: preview sheet -> owner approves -> lock + ASSET_LIBRARY.md row -> "save now or later?"
