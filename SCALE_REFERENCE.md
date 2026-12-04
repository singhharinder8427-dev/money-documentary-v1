# Scale reference (owner note 5, 4 Dec 2026)

Use this every time a character stands next to furniture or holds a prop. Frame = 1920 x 1080.

## The ruler
- A character at `s = 1.0` measures **561 px** from the soles of the feet to the top of the head (the `kit.draw_char` cast).
- Read that as an adult of about **170 cm** -> **1 px = 0.30 cm** at `s = 1.0` (multiply every value below by the character's `s`).
- Feet stand ON the floor line of the set. Every character gets a soft contact shadow under the feet (`actor.contact_shadow`,
  engine-wide, PENDING approval). A character drawn behind furniture must be further back: smaller `s` and a higher floor line.

## Real sizes in pixels (at s = 1.0; scale with the character)
| Object | Real size | Pixels |
|---|---|---|
| Adult (feet to head top) | 170 cm | 561 |
| Dining / kitchen table top (height from floor) | 75 cm | 248 |
| Office desk top (height) | 75 cm | 248 |
| Chair seat (height) | 45 cm | 149 |
| Door (height x width) | 203 x 90 cm | 670 x 297 |
| Letter / A4 sheet held in the hands (height) | 28 cm | 92 |
| Bank statement / check slip (width) | 15-21 cm | 50-70 |
| Phone (height) | 15 cm | 50 |
| Laptop (width) | 33 cm | 109 |
| Dollar bill (width) | 15.6 cm | 51 |
| Briefcase (width) | 45 cm | 149 |
| Handbag (width) | 30 cm | 99 |
| Casino chip stack (10 chips, height) | 3.3 cm | 11 |

## Placement in depth (flat sets)
| Where | `s` | Feet (floor line) y |
|---|---|---|
| Front, main speaker / hero | 0.95 - 1.05 | 1000 - 1040 |
| Middle ground (behind a table) | 0.80 - 0.85 | 940 - 970 |
| Back wall / far side of the room | 0.60 - 0.70 | 860 - 900 |
| Outdoor pedestrians on the street plane (background life) | 0.45 - 0.60 | on the pavement line of the set |

Front figures overlap the table edge, so the table must be drawn behind them (z-order). Back figures stand behind it.

## Story props that are bigger on purpose
A document, statement or check the viewer must READ may be shown bigger than real size, but only:
1. as an **insert** (push-through / cut to the object filling the frame), or
2. clearly held by the character as a **metaphor** (both hands on it, contact shadow under it), never floating next to them at
   twice their height.
Example (n010): the saver holds a small 401(k) statement at real size, then a push-through goes to the statement insert.

`scripts/qa_check.py` cannot measure pixels without stills; scale is manual check **M2** in the QA report.
