"""Preview: the new UK roles for the GTA 6 hacker video next to Kurtaj and the detective -> previews/cast_check.png"""
import sys, pathlib, skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from hk_lib import *                                             # noqa: F401,F403
from engine import cast as CA
W_, H_ = 1920, 1080; s = skia.Surface(W_, H_); c = s.getCanvas()
g(c, 0, 0, W_, H_, '#2E3770', '#1B2250'); c.drawRect(skia.Rect(0, 860, W_, H_), skia.Paint(Color=skia.Color(58, 46, 110)))
ROW = [('ukpolice', 'UK POLICE', dict(arms=('hold', 'down'))), ('ukjudge', 'CROWN COURT JUDGE', dict(arms=('down', 'down'), brow=.2)),
       ('ukguard', 'PRISON OFFICER', dict(arms=('down', 'down'))), ('doctor', 'DOCTOR', dict(arms=('hold', 'down'))),
       ('developer', 'DEVELOPER', dict(arms=('hold', 'down'))), ('developer2', 'DEVELOPER 2', dict(arms=('down', 'down'))),
       ('kurtaj', 'KURTAJ (locked)', dict(eyes='dot', mouth='flat')), ('detective', 'DETECTIVE (locked)', dict(arms=('down', 'hold')))]
for i, (k, lab, kw) in enumerate(ROW):
    x = 130 + i * 238; contact(c, x, 860, 70)
    kit.draw_char(c, x, 860, .72, CA.CAST[k], hat=k not in ('ukguard', 'doctor', 'developer', 'developer2'), **kw)
    text(c, lab, x, 960, 24, '#FFFFFF', align='center')
s.makeImageSnapshot().save(str(HERE / 'previews' / 'cast_check.png'))
print('previews/cast_check.png')
