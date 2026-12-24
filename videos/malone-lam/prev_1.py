"""Owner-approved check stills (24 Dec 2026): the stuffed animal + Malone Lam -> previews/"""
from ml_props import *                                           # noqa: F401,F403
import hk_core as HC
from engine import cast as CA
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def save(fn, name):
    s = skia.Surface(W, H); c = s.getCanvas(); fn(c); s.makeImageSnapshot().save(str(OUT / name), skia.kPNG); print(name)
def desk_side(c):
    g(c, 0, 0, W, 700, '#2E3770', '#1B2250'); glow(c, 1450, 120, 800, '#FFD58A', 80); g(c, 0, 700, W, H, '#8A5A38', '#5A3620'); g(c, 0, 700, W, 712, '#B98456', '#9A6A42')
def bear(c):
    desk_side(c)
    for x, st, lab in ((360, 'closed', 'MAILED'), (960, 'open', 'CUT OPEN: $25,000'), (1560, 'empty', 'THE END: EMPTY')):
        plush(c, x, 900, 520, state=st); text(c, lab, x, 1010, 50, '#FFFFFF', align='center')
    text(c, 'STUFFED ANIMAL (HERO OBJECT)', 960, 96, 60, '#FFFFFF', align='center')
LOOKS = [('lam', 'PLEASED', dict(eyes='half', mouth='smirk', brow=.3, brow_lift=.5, face=.2, arms=('pocket', 'present'))),
         ('lam', 'SHOWING OFF', dict(eyes='happy', mouth='open', brow=.7, tilt=-5, arms=('down', 'cheer'))),
         ('lam', 'TIPPED OFF', dict(eyes='wide', mouth='o', brow=.9, sweat=.6, arms=('down', 'count'))),
         ('lam_court', 'IN COURT', dict(eyes='dot', mouth='flat', brow=.2, brow_tilt=-.5, arms=('down', 'down')))]
def lam(c):
    g(c, 0, 0, W, 900, '#3A2E6E', '#1B2250'); g(c, 0, 900, W, H, '#232A5C', '#151B3A'); glow(c, 960, 500, 900, '#FFD58A', 38)
    for i, (k, lab, kw) in enumerate(LOOKS):
        x = 260 + i * 467; contact(c, x, 920, 105); kit.draw_char(c, x, 920, 1.2, CA.CAST[k], rim=RIM_NIGHT, **kw); text(c, lab, x, 1010, 46, '#FFFFFF', align='center')
    text(c, 'MALONE LAM', 960, 96, 60, '#FFFFFF', align='center')
def hook(c):
    """n001: the cut-open bear on the detective's desk (detective behind it)."""
    import office25d as OF
    from detective_emotions import EMOTIONS
    from hk_props import case_folder
    cam = dict(x=40, y=95, zoom=1.42); kw = dict(EMOTIONS['suspicious'], arms=('down', 'chin'), face=-.55, pupil=-.9)
    def act(k):
        kit.draw_char(k, 1200, 1015, 1.0, CA.CAST['detective'], hat=True, rim=RIM_NIGHT, **kw)
    OF.frame(c, 2.0, cam, actors=act)
    plush(c, 880, 752, 262, state='open')                            # desk top runs y 703..760 in this camera: everything sits on it
    bill(c, 1008, 738, 84, -5, thick=8); bill(c, 1012, 724, 84, 4, thick=8)
    WG.tag(c, '$25,000', 690, 545, 1.0, rot=-5, hang=(795, 575), size=46)
sys.path.insert(0, str(REPO / 'characters'))
if __name__ == '__main__':
    save(bear, 'bear.png'); save(lam, 'lam.png'); save(hook, 'hook.png')
