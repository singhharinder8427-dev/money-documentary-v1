"""GTA 6 asset library stills (owner: render the full library + QA, 7 Dec 2026). python render_library.py [names...] -> previews/lib_*.png + lib_sheet.jpg"""
import sys, skia
from places_hook import *
from places_all import *
from places_extra import *
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
def scr(fn, r_, *a, **k): return lambda c: (c.save(), c.clipRect(skia.Rect(*r_)), fn(c, r_, 1.0, *a, **k), c.restore())
def fb(pl):   # flashback places are drawn through the sunset tint
    return lambda c, z, fx, fy, lives=None: flashback(c, lambda k: draw_place(k, pl, z, fx, fy, lives=lives))
SPECS = {
 'store_inside': (STORE, None, {'far': lambda k: st_tv(k, 1.5), 'main': lambda k: receipt_printing(k, PRINT_SLOT[0], PRINT_SLOT[1], 180, .55)}),
 'store_outside': (STORE_FRONT, None, {}),
 'miami_sunset': (MIAMI_SUNSET, None, {}), 'miami_night': (MIAMI_NIGHT, None, {}),
 'living': (LIVING, None, {'main': scr(scr_countdown, TV_RECT)}),
 'warehouse': (WAREHOUSE, None, {'far': lambda k: wh_display(k, 1)}),
 'cinema': (CINEMA, None, {'far': lambda k: boxoffice_board(k, 1, 1580, 440, 2220, 760)}),
 'store2013': (STORE2013, 'fb', {}, {'main': lambda k: display(k, *CRT_SALES, '$800,000,000', YEL, '24 HOURS', CYAN)}),
 'consoles': (CONSOLES, None, {}),
 'release_row': (RELEASE_ROW, None, {'main': lambda k: gta_box(k, 2060, 561, 100)}),
 'budget': (BUDGET, None, {'main': lambda k: ledger(k, 1050, 600)}),
 'arena': (ARENA, None, {'far': lambda k: jumbotron(k, 1)}),
 'dundee': (DUNDEE, 'fb', {}), 'loft': (LOFT, 'fb', {}),
 'billboards': (BILLBOARDS, None, {'far': scr(scr_trailer, BIG_SCREEN, record=True)}),
 'studio': (STUDIO, None, {'far': lambda k: server_alert(k, 0)}), 'studio_fired': (STUDIO_FIRED, None, {}),
 'courtroom': (COURTROOM, None, {'main': lambda k: court_paper(k, 1400, 640)}),
 'calendar': (CALENDAR, None, {'far': lambda k: calendar_pages(k, 1, 3)}),
 'kitchen': (KITCHEN, None, {'fore': lambda k: (paper_flat(k, 950, 820, 380), phone_stand(k, 1450, 830, 130, scr_stock))}),
 'investor': (INVESTOR, None, {'far': scr(scr_bars, INVESTOR_SCREEN)}),
 'hacker': (HACKER, None, {'main': lambda k: [scr(f, r_)(k) for f, r_ in zip((scr_handle, scr_ransom, scr_crypto), HACK_SCREENS)]}),

 'box_mountain': (BOX_MOUNTAIN, None, {'main': lambda k: (display(k, *MOUNT_SIGN, '230,000,000', YEL, 'COPIES', CYAN), rival_boxes(k, 1))}),
 'city_model': (CITY_MODEL, None, {'main': lambda k: city_model(k, 1, 1.2)}),
 'store2008': (STORE2008, 'fb', {}, {'main': lambda k: display(k, *CRT_SALES, '$500,000,000', YEL, 'FIRST WEEK', CYAN)}),
 'tower': (TOWER, None, {}),
}
def papers_sheet(c):
    wall(c, 0, W, 300, '#2E2058', '#1A1036'); c.drawRect(skia.Rect(0, 300, W, H), P('#6A4A3A')); c.drawRect(skia.Rect(0, 300, W, H), P('#000000', a=40))
    for fn, x, y, kw in ((press_release, 330, 290, {}), (certificate, 960, 270, {}), (newspaper, 1590, 290, {}),
                         (research_report, 330, 800, {}), (pie_handout, 960, 810, {}), (support_ticket, 1590, 810, {})):
        c.save(); c.translate(x, y); c.scale(.62, .62); fn(c, 0, 0, **kw); c.restore()
def props_sheet(c):
    sky(c, 0, 0, W, H, 'night', seed=2); us_map(c, 60, 60, 900, 520, .7)
    scr_cash_slot(c, (980, 60, 1860, 500), 1.0, 1.0); scr_cash_slot(c, (980, 540, 1420, 800), 1.0, 1.0, jam=True)
    box(c, 40, 560, 940, 1060, '#3E2A6E', '#2A1A4E'); price_strip(c, 80, 900, 900, 1.0); gta_box(c, 650, 790, 110); price_sticker(c, 690, 800, 110)
    old_box(c, 300, 790, 110, 'V'); coming_soon_shelf(c, 1460, 760, 1880); desk(c, 1000, 1000, 1880, ('#7A4E3A', '#4E2E22')); payroll_pile(c, 1200, 1000, 12)
def screens_sheet(c):
    sky(c, 0, 0, W, H, 'night', seed=2)
    for (fn, r_, kw) in ((scr_online_shop, (40, 40, 940, 400), {}), (scr_store_checkout, (980, 40, 1880, 520), {'cut': True}), (scr_editions, (40, 440, 640, 760), {}),
                         (scr_code, (680, 560, 1180, 760), {'state': 'used'}), (scr_download, (1220, 560, 1560, 760), {'state': 'norun'}), (scr_download, (1580, 560, 1880, 760), {'state': 'malware'}),
                         (scr_crypto, (40, 800, 640, 1060), {'crash': 1.0}), (scr_stock, (680, 800, 1180, 1060), {})):
        scr(fn, r_, **kw)(c); c.drawRect(skia.Rect(*r_), P(CYAN, stroke=2))
    used_bin(c, 1530, 1060, 420, 1.0)
names = sys.argv[1:] or list(SPECS) + ['screens', 'papers', 'props']
s = skia.Surface(W, H); c = s.getCanvas(); made = []
for n in names:
    c.clear(skia.ColorBLACK)
    if n in ('screens', 'papers', 'props'): globals()[n + '_sheet'](c)
    else:
        pl, mode, lives, *top = SPECS[n]
        if mode == 'fb':
            flashback(c, lambda k: draw_place(k, pl, 1.0, pl.subject[0], 540, lives=lives))
            for nm, fn in (top[0] if top else {}).items(): c.save(); cam_scene(c, 1.0, pl.subject[0], 540, pl.layers[nm][0]); fn(c); c.restore()   # live screens stay untinted
        elif mode == 'up': draw_place(c, pl, 1.0, pl.subject[0], -150, lives=lives)
        else: draw_place(c, pl, 1.0, pl.subject[0], 540, lives=lives)
        pl.drop()
    p = OUT / f'lib_{n}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); made.append(p); print(p)
if not sys.argv[1:]:   # contact sheet, 4 per row
    from PIL import Image, ImageDraw
    th = [Image.open(p).resize((480, 270)) for p in made]; rows = (len(th) + 3) // 4
    sh = Image.new('RGB', (4 * 480 + 50, rows * 300 + 10), (14, 6, 38)); d = ImageDraw.Draw(sh)
    for i, (im, p) in enumerate(zip(th, made)):
        x, y = 10 + (i % 4) * 490, 10 + (i // 4) * 300; sh.paste(im, (x, y)); d.text((x + 4, y + 272), p.stem[4:], fill=(255, 255, 255))
    sh.save(OUT / 'lib_sheet.jpg', quality=88); print(OUT / 'lib_sheet.jpg')
