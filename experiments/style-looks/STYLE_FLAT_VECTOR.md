# Flat vector + soft shading - LOCKED by the owner (1 Dec 2026)

Owner: "it looks fantastic... clean and very appealing", and noticed the extra detail.
**Status (3 Dec 2026): the OFFICIAL video style.** Used for the whole of "Who's Still Lending America $40 Trillion?" (on
`main`), then made the standard for every new video by the owner - `CLAUDE.md` 3d, `BRAND.md`, `START_HERE.md` updated.
(History below kept as written at the time.)

## The look
- **Places and props:** clean flat shapes with **soft vertical gradients** (light top -> darker bottom), **no ink outlines**,
  soft drop shadows under objects, real light sources that **glow** (lamps, screens, neon, windows, moon) and spill light
  onto nearby surfaces (a light cone, a warm pool on the desk), a dark radial vignette at the edges.
- **Detail level (keep it):** many small layered parts per place - window mullions + glass reflections, a lit skyline,
  book spines, a clock with ticks, a framed license with a seal, fridge magnets, brick courses, awning stripes, steam.
- **Palette:** night scenes on deep navy/indigo/purple (`#0B1230` -> `#3A2E6E` skies, `#2E3770` walls), warm gold/orange
  lights (`#FCA311`, `#FFC060`, `#FFD58A`), real object colours (wood, paper, brick, money green for cash).
- **Characters:** our LOCKED cast stays EXACTLY as it is (engine `Actor` / `kit.draw_char`, glossy rectangular heads,
  thick outlines). The owner chose this mix: cast unchanged, everything else in the new look.
- Second favourite (not locked): **papercut layers** = the same scene with flat fills, stronger drop shadows and paper grain
  (`R(c, 'paper')` in `detailed.py`).

## Files (code-only; run with `D:\pyenv\Scripts\python.exe`)
| File | What it makes |
|---|---|
| `flat_assets.py` | **the locked reference**: our cast in flat-vector places + props -> `flat_1..4.png` (CEO office + The Scammer, bank + pawn-shop street + The Agent / The Saver, kitchen with bills + The Retiree, props sheet) |
| `detailed.py` | the 7-look comparison, one scene (`detail_1..7.png`); `R` renderer with `'vector'` / `'paper'` modes; `office()` scene |
| `looks.py` | first rough 7-look sketches (`look_1..7.png`) |
| `flat_more.py` | more situations (1 Dec 2026): busy day street + crowd, sunset sky + birds + rooftop, busy trading floor, cozy rainy living room, airport terminal, interior-elements sheet -> `flat_5..10.png` |

## Before it is used in a real video (open items)
- Port the renderer (`R.fill` gradients / `R.glow`) into the engine as a new set look next to `looks.real_night`, and redraw
  sets/props there, so shots, camera, QA and render work unchanged.
- Animation test (owner idea): ~10 s clip - police car pulls up at the pawn shop, siren light washing over the walls and The
  Saver. Needs the owner's OK to render.
- Fix before real use: the Retiree's hand-on-forehead pose (QA rule: no empty hand at the head); check that the glossy
  outlined cast against outline-free sets reads as a "pop", not a mismatch.

## Owner decision (1 Dec 2026, after flat_5..10)
- Owner: "mesmerized by the details"; the scenes look perfect.
- Why the engine looks flatter: `looks.real_night` maps every unlit part onto 4 navies (only 20% real colour kept),
  adds halftone dots, and CLAUDE.md 3d bans gradients - so small details merge. The new look keeps real colours,
  soft gradients, glows and many layered parts.
- **Keep this on the `style/flat-vector` branch only. Do NOT change `main`, CLAUDE.md, BRAND.md or ASSET_LIBRARY.md yet.**
- Next: make **one full new video** in this style as the test (render in the **cloud**, only after the owner's render OK).
  If the owner likes the finished video, THEN lock the style and update the standing instructions on `main`.
- Daytime note: on day scenes the outlined cast pops more than at night - ask the owner if it is OK.
