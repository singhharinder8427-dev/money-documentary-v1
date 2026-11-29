"""Preview of Chen Zhi (PENDING) next to locked characters for scale.
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/bitcoin-seizure/character_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine.actor import Actor
from engine.core import W, H, F_TITLE, F_LABEL, NAVY, GOLD, WHITE
from engine.kit import label, rect, text_w
from engine import logos
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(246, 239, 226))
ROW = [('chen', 'CHEN ZHI', 'NEW - real, pending', dict(face=.25, mouth='flat')),
       ('chen', 'CHEN ZHI', 'smirk, turned', dict(face=-.45, mouth='smile')),
       ('scammer', 'THE SCAMMER', 'locked (reused)', dict(face=-.3, mouth='smile')),
       ('saver', 'THE SAVER', 'locked (reused)', dict(face=.3, mouth='o'))]
for i, (w, nm, sub, kw) in enumerate(ROW):
    x = 260 + i * 470
    Actor(w, x, 760, 1.0, light=1, rim='#FFE3A6', **kw).draw(c, 1.0)
    rect(c, x - 200, 862, x + 200, 982, NAVY, 5, r=10)
    label(c, nm, x, 912, 36 * min(1, 360 / text_w(nm, 36, F_TITLE)), GOLD, font=F_TITLE, align='center', skew=0)
    label(c, sub, x, 960, 24, WHITE, font=F_LABEL, align='center', skew=0)
rect(c, 1500, 40, 1880, 200, '#F4EFE2', 4, r=10); logos.prince_crown(c, 1690, 105, 80)
label(c, 'PRINCE crown (rough)', 1690, 185, 22, NAVY, font=F_LABEL, align='center', skew=0)
surf.makeImageSnapshot().save(str(OUT / 'chen_preview.png'), skia.kPNG); print('wrote chen_preview.png')
