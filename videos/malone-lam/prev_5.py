"""Check sheet, props batch 2 -> previews/props.png"""
from ml_props2 import *                                          # noqa: F401,F403
CELLS = [lambda c: club_receipt(c, 480, 500, h=880), lambda c: laundry(c, 540, 960, 1.7), lambda c: name_list(c, 480, 510, circle=1), lambda c: alerts(c, 480, 500),
 lambda c: (day_card(c, 280, 330, 7, 'AUG 25', 1.2, -4), day_card(c, 680, 640, 31, 'SEPT 18', 1.4, 4, True)), lambda c: tow_truck(c, 480, 760, .74, .1, load=lambda k: car(k, -40, 0, .78, 'super', refl=False, lights=False)), lambda c: (google(c, 280, 300, 1.4), gemini(c, 680, 300, 1.4), car_badge(c, 180, 720, 'lamborghini', 1.1), car_badge(c, 480, 720, 'ferrari', 1.1), car_badge(c, 780, 720, 'rolls', 1.1)), lambda c: (llc_form(c, 480, 300), lease(c, 1500, 0)),
 lambda c: lease(c, 480, 500), lambda c: text_thread(c, 480, 500), lambda c: (c.scale(.86, .86), jail_call(c, 560, 330), judge_quote(c, 560, 860)), lambda c: (court_order(c, 330, 300), case_folder(c, 560, 740, 560, stamp_t=2, case='CASE 003')), 
 lambda c: bear_tally(c, 480, 460, 23), ]
if __name__ == '__main__':
    S_ = skia.Surface(960 * 5 // 2, 1000 * 3 // 2); k = S_.getCanvas(); k.scale(.5, .5)
    for i, fn in enumerate(CELLS):
        k.save(); k.translate((i % 5) * 960, (i // 5) * 1000); k.clipRect(skia.Rect(0, 0, 960, 1000)); g(k, 0, 0, 960, 1000, '#2E3770', '#171C44'); k.drawRect(skia.Rect(0, 0, 960, 1000), st(4, '#0B1230')); fn(k); k.restore()
    S_.makeImageSnapshot().save(str(HERE / 'previews' / 'props.png'), skia.kPNG); print('props.png')
