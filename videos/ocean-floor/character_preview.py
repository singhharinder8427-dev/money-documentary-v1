"""Owner preview, batch 3 (30 Nov 2026): the new generic roles (PENDING) - line-up + each in their set. Stills only.
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/ocean-floor/character_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine.actor import Actor
from engine.core import W, H, F_TITLE, F_LABEL, NAVY, GOLD, WHITE
from engine.kit import label, rect, text_w, hand_pos
from engine import shots, render, props_ocean as P, widgets as Wd
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM = '#9FB8F0'

surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(246, 239, 226))
ROW = [('geologist', 'THE GEOLOGIST', 'hard hat, work jacket', dict(face=.25, mouth='smile'), True),
       ('engineer', 'THE ENGINEER', 'coveralls, headset', dict(face=.2, mouth='flat'), False),
       ('engineer2', 'THE SECOND ENGINEER', 'coveralls, glasses', dict(face=-.2, mouth='o'), False),
       ('delegate', 'THE DELEGATE', 'Nauru pin, badge', dict(face=.2, mouth='flat'), False),
       ('scientist', 'THE SCIENTIST', 'lab coat', dict(face=-.2, mouth='smile'), False),
       ('scientist2', 'THE SECOND SCIENTIST', 'lab coat', dict(face=-.3, mouth='flat'), False)]
for i, (w, nm, sub, kw, hat) in enumerate(ROW):
    x = 170 + i * 316
    Actor(w, x, 700, .85, light=1, rim='#FFE3A6', hat=hat, **kw).draw(c, 1.0)
    rect(c, x - 150, 820, x + 150, 930, NAVY, 5, r=10)
    label(c, nm, x, 866, 30 * min(1, 270 / text_w(nm, 30, F_TITLE)), GOLD, font=F_TITLE, align='center', skew=0)
    label(c, sub, x, 910, 24, WHITE, font=F_LABEL, align='center', skew=0)
surf.makeImageSnapshot().save(str(OUT / 'pv_cast_lineup.png'), skia.kPNG)

def act(who, x, y, s, face=.3, arms=('down', 'down'), hat=False, **e): return Actor(who, x, y, s, face=face, rim=RIM, hat=hat).pose(0, arms).expression(0, **e)
geo = act('geologist', 760, 1010, 1.0, arms=('down', 'present'), hat=True, mouth='smile')
def deck(c, t):
    hx, hy = hand_pos(760, 1010, 1.0, ('down', 'present'), 1); P.nodule(c, hx, hy - 30, 46, seed=5)
    Wd.lower_third(c, 'THE GEOLOGIST', 'Research ship, Pacific', 1)
stills = [str(OUT / 'pv_cast_lineup.png'),
          render.still(shots.wide('night/ship_deck', [geo, act('clerk', 1260, 1010, 1.0, face=-.3, mouth='o')], overlay=deck), 1.0, str(OUT / 'pv_geologist_deck.png')),
          render.still(shots.wide('night/control_room', [act('engineer', 640, 1040, 1.0, face=-.2, mouth='flat'), act('engineer2', 1280, 1040, 1.0, face=-.4, mouth='o')],
                                  overlay=lambda c, t: Wd.lower_third(c, 'THE ENGINEER', 'Mining trial ship', 1)), 1.0, str(OUT / 'pv_engineers.png')),
          render.still(shots.wide('night/commerce_room', [act('delegate', 960, 1010, 1.0, arms=('down', 'point'), mouth='flat')],
                                  overlay=lambda c, t: Wd.lower_third(c, 'THE DELEGATE', 'Nauru', 1)), 1.0, str(OUT / 'pv_delegate.png'))]
render.contact_sheet(stills, str(OUT / 'qa_batch3.jpg'), cols=2); print(OUT / 'qa_batch3.jpg')

# Andrew Sweetman (REAL, PENDING): front + turned + next to the scientist for scale, and on the seabed-lab placeholder with his name tag
surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(246, 239, 226))
for i, (w, nm, sub, kw) in enumerate([('sweetman', 'ANDREW SWEETMAN', 'NEW - real, pending', dict(face=.2, mouth='open')),
                                      ('sweetman', 'ANDREW SWEETMAN', 'serious, turned', dict(face=-.45, mouth='flat')),
                                      ('scientist', 'THE SCIENTIST', 'batch 3 (scale)', dict(face=-.2, mouth='smile'))]):
    x = 360 + i * 600
    Actor(w, x, 760, 1.0, light=1, rim='#FFE3A6', **kw).draw(c, 1.0)
    rect(c, x - 200, 862, x + 200, 982, NAVY, 5, r=10)
    label(c, nm, x, 912, 36 * min(1, 360 / text_w(nm, 36, F_TITLE)), GOLD, font=F_TITLE, align='center', skew=0)
    label(c, sub, x, 960, 24, WHITE, font=F_LABEL, align='center', skew=0)
surf.makeImageSnapshot().save(str(OUT / 'pv_sweetman.png'), skia.kPNG); print(OUT / 'pv_sweetman.png')
