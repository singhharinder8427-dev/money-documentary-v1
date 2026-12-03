# Visual beats plan - The $4.5 Billion Heist That Paid for The Wolf of Wall Street (filled 3 Dec 2026, PENDING the owner's OK)

114 lines, ~250 beats (a NEW element about every 3 s). Line times are ESTIMATES (155 words/min, `voices_estimate/`) until the
owner's narration is in; `make_video.py beats` re-times after `voices`. Format: `id (est s) SET | beat -> beat ...` (each beat = the NEW
element + the word it lands on) `MUTE:` what a viewer with the sound OFF understands from the picture alone (CLAUDE.md 4c).
Rules applied: fast opening (first 6 s a new element every 1-1.5 s, no place longer than 3 s until 0:20); one idea per frame; every
number sits on its object (counters with `box=`); `date_tag` on every time jump; `lower_third` on first appearances + returns; plain
`widgets.tag` labels only on story things; scenes connect (same object / money / reaction carries over); metaphor **CALLBACK**s marked.
Jho Low is always "accused / charged / prosecutors say" on screen (tag 'Malaysian financier, accused').

**New sets (PENDING, `jl_sets.py`):** jl_premiere, jl_kl, jl_fund (vault), jl_penang (day), jl_lounge, jl_strip, jl_casino, jl_ballroom,
jl_goldman, jl_sea, jl_bali (day), jl_fbi, jl_doj, jl_polling (day), jl_raid, jl_klcourt (day), jl_studio (day).
**Library sets reused:** flat/kitchen (US kitchen + Malaysian family table), flat/street_day, flat/trading, flat/capitol, flat/open_house
(garden party), flat/airport. **To add (small):** a desert backdrop for the PetroSaudi rig (n034), a courtroom + cell door
(reuse `story_assets.law.cell_corridor`, restyle flat), a prison-calendar wall (n101).
**Metaphors:** 1 film reel + ticket (movie) - 2 vault + blueprint (fund) - 3 bond/IOU stack (bonds) - 4 Equanimity yacht.
Callbacks: reel n022, n057, n066, n069, n082, n112, n113 | vault n038, n039, n057, n067 | bonds n053, n102 | yacht n084-n086 | blueprint n107 | WANTED poster n108.
**Text stages in order (18 cards + 2 graphic beats):** blur n003 - phone n004 - framed n011/n012 (graphic) - black n013 - desk n037 - board n038 - monitor n039 -
framed n049 - desk n053 (80 s after n037) - blur n056 - monitor n073 - cork n080 - blur n085 - desk n091 - framed n099 - board n106 -
cork n107 - monitor n112 - black n113. (No stage returns within 60 s.)
**Counters (on their objects, `panel=False`, `box=`):** n008 $4.5B vault display - n015 $87M chip-tray plaque - n035 $1B wire slip -
n036 $700M side-pipe meter - n041 $6.5B top bond - n065 $8M jewelry price tag - n072 $681M statement balance box - n083 $60M check -
n093 $2.9B invoice total - n100 $2.8B fine notice. Gold = money moved, orange = money lost/fines.

## HOOK (~59 s) - fast opening
- n001 (3.5) jl_premiere | date_tag DEC 2013 + marquee lights pop on ("December", 0.0) -> camera flashes burst from the press pen ("red carpet", 1.2) -> push in, marquee reads THE WOLF OF WALL STREET ("New York", 2.4). OPENING IMAGE. MUTE: a big movie premiere in New York, Dec 2013.
- n002 (8.1) 3 places, each <3 s | film_reel spins in front of the blurred marquee ("The movie", 3.5) -> the strip unspools: frame 1 = a broker grabbing cash (flat/trading, "a guy who steals", 6.4) -> frame 2 = investors' empty hands on flat/street_day ("who trust him", 9.0). MUTE: the movie is about a man taking people's money.
- n003 (6.2) jl_premiere carpet -> stage blur | a hand holds a movie_ticket ("And according", 11.6) -> TEXT CARD on blur (premiere): "the money that paid for it was stolen" (14.6) -> ticket flips, gold stamp STOLEN FUNDS / ALLEGED ("stolen", 16.6). MUTE: the ticket itself was bought with stolen money (alleged).
- n004 (3.5) NYC skyline -> whip -> jl_kl | CARD on phone stage: "Not from Wall Street." over the Goldman/NYC skyline (17.7) -> whip pan, KL towers + Malaysia flag ("whole country", 19.4). MUTE: the money came from Malaysia, not New York.
- n005 (3.1) jl_fbi | THE AGENT at the desk, lower_third THE AGENT ("We followed", 21.2) -> red string pulls taut from the film reel pinned on the cork board (22.8). MUTE: an FBI agent traces the movie's money.
- n006 (1.5) jl_fbi reverse | THE ANALYST leans in, eyebrows up; lower_third THE ANALYST (24.2). MUTE: a colleague asks where it leads.
- n007 (3.8) jl_fbi board close -> jl_fund | camera rides the red string ("A fund", 25.7) -> string ends on the vault door, mdb_logo + Malaysia flag (27.6, sting). MUTE: the trail ends at a Malaysian fund's vault.
- n008 (5.4) jl_fund | vault door swings open ("More than", 29.6) -> shelves EMPTY (31.0) -> counter $0 -> $4.5B orange on the vault's own display, `box=` ("billion", 32.6). MUTE: $4.5 billion is missing from the vault.
- n009 (4.6) jl_fund wide | missing-money outline glows on the empty shelves ("That's more", 35.0) -> two NFL stadiums (props) drop in and both fit inside it ("two new NFL stadiums", 36.8). MUTE: the missing money is bigger than two stadiums.
- n010 (7.7) flat/kitchen (US, day) | a 401(k) statement slides onto the table ("And one of the banks", 39.6) -> one line glows, a small bank-tower icon on it ("in the middle", 42.0) -> the saver's hand stops on it ("your 401(k)", 44.6). MUTE: this story touches an ordinary American's retirement account.
- n011 (5.4) framed stage | a silhouette steps forward ("one man", 47.3) -> a banker figure appears + gets crossed out ("Not a banker", 49.4) -> a politician figure, crossed out ("Not a politician", 51.0). MUTE: the man behind it is neither a banker nor a politician.
- n012 (3.8) same stage | silhouette lights up = Jho Low, smiling ("twenty-seven", 52.7) -> ID badge on his chest: TITLE: NONE ("no official job", 54.6); lower_third JHO LOW / Malaysian financier, accused. MUTE: a young man with no title is the one accused.
- n013 (2.7) black stage | Low fades out of frame, wanted_poster stays (56.5) -> CARD "And today, nobody can find him." (57.4) -> TITLE CARD "WHO IS JHO LOW?". MUTE: he's on the run.

## CH1 - The Kid From Penang (chapter card)
- n014 (4.2) jl_casino | a giant whale shadow glides over the slot machines + table ("Whales", 61.8) (fresh beat after the title). MUTE: a casino calls its biggest gamblers whales.
- n015 (7.7) jl_casino table (fg) | chip_tower grows on the table ("this one bet", 63.4) -> counter $0 -> $87M orange on a brass plaque on the chip tray ("eighty-seven million", 67.3) -> a hand pushes it all in (69.8). MUTE: one gambler lost about $87M at one casino.
- n016 (2.3) jl_casino side | THE PIT BOSS with earpiece, lower_third THE PIT BOSS (71.1). MUTE: staff are watching the losses.
- n017 (1.9) jl_casino over-shoulder | THE DEALER slides another chip tower (73.4, sting); lower_third THE DEALER. MUTE: he loses this much every hour.
- n018 (4.6) jl_casino, Low at the table | Low turns to camera, smile ("His name", 75.3) -> lower_third JHO LOW / Malaysian financier, accused ("Jho Low", 77.6). MUTE: this gambler is Jho Low.
- n019 (6.2) jl_penang (day) | date_tag 1980s PENANG ("He grew up", 79.9) -> family car pulls up (82.1) -> a modest money bag on a scale, tag "family money" ("Not crazy money", 84.3). MUTE: he grew up comfortable in Penang, not super rich.
- n020 (5.4) passport close-up (desk stage-free prop) | UK stamp + date_tag LONDON ("boarding school", 86.1) -> US stamp + date_tag PHILADELPHIA ("Wharton", 89.0). MUTE: he studied in London, then the US.
- n021 (6.2) jl_lounge | Low hands a bill to a waiter ("figured something out", 91.5) -> guests turn to look (94.4) -> they raise glasses to him ("other rich people", 96.0). PLANT: he always pays. MUTE: he wins rich friends by paying for everything.
- n022 (3.8) jl_lounge | film_frame_border wraps the party (**CALLBACK** reel, "Just like in the movie", 99.4) -> a bill pile grows on the table ("Big tabs", 97.6). MUTE: his life looks like the movie.
- n023 (2.3) jl_lounge bar | THE GUEST, drink up; lower_third THE GUEST (101.5). MUTE: someone asks who pays.
- n024 (1.9) jl_lounge | THE FRIEND shrugs, Low waves a card behind him (103.8, sting); lower_third THE FRIEND. MUTE: Jho always pays.
- n025 (6.6) flat/open_house (garden party, day) | Low shakes hands ("got close", 105.7) -> camera finds a portrait frame of a politician (109.2). MUTE: he gets close to a powerful politician's family.
- n026 (5.8) jl_kl podium (day? night) | Najib at a podium, date_tag 2009, lower_third NAJIB RAZAK / Prime Minister of Malaysia, 2009-2018 ("Prime Minister", 112.2) -> mdb_sign drape slides off ("1MDB", 116.6). MUTE: the new PM launches a fund called 1MDB.
- n027 (5.8) desk (flat/fund) | blueprint unrolls: power plant drawn ("Power plants", 120.9) -> towers + tiny workers ("Jobs", 122.6). MUTE: the fund was supposed to build plants and jobs.
- n028 (6.6) flat/street_day (KL dressing) | big_iou rises ("couldn't pay", 123.8) -> teacher, driver, shop owner each grab a corner ("taxpayer", 127.6). MUTE: ordinary Malaysians are stuck with the fund's debt.
- n029 (6.2) board stage-free org-chart prop | org chart boxes pop in, Low's name NOT on it ("no job there", 130.3) -> strings from every box run off the edge to Low ("called the shots", 133.4). MUTE: officially not there, actually in control.
- n030 (2.7) jl_fund | THE BANKER holds a contract; lower_third THE BANKER (136.5).
- n031 (1.9) jl_fund | THE CLERK at a filing cabinet; lower_third THE CLERK (139.2).
- n032 (1.1) jl_fund | banker leans closer (141.1).
- n033 (0.7) jl_fund | phone_ring on the desk, caller ID 'JHO' (142.2, sting). MUTE (n030-33): on paper nobody's in charge, but Jho is calling.
- n034 (5.4) desert backdrop (to add) | oil_rig rises, date_tag 2009 ("first big deal", 142.9) -> petrosaudi_sign slides in ("PetroSaudi", 146.0). MUTE: the fund's first deal is with a Saudi oil company.
- n035 (2.7) desert -> desk | a wire slip slides toward the rig; counter $0 -> $1B gold on the slip, `box=` ("one billion", 148.3). MUTE: the fund sends $1B.
- n036 (6.6) same | the slip splits, a big chunk peels into money_pipe ("seven hundred million", 151.0) -> counter $700M orange on the pipe's meter (153.6) -> pipe ends at a door ("Jho Low controlled", 156.0). MUTE: $700M of it is diverted to Low's company.
- n037 (1.9) desk stage | shell_mailbox GOOD STAR with the gold star sticker; CARD "Its name? Good Star." (157.6, dry joke). MUTE: the company is just a mailbox.
- n038 (6.2) board stage -> jl_fund | CARD "How much more could they borrow?" (159.5) -> vault, a bigger empty shelf glows (**CALLBACK** vault, 162.6, cliffhanger). MUTE: nobody stopped it, they want more.

## CH2 - Borrowed Billions (chapter card)
- n039 (5.0) monitor stage | re-hook CARD "Seven hundred million gone..." on a trading screen (165.6) -> the side pipe still dripping + NEXT arrow to New York (168.1). MUTE: after $700M, they go bigger.
- n040 (4.6) jl_goldman | goldman_logo on the tower, lower_third GOLDMAN SACHS / Wall Street bank ("Goldman Sachs", 172.6). MUTE: a big Wall Street bank comes in.
- n041 (6.9) desk (goldman interior) | bond_stack slams down, date_tag 2012-2013 ("bonds", 175.2) -> counter $0 -> $6.5B gold on the top bond, `box=` ("six and a half billion", 178.6). MUTE: Goldman raises $6.5B in bonds for the fund.
- n042 (7.7) clean flat backdrop (flat/trading blurred) | IOU passes right ("IOU", 182.2) -> cash passes left ("hand over cash", 184.6) -> interest arrow loops back ("with interest", 187.4). MUTE: a bond = cash now, repaid later with interest.
- n043 (4.6) desk | a fee check slides out of the stack, tag $600M FEES ("fees", 192.0). MUTE: Goldman earned $600M on it.
- n044 (2.3) goldman office | THE INVESTOR holds the check to the light; lower_third THE INVESTOR (194.5).
- n045 (1.5) same | THE BANKER straightens his tie (196.8, sting). MUTE: huge fees for paperwork.
- n046 (7.7) jl_goldman lobby | Leissner walks in, lower_third TIM LEISSNER / ex-Goldman banker, pleaded guilty ("Tim Leissner", 200.5) -> Ng joins, lower_third ROGER NG / ex-Goldman banker, convicted ("Roger Ng", 203.6). MUTE: two Goldman bankers, both found guilty.
- n047 (6.6) world_map | route NY -> KL draws with envelope ("Malaysia", 208.4) -> route NY -> Abu Dhabi ("Abu Dhabi", 210.2). MUTE: bribes went to Malaysia and Abu Dhabi (prosecutors say).
- n048 (5.0) bank counter (flat/trading desk) | bond cash lands in the bank_tray ("landed", 213.6) -> tray tips toward a pipe ("didn't stay put", 215.6). MUTE: the money doesn't stay where it landed.
- n049 (6.9) framed stage | two name_plates side by side, identical ("copied the name", 217.6) -> CARD "Same name. Different owner." -> right plate flips: NOT THE FUND ("Different owner", 223.0). MUTE: a fake look-alike company.
- n050 (3.1) jl_fbi | THE ANALYST points at the plates (224.5).
- n051 (4.6) jl_fbi | THE AGENT taps the NOT THE FUND side (226.8, sting). MUTE: a copycat name fooled people.
- n052 (5.4) money_pipe long shot -> jl_strip | the pipe runs across frame ("wherever", 232.2) -> it ends at a glowing Las Vegas sign (235.0, cliffhanger). MUTE: the money is headed to Vegas.

## CH3 - Party Money (chapter card)
- n053 (5.4) desk stage | re-hook CARD "Billions borrowed in Malaysia's name." over the bond stack (237.6) -> top bond peels off, turns into a party_invite (**CALLBACK** bonds, "spend it", 240.6). MUTE: the borrowed money becomes party money.
- n054 (3.1) jl_strip | date_tag NOV 2012 + traffic, neon pop ("Las Vegas", 242.9). MUTE: Vegas, Nov 2012.
- n055 (2.3) jl_ballroom | banner HAPPY BIRTHDAY JHO drops on the stage banner board ("birthday", 246.0). MUTE: his birthday party.
- n056 (5.8) blur stage (ballroom) | cake rolls on ("giant cake", 248.3) -> burst + confetti, a generic singer silhouette pops out ("pops out", 251.5); CARD line typed. MUTE: a celebrity pops out of a giant cake.
- n057 (6.9) jl_ballroom -> reel | the party shot shrinks into a frame on the film reel (**CALLBACK** reel, "Just like in the movie", 254.1) -> pull back: the empty vault behind the reel (**CALLBACK** vault, "a country's money", 258.0). MUTE: the party = the movie = the missing fund money.
- n058 (5.0) jl_ballroom crowd | spotlights sweep silhouettes ("perform", 261.0) -> three small name tags pop: KANYE WEST, JAMIE FOXX, LEONARDO DICAPRIO (263.4). MUTE: big stars were there.
- n059 (1.9) jl_lounge-style bar in ballroom | THE GUEST; lower_third THE GUEST (266.0).
- n060 (3.1) same | THE BARTENDER slides a drink (267.9, sting); lower_third THE BARTENDER. MUTE: nobody knew who he was; drinks were free.
- n061 (8.9) jl_fbi cork board | pins land one by one: mansion photo ("mansions", 272.6) -> private jet (props_btc.jet, "private jet", 275.2) -> two framed paintings ("Monet and Van Gogh", 277.6). MUTE: the money bought homes, a jet and art.
- n062 (4.6) jl_sea | superyacht glides in ("superyacht", 280.6) -> hull name EQUANIMITY + tag "means: calm" ("It means calm", 283.2). PLANT yacht. MUTE: a huge yacht named "calm".
- n063 (7.7) studio-free gift table (flat/living) | gift box opens: painting ("Picasso", 287.0) -> second box: second painting ("Basquiat", 288.4) -> third box: gold_statuette ("Oscar", 290.4). MUTE: he gave a movie star art and an award statue.
- n064 (4.2) same -> jl_fbi | boxes close, slide onto the evidence_cart ("handed all of it over", 293.4). MUTE: the gifts were given to the government.
- n065 (8.1) jl_fbi desk | jewelry_case opens, diamond sparkles ("diamonds", 299.0) -> price_tag, counter $0 -> $8M gold on the tag ("eight million", 300.6) -> case onto the cart ("turned them over", 302.6). MUTE: $8M in diamonds, handed back too.
- n066 (6.2) jl_studio | film reel rolls in front of the gate (**CALLBACK** reel, "the movie", 304.5) -> red_granite_logo on the gate name board ("Red Granite", 307.2). MUTE: this studio made the movie.
- n067 (6.2) board-free family-tree prop on jl_studio blur | Najib -> stepson -> studio boxes link ("co-founded", 310.7) -> a gold money line runs from the vault to the reel (**CALLBACK** vault, "1MDB money", 314.6). MUTE: the PM's stepson's studio was paid with fund money (prosecutors say).
- n068 (2.7) jl_fbi | THE ANALYST at the cork board (316.8).
- n069 (3.5) jl_fbi | THE AGENT pins the reel next to the vault photo (**CALLBACK**, 319.5, sting). MUTE: the fraud movie was funded by a fraud.
- n070 (5.4) jl_fbi board | the money line keeps going, off the board ("last place", 323.0) -> it points to a government building silhouette (325.8, cliffhanger). MUTE: the money led to the government itself.

## TWIST - The Gift
- n071 (3.8) newspaper spin | anim.newspaper, headline blurred, date_tag JUL 2015 ("July 2015", 328.3). MUTE: a big newspaper story breaks.
- n072 (5.4) desk | bank statement, a long deposit line highlights ("traced", 332.2) -> counter $0 -> $681M orange on the balance box ("six hundred eighty-one million", 334.6). MUTE: $681M landed in one account.
- n073 (3.8) monitor stage | CARD "The account belonged to the Prime Minister of Malaysia." -> HOLD + music drop -> name box reveals NAJIB RAZAK (339.4). MUTE: the account was the PM's.
- n074 (6.9) desk | a gift box with a bow lands on the statement ("a gift", 342.6) -> a smaller box slides back ("sent back", 346.8). MUTE: he called it a gift and returned most.
- n075 (3.5) jl_klcourt steps (day) | THE REPORTER with a mic; lower_third THE REPORTER (348.4).
- n076 (1.5) same podium | THE SPOKESMAN, deadpan (351.8, sting); lower_third THE SPOKESMAN. MUTE: an unbelievable "gift".
- n077 (3.1) desk (KL) | gold stamp CLOSED hits a case file ("Case closed", 355.0). MUTE: Malaysia closed the case.
- n078 (4.6) jl_fbi desk | the same file slides in, a hand flips it open ("already reading", 357.8). MUTE: the FBI kept digging.

## CH4 - Nobody Can Find Him (chapter card)
- n079 (8.1) world_map | money line from KL passes through New York (361.0) -> a $ sign lights on New York ("American banks", 364.2) -> tag US DOLLARS ("In US dollars", 367.4). MUTE: the money passed through US banks.
- n080 (2.7) cork stage | CARD "And that made it America's case." -> FBI case folder slams shut, gold US seal stamp (371.0). MUTE: now the US is on it.
- n081 (6.9) jl_doj | date_tag 2016 ("In 2016", 371.8) -> a thick lawsuit lands on a desk inside the lit doorway ("biggest case ever", 375.0). MUTE: the US files a huge case.
- n082 (7.3) jl_fbi cork board | evidence_tag SEIZED on the mansion ("mansions", 382.0) -> painting ("paintings", 383.2) -> jet ("jet", 384.0) -> film reel (**CALLBACK**, "the movie", 385.0). MUTE: the US went after everything he bought.
- n083 (6.9) jl_studio | date_tag 2018 -> a settlement check slides under the gate ("sixty million", 388.0) -> counter $60M gold on the check; tag NO ADMISSION ("didn't admit", 391.2). MUTE: the studio paid $60M without admitting fault.
- n084 (3.5) jl_bali (day) | date_tag FEB 2018 + police boats circle the yacht, lights flashing (**CALLBACK** yacht, "Bali", 393.0). MUTE: police seize the yacht in Bali.
- n085 (3.5) blur stage (bali) | close on the hull EQUANIMITY -> police tape flaps across it ("bad name", 398.0); CARD typed (dry joke). MUTE: the "calm" yacht got seized.
- n086 (7.7) jl_bali | paper.price_tag on the yacht, $250M crossed out ("sold it", 401.0) -> $126M written under it ("hundred twenty-six million", 404.0) -> tag HALF PRICE ("About half", 406.4). MUTE: the yacht sold for half price. (Check $250M before render, sources.md #6.)
- n087 (5.8) jl_polling (day) | date_tag MAY 2018 + voting line, ballot_box ("vote", 408.6) -> results board flips, Najib's side LOSES ("loses", 412.0). MUTE: Malaysians vote Najib's side out.
- n088 (8.1) jl_raid | police open the closet: handbag_row fills the shelves ("handbags", 417.0) -> jewelry trays ("jewelry", 418.8) -> cash stacks on a bed ("piles of cash", 420.6). MUTE: raids find bags, jewelry and cash.
- n089 (1.5) jl_raid | THE OFFICER with clipboard; lower_third THE OFFICER (421.5).
- n090 (1.5) jl_raid | second officer buried behind a wall of boxes (423.0, sting). MUTE: too much to count.
- n091 (8.5) desk stage | date_tag NOV 2018 + indictment lands ("charges", 425.6) -> CARD "...this time, nobody's home." -> the chair behind is empty, drawer: passport gone ("nobody's home", 431.4). MUTE: he's charged, but gone.
- n092 (8.5) desk | asset_list rolls down ("seven hundred million", 435.0) -> lawyer's signature writes itself -> tag $700M+ ASSETS + NO ADMISSION ("didn't admit", 440.0). MUTE: he gave up $700M+ but admits nothing.
- n093 (8.1) jl_goldman | date_tag 2020 + a giant invoice rolls down the tower ("its bill", 443.0) -> counter $0 -> $2.9B orange on the invoice total ("two point nine billion", 447.0). MUTE: Goldman pays $2.9B.
- n094 (6.6) jl_goldman | GUILTY PLEA stamp on a small 'Goldman Malaysia' office sign ("pleaded guilty", 451.0) -> second invoice $3.9B under the first, Malaysia flag on it ("three point nine billion", 454.2). MUTE: more penalties, a guilty plea.
- n095 (1.5) goldman office | THE BANKER stares at the old $600M check (456.1).
- n096 (3.1) same | THE INVESTOR drops it in the shredder (457.6, sting). MUTE: the fees cost far more than they made.
- n097 (5.0) cell_corridor (flat restyle) | door 1 closes, timer 10 YRS + tag ROGER NG ("ten years", 461.6) -> door 2, 2 YRS + tag TIM LEISSNER ("two", 463.6). MUTE: the two bankers went to prison.
- n098 (7.7) flat/capitol | Pras walks out, lower_third PRAS MICHEL / rapper, Fugees - convicted ("Pras Michel", 465.7) -> date_tag NOV 2025 + a door closes, timer 14 YRS ("fourteen years", 468.6). MUTE: a famous rapper got 14 years.
- n099 (4.2) framed stage (courtroom) | date_tag DEC 2025, gavel ("December 2025", 474.4) -> CARD "Guilty. Abuse of power. Money laundering." -> Najib in the dock ("Guilty", 475.6). MUTE: the former PM is found guilty.
- n100 (5.8) courtroom | a fine notice passes across the bench ("fines", 480.4) -> counter $0 -> $2.8B orange on the notice; tag 15 MORE YEARS ("fifteen", 478.0). MUTE: 15 more years and a $2.8B fine.
- n101 (4.2) prison-calendar wall (to add) | an earlier sentence bar (484.0) -> the new bar stacks after it ("earlier 1MDB case", 486.0). MUTE: he was already in prison.
- n102 (6.6) flat/kitchen (Malaysian family dressing) | the bond IOUs land on a family's table (**CALLBACK** bonds, "fund's debts", 489.0) -> DUE stamps hit them one by one ("still paying", 492.4). MUTE: ordinary families pay the fund's debts.
- n103 (9.3) flat/kitchen (US) | Goldman's invoice shrinks ("Goldman's bill", 494.2) -> lands as a tiny line on the 401(k) statement (from n010, "shareholders", 497.6) -> the saver picks it up ("might include you", 501.4). MUTE: American savers indirectly paid a bit too.
- n104 (2.7) flat/kitchen | THE SAVER, shocked; lower_third THE SAVER (503.4).
- n105 (3.1) same | THE ANALYST holds up a crumb-size coin (506.1, sting). MUTE: a tiny share, but real.
- n106 (3.1) board stage | CARD "So almost everyone paid. Except one guy." -> row of figures each holding a bill, one empty spot (510.6). MUTE: everyone paid except Jho Low.

## END - callback ending
- n107 (8.5) cork stage | CARD typed; the old blueprint unrolls (**CALLBACK** blueprint, "a fund meant to build", 512.2) -> drawings morph into reel, yacht, cake (`loot` 0 -> 1, "a movie, a yacht, and a birthday party", 517.0). MUTE: the building plan turned into a movie, a yacht and a party.
- n108 (2.3) jl_premiere (empty, day-after) | the WANTED poster flaps on a lamp post (**CALLBACK** poster, 520.7). MUTE: still wanted.
- n109 (6.2) world_map | pins SHANGHAI + MACAU, bobbing ? marks ("China", 525.6) -> DENIED stamp ("denied", 528.0). MUTE: rumored in China; China denies.
- n110 (6.9) desk | pardon_form slides in, date_tag NOV 2026 ("pardon", 531.6) -> status box PENDING blinks ("pending", 534.6). MUTE: he asked for a pardon; still pending.
- n111 (3.1) jl_fund (dim) | Low's empty chair, a statement sheet on it, tag "denies wrongdoing" (536.1). MUTE: he says he's innocent.
- n112 (3.5) monitor stage (theater screen) | the reel's last frame: a cell door closes on the movie character's silhouette (**CALLBACK** reel, "went to prison", 540.6). MUTE: the movie's wolf went to prison.
- n113 (5.8) black stage | CARD "The man accused of paying for it has never spent a day in court." -> HOLD on the reel + empty chair (545.0). MUTE: the real man never faced a trial.
- n114 (8.5) END SCREEN (10 s, style A 'The Coin') | the Ponzi video tile lights up as it's named ("Charles Ponzi", 551.0) -> subscribe pulse (554.0). MUTE: watch the Ponzi video next.
