# GTA 6 video - asset library QA log (7 Dec 2026)

Video: "How GTA 6 Sold $3.79 Billion in One Day". Assets: `videos/gta6-one-day/flat_gta.py`, `places_hook.py`, `places_all.py`.
Stills: `python3 render_library.py` -> `previews/lib_<name>.png` + contact sheet `previews/lib_sheet.jpg` (23 tiles), authorised by the owner.

## Method
Every still checked against QA_CHECKLIST (M2 scale / grounding / z-order, M3 calm background behind numbers, M4 colour = the Vice City
palette for this video, M5 typed cards, M7 stray elements), the "watch on mute" rule (4c: every number sits on its object), FIXES 72
(jointless crowds) and the 3f grounding check (nothing floating, furniture complete, depth order). `scripts/qa_check.py` and the layout
probe run on shot code, which does not exist yet; they run at the shot stage.

## Previews (P1 / P2 + hero props) - 11 findings, all fixed
Counter off-centre; receipt printed downward (now rises out of the slot); box pyramid overlapping; porthole read as a sun; storey scale;
hotels too tall; people too big; real hotel names (now generic SURF / CORAL / LUNA / VICE / PALMS); black side-street gaps;
receipt labels covered text (now side tabs); logo cut on the code card + cramped stamp.

## Library round 1 - 17 findings, all fixed
1. Flashback tint rendered blank (colour matrix offsets must be 0..1).
2. Warehouse display hidden behind a rack.
3. Cinema board over the marquee.
4. Console intersecting a shelf.
5. BUDGET label over the binder shelf.
6. Papers floating in the air (now on clipboards or lying flat).
7. Ledger total overlapping its lines.
8. Courtroom crest + chair read as a person (redesigned: shield with supporters, chair top only).
9. Calendar "2025" overflowing the page.
10. Kitchen phone with no stand.
11. Investor logo cut at the screen edge.
12. Investor chairs covering the bar labels.
13. Hacker screens misaligned with their monitors.
14-16. Screen texts overflowing (stock, editions, handle scaled to fit).
17. BREACH alert cut at the frame edge.

## Round 2 - 6 findings, all fixed
1. Warehouse display still behind a rack (moved to the aisle, x 1000-1600).
2. Cinema board cramped (resized, moved clear of the marquee).
3. CRT sales counter unreadable under the flashback tint (live screens now drawn untinted on top).
4. LAUNCH TONIGHT overlapping the shelves (moved to y=120).
5. Kitchen statement standing upright (now `paper_flat`).
6. Ransom / handle text overflow (scaled).

## Round 3 - final sheet: clean
All fixes visible. Cinema board pulled in from the right edge; budget still re-checked full size (ledger readable, nothing floating).

## Accepted (by design, at the default library camera)
- OPEN sign and the WITNESS label sit near the frame edge in the wide library view; shots frame them with the camera.
- Small sub-labels on the cinema board (WHOLE THEATER RUN / ONE DAY) - the shot pushes in on the board.

## Still to do (TODO before render)
- GTA VI logo gradient: sample the real colours from Rockstar's official art and list them in `sources.md` (rule 3b).
- Ultimate edition price: confirm before it appears on any screen.
- Verify Take-Two / PlayStation / Xbox brand colours from their official brand pages and list them in `sources.md`.

## Second asset generation (shot plan needs) - 7 Dec 2026
New: BOX_MOUNTAIN, CITY_MODEL, STORE2008, TOWER, six paper props, shelf props, US map, cash-slot screen (`places_extra.py`).
Round 1 - 5 findings, all fixed:
1. Box-mountain sign sat on top of the boxes with no visible posts (raised; posts stand on the top box).
2. US map north-east corner was a thin spike (outline softened).
3. Paper props overlapped on the check sheet, so their text could not be judged (sheet re-laid out; each prop checked: nothing cut).
4. Take-Two tower top and logo out of frame (rebuilt at frame scale: box 300 wide, tower on it, crown + logo in view).
5. Black strip under the tower skyline (sidewalk band added in the far layer).
Round 2 - full sheet (30 tiles): clean.
Shot plan: `shot_plan.md` (101 shots, every line covered, mute line per shot) from `make_shot_plan.py`.
