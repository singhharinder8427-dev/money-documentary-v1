"""Check stills of the new places (court, hotel, forum screen) with the cast in front -> previews/places_check.png"""
from hk_places import *
from engine.cast import CAST
K = CAST['kurtaj']
def court(c):
    COURT.frame(c, 1.0, dict(zoom=1.9, x=0, y=140), lives={'building': lambda c, t: court_doors(c, t, .9), 'fore': lambda c, t: press(c, t, (0.95,))},
                actors=lambda c: (contact(c, 960, 790, 20), kit.draw_char(c, 960, 790, .21, K, hat=True, rim=RIM_WARM, legs=walk_legs(.3), eyes='dot', mouth='flat')))
def hotel(c):
    def act(c):
        kit.draw_char(c, 980, 867, .6, K, hat=True, rim='#BFE4FF', face=-.5, pupil=-.8, eyes='half', mouth='flat', arms=('hold', 'hold'))
    HOTEL.frame(c, 1.0, dict(zoom=1.0), actors=act, lives={'tv': lambda c, t: stick(c, t)})
def screen(c):
    c.clear(col('#000000')); forum(c, (160, 90, 1760, 990), 9.0, 0.0)
sheet = skia.Surface(1920, 1080 + 540); k = sheet.getCanvas()
for i, fn in enumerate((court, hotel, screen)):
    s = skia.Surface(1920, 1080); fn(s.getCanvas()); img = s.makeImageSnapshot()
    if i == 0: k.drawImage(img, 0, 0)
    else: k.save(); k.translate((i - 1) * 960, 1080); k.scale(.5, .5); k.drawImage(img, 0, 0); k.restore()
sheet.makeImageSnapshot().save(str(HERE / 'previews' / 'places_check.png'), skia.kPNG); print('ok')
