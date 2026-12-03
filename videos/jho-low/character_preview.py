"""Owner preview, batch 1 (3 Dec 2026): Jho Low video characters (PENDING) - two line-up sheets. Stills only.
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/jho-low/character_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine.actor import Actor
from engine.core import W, H, F_TITLE, F_LABEL, NAVY, GOLD, WHITE
from engine.kit import label, rect, text_w
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)

def lineup(row, name, s=.85):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(246, 239, 226))
    step = W / len(row)
    for i, (w, nm, sub, kw, hat) in enumerate(row):
        x = step * (i + .5)
        Actor(w, x, 700, s, light=1, rim='#FFE3A6', hat=hat, **kw).draw(c, 1.0)
        bw = step / 2 - 14
        rect(c, x - bw, 820, x + bw, 930, NAVY, 5, r=10)
        label(c, nm, x, 866, 30 * min(1, (2 * bw - 30) / text_w(nm, 30, F_TITLE)), GOLD, font=F_TITLE, align='center', skew=0)
        label(c, sub, x, 910, 22 * min(1, (2 * bw - 20) / text_w(sub, 22, F_LABEL)), WHITE, font=F_LABEL, align='center', skew=0)
    p = OUT / name; surf.makeImageSnapshot().save(str(p), skia.kPNG); print(p)

lineup([('jholow', 'JHO LOW', 'charged - denies wrongdoing', dict(face=.2, mouth='smile'), False),
        ('jholow', 'JHO LOW', 'serious, turned', dict(face=-.45, mouth='flat'), False),
        ('najib', 'NAJIB RAZAK', 'ex-PM, convicted', dict(face=.2, mouth='flat'), False),
        ('najib', 'NAJIB RAZAK', 'official: songkok', dict(face=-.2, mouth='smile'), True),
        ('leissner', 'TIM LEISSNER', 'ex-Goldman, pleaded guilty', dict(face=.25, mouth='smile'), False),
        ('rogerng', 'ROGER NG', 'ex-Goldman, convicted', dict(face=-.2, mouth='flat'), False),
        ('pras', 'PRAS MICHEL', 'Fugees, convicted', dict(face=-.3, mouth='flat'), False)], 'pv_real.png', s=.78)
lineup([('pitboss', 'THE PIT BOSS', 'casino suit, gold badge', dict(face=.2, mouth='flat'), False),
        ('dealer', 'THE DEALER', 'vest + bow tie', dict(face=-.2, mouth='smirk'), False),
        ('bartender', 'THE BARTENDER', 'vest, bow tie, apron', dict(face=.2, mouth='smile'), False),
        ('mypolice', 'THE OFFICER', 'Malaysia police', dict(face=.2, mouth='o'), True),
        ('spokesman', 'THE SPOKESMAN', 'podium voice', dict(face=-.2, mouth='flat'), False)], 'pv_roles.png')
