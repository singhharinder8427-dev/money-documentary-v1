"""Showcase v7 (owner, 3 Dec 2026): the 20 paper props (paper_props.py) on 4 catalogue sheets, 5 per sheet, numbered.
Writes props_1..4.png into this folder."""
import sys, pathlib, skia
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(__file__).parent
for p in (ROOT / '.claude/skills/documentary-animator', OUT): sys.path.insert(0, str(p))
from engine import widgets as w
from engine import paper as PP
from engine.paper import grad
W, H = 1920, 1080
SLOTS = [(360, 300, .62), (960, 300, .62), (1560, 300, .62), (620, 790, .62), (1300, 790, .62)]   # x, y, scale

for sheet in range(4):   # first 20 props
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawRect(skia.Rect(0, 0, W, H), grad(0, H, ['#EEF2F7', '#E2E8F0']))
    for k, (x, y, sc) in enumerate(SLOTS):
        i = sheet * 5 + k; name, fn = PP.PROPS[i]
        c.save(); c.translate(x, y); c.scale(sc, sc); fn(c, 0, 0); c.restore()
        w.text(c, f'{i + 1}. {name}', x, y + 245, 36, PP.INK, align='center')
    s.makeImageSnapshot().save(str(OUT / f'props_{sheet + 1}.png'), skia.kPNG); print('props', sheet + 1)
