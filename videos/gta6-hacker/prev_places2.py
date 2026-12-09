"""Check stills: STREET (night, + police lights), BEDROOM -> previews/places2_check.png"""
from hk_places2 import *
from engine.cast import CAST
K = CAST['kurtaj']; P = CAST['ukpolice']
def street(c):
    STREET.frame(c, 1.0, dict(zoom=1.2, y=60), lives={'houses': street_life},
                 actors=lambda c: (contact(c, 760, 842, 30), kit.draw_char(c, 760, 842, .25, K, hat=True, rim=RIM_NIGHT, legs=walk_legs(.3), face=.4, eyes='dot', mouth='flat')))
def arrest(c):
    STREET.frame(c, 1.0, dict(zoom=1.2, y=60), lives={'houses': street_life, 'fore': lambda c, t: police(c, t)},
                 actors=lambda c: (contact(c, 1000, 842, 30), kit.draw_char(c, 1000, 842, .25, P, hat=True, rim='#7FA2FF', face=-.4, eyes='dot', mouth='flat')))
def bedroom(c):
    BEDROOM.frame(c, 1.0, dict(zoom=1.0), lives={'back': lambda c, t: screens(c, t)},
                  actors=lambda c: sit_char(c, CHAIR_X, 846, .95, K, hat=True, rim='#BFE4FF', face=.6, pupil=.9, eyes='half', mouth='flat', arms=('hold', 'hold')))
J = CAST['ukjudge']; G = CAST['ukguard']; D = CAST['doctor']
def hospital(c):
    HOSPITAL.frame(c, 1.0, dict(zoom=1.0), actors=lambda c: (contact(c, 600, 1000, 90), kit.draw_char(c, 600, 1000, 1.05, D, rim='#EAF6FF', face=.4, eyes='dot', mouth='flat', arms=('hold', 'down'))))
def court(c):
    def act(c):
        kit.draw_char(c, 960, 560, .5, J, hat=True, face=0, eyes='half', mouth='flat', arms=('down', 'down'))
        kit.draw_char(c, 1640, 860, .42, G, face=-.5); kit.draw_char(c, 1820, 860, .42, K, hat=True, face=-.6, pupil=-.8, eyes='dot', mouth='flat')
    CROWN.frame(c, 1.0, dict(zoom=1.0), actors=act)
sheet = skia.Surface(1920, 1080 + 1080); k = sheet.getCanvas()
for i, fn in enumerate((street, arrest, bedroom, hospital, court)):
    s = skia.Surface(1920, 1080); fn(s.getCanvas()); img = s.makeImageSnapshot()
    if i == 0: k.drawImage(img, 0, 0)
    else: k.save(); k.translate(((i - 1) % 2) * 960, 1080 + ((i - 1) // 2) * 540); k.scale(.5, .5); k.drawImage(img, 0, 0); k.restore()
sheet.makeImageSnapshot().save(str(HERE / 'previews' / 'places2_check.png'), skia.kPNG); print('ok')
