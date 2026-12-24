"""Check stills, places batch 1 -> previews/ (python3 prev_2.py [kitchen mansion dock under])"""
from ml_places import *                                          # noqa: F401,F403
from engine import cast as CA
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def kitchen(c):
    KITCHEN.frame(c, 1.0, {}, lives={'table': lambda c, t: (laptop(c, t, 'safe', .0), ring(c, t))})
def mansion(c):
    def act(c):
        for x, k, kw in zip(DESKS, ('caller', 'caller2', 'caller3'), (dict(face=.4, mouth='smile', eyes='half', arms=('gesture', 'down')), dict(face=.3, mouth='open', brow=.5, arms=('down', 'gesture')), dict(face=.4, mouth='mid', arms=('chin', 'down')))):
            kit.draw_char(c, x - 60, 1010, .86, CA.CAST[k], rim='#BFD9FF', light=-1, **kw)
    MANSION.frame(c, 1.0, {}, actors=act)
def dock(c):
    def act(c):
        contact(c, 1110, 826, 56); kit.draw_char(c, 1110, 826, .62, CA.CAST['lam'], rim='#FFD58A', face=.6, pupil=.8, eyes='wide', mouth='flat', brow=.7, brow_tilt=-.4, arms=('down', 'present'))
        cell(c, 1300, 750, .8, 24)
    DOCK.frame(c, 1.4, {}, lives={'house': lambda c, t: police(c, t)}, actors=act)
def under(c):
    UNDER.frame(c, 1.15, {}, lives={'back': lambda c, t: surface(c, t, 1.0), 'mid': lambda c, t: (bubbles(c, t, 1010, 560), fish(c, 1430, 430, .9), fish(c, 1510, 490, .7), fish(c, 1390, 505, .6))}, actors=lambda c: cell(c, 1010, 580, 2.6, 28))
if __name__ == '__main__':
    for n in (sys.argv[1:] or ('kitchen', 'mansion', 'dock', 'under')):
        s = skia.Surface(W, H); globals()[n](s.getCanvas()); s.makeImageSnapshot().save(str(OUT / f'{n}.png'), skia.kPNG); print(n)
