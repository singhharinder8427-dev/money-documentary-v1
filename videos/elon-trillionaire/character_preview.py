"""Owner preview (5 Dec 2026): Elon Musk at three ages + the recurring cast (PENDING). Stills only.
   cd .claude/skills/documentary-animator && python ../../../videos/elon-trillionaire/character_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine.actor import Actor
from engine.core import W, H, F_TITLE, F_LABEL, NAVY, GOLD, WHITE
from engine.kit import label, rect, text_w
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def lineup(row, name):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(246, 239, 226)); step = W / len(row)
    for i, (w, nm, sub, s, kw) in enumerate(row):
        x = step * (i + .5); Actor(w, x, 760, s, light=1, rim='#FFE3A6', **kw).draw(c, 1.0); bw = step / 2 - 14
        rect(c, x - bw, 840, x + bw, 950, NAVY, 5, r=10)
        label(c, nm, x, 886, 30 * min(1, (2 * bw - 30) / text_w(nm, 30, F_TITLE)), GOLD, font=F_TITLE, align='center', skew=0)
        label(c, sub, x, 930, 22 * min(1, (2 * bw - 20) / text_w(sub, 22, F_LABEL)), WHITE, font=F_LABEL, align='center', skew=0)
    p = OUT / name; surf.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
lineup([('musk_kid', 'ELON, 12', 'Pretoria, school uniform', .62, dict(face=.2, mouth='flat', brow=.3)),
        ('musk_teen', 'ELON, 17', 'one-way ticket, 1989', .78, dict(face=-.2, mouth='smile')),
        ('musk', 'ELON MUSK', 'today: black T-shirt', .92, dict(face=.25, mouth='smirk')),
        ('musk', 'ELON MUSK', '2008: worried', .92, dict(face=-.3, mouth='flat', brow=.6, sweat=0))], 'pv_musk.png')
lineup([('banker', 'THE BANKER', 'bank where his money moves', .85, dict(face=.25, mouth='smile')),
        ('clerk', 'THE TELLER', 'next window', .85, dict(face=-.2, mouth='o')),
        ('saver', 'THE SHAREHOLDER', 'Tesla in her 401(k)', .85, dict(face=.2, mouth='smile')),
        ('nasa', 'THE NASA OFFICIAL', 'the Dec 23 call', .85, dict(face=-.25, mouth='smile'))], 'pv_cast.png')
