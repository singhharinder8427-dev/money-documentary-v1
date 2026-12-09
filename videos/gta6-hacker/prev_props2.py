"""Check sheet for props batch 2 (R1-R13 + logos), with Kurtaj at s=.6 (1.98 px/cm) for scale -> previews/props2_check.png"""
# sizes: chest w=119 (60 cm) and TV w=242 (122 cm) at 1.98 px/cm (Kurtaj s=.6)
from hk_props2 import *
from engine.cast import CAST
K = CAST['kurtaj']
def sheet_a(c):
    c.clear(col('#2E3770')); g(c, 0, 820, 1920, 1080, '#3A3456', '#221E36')
    logo_strip(c, 960, 90, 110, ['samsung', 'microsoft', 'nvidia', 'bt', 'ee', 'uber', 'revolut'], 1.0)
    ransom_note(c, 220, 420, 300, -4); gpu(c, 560, 360, 300, 0, 1.0); phones_row(c, 860, 600, 5, 60, .5)
    btc_chest(c, 1360, 900, 119); kit.draw_char(c, 1560, 900, .6, K, hat=True, face=-.4, eyes='wide', mouth='o')
    contact(c, 1560, 900, 50); badge_roll(c, 1250, 200, 1.0, 10, 90)
    bill_card(c, 260, 860, 'uber', 300, -3); bill_card(c, 600, 880, 'revolut', 300, 2); bill_card(c, 940, 860, 'ee', 300, -2)
def sheet_b(c):
    c.clear(col('#2E3770')); g(c, 0, 820, 1920, 1080, '#6A4426', '#4E321C')              # a desk top
    scales(c, 300, 840, 420, .6, left=lambda c, px, py: bills_pile(c, px, py, 3, 120), right=lambda c, px, py: birth_card(c, px, py, 130))
    mini_buildings(c, 900, 840, 640, (1.0, .5, -1)); stopwatch(c, 1500, 300, 160, 114); trophy(c, 1750, 840, 360)
    clip_thumb(c, 300, 120 + 60, 360, 'diner'); clip_thumb(c, 720, 180, 360, 'lead', 3); clip_thumb(c, 1130, 200, 360, 'city', -3, 1.0)
def sheet_c(c):
    c.clear(col('#2E3770')); g(c, 0, 900, 1920, 1080, '#3A3456', '#221E36')
    time_cards(c, 260, 260, 300); tally_sheet(c, 700, 300, 320, 23); diary_page(c, 1100, 300, 320)
    licence_diagram(c, 520, 760, 760, 1.0, 1.0)
    trailer_cart(c, 1520, 960, 242, 90000000, 3.0); kit.draw_char(c, 1220, 960, .6, K, hat=True, face=.5, eyes='wide', mouth='open'); contact(c, 1220, 960, 50)
out = skia.Surface(1920, 1080 * 3); k = out.getCanvas()
for i, fn in enumerate((sheet_a, sheet_b, sheet_c)):
    s = skia.Surface(1920, 1080); fn(s.getCanvas()); k.drawImage(s.makeImageSnapshot(), 0, i * 1080)
out.makeImageSnapshot().save(str(HERE / 'previews' / 'props2_check.png'), skia.kPNG); print('ok')
