"""Preview stills of the first GTA places + props (owner OK, 7 Dec 2026). python preview_hook.py -> previews/*.png"""
import skia
from places_hook import *
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def save(s, n): s.makeImageSnapshot().save(str(OUT / n), skia.kPNG); print(OUT / n)
s = skia.Surface(W, H); c = s.getCanvas()
c.clear(skia.ColorBLACK); draw_place(c, STORE, 1.0, 1300, 540, lives={'far': lambda k: st_tv(k, 1.5),
          'main': lambda k: receipt_printing(k, PRINT_SLOT[0], PRINT_SLOT[1], 180, .55)}); save(s, 'p1_store_inside.png')
c.clear(skia.ColorBLACK); draw_place(c, STORE_FRONT, 1.0, 1450, 540); save(s, 'p1_store_outside.png')
c.clear(skia.ColorBLACK); draw_place(c, MIAMI_SUNSET, 1.0, 1900, 540); save(s, 'p2_miami_sunset.png')
c.clear(skia.ColorBLACK); draw_place(c, MIAMI_NIGHT, 1.0, 1900, 540); save(s, 'p2_miami_night.png')
c.clear(skia.ColorBLACK); sky(c, 0, 0, W, H, 'night', seed=1)
receipt(c, 230, 60, 380, 1.0)
receipt(c, 560, 60, 300, 1.0, slices=[('STORE', .55, .75, LOSS), ('CONSOLE STORE', .75, 1.0, CYAN)])
gta_box(c, 1000, 300, 230); gta_box(c, 1500, 300, 230, 0, 'open', 'code')
code_card(c, 1100, 790, 200, 'blank'); code_card(c, 1350, 790, 200, 'redeemed')
display(c, 1520, 650, 1880, 820, '$3,790,000,000', YEL, 'FIRST DAY')
tag(c, 'NO DISC', 1700, 900); date_tag(c, 'NOV 19 2026')
car(c, 300, 1040, 380); crowd(c, 560, 940, 1050, 150, 6, seed=3, a=230, col='#000000')
for i, x in enumerate((1050, 1260)): palm(c, x, 1070, 220, .1, ('day', 'night')[i], 5 + i)
rockstar_logo(c, 1480, 1000, .6); taketwo_logo(c, 1620, 1010, .55)
save(s, 'props_sheet.png')
