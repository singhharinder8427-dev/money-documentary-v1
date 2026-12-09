"""Preview: Arion Kurtaj in cap + black mask + hoodie (owner, 8 Dec 2026) - 5 poses + the detective for scale.
   python3 videos/gta6-hacker/hacker_preview.py -> videos/gta6-hacker/previews/hacker_preview.png"""
import sys, pathlib, skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import kit
from engine.cast import CAST
from engine.kit import fp
POSES = [('neutral', dict(eyes='dot', mouth='flat', arms=('down', 'down'))),
         ('typing at night', dict(eyes='half', mouth='flat', face=.2, pupil=.6, arms=('hold', 'hold'))),
         ('smirk (the leak)', dict(eyes='half', mouth='smirk', brow=.1, brow_tilt=.5, face=-.2, arms=('down', 'hold'))),
         ('walking out', dict(eyes='dot', mouth='flat', face=.4, arms=('down', 'down'), tilt=-3)),
         ('caught', dict(eyes='wide', mouth='o', brow=.8, arms=('gesture', 'gesture')))]
W, H = 1920, 760; s = skia.Surface(W, H); c = s.getCanvas()
c.drawRect(skia.Rect(0, 0, W, H), kit.sp(kit.linear(0, 0, 0, H, [kit.col('#2E3770'), kit.col('#0B1230')])))
f = skia.Font(skia.Typeface('DejaVu Sans', skia.FontStyle.Bold()), 24)
for i, (name, kw) in enumerate(POSES + [('(detective, same scale)', None)]):
    x, floor = 160 + i * 320, 640; c.drawOval(skia.Rect(x - 60, floor - 10, x + 60, floor + 10), fp('#000000', 120, blur=6))
    if kw is None: kit.draw_char(c, x, floor, .8, CAST['detective'], hat=True, rim='#9FB8F0', eyes='dot', mouth='smirk', arms=('down', 'down'))
    else: kit.draw_char(c, x, floor, .8, CAST['kurtaj'], hat=True, rim='#9FB8F0', **kw)
    c.drawString(name, x - f.measureText(name) / 2, floor + 50, f, fp('#FFFFFF'))
out = HERE / 'previews' / 'hacker_preview.png'; s.makeImageSnapshot().save(str(out), skia.kPNG); print(out)
