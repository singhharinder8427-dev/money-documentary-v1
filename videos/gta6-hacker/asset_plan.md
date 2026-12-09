# Asset plan - The GTA 6 Hacker (full video, locked script 9 Dec 2026)

Look: the flat-vector illustration style (CLAUDE.md 3d) built as 2.5D layered sets like the 30 s test (`hk_lib.Set25`), brand
vignette, night + day only. Characters stay exactly as locked. Every new item: research checklist first, one QA still, grounding +
depth-order check, then a row in ASSET_LIBRARY.md as CREATED (Claude).

## 1. Reused from the library (no new work)
| Need (lines) | Library asset |
|---|---|
| Detective's office, evidence board, top-down desk (hook, every chapter end, verdict) | `office25d` + `pin_board`, `hk_video.desk_top` |
| Woolwich Crown Court outside, doors, press (n002, n099-n107) | `hk_places.COURT` |
| Hotel room + streaming stick (n028-n030, n039, n116) | `hk_places.HOTEL` + `stick` |
| Forum page, 90 tiles (n044-n047) | `hk_places.forum` |
| Case file, sentence paper + stamps, judge's hand, cost sheet, instant photo, keyboard | `hk_props` |
| Chat window on a monitor (n010, n032-n034) | stage `monitor` |
| Phone screens: bank code, 999 call, app padlocks (n016, n088, n110) | stage `phone` |
| Wall clock (24-hour ultimatum), steam, blinds, phone blink | `bglife` / `ambience` |
| Calendar flips (2013 -> 2022, four-year wall calendar, n043, n103) | `paper.calendar_page`, Jho Low `prison calendar` |
| Cell + cell door (n054, n087) | Jho Low `flat/jl_cell`, `cell door` |
| Trader + stock ticker board (n050) | cast `trader`, `ambience.ticker` / `paper.ticker_tape` |
| Rockstar statement, doctors' reports, medical report, incident log, charge sheets | `paper.py` helpers (`card` `T` `bars` `stamp` `round_stamp`) |
| Ransom envelope (the empty one), evidence bag, police tape, gavel | `anim` Envelope, `story_assets.paper_trail_props`, Jho Low props |
| Car next to the price tag (n073), walkers, police car + spotlight | `bglife.vehicle`, `anim` Police Car |
| Midnight game store, living-room TVs (launch night, n094-n098) | GTA 6 video `places_hook.STORE`, `places_all.LIVING` (a callback to our last video) |
| Logos: Rockstar R, Take-Two, GTA VI | `flat_gta` rough marks |
| SFX | `assets/sfx` (118) + `engine/audio` |

## 2. New places (flat 2.5D, brand look)
| # | Place | Lines | Research checklist (what makes it recognisable) |
|---|---|---|---|
| P1 | Oxfordshire street at night | n008, n052 | red-brick semi-detached houses, bay windows, white PVC doors, wheelie bins, low brick walls + hedges, a lamp post, one lit upstairs window; police car lights version for the arrest |
| P2 | Teen bedroom (Kurtaj's room) | n009-n010, n024 | single bed, gaming chair, desk with three monitors, RGB strip under the desk, posters, curtains, door with light under it (for the dad shot) |
| P3 | Phone-shop front (BT / EE) | n013-n014 | UK high-street shop, EE teal-and-yellow sign (rough, colours checked), glass front with phone displays, a sale banner |
| P4 | Server room | n014-n015 | rack rows on a raised floor, cold blue LEDs, cable trays, one rack turning red |
| P5 | Uber office, San Francisco (night) | n031-n036 | open plan, black Uber wordmark wall, desks + monitors, a breaker / switch panel (all screens go dark) |
| P6 | Rockstar studio (night) | n037-n042, n049 | rows of desks with dual monitors, concept art on walls, yellow R mark on a glass door, quiet office at night |
| P7 | UK Crown Court room | n059-n067, n100-n101 | royal coat of arms above the bench, judge's raised bench, glass-walled dock, jury box (12 seats), barristers' benches, wood panelling (NOT the US courtroom: no US flag, no gold seal) |
| P8 | Secure hospital corridor + locked door | n068-n069, n082-n083, n085-n086 | long pale corridor, heavy door with a small wire-glass window + keypad, handrail, ward sign with no date, night lighting |
| P9 | Kitchen doorway (dad) | n024 | BUILT AS the bedroom door opening (`hk_places2.door_open`): the dad's silhouette in the lit hall doorway while the son's screens glow - says 'he thought his son was just playing video games' better than a kitchen |

## 3. New characters / looks (kit options, default off; locked looks unchanged)
| # | Who | Notes |
|---|---|---|
| C1 | UK police officer | black peaked cap with the black-and-white chequered band, black stab vest with POLICE, white shirt (variant of cast `officer`) |
| C2 | Crown Court judge | short horsehair wig (new kit `hat_style='wig'`), robe; a female variant (the 2023 judge was a woman; generic role, no name tag) |
| C3 | UK prison officer | white shirt, black tie, epaulettes, key chain (variant of cast `guard`) |
| C4 | Developer (Rockstar / Uber staff) | BUILT as new cast `developer` / `developer2` (the old `engineer` has a Chinese-flag badge) |
| C5 | Doctor | white coat over shirt, lanyard (variant of `scientist`) |
| C6 | Jury, dad, co-defendant, fans | faceless silhouettes (`hk_lib.sil`) |

## 4. New props
| # | Prop | Lines |
|---|---|---|
| R1 | Ransom note (typed, paper.py) + graphics card | n017-n020 |
| R2 | Hijacked phones row (SIM cards fly out) | n015, n080 |
| R3 | Bitcoin treasure chest (full -> empty) + CLAIMED tag | n022-n023, n117 (callback) |
| R4 | Nvidia badge roll (blank employee badges) | n019 |
| R5 | Rough company marks: Samsung, Microsoft, Nvidia, BT, EE, Uber, Revolut (colours from official brand pages, sources.md) | n011, n013, n031-n036, n077-n079 |
| R6 | Bills board pieces: Uber bill, Revolut customer cards, EE phone row | n077-n080, n111-n115 |
| R7 | Brass scales (bills vs a 2005 birth-year card + medical folder) | n101 |
| R8 | Three mini buildings (police, court, hospital) with a coin dropping in | n081, n115 |
| R9 | Stopwatch (0 -> 1:54) | n119 |
| R10 | Trophy (biggest launch) | n097 |
| R11 | Three leak-clip thumbnails (diner, a woman in a cap, neon skyline), flat, no real footage | n046 |
| R12 | Time cards stack, tally sheet, licence two-panel diagram, court diary page | n071, n089, n104, n106 |
| R13 | Trailer screen on a cart (90,000,000 view counter, white) | n056-n063 |

## 5. Metaphor objects (callbacks, `script.json` "metaphors")
The empty ransom envelope (Exhibit 1 -> verdict), the bills board (Exhibit 3 -> verdict), the locked hospital door with no date
(midpoint -> Exhibit 4 unlocks it), the four-year wall calendar (Exhibit 4), the bitcoin chest (full in Exhibit 1 -> empty at the end).

## 6. Build order (owner: "build one by one, QA, fix, repeat")
1. Characters C1-C3, C5 (kit variants + one sheet).
2. Places P1, P2, P8, P7 (the story's anchors), each with a character in front.
3. Places P3-P6, P9.
4. Props R1-R13 + logos R5 (one sheet per batch).
5. ASSET_LIBRARY.md rows, then the beats plan (`beats.md`) and the shots.

## Build status (9 Dec 2026) - ALL ASSETS BUILT, QA'd with a character in front, measured against SCALE_REFERENCE.md
- Characters C1-C5: `engine/cast.py` ukpolice, ukjudge, ukguard, doctor (+ kit: peaked-cap check band, `hat_style='wig'`, `vest_label`); C6 = `sil()`.
  Check still `previews/cast_check.png`.
- Places: `hk_places2.py` STREET (+ `street_life`, `police`), BEDROOM (+ `screens`, `door_open`, `sit_char`), HOSPITAL, CROWN;
  `hk_places3.py` SHOP, SERVER (+ `rack_alert`), UBER (+ `uber_screens`), STUDIO (+ `studio_screens`). Stills `previews/places2_check.png`,
  `previews/places3_check.png`. Measurements are written in each file's docstring.
- Props + logos: `hk_props2.py` R1-R13 (real sizes in the docstring); still `previews/props2_check.png`.
- Deep QA pass (9 Dec 2026, full-size stills): fixed door/bay/window overlaps + garden paths on the street, bins moved to the pavement, police car proportions + windows, bedroom desk clutter off the monitor bases, hospital bench rebuilt (seat depth, legs, backrest), court lectern removed (read as a gavel), cafe chairs removed, server alert on two whole racks, Uber plants clear of the desks, studio desk lamps + headphones redrawn, developers without flag badges, model-building windows + roof coin slots.
