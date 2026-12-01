# Asset plan - Who's Still Lending America $40 Trillion? (flat-vector test video, branch style/flat-vector)

Script LOCKED by the owner (1 Dec 2026). All new places/props are drawn in the **flat vector + soft shading** look
(`experiments/style-looks/STYLE_FLAT_VECTOR.md`), NOT `looks.real_night`. Our cast keeps its locked faces/bodies.
Nothing here touches `main` until the owner approves the finished test video.

## A. Accessories for the cast (owner request, 1 Dec 2026) - new optional `spec` keys in `kit.draw_char`
Default = off, so every LOCKED character still looks exactly the same unless a video switches an accessory on.
| Accessory | Key (proposed) | Who wears it in this video |
|---|---|---|
| Wrist watch (gold / steel, on the visible wrist) | `watch='gold'/'steel'` | Bessent, Warsh, Official, Desk Head, Realtor, Seller |
| Gold chain (neck, over shirt / sweater) | `chain=True` | Trader, Second Trader (London) |
| Tie clip / tie bar (gold bar across the tie) | `tie_clip=True` | Official, Accountant, Adviser, Bessent |
| Pocket handkerchief (exists: `hanky`) - make it stick out of the pocket in a puff or 3 points | `hanky=col`, `hanky_style='puff'/'points'` | Bessent, Realtor, Seller, Banker types |
| Cufflinks (small gold dots at the cuffs) | `cufflinks=True` | Warsh, Official |
| Ring / wedding band | `ring=True` | Retiree, Home Buyer |
| Pearl necklace / earrings | `pearls=True`, `earrings=True` | Liz Truss, Economist |
| Flag lapel pin (exists: `pin`) | `pin='us'` | Trump (already), Bessent, Official |
| Police / security uniform: shoulder epaulettes with **stars**, chest badge, cap | `rank_stars=n`, `badge`, `hat_style='police'` | Security guard at the closed SVB door (optional, see C) |
| Press / ID lanyard (exists) | `lanyard` | Reporters on the tarmac, Clerk, Trainee |
| **President = flag beside him** | not a body accessory: a US flag on a pole (+ seal on the podium) placed next to him in every Trump shot | Trump (tarmac podium, Oval Office) |

## B. Characters
**Real people (need the owner's reference photos, then built in our style, locked in `REAL`):**
| Character | Signature traits to check from references | Scenes |
|---|---|---|
| Donald Trump | LOCKED (`trump`) - reuse; add flag beside him | HOOK tarmac, CH4 Oval Office |
| Scott Bessent (Treasury Secretary) | silver-grey short hair, navy suit, white shirt, tie, flag pin, watch, tie clip, pocket square | CH4 two levers |
| Kevin Warsh (Fed Chair) | dark side-parted hair, slim, dark suit, cufflinks, watch | CH4 tug of war |
| Liz Truss (UK PM, 2022) | blonde bob, bold-colour dress/blazer, pearl necklace | CH4 London |

**Generic roles (reuse our cast + accessories; THE <ROLE> tags):**
| Role (tag) | Cast key | Accessories |
|---|---|---|
| THE TRADER | `grad` | gold chain, headset |
| THE ANALYST / THE ADVISER | `analyst` | tie clip, watch |
| THE CLERK / THE TRAINEE | `grad` / `reporter2` | ID lanyard |
| THE ACCOUNTANT | `professor` | tie clip, glasses |
| THE OFFICIAL (Treasury) | `banker` | tie clip, watch, flag pin, cufflinks |
| THE BUYER / THE SELLER | `investor` / `scammer` | watch, pocket square (seller) |
| THE DIPLOMAT | `agent` | lapel pin |
| THE RETIREE | `retiree` | wedding ring |
| THE SAVER / THE HOME BUYER | `saver` | ring |
| THE DESK HEAD | `reporter2` | watch |
| THE ECONOMIST | `investor` | pearls, earrings |
| THE LONDON TRADER / SECOND TRADER | `worker` / `investor` | chain |
| THE REALTOR | `ceo` | pocket square, watch |
| Reporters (tarmac), lenders (silhouettes), crowd | mixed cast | press lanyards |

## C. Places (new, flat-vector look) - reuse the 10 style stills where they fit
| # | Place | Lines | New or reuse |
|---|---|---|---|
| 1 | **Treasury exterior at night + debt water tower + revolving door** (hero set, comes back 6+ times) | HOOK, CH1, CH2, TWIST, END | NEW |
| 2 | Treasury "checking account" room: vault door opening on a plain checkbook | CH1 | NEW |
| 3 | Capitol at night with a red DEBT LIMIT bar | CH1 | NEW |
| 4 | Treasury auction room: gavel, tally board, bidders | CH1 | NEW |
| 5 | Federal Reserve building exterior + Fed vault interior | CH2, TWIST | NEW |
| 6 | California glass bank tower street + bank lobby with a line out the door (+ optional security guard with stars) | CH2 | NEW |
| 7 | Trading floor | HOOK, CH4 | REUSE `flat_7` (redraw to set) |
| 8 | Beijing government meeting room (long table, gold bar) + Beijing skyline | CH3 | NEW |
| 9 | Tokyo street at night | CH3 | NEW |
| 10 | Social Security office + trust-fund jar | CH3 | NEW |
| 11 | Retiree kitchen / mortgage kitchen | CH3, CH4 | REUSE `flat_3` |
| 12 | Data center aisle (flat-vector) | CH3 | NEW |
| 13 | Economist's desk at night (printouts, highlighter) | TWIST | NEW |
| 14 | Saver's living room | TWIST | REUSE `flat_8` |
| 15 | Bessent's Treasury office with two big levers | CH4 | NEW |
| 16 | Airport tarmac at dusk: jet, podium with seal, US flag, reporters | HOOK | NEW |
| 17 | Oval Office (flat-vector redraw: flags, desk, drapes) | CH4 | NEW (redraw of the locked night set) |
| 18 | Fed boardroom (long table, seal, windows) | CH4 | NEW |
| 19 | London at night: street + London trading desk + PM podium | CH4 | NEW |
| 20 | Suburban open house (day look) | CH4 | NEW |
| 21 | 1946 sepia: victory parade street + 1940s town with water tower | CH4 | NEW |
| 22 | Supermarket checkout (grocery receipt payoff) | END | NEW |
| 23 | Busy downtown crosswalk (day) | HOOK n002 | REUSE `flat_5` |
| 24 | Airport gate with a China flag (cliffhanger) | CH2 end | REUSE `flat_9` |

## D. Props
- **Metaphor objects (4):** debt water tower (fills / drains, % gauge), revolving door (turns, locks, side door), tug-of-war rope
  (Treasury vs Fed), grocery receipt (grows longer).
- IOU envelopes in 3 sizes with tags BILLS / NOTES / BONDS; Treasury envelope stacks (shrink per country); checkbook + bank statement
  (balance counter); gavel + tally board; two big levers; yen coin; gold bars; trust-fund jar (drains); laptop with "T-BILLS" in a fund;
  mortgage bill; CLOSED BY REGULATORS stamp; piggy bank; 100-year bond certificate "2126"; rate gauge; thermometer with gas tag;
  pension building crack; date tags + labels (`widgets`).
- **Real company / institution marks (rough 2D, real colours, checked on official pages - CLAUDE.md 3b):** Silicon Valley Bank,
  Alphabet / Google, BNP Paribas, US Treasury seal (simplified), Federal Reserve seal (simplified), Bank of England (simplified).

## E. Build order (each batch: preview with a character in front -> owner approves -> lock)
1. Accessories on the cast (sheet: every role from B with its accessories) + Trump with flag.
2. Real people: Bessent, Warsh, Truss (after the owner sends reference photos).
3. Hero set #1 (Treasury + water tower + revolving door) + the 4 metaphor props.
4. Places 2-6, 8-10, 12-13, 15-22 in batches of 4-5.
5. Small props + logos.
