"""Check sheet of the paper props -> previews/props_check.png"""
from hk_props import *
s = skia.Surface(1920, 1080); c = s.getCanvas(); c.drawRect(skia.Rect(0, 0, 1920, 1080), sp(linear(0, 0, 0, 1080, [col('#6A4126'), col('#3E2414')])))
case_folder(c, 330, 260, 520, stamp_t=1.0)
def inner(c, w, h): game_photo(c, w * .3, h * .5, w * .42, rot=-4); court_paper(c, w * .72, h * .52, w * .4, rot=3)
case_folder(c, 330, 760, 520, open_k=1.0, inner=inner)
court_paper(c, 960, 540, 560, s7=1.0, srel=1.0); judge_hand(c, 1220, 900, .7, 1.0)
cost_sheet(c, 1580, 470, 480, val=5000000, tag_u=1.0); keyboard(c, 1580, 950)
s.makeImageSnapshot().save(str(HERE / 'previews' / 'props_check.png'), skia.kPNG); print('ok')
