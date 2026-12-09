"""Check stills: SHOP, SERVER (+ alert), UBER (+ screens going dark), STUDIO (+ message), BEDROOM door open -> previews/places3_check.png"""
from hk_places3 import *
from hk_places2 import BEDROOM, screens, door_open, CHAIR_X
from engine.cast import CAST
K = CAST['kurtaj']; DEV = CAST['developer']; DEV2 = CAST['developer2']
def shop(c):
    SHOP.frame(c, 1.0, {}, actors=lambda c: (contact(c, 1200, 900, 44), kit.draw_char(c, 1200, 900, .45, K, hat=True, rim=RIM_NIGHT, face=-.5, eyes='dot', mouth='flat')))
def server(c):
    SERVER.frame(c, 1.0, {}, lives={'back': lambda c, t: rack_alert(c, t, 1.0)},
                 actors=lambda c: (contact(c, 820, 1000, 70), kit.draw_char(c, 820, 1000, .86, DEV, rim='#4FA8FF', face=.3, eyes='wide', mouth='o')))
def uber(c):
    UBER.frame(c, 1.0, {}, lives={'desks': lambda c, t: uber_screens(c, t, .45)},
               actors=lambda c: (contact(c, 1180, 900, 60), kit.draw_char(c, 1180, 900, .7, DEV2, face=-.3, eyes='wide', mouth='o', arms=('gesture', 'gesture'))))
def studio(c):
    STUDIO.frame(c, 1.0, {}, lives={'desks': lambda c, t: studio_screens(c, t, 'msg', 1.0)},
                 actors=lambda c: (contact(c, 1080, 900, 60), kit.draw_char(c, 1080, 900, .7, DEV, face=-.4, eyes='wide', mouth='frown')))
def bedroom(c):
    BEDROOM.frame(c, 1.0, {}, lives={'back': lambda c, t: (screens(c, t), door_open(c, t, 1.0))},
                  actors=lambda c: sit_char(c, CHAIR_X, 846, .95, K, hat=True, rim='#BFE4FF', face=.6, pupil=.9, eyes='half', mouth='flat', arms=('hold', 'hold')))
sheet = skia.Surface(1920, 1080 + 1080); k = sheet.getCanvas()
for i, fn in enumerate((shop, server, uber, studio, bedroom)):
    s = skia.Surface(1920, 1080); fn(s.getCanvas()); img = s.makeImageSnapshot()
    if i == 0: k.drawImage(img, 0, 0)
    else: k.save(); k.translate(((i - 1) % 2) * 960, 1080 + ((i - 1) // 2) * 540); k.scale(.5, .5); k.drawImage(img, 0, 0); k.restore()
sheet.makeImageSnapshot().save(str(HERE / 'previews' / 'places3_check.png'), skia.kPNG); print('ok')
