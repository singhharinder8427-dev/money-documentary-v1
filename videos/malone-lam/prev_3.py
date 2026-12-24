"""Check stills, places batch 2 -> previews/ (python3 prev_3.py [club showroom garage warehouse warehouse_empty])"""
from ml_places2 import *                                         # noqa: F401,F403
from engine import cast as CA
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def club(c):
    def act(c):
        contact(c, 610, PLAT + 6, 56); kit.draw_char(c, 690, PLAT + 8, .72, CA.CAST['lam'], rim='#FF7AB8', face=.4, eyes='happy', mouth='open', brow=.7, tilt=-6, arms=('down', 'cheer'))
        for x, y, w, r_ in ((905, 420, 78, 24), (1040, 350, 72, -30)): handbag(c, x, y, w, r_)
    CLUB.frame(c, .6, {}, lives={'back': lambda c, t: beams(c, t), 'table': lambda c, t: (sparkler(c, t, 292, 590), sparkler(c, t, 532, 590)), 'front': crowd}, actors=act)
def showroom(c):
    SHOWROOM.frame(c, 1.0, {}, lives={'floor': lambda c, t: lineup(c, t, 12)}, actors=lambda c: (contact(c, 960, 1000, 70), kit.draw_char(c, 960, 1000, .66, CA.CAST['lam'], rim=RIM_WARM, eyes='half', mouth='smirk', brow_lift=.5, arms=('present', 'present'))))
def garage(c):
    from detective_emotions import EMOTIONS
    SHOWROOM.frame(c, 1.0, {}, lives={'floor': lambda c, t: lineup(c, t, empty=True)}, actors=lambda c: (contact(c, 960, 1000, 74), kit.draw_char(c, 960, 1000, .66, CA.CAST['detective'], hat=True, rim=RIM_NIGHT, **dict(EMOTIONS['thinking'], arms=('hold', 'chin'))), kit.notebook(c, 960, 1000, .66, ('hold', 'chin'), side=-1)))
def warehouse(c):
    WAREHOUSE.frame(c, 1.0, {}, lives={'back': lambda c, t: forklift(c, 1010, 836, .62)}, actors=lambda c: (contact(c, 800, 903, 82), kit.draw_char(c, 800, 903, .8, CA.CAST['detective'], hat=True, rim=RIM_WARM, eyes='wide', mouth='o', brow=.8, face=.3, arms=('down', 'present'))))
def warehouse_empty(c):
    WAREHOUSE_EMPTY.frame(c, 1.0, {}, lives={'back': dust}, actors=lambda c: (contact(c, 860, 903, 82), kit.draw_char(c, 860, 903, .8, CA.CAST['detective'], hat=True, rim=RIM_NIGHT, eyes='half', mouth='flat', brow_tilt=.4, face=.35, arms=('down', 'hold'))))
sys.path.insert(0, str(REPO / 'characters'))
if __name__ == '__main__':
    for n in (sys.argv[1:] or ('club', 'showroom', 'garage', 'warehouse', 'warehouse_empty')):
        s = skia.Surface(W, H); globals()[n](s.getCanvas()); s.makeImageSnapshot().save(str(OUT / f'{n}.png'), skia.kPNG); print(n)
    from PIL import Image
    S = Image.new('RGB', (2560, 2160))
    for i, n in enumerate(('club', 'showroom', 'garage', 'warehouse', 'warehouse_empty')): S.paste(Image.open(OUT / f'{n}.png').convert('RGB').resize((1280, 720)), ((i % 2) * 1280, (i // 2) * 720))
    S.save(OUT / 'batch2.png')
