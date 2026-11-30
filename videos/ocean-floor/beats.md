# Visual beats plan (87 lines, 87 beats, one new element every ~3 s)
Fill every beat slot BEFORE coding shots: what NEW element appears, on which word. Same set may stay while elements change;
never the same text stage within 60 s; label props with widgets.tag; metaphors come back changed (callbacks).

**Metaphor objects:** rock = the rock with a battery inside (props_ocean.hand_rock / nodule / battery); miles down = depth gauge (props_ocean.depth_gauge); feet = depth gauge (props_ocean.depth_gauge); race = seabed chessboard, China vs US + Nauru piece (props_ocean.chessboard); contracts = seabed chessboard (props_ocean.chessboard); oxygen = oxygen bubble rising from a rock (props_ocean.bubbles)

## n001 · NARRATOR · 1.5s · 1 beat
> Imagine you're holding a black rock. About the size of a potato.
- show: Imagine, you're, holding, black, rock, size, potato
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); The Second Trader (`cast trader2`); The Scammer (`scammer`); The Judge (`cast judge + kit outfit='robe'`)
- beat 1: 

## n002 · NARRATOR · 1.5s · 1 beat
> It looks like nothing. But crack it open, and there's a battery inside.
- show: looks, nothing, crack, open, there's, battery, inside
- reuse from library: Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); The Scammer (`scammer`); The Professor (`professor`); Ship deck, stern (real-colour night) (`set night/ship_deck`)
- beat 1: 

## n003 · NARRATOR · 1.5s · 1 beat
> Nickel. Cobalt. Manganese. Copper. The metals in your phone and your car.
- show: Cobalt, Manganese, Copper, Nickel, metals, phone
- reuse from library: Four metals (`props_ocean.metal_chips(c, x, y, s, u)`); Walking silhouettes (`silhouettes`); TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); Sounds (`audio page_flips, phone_ring, pickup, footsteps, room_tone`)
- beat 1: 

## n004 · NARRATOR · 1.5s · 1 beat
> More than twenty-one billion tons of them lie three miles down, on the floor of the Pacific.
- show: Pacific, twenty-one, tons, miles, floor
- CALLBACK: miles down -> depth gauge (props_ocean.depth_gauge)
- reuse from library: Trading Floor (night) (`night/trading`); Scam floor (real-colour night) (`set night/scam_floor`); Sales Floor (night) (`night/sales_floor`); Ordinary Office Floor / Startup Workspace / Stock Exchange Exterior / Warehouse (`day/ordinary_office day/startup_workspace day/stock_exchange day/warehouse`)
- beat 1: 

## n005 · NARRATOR · 1.5s · 1 beat
> In November, a Chinese robot went down there. Seventeen thousand five hundred feet.
- show: November, Chinese, Seventeen, robot, went, feet
- widgets: date_tag('November')
- CALLBACK: feet -> depth gauge (props_ocean.depth_gauge)
- beat 1: 

## n006 · ANALYST · 1.5s · 1 beat
> Who gave them permission?
- show: gave, permission
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n007 · DIPLOMAT · 1.5s · 1 beat
> Technically? A UN office in Jamaica.
- show: UN, Jamaica, Technically, office
- widgets: acting change on the line (face + gesture)
- reuse from library: Private Banker's Office / Bank Vault (`night/private_banker night/bank_vault`); Oval Office (real-colour night) (`night/oval_office`); Ordinary Office Floor / Startup Workspace / Stock Exchange Exterior / Warehouse (`day/ordinary_office day/startup_workspace day/stock_exchange day/warehouse`); OpenAI HQ, San Francisco (real-colour night) (`set night/openai_hq`)
- beat 1: 

## n008 · ANALYST · 1.5s · 1 beat
> So... that's a yes?
- show: that's
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n009 · NARRATOR · 1.5s · 1 beat
> America has its own plan to get there. It skips the UN entirely.
- show: UN, America, plan, skips, entirely
- reuse from library: Subscribe-for-next-part card (`anim subscribe_next`)
- beat 1: 

## n010 · NARRATOR · 1.5s · 1 beat
> And scientists say these rocks might be doing something no rock should do.
- show: scientists, rocks, doing, something, rock
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: The Second Scientist (`cast scientist2`); The Scientist (`cast scientist`); Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`)
- beat 1: 

## n011 · NARRATOR · 1.5s · 1 beat
> So who gets to pick it up?
- show: pick
- beat 1: 

## n012 · NARRATOR · 1.5s · 1 beat
> The Clarion-Clipperton Zone. Pacific seafloor between Hawaii and Mexico.
- show: Clarion-Clipperton, Zone, Pacific, Hawaii, Mexico, seafloor
- reuse from library: CCZ map (`props_ocean.ccz_map(c, x, y, s, u, overlay)`)
- beat 1: 

## n013 · NARRATOR · 1.5s · 1 beat
> More than half the size of the lower forty-eight.
- show: half, size, lower, forty-eight
- reuse from library: Cards, counters, stamps, charts, sticky note, document, polaroid, lower third, place tag, money props (`widgets.*`); CCZ map (`props_ocean.ccz_map(c, x, y, s, u, overlay)`)
- beat 1: 

## n014 · NARRATOR · 1.5s · 1 beat
> Pitch black. Near freezing. Crushing pressure.
- show: Near, Crushing, Pitch, black, freezing, pressure
- reuse from library: The Second Trader (`cast trader2`); The Scammer (`scammer`); The Judge (`cast judge + kit outfit='robe'`); The Investor (`investor`)
- beat 1: 

## n015 · NARRATOR · 1.5s · 1 beat
> And the floor is covered in these rocks. Just lying there.
- show: floor, covered, rocks, lying
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Trading Floor (night) (`night/trading`); Scam floor (real-colour night) (`set night/scam_floor`); Sales Floor (night) (`night/sales_floor`); Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`)
- beat 1: 

## n016 · GEOLOGIST · 1.5s · 1 beat
> It's four mines in one rock.
- show: It's, mines, rock
- widgets: acting change on the line (face + gesture)
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Rainforest nickel mine (day look) (`set day/nickel_mine`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n017 · CLERK · 1.5s · 1 beat
> And you just pick it up?
- show: pick
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n018 · GEOLOGIST · 1.5s · 1 beat
> Sure. From three miles down.
- show: Sure, miles
- widgets: acting change on the line (face + gesture)
- CALLBACK: miles down -> depth gauge (props_ocean.depth_gauge)
- beat 1: 

## n019 · NARRATOR · 1.5s · 1 beat
> Here's the strange part. They grow a few millimeters every million years.
- show: Here's, strange, part, grow, millimeters, years
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); The Attorney (`attorney`); Subscribe-for-next-part card (`anim subscribe_next`); Route Map, Port Pulses, Goods-to-Routes (hub with routes) (`engine.explainers`)
- beat 1: 

## n020 · NARRATOR · 1.5s · 1 beat
> The one in your hand is older than humans. By millions of years.
- show: hand, older, humans, millions, years
- reuse from library: Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`); Velvet Chip Display (`props.velvet_display`); Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`)
- beat 1: 

## n021 · NARRATOR · 1.5s · 1 beat
> For decades, nobody bothered. Too deep. Too expensive.
- show: decades, nobody, bothered, deep, expensive
- reuse from library: New York auction room (real-colour night) (`set night/auction`); Deep-sea winch (`props_ocean.winch(c, x, y, s, t, pay, cable)`); Deep seabed, low angle (`set night/seabed_low`); Deep seabed - nodule field (lamp-lit) (`set night/seabed (real_places_ocean.py)`)
- beat 1: 

## n022 · NARRATOR · 1.5s · 1 beat
> Then came electric cars. And a fight over who controls the metals inside them.
- show: came, electric, cars, fight, controls, metals, inside
- reuse from library: The Compliance Officer (`compliance-officer`); TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); Ship control room (real-colour night) (`set night/control_room`); Metal refinery (real-colour night) (`set night/refinery`)
- beat 1: 

## n023 · NARRATOR · 1.5s · 1 beat
> One country saw it coming years ago.
- show: country, coming, years
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`)
- beat 1: 

## n024 · NARRATOR · 1.5s · 1 beat
> That country is China. In November 2026, it ran what state media called its first big mining trial in international waters.
- show: China, November, country, state, media, called, first, mining, trial, international, waters
- widgets: date_tag('November 2026')
- reuse from library: Research / mining ship at sea (real-colour night) (`set night/ship_sea`); The Second Engineer (`cast engineer2`); The Engineer (`cast engineer`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`)
- beat 1: 

## n025 · NARRATOR · 1.5s · 1 beat
> A winch lowers a collector called Kunpeng, named after a giant fish from Chinese legend.
- show: Kunpeng, Chinese, winch, lowers, collector, called, named, giant, fish, legend
- reuse from library: Kunpeng legend scroll (`props_ocean.legend_ink(c, x, y, s, u)`); Kunpeng collector (`props_ocean.collector(c, x, y, s, t, livery, intake, plume)`); Ship deck, stern (real-colour night) (`set night/ship_deck`); Research / mining ship at sea (real-colour night) (`set night/ship_sea`)
- beat 1: 

## n026 · ENGINEER · 1.5s · 1 beat
> Target found.
- show: Target, found
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n027 · SECOND ENGINEER · 1.5s · 1 beat
> Three miles down? In the dark?
- show: miles, dark
- widgets: acting change on the line (face + gesture)
- CALLBACK: miles down -> depth gauge (props_ocean.depth_gauge)
- reuse from library: The Officer (intel) (`intel`); The Judge (`cast judge + kit outfit='robe'`); The Delegate (`cast delegate`); The Banker (`banker`)
- beat 1: 

## n028 · ENGINEER · 1.5s · 1 beat
> Within three feet.
- show: Within, feet
- widgets: acting change on the line (face + gesture)
- CALLBACK: feet -> depth gauge (props_ocean.depth_gauge)
- beat 1: 

## n029 · NARRATOR · 1.5s · 1 beat
> And it almost didn't happen. In 2025, rough seas damaged the machine.
- show: almost, didn't, happen, rough, seas, damaged, machine
- widgets: date_tag('2025')
- reuse from library: TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Prince Group crown (rough) (`logos.prince_crown(c, x, y, h), logos.prince badge`); Nvidia logo (rough 2D) (`props nvidia_logo`)
- beat 1: 

## n030 · NARRATOR · 1.5s · 1 beat
> China told the UN's seabed authority it'd be back next year. It was.
- show: UN's, China, told, seabed, authority, it'd, next, year
- reuse from library: Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); The Second Engineer (`cast engineer2`); The Engineer (`cast engineer`)
- beat 1: 

## n031 · NARRATOR · 1.5s · 1 beat
> China holds five exploration contracts down there. More than any other country.
- show: China, holds, exploration, contracts, country
- CALLBACK: contracts -> seabed chessboard (props_ocean.chessboard)
- reuse from library: Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); The Second Engineer (`cast engineer2`); The Engineer (`cast engineer`); Phone pose always holds a phone (`kit _draw_arm`)
- beat 1: 

## n032 · NARRATOR · 1.5s · 1 beat
> It's also the biggest funder of the authority that hands them out.
- show: It's, biggest, funder, authority, hands
- reuse from library: Velvet Chip Display (`props.velvet_display`); Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Reporter hand microphone (`props_dc.hand_mic(c, x, y, s, rot, arm)`); Reaching hand (sleeve + fingers) (`props velvet_display(hand_k)`)
- beat 1: 

## n033 · REPORTER · 1.5s · 1 beat
> So they're funding the referee?
- show: they're, funding, referee
- widgets: acting change on the line (face + gesture)
- reuse from library: Story documents (`props_ocean.document(c, x, y, s, kind)`)
- beat 1: 

## n034 · ANALYST · 1.5s · 1 beat
> More than anyone else is.
- show: anyone, else
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n035 · NARRATOR · 1.5s · 1 beat
> And China already refines about three-quarters of the world's cobalt.
- show: China, refines, three-quarters, world's, cobalt
- reuse from library: The Second Engineer (`cast engineer2`); The Engineer (`cast engineer`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); Kunpeng collector (`props_ocean.collector(c, x, y, s, t, livery, intake, plume)`)
- beat 1: 

## n036 · NARRATOR · 1.5s · 1 beat
> Control the seabed and the refineries, and you get a say in what your next phone costs.
- show: Control, seabed, refineries, next, phone, costs
- reuse from library: Walking silhouettes (`silhouettes`); The Compliance Officer (`compliance-officer`); Subscribe-for-next-part card (`anim subscribe_next`); Sounds (`audio page_flips, phone_ring, pickup, footsteps, room_tone`)
- beat 1: 

## n037 · NARRATOR · 1.5s · 1 beat
> But the loudest push to start mining came from an island of twelve thousand people.
- show: loudest, push, start, mining, came, island, twelve, people
- reuse from library: Walking silhouettes (`silhouettes`); Research / mining ship at sea (real-colour night) (`set night/ship_sea`); Nauru from the air (real-colour night) (`set night/nauru_air`); Bitcoin mining farm (real-colour night) (`set night/mining_farm`)
- beat 1: 

## n038 · NARRATOR · 1.5s · 1 beat
> The deep seabed belongs to no country.
- show: deep, seabed, belongs, country
- reuse from library: Deep seabed, low angle (`set night/seabed_low`); Deep seabed - nodule field (lamp-lit) (`set night/seabed (real_places_ocean.py)`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); New York auction room (real-colour night) (`set night/auction`)
- beat 1: 

## n039 · NARRATOR · 1.5s · 1 beat
> A UN treaty calls it the common heritage of mankind.
- show: treaty, calls, common, heritage, mankind
- reuse from library: Story documents (`props_ocean.document(c, x, y, s, kind)`); The Call-Center Operator (`call-center-operator`); Sales Floor (night) (`night/sales_floor`); Jail Visiting Room (+call version) / Jail Intake Desk / Cell Corridor (`day/visiting_room day/visiting_room_call day/jail_intake_desk night/cell_corridor`)
- beat 1: 

## n040 · NARRATOR · 1.5s · 1 beat
> To mine it, a company needs a sponsor country that signed that treaty.
- show: mine, company, needs, sponsor, country, signed, treaty
- reuse from library: Audit Memo, Corporate Filing, Signed Contract, Prospectus, Pitch Deck (`story_assets.paper_trail_props`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Rainforest nickel mine (day look) (`set day/nickel_mine`)
- beat 1: 

## n041 · NARRATOR · 1.5s · 1 beat
> Nauru signed it.
- show: Nauru, signed
- reuse from library: The Delegate (`cast delegate`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); Nauru from the air (real-colour night) (`set night/nauru_air`); Kit add-ons (`kit hat_style='hard', headset=True, pin='nauru'; logos cn_flag badge`)
- beat 1: 

## n042 · NARRATOR · 1.5s · 1 beat
> It sponsors a company called The Metals Company, or TMC.
- show: Metals, Company, TMC, sponsors, company, called
- reuse from library: TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); The Diplomat / The Executive (`cast diplomat (director + UN lanyard), executive (CEO + TMC badge)`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`)
- beat 1: 

## n043 · NARRATOR · 1.5s · 1 beat
> June 2021. Nauru pulls an emergency lever, called the two-year rule.
- show: Nauru, pulls, emergency, lever, called, two-year, rule
- widgets: date_tag('June 2021')
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); The Delegate (`cast delegate`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); Rule books / draft tower (`props_ocean.rule_book(...), props_ocean.book_tower(...)`)
- beat 1: 

## n044 · DELEGATE · 1.5s · 1 beat
> Finish the mining rules in two years. Or we apply anyway.
- show: Finish, mining, rules, years, apply, anyway
- widgets: acting change on the line (face + gesture)
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Rule books / draft tower (`props_ocean.rule_book(...), props_ocean.book_tower(...)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Research / mining ship at sea (real-colour night) (`set night/ship_sea`)
- beat 1: 

## n045 · CLERK · 1.5s · 1 beat
> Two years? We've been at this for years.
- show: We've, years
- widgets: acting change on the line (face + gesture)
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`)
- beat 1: 

## n046 · NARRATOR · 1.5s · 1 beat
> Two years passed. The rules weren't done. They still aren't.
- show: years, passed, rules, weren't, aren't
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Rule books / draft tower (`props_ocean.rule_book(...), props_ocean.book_tower(...)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Nvidia logo (rough 2D) (`props nvidia_logo`)
- beat 1: 

## n047 · NARRATOR · 1.5s · 1 beat
> America never ratified that treaty. So it found another door.
- show: America, ratified, treaty, found, another, door
- reuse from library: White House - north front (real-colour night) (`night/white_house`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); Brooklyn federal courthouse (real-colour night) (`set night/brooklyn_court`)
- beat 1: 

## n048 · NARRATOR · 1.5s · 1 beat
> April 2025. President Trump signs an order to fast-track US mining permits. Even in international waters.
- show: President, Trump, signs, order, fast-track, mining, permits, international, waters
- widgets: date_tag('April 2025')
- reuse from library: Research / mining ship at sea (real-colour night) (`set night/ship_sea`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Singapore Shophouse Street (night) (`night/sg_street`); Prince Holding Group HQ, Phnom Penh (real-colour night) (`set night/prince_hq`)
- beat 1: 

## n049 · NARRATOR · 1.5s · 1 beat
> China called it a violation of international law.
- show: China, called, violation, international
- reuse from library: The Second Engineer (`cast engineer2`); The Engineer (`cast engineer`); Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); Kunpeng collector (`props_ocean.collector(c, x, y, s, t, livery, intake, plume)`)
- beat 1: 

## n050 · ANALYST · 1.5s · 1 beat
> So everyone says they're following the rules?
- show: everyone, they're, following, rules
- widgets: acting change on the line (face + gesture)
- reuse from library: Rule books / draft tower (`props_ocean.rule_book(...), props_ocean.book_tower(...)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Nvidia logo (rough 2D) (`props nvidia_logo`)
- beat 1: 

## n051 · DIPLOMAT · 1.5s · 1 beat
> Sure. Different rule books.
- show: Different, Sure, rule, books
- widgets: acting change on the line (face + gesture)
- reuse from library: Rule books / draft tower (`props_ocean.rule_book(...), props_ocean.book_tower(...)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Nvidia logo (rough 2D) (`props nvidia_logo`)
- beat 1: 

## n052 · NARRATOR · 1.5s · 1 beat
> In January 2026, TMC applied to the US for a commercial mining permit.
- show: January, TMC, applied, commercial, mining, permit
- widgets: date_tag('January 2026')
- reuse from library: The Diplomat / The Executive (`cast diplomat (director + UN lanyard), executive (CEO + TMC badge)`); TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Research / mining ship at sea (real-colour night) (`set night/ship_sea`)
- beat 1: 

## n053 · NARRATOR · 1.5s · 1 beat
> A sign-off is expected by mid-December. The final permit could come next year.
- show: sign-off, expected, mid-December, final, permit, come, next, year
- widgets: date_tag('December')
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Subscribe-for-next-part card (`anim subscribe_next`); Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`)
- beat 1: 

## n054 · NARRATOR · 1.5s · 1 beat
> But those rocks might be doing a job nobody knew about.
- show: rocks, doing, nobody, knew
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n055 · NARRATOR · 1.5s · 1 beat
> In 2024, scientists measuring that seafloor saw something odd.
- show: scientists, measuring, seafloor, something
- widgets: date_tag('2024')
- reuse from library: The Second Scientist (`cast scientist2`); The Scientist (`cast scientist`); Andrew Sweetman (REAL) (`cast sweetman`)
- beat 1: 

## n056 · NARRATOR · 1.5s · 1 beat
> Oxygen. Rising in the dark. No sunlight. No plants.
- show: Rising, Oxygen, dark, sunlight, plants
- CALLBACK: oxygen -> oxygen bubble rising from a rock (props_ocean.bubbles)
- reuse from library: Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`); The Officer (intel) (`intel`); The Judge (`cast judge + kit outfit='robe'`); The Delegate (`cast delegate`)
- beat 1: 

## n057 · NARRATOR · 1.5s · 1 beat
> The team, led by Andrew Sweetman, said the rocks might be making it.
- show: Andrew, Sweetman, team, rocks, making
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Andrew Sweetman (REAL) (`cast sweetman`); Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n058 · NARRATOR · 1.5s · 1 beat
> Like tiny batteries, splitting seawater. They called it dark oxygen.
- show: tiny, batteries, splitting, seawater, called, dark, oxygen
- CALLBACK: oxygen -> oxygen bubble rising from a rock (props_ocean.bubbles)
- reuse from library: Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`); The Officer (intel) (`intel`); The Judge (`cast judge + kit outfit='robe'`); The Delegate (`cast delegate`)
- beat 1: 

## n059 · NARRATOR · 1.5s · 1 beat
> Here's the catch. Part of that research was paid for by The Metals Company.
- show: Part, Metals, Company, Here's, catch, research, paid
- reuse from library: The Attorney (`attorney`); TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); Subscribe-for-next-part card (`anim subscribe_next`); Route Map, Port Pulses, Goods-to-Routes (hub with routes) (`engine.explainers`)
- beat 1: 

## n060 · SCIENTIST · 1.5s · 1 beat
> Good news. We found oxygen.
- show: Good, news, found, oxygen
- widgets: acting change on the line (face + gesture)
- CALLBACK: oxygen -> oxygen bubble rising from a rock (props_ocean.bubbles)
- reuse from library: Story documents (`props_ocean.document(c, x, y, s, kind)`); Route Map, Port Pulses, Goods-to-Routes (hub with routes) (`engine.explainers`); Prince Holding Group HQ, Phnom Penh (real-colour night) (`set night/prince_hq`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n061 · EXECUTIVE · 1.5s · 1 beat
> We'd like a second opinion.
- show: We'd, second, opinion
- widgets: acting change on the line (face + gesture)
- reuse from library: The Second Trader (`cast trader2`); The Second Scientist (`cast scientist2`); The Second Engineer (`cast engineer2`); The Director / The Second Director (`cast director, director2`)
- beat 1: 

## n062 · NARRATOR · 1.5s · 1 beat
> TMC disputed it. So did other scientists. A German team found no oxygen at all.
- show: German, disputed, scientists, team, found, oxygen
- CALLBACK: oxygen -> oxygen bubble rising from a rock (props_ocean.bubbles)
- reuse from library: The Second Scientist (`cast scientist2`); The Scientist (`cast scientist`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n063 · NARRATOR · 1.5s · 1 beat
> Sweetman's team went back this year. No results yet.
- show: Sweetman's, team, went, year, results
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`)
- beat 1: 

## n064 · NARRATOR · 1.5s · 1 beat
> So nobody knows if the rocks breathe. And the permits might come first.
- show: nobody, knows, rocks, breathe, permits, come, first
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nvidia HQ - Endeavor entrance (real-colour night) (`night/nvidia_hq`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n065 · NARRATOR · 1.5s · 1 beat
> So what happens when a mining machine rolls across this floor?
- show: happens, mining, machine, rolls, across, floor
- reuse from library: Bitcoin mining farm (real-colour night) (`set night/mining_farm`); Trading Floor (night) (`night/trading`); The List (`props_ipo.investor_list`); Scam floor (real-colour night) (`set night/scam_floor`)
- beat 1: 

## n066 · NARRATOR · 1.5s · 1 beat
> It vacuums up the rocks. And whatever lives on them.
- show: vacuums, rocks, whatever, lives
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Live screen / Ticker (`screen (chart code mail, bg) ticker`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n067 · NARRATOR · 1.5s · 1 beat
> It kicks up clouds of mud. And it's loud.
- show: kicks, clouds, it's, loud
- reuse from library: Certificate (`props.certificate`); Birds / Clouds / Stars / Plane / Rain (`birds clouds stars plane rain`)
- beat 1: 

## n068 · NARRATOR · 1.5s · 1 beat
> More than ninety percent of the species down there have never been named.
- show: ninety, percent, species, named
- beat 1: 

## n069 · SCIENTIST · 1.5s · 1 beat
> What's this one called?
- show: What's, called
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n070 · SECOND SCIENTIST · 1.5s · 1 beat
> Nothing yet. Maybe never.
- show: Maybe, Nothing
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n071 · NARRATOR · 1.5s · 1 beat
> Remember how fast these rocks grow?
- show: Remember, fast, rocks, grow
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Dark-oxygen bubbles (metaphor 4) (`props_ocean.bubbles(c, x, y, s, t, spark)`)
- beat 1: 

## n072 · NARRATOR · 1.5s · 1 beat
> What took millions of years can be gone in seconds.
- show: took, millions, years, gone, seconds
- reuse from library: Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`); Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); The Second Trader (`cast trader2`); The Second Scientist (`cast scientist2`)
- beat 1: 

## n073 · NARRATOR · 1.5s · 1 beat
> TMC says mining on land is worse. It points to rainforest cleared for nickel mines.
- show: mining, land, worse, points, rainforest, cleared, nickel, mines
- reuse from library: Rainforest nickel mine (day look) (`set day/nickel_mine`); Bitcoin mining farm (real-colour night) (`set night/mining_farm`); Research / mining ship at sea (real-colour night) (`set night/ship_sea`); Four metals (`props_ocean.metal_chips(c, x, y, s, u)`)
- beat 1: 

## n074 · NARRATOR · 1.5s · 1 beat
> Critics say ocean mining won't replace those mines. It'll add to them.
- show: It'll, Critics, ocean, mining, won't, replace, mines
- reuse from library: Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Subscribe-for-next-part card (`anim subscribe_next`); Subscribe button (end of video) (`props_ipo.subscribe_button`); Story documents (`props_ocean.document(c, x, y, s, kind)`)
- beat 1: 

## n075 · NARRATOR · 1.5s · 1 beat
> These metals end up in phones, electric cars and wind turbines.
- show: metals, phones, electric, cars, wind, turbines
- reuse from library: Walking silhouettes (`silhouettes`); TMC badge + wordmark (rough) (`logos badge tmc, logos.tmc_wordmark(c, x, y, h, col)`); Sounds (`audio page_flips, phone_ring, pickup, footsteps, room_tone`); Scam floor (real-colour night) (`set night/scam_floor`)
- beat 1: 

## n076 · BUYER · 1.5s · 1 beat
> So my next car...
- show: next
- widgets: acting change on the line (face + gesture)
- reuse from library: Subscribe-for-next-part card (`anim subscribe_next`)
- beat 1: 

## n077 · DEALER · 1.5s · 1 beat
> Might start three miles under the Pacific.
- show: Pacific, start, miles
- widgets: acting change on the line (face + gesture)
- beat 1: 

## n078 · NARRATOR · 1.5s · 1 beat
> That's why this is a race. The prize isn't the rocks. It's who sets the price.
- show: It's, That's, race, prize, isn't, rocks, sets, price
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery); race -> seabed chessboard, China vs US + Nauru piece (props_ocean.chessboard)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Price tag (`props_ipo.price_tag`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Living Room / Kitchen / Bank / Street / Lesson (day) (`day/living day/kitchen day/bank day/street day/lesson`)
- beat 1: 

## n079 · NARRATOR · 1.5s · 1 beat
> In Jamaica, the rule book still isn't finished.
- show: Jamaica, rule, book, isn't, finished
- reuse from library: Rule books / draft tower (`props_ocean.rule_book(...), props_ocean.book_tower(...)`); Rough company marks (`logos.anthropic / openai / nasdaq, logos.badge`); Nvidia logo (rough 2D) (`props nvidia_logo`)
- beat 1: 

## n080 · NARRATOR · 1.5s · 1 beat
> In Washington, a permit decision is getting close.
- show: Washington, permit, decision, getting, close
- reuse from library: Howard Lutnick (`lutnick`); Deep seabed, low angle (`set night/seabed_low`)
- beat 1: 

## n081 · NARRATOR · 1.5s · 1 beat
> And in the Pacific, a Chinese robot already knows the way down.
- show: Pacific, Chinese, robot, knows
- beat 1: 

## n082 · NARRATOR · 1.5s · 1 beat
> So picture that black rock in your hand again.
- show: picture, black, rock, hand
- CALLBACK: rock -> the rock with a battery inside (props_ocean.hand_rock / nodule / battery)
- reuse from library: Rock in a hand (metaphor 1) (`props_ocean.hand_rock(c, x, y, s, crack, glow, t)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`); Velvet Chip Display (`props.velvet_display`); The Second Trader (`cast trader2`)
- beat 1: 

## n083 · NARRATOR · 1.5s · 1 beat
> Millions of years to grow. A battery inside. Maybe even a little oxygen.
- show: Maybe, Millions, years, grow, battery, inside, little, oxygen
- CALLBACK: oxygen -> oxygen bubble rising from a rock (props_ocean.bubbles)
- reuse from library: Growth ruler (`props_ocean.growth_ruler(c, x, y, s, u)`); Two-year timer / emergency lever (`props_ocean.timer(c, x, y, s, u, text), props_ocean.lever(c, x, y, s, pull)`); Story documents (`props_ocean.document(c, x, y, s, kind)`); Nodule (the rock) (`props_ocean.nodule(c, x, y, r, seed, crack, glow)`)
- beat 1: 

## n084 · NARRATOR · 1.5s · 1 beat
> The treaty says it belongs to all of us.
- show: treaty, belongs
- reuse from library: Story documents (`props_ocean.document(c, x, y, s, kind)`)
- beat 1: 

## n085 · NARRATOR · 1.5s · 1 beat
> China wants it. America wants it. And a tiny island opened the door.
- show: America, China, wants, tiny, island, opened, door
- reuse from library: Seabed chessboard (metaphor 3) (`props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)`); White House - north front (real-colour night) (`night/white_house`); The Second Engineer (`cast engineer2`); The Reporter (`reporter`)
- beat 1: 

## n086 · NARRATOR · 1.5s · 1 beat
> So who should get to pick it up?
- show: pick
- beat 1: 

## n087 · NARRATOR · 1.5s · 1 beat
> Tell us in the comments.
- show: Tell, comments
- beat 1: 
