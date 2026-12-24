"""Check stills, places batch 3 -> previews/ (python3 prev_4.py [pack parking lane lane_after adobe])"""
from ml_places3 import *                                         # noqa: F401,F403
from engine import cast as CA
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def pack(c):
    def act(c):
        kit.draw_char(c, 806, 985, 1.02, CA.CAST['cashguy'], rim='#FFF1CC', face=-.35, pupil=-.7, eyes='dot', mouth='smirk', arms=('push', 'down'))
    PACK.frame(c, 1.0, {}, actors=act)
def parking(c):
    def act(c):
        car(c, 1290, 1010, 1.12, 'sedan', '#2E3248', '#0E1020', refl=False, riders=(20,)); trunk_lid(c, 868, 792)
        contact(c, 556, 1000, 84); kit.draw_char(c, 556, 1000, .82, CA.CAST['cashguy'], rim='#DCE6FF', face=.5, pupil=.8, eyes='half', mouth='flat', brow_tilt=-.3, arms=('down', 'push'))
        duffel(c, 762, 822, 190, 5, open_k=1)
    PARKING.frame(c, 1.0, {}, actors=act)
def lane(c):
    def act(c): car(c, 620, 900, .62, 'suv', '#F2F0EA', '#A9A4AC', refl=False, lights=False, riders=(-10, -280)); bow(c, 790, 757, .56); van(c, 1610, 1000, .72)
    LANE.frame(c, 1.0, {}, actors=act)
def lane_after(c):
    LANE.frame(c, 1.0, dict(x=60, y=110, zoom=1.25), actors=lambda c: keys(c, 760, 985, 1.5, -12))
def adobe(c):
    ADOBE.frame(c, .3, {}, lives={'house': lambda c, t: (window(c, t), camera_led(c, t))}, actors=lambda c: tripod_phone(c, .3, 330, 1062, .95))
if __name__ == '__main__':
    N = ('pack', 'parking', 'lane', 'lane_after', 'adobe')
    for n in (sys.argv[1:] or N):
        s = skia.Surface(W, H); globals()[n](s.getCanvas()); s.makeImageSnapshot().save(str(OUT / f'{n}.png'), skia.kPNG); print(n)
    from PIL import Image
    S = Image.new('RGB', (2560, 2160))
    for i, n in enumerate(N): S.paste(Image.open(OUT / f'{n}.png').convert('RGB').resize((1280, 720)), ((i % 2) * 1280, (i // 2) * 720))
    S.save(OUT / 'batch3.png')
