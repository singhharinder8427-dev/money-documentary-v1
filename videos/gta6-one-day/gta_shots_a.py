"""HOOK + CHAPTER 1 "The $800 Million Day" (n001-n027) - shot_plan.md shots 1-27 (n001 is split in two: the opening must change
place within 3 s, CLAUDE.md 4c-1). World coordinates are the places' own (places_hook / places_all / places_extra)."""
from gta_core import *                                            # noqa: F401,F403
from places_hook import STORE, STORE_FRONT, MIAMI_NIGHT, PRINT_SLOT, RX, REG, st_tv
from places_all import (LIVING, TV_RECT, WAREHOUSE, wh_display, CINEMA, boxoffice_board, STORE2013, CRT_SALES, CONSOLES, BUDGET, ledger,
                        KITCHEN, CALENDAR, scr_countdown, scr_code, scr_online_shop, scr_topdown, screen_bg, console, old_box)
from places_extra import (BOX_MOUNTAIN, MOUNT_SIGN, rival_boxes, press_release, certificate, newspaper, us_map, scr_cash_slot,
                          price_sticker)
import random

# ------------------------------------------------------------------ small shared pieces
def inset(c, behind, fn, blur=20.0):
    """A paper prop / close-up on a calm, out-of-focus copy of the place it belongs to (M3: calm background behind numbers)."""
    cine_bg(c, behind, blur); fn(c)
def desk_top(c, t, t0, d, fn, wood=('#7A4E3A', '#4E2E22')):
    """Top-down desk: wood grain, soft lamp pool; fn draws the papers; slow push (scale 1.0 -> 1.08 over the shot)."""
    grad(c, skia.Rect(0, 0, W, H), *wood)
    for y in range(0, H, 46): c.drawLine(0, y + 10 * math.sin(y), W, y, P('#000000', stroke=2, a=28))
    glow(c, 820, 460, 900, '#FFE7B0', 70)
    k = 1 + .08 * lin(t, t0, d); c.save(); c.translate(960, 540); c.scale(k, k); c.translate(-960, -540); fn(c); c.restore()
def street_clock(c, x, base, t, t12):
    """Street clock on a post (main layer of the store front): 11:59 -> 12:00 at t12."""
    c.drawRect(skia.Rect(x - 8, base - 300, x + 8, base), P('#2A1E3E')); shadow(c, x, base, 40, 90)
    c.drawCircle(x, base - 340, 62, P('#F4F1FA')); c.drawCircle(x, base - 340, 62, P('#2A1E3E', stroke=10)); glow(c, x, base - 340, 120, YEL_G, 60)
    m = 59 if t < t12 else 0; a_m = math.radians(m * 6 - 90); a_h = math.radians(((11 if t < t12 else 12) % 12 + m / 60) * 30 - 90)
    c.drawLine(x, base - 340, x + 30 * math.cos(a_h), base - 340 + 30 * math.sin(a_h), P('#1B1030', stroke=8))
    c.drawLine(x, base - 340, x + 48 * math.cos(a_m), base - 340 + 48 * math.sin(a_m), P('#1B1030', stroke=5))
def lit_windows(c, t, t0, d, n, x0, x1, y0, y1, seed, col=CYAN, size=12):
    """Windows switching on one after another between t0 and t0 + d (console glow)."""
    rnd = random.Random(seed)
    for i in range(n):
        x, y, ti = rnd.uniform(x0, x1), rnd.uniform(y0, y1), t0 + d * i / n
        if t >= ti: a = clamp((t - ti) / .2); glow(c, x, y, size * 3, col, int(90 * a)); c.drawRect(skia.Rect(x - size / 2, y - size * .7, x + size / 2, y + size * .7), P('#BFF6FF', a=int(230 * a)))
def two(c, t, tm, fa, fb, d=.3):
    """One continuous move across two places: fa until tm, a short blend, then fb."""
    if t < tm: fa(c, t)
    elif t < tm + d: fa(c, t); c.saveLayerAlpha(None, int(255 * ease((t - tm) / d))); fb(c, t); c.restore()
    else: fb(c, t)

# ================================================================== HOOK
@shot('n001', name='n001a', place='STORE_FRONT', beats=(lambda: K('n001', 'November'), lambda: K('n001', 'Midnight')))
def s001a(c, t):
    p = [(0, 1.15, 1450, 520), (K('n001', 'A'), 1.32, 1560, 560)]                     # clock (x 2058-2182) inside [833, 2287] at the end
    view(c, t, STORE_FRONT, p, lives={'main': lambda k: street_clock(k, 2120, 800, t, K('n001', 'Midnight'))})
    dtag(c, t, K('n001', 'November'), 'NOV 19, 2026')
@shot('n001', at=lambda: K('n001', 'A', -.1), trans='match', name='n001b', place='STORE',
      beats=(lambda: K('n001', 'prints'), lambda: K('n001', 'Grand'), lambda: K('n001', 'Seventy-nine')))
def s001b(c, t):
    t0 = K('n001', 'A', -.1); sh = lin(t, K('n001', 'prints', -.2), E('n001', 'ninety-nine') - K('n001', 'prints') + .2)
    p = [(t0, 3.0, RX, 560), (E('n001'), 2.2, RX, 470)]
    view(c, t, STORE, p, lives={'main': lambda k: receipt_printing(k, PRINT_SLOT[0], PRINT_SLOT[1], 190, sh)})
    dtag(c, t, 0, 'NOV 19, 2026')
    if t > K('n001', 'Seventy-nine'): glow(c, 960, 300, 260, PINK, int(60 * u(t, K('n001', 'Seventy-nine'), .3)))

@shot('n002', trans='through', place='STORE -> MIAMI_NIGHT', beats=(lambda: K('n002', 'same'), lambda: K('n002', 'unlocks'), lambda: K('n002', 'millions')))
def s002(c, t):
    t0 = L0('n002'); tm = K('n002', 'game')
    def store(k, t):
        view(k, t, STORE, [(t0, 2.2, RX, 470), (tm - .4, 1.3, 600, 430), (tm, 2.6, 350, 420)],
             lives={'main': lambda kk: receipt(kk, PRINT_SLOT[0], PRINT_SLOT[1] - 230, 190, 1.0)})
    def city(k, t):
        z, fx, fy = view(k, t, MIAMI_NIGHT, [(tm, 2.2, 1900, 600), (E('n002'), 1.0, 1900, 540)],
                         lives={'far': lambda kk: lit_windows(kk, t, K('n002', 'unlocks'), 2.2, 160, 300, 3500, 470, 590, 3),
                                'main': lambda kk: lit_windows(kk, t, K('n002', 'millions'), 1.4, 90, 60, 3600, 560, 800, 8, col='#9EE8FF', size=14)})
    two(c, t, tm, store, city)
    if t < tm: stag(c, t, K('n002', 'same'), 'MIDNIGHT', 960, 150, 40, PINK)

@shot('n003', trans='dissolve', place='MIAMI window -> LIVING', beats=(lambda: K('n003', 'downloaded'), lambda: K('n003', 'week'), lambda: K('n003', 'clock')))
def s003(c, t):
    t0 = L0('n003'); tcd = E('n003') - 3.3
    p = [(t0, 2.45, 1350, 445), (K('n003', 'downloaded'), 2.0, 1300, 440), (K('n003', 'week'), 1.75, 1350, 445), (E('n003'), 2.1, 1350, 445)]
    def tv(k):
        if t < tcd: screen_in(k, TV_RECT, scr_code, (t - t0) * 1.2, 'download')
        else: screen_in(k, TV_RECT, scr_countdown, t - tcd, 3)
    view(c, t, LIVING, p, lives={'main': lambda k: (tv(k), wtag(k, t, K('n003', 'week'), 'DOWNLOADED A WEEK EARLY', 1350, 230, 30, CYAN))})

@shot('n004', trans='match', name='n004a', place='STORE box pyramid', beats=(lambda: K('n004', 'Take-Two'), lambda: K('n004', 'owns')))
def s004a(c, t):
    t0 = L0('n004')
    def logo(k):                                                         # fore layer: pyramid top box top at y 515 (st_fore)
        if t > K('n004', 'Take-Two'):
            a = pop(t, K('n004', 'Take-Two')); k.save(); k.translate(2280, 515); k.scale(a, a)
            k.drawRect(skia.Rect(-7, -44, 7, 0), P('#2A1E3E')); shadow(k, 0, 0, 40, 80)
            drop(k, -130, -150, 130, -40, r=10, a=120); k.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-130, -150, 130, -40), 10, 10), P(PANEL))
            neon_rect(k, -130, -150, 130, -40, CYAN, 3, 10); taketwo_logo(k, 0, -100, .62); k.restore()
        wtag(k, t, K('n004', 'owns'), 'THE COMPANY THAT OWNS GTA', 1960, 600, 22, CYAN)
    view(c, t, STORE, [(t0, 1.35, 1750, 600), (K('n004', 'says', -.1), 1.45, 1938, 620)], lives={'fore': logo})   # standee top 365 -> screen ~110, table 900 -> ~946
    dtag(c, t, t0, 'NOV 19, 2026')
@shot('n004', at=lambda: K('n004', 'says', -.1), trans='whip', name='n004b', place='STORE register', beats=(lambda: K('n004', 'three'), lambda: K('n004', 'worth.')))
def s004(c, t):
    t0 = K('n004', 'says', -.1); v = count_to(t, K('n004', 'three'), E('n004'), 3_790_000_000)
    def reg(k):
        display(k, *REG, money(v), YEL, 'GTA VI SALES', CYAN)
        if t > K('n004', 'Take-Two'): a = pop(t, K('n004', 'Take-Two')); k.save(); k.translate(1710, 358); k.scale(a * .42, a * .42); taketwo_logo(k, 0, 0); k.restore()
    view(c, t, STORE, [(t0, 2.2, 1710, 470), (K('n004', 'three'), 2.6, 1710, 450), (E('n004'), 2.8, 1710, 450)], lives={'main': reg})
    dtag(c, t, 0, 'NOV 19, 2026'); stag(c, t, K('n004', 'says'), 'TAKE-TWO SAYS', 960, 150, 36, CYAN)
def store_display_view(k, t, z=3.0, value=3_790_000_000, label='GTA VI SALES'):
    view(k, t, STORE, [(0, z, 1710, 460)], lives={'main': lambda kk: display(kk, *REG, money(value), YEL, label, CYAN)})
@shot('n005', place='STORE display (typed card)', beats=(lambda: K('n005', 'one'),))
def s005(c, t):
    store_display_view(c, t, 3.2); typed(c, t, L0('n005'), ['IN ONE DAY.'], behind=lambda k: store_display_view(k, t, 3.2), hi=('IN ONE DAY.',))

@shot('n006', trans='whip', place='CINEMA', beats=(lambda: K('n006', 'Avengers:'), lambda: K('n006', 'theaters.'), lambda: K('n006', 'whole')))
def s006(c, t):
    t0 = L0('n006'); g = u(t, K('n006', 'whole', -.3), .9)
    view(c, t, CINEMA, [(t0, 1.15, 1400, 480), (K('n006', 'Avengers:'), 1.6, 1720, 560), (E('n006'), 1.71, 1768, 552)],
         lives={'far': lambda k: boxoffice_board(k, t, 1580, 440, 2220, 760, max(.02, g))})

@shot('n007', trans='through', place='WAREHOUSE', beats=(lambda: K('n007', 'Thirty-two'), lambda: K('n007', 'copies'), lambda: K('n007', 'came')))
def s007(c, t):
    t0 = L0('n007'); v = count(t, K('n007', 'Thirty-two'), E('n007', 'million') - K('n007', 'Thirty-two') + .4, 32_500_000) if t > K('n007', 'Thirty-two') else 0
    view(c, t, WAREHOUSE, [(t0, 1.4, 950, 560), (K('n007', 'copies'), 1.45, 1100, 470), (E('n007'), 1.55, 1300, 430)],
         lives={'far': lambda k: (wh_display(k, t, v), wtag(k, t, K('n007', 'came'), 'BEFORE LAUNCH', 1300, 540, 34, PINK))})

@shot('n008', trans='dissolve', place='desk: press release', beats=(lambda: K('n008', 'calls'), lambda: K('n008', 'biggest')))
def s008(c, t):
    t0 = L0('n008'); hi = lin(t, K('n008', 'biggest'), .9)
    desk_top(c, t, t0, L1('n008') - t0, lambda k: press_release(k, 960, 560, -2, hi))
    stag(c, t, K('n008', 'calls'), 'TAKE-TWO SAYS', 1500, 200, 40, CYAN)

def receipt_view(k, t, z=2.4, slices=(), fy=470):
    view(k, t, STORE, [(0, z, RX, fy)], lives={'main': lambda kk: receipt(kk, PRINT_SLOT[0], PRINT_SLOT[1] - 230, 190, 1.0, slices=slices)})
@shot('n009', trans='match', place='STORE receipt (title card)', beats=(lambda: L0('n009') + 2.2, lambda: K('n009', 'how'), lambda: K('n009', 'keeps')))
def s009(c, t):
    t0 = L0('n009'); sl = ((SL_CONSOLE, SL_T2, SL_STORE) if t > K('n009', 'keeps') else ())
    p = [(t0, 2.05, RX, 470), (E('n009'), 2.7, RX, 470)]
    view(c, t, STORE, p, lives={'main': lambda k: (receipt(k, PRINT_SLOT[0], PRINT_SLOT[1] - 230, 190, 1.0, slices=sl),
                                                    wtag(k, t, K('n009', 'how'), 'HOW?', PRINT_SLOT[0], 330, 40, PINK))})
    chap(c, t, t0, '$3.79 BILLION IN ONE DAY', 'how one game did it', lambda k: receipt_view(k, t, 2.05), 2.2)

# ================================================================== CHAPTER 1 - THE $800 MILLION DAY
def cal_flip(c, t, t0, d, y_from, y_to, x, y, mon='SEPTEMBER', day='17', s=1.0):
    """A wall calendar page whose year flips from y_from to y_to over d seconds (the top page tears off each step)."""
    if s != 1.0: c.save(); c.translate(x, y); c.scale(s, s); r = cal_flip(c, t, t0, d, y_from, y_to, 0, 0, mon, day); c.restore(); return r
    n = abs(y_to - y_from); k = clamp((t - t0) / d) if d > 0 else 1; step = int(k * n); sg = 1 if y_to > y_from else -1; yr = y_from + sg * step
    f = (k * n) % 1 if 0 < k < 1 and yr != y_to else 0
    paper.calendar_page(c, x, y, rot=3, mon=mon, day=day, dow=str(yr + sg if f > 0 else yr))          # the next page underneath
    if f > 0:                                                                                         # this year's page tears away
        c.save(); c.translate(x, y - 210); c.rotate(-40 * f); c.translate(-x, -(y - 210))
        c.saveLayerAlpha(None, int(255 * (1 - f))); paper.calendar_page(c, x, y, rot=3, mon=mon, day=day, dow=str(yr)); c.restore(); c.restore()
    return yr
def cal_year(c, t, t0, d, y_from, y_to, x, y):
    """Desk calendar whose BIG number is the year ('18 -> '26) under a GTA 5 SALES header; the full year small below. Paper look
    unchanged (paper.py), only its words. Returns the year shown."""
    n = abs(y_to - y_from); k = clamp((t - t0) / d) if d > 0 else 1; step = int(k * n); yr = y_from + step
    page = lambda yy: paper.calendar_page(c, x, y, rot=3, mon='GTA 5 SALES', day=f"'{yy % 100:02d}", dow=str(yy))
    f = (k * n) % 1 if 0 < k < 1 and yr < y_to else 0
    page(yr + 1 if f > 0 else yr)
    if f > 0: c.save(); c.translate(x, y - 210); c.rotate(-40 * f); c.translate(-x, -(y - 210)); c.saveLayerAlpha(None, int(255 * (1 - f))); page(yr); c.restore(); c.restore()
    return yr
def s2013(k, t, p, lives=None, top=None): return view(k, t, STORE2013, p, lives=lives, top=top, fb=True)
@shot('n010', trans='flash', place='STORE2013 calendar', beats=(lambda: K('n010', 'thirteen'),))
def s010(c, t):
    t0 = L0('n010'); p = [(t0, 1.9, 2150, 283), (E('n010'), 2.0, 2150, 283)]          # page 59-541 world -> fits at zoom 2.0
    s2013(c, t, p, lives={'far': lambda k: cal_flip(k, t, K('n010', 'back'), max(.6, E('n010') - .4 - K('n010', 'back')), 2026, 2013, 2150, 300, s=1.15)})
    chap(c, t, t0, 'The $800 Million Day', 'GTA 5, 2013', lambda k: s2013(k, t, p), 1.6)
@shot('n011', trans='cut', place='STORE2013', beats=(lambda: K('n011', 'September'), lambda: K('n011', 'Grand')))
def s011(c, t):
    t0 = L0('n011'); s2013(c, t, [(t0, 1.25, 1150, 560), (E('n011'), 1.7, 1950, 600)])
    dtag(c, t, K('n011', 'September'), 'SEP 17, 2013')
    if t > K('n011', 'Grand'): stag(c, t, K('n011', 'Grand'), 'GTA 5 COMES OUT', 1300, 200, 36, PINK)
@shot('n012', trans='match', place='BUDGET ledger', beats=(lambda: K('n012', 'make'), lambda: K('n012', 'two'), lambda: K('n012', 'time.')))
def s012(c, t):
    t0 = L0('n012'); v = count_to(t, K('n012', 'two'), E('n012', 'market.'), 265_000_000)
    view(c, t, BUDGET, [(t0, 1.8, 1120, 460), (K('n012', 'two'), 1.95, 1050, 415), (E('n012'), 2.0, 1050, 410)],      # clipboard 170-610 fits
         lives={'main': lambda k: (ledger(k, 1050, 600, total=money(v) if v else '$ ...'),
                                   wtag(k, t, K('n012', 'One'), 'AMONG THE PRICIEST EVER', 1330, 330, 26, PINK))})
    dtag(c, t, t0, '2013')
@shot('n013', trans='dissolve', place='STORE2013 box', beats=(lambda: K('n013', 'fifty-nine'),))
def s013(c, t):
    t0 = L0('n013'); s2013(c, t, [(t0, 2.6, 1960, 700), (E('n013'), 3.1, 1975, 760)],
                           top={'main': lambda k: price_sticker(k, 1990, 820, 120, lin(t, K('n013', 'fifty-nine'), .35), '$59.99')})
def mini_printer(k, x, base, t, t0, d, lines, total):
    box(k, x - 90, base - 70, x + 90, base, '#3A2E50', '#221A33', 10); shadow(k, x, base, 110, 90); k.drawRect(skia.Rect(x - 70, base - 66, x + 70, base - 58), P('#0B0614'))
    receipt_printing(k, x, base - 62, 140, lin(t, t0, d), lines=lines, total=total)
@shot('n014', trans='cut', place='STORE2013 CRT', beats=(lambda: K('n014', 'first'), lambda: K('n014', 'eight')))
def s014(c, t):
    t0 = L0('n014'); v = count_to(t, K('n014', 'eight'), E('n014'), 800_000_000)
    s2013(c, t, [(t0, 1.7, 1000, 520), (E('n014'), 2.1, 860, 520)],
          top={'main': lambda k: (display(k, *CRT_SALES, money(v), YEL, 'FIRST 24 HOURS', CYAN),
                                  mini_printer(k, 1120, 690, t, K('n014', 'first'), 2.0, old_receipt_lines('09/17/2013  12:00 AM'), '$59.99'))})
@shot('n015', trans='dissolve', place='STORE2013 counter + certificate', beats=(lambda: K('n015', 'Three'), lambda: K('n015', 'billion.'), lambda: K('n015', 'Guinness'), lambda: K('n015', 'fastest')))
def s015(c, t):
    t0 = L0('n015')
    def props(k):
        for i in range(3):
            tt = K('n015', 'Three') + i * .3
            if t > tt: a = pop(t, tt); k.save(); k.translate(560 + i * 170, 330); k.scale(a, a); tag(k, f'DAY {i + 1}', 0, 0, 46, YEL if i == 2 else CYAN); k.restore()
        sl = u(t, K('n015', 'billion.', -.4), .6)
        if sl > 0: k.save(); k.translate(960 + (1 - sl) * 1200, 640); k.scale(.95, .95); certificate(k, 0, 0, -3); k.restore()
    inset(c, lambda k: s2013(k, t, [(0, 1.6, 800, 560)]), props)
    stag(c, t, K('n015', 'Guinness'), 'GUINNESS WORLD RECORDS', 960, 170, 40, CYAN, t1=K('n015', 'fastest'))
    stag(c, t, K('n015', 'fastest'), 'FASTEST TO $1 BILLION', 960, 170, 40, YEL)
def sales_years(c, t, t0, d, fade_t, x0=160, y0=180, x1=1760, y1=900):
    """The store's sales screen filling the frame: a typical game line falls after year 1; GTA V keeps climbing; years tick."""
    screen_bg(c, (x0, y0, x1, y1)); neon_rect(c, x0, y0, x1, y1, CYAN, 3, 10)
    txt(c, 'SALES', x0 + 40, y0 + 70, 48, LILAC, BC, 'left'); k = clamp((t - t0) / d)
    for i, yr in enumerate(range(2013, 2019)): txt(c, str(yr), x0 + 120 + i * (x1 - x0 - 240) / 5, y1 - 30, 36, LILAC, BC)
    def line(col, f, wdt):
        p = skia.Path(); n = max(2, int(2 + 58 * k))
        for i in range(n): x = x0 + 120 + (x1 - x0 - 240) * i / 59; y = y1 - 90 - (y1 - y0 - 220) * f(i / 59); (p.moveTo if i == 0 else p.lineTo)(x, y)
        c.drawPath(p, P(col, stroke=wdt))
    line('#9AA6B8', lambda v: .5 * math.exp(-((v - .12) / .1) ** 2) + .05, 6)
    if t > fade_t: line(YEL, lambda v: .15 + .8 * v ** .8, 9)
    if t > fade_t + .4: tag(c, 'GTA 5', x1 - 300, y0 + 150, 40, YEL)
    tag(c, 'MOST HIT GAMES', x0 + 260, y1 - 330, 32, LILAC)
@shot('n016', trans='through', place='STORE2013 CRT -> sales screen', beats=(lambda: K('n016', 'fade'), lambda: K('n016', "didn't.")))
def s016(c, t):
    t0 = L0('n016'); k = 1 + .06 * lin(t, t0, 3.6); c.save(); c.translate(960, 540); c.scale(k, k); c.translate(-960, -540)
    grad(c, skia.Rect(0, 0, W, H), '#2B1257', '#0E0626'); sales_years(c, t, t0, L1('n016') - t0 + .3, K('n016', 'This', -.1)); c.restore()

@shot('n017', trans='whip', place='CONSOLES', beats=(lambda: K('n017', 'one', n=1), lambda: K('n017', 'next'), lambda: K('n017', 'after')))
def s017(c, t):
    t0 = L0('n017'); ts = (K('n017', 'one', n=1), K('n017', 'next'), K('n017', 'after'))
    p = [(t0, 2.1, 1200, 250), (ts[0] + .6, 2.1, 1200, 260), (ts[1], 1.9, 1200, 444), (ts[2], 1.75, 1200, 744), (E('n017'), 1.6, 1200, 700)]
    def lights(k):
        for i, (y, tt) in enumerate(zip((300, 520, 790), ts)):
            if t > tt: glow(k, 1200, y - 70, 420, (CYAN, VIOLET, PINK)[i], int(80 * u(t, tt, .3)))
    view(c, t, CONSOLES, p, lives={'far': lights})
def receipts3(c, t):
    for i, (d, w_) in enumerate((('09/17/2013', 'bought'), ('11/18/2014', 'again'), ('03/15/2022', 'again.'))):
        t1 = K('n018', w_, -.2)
        if t > t1 - .1: receipt(c, 520 + i * 440, 230, 300, lin(t, t1, .8), (i - 1) * 3, '$59.99' if i < 2 else '$39.99', lines=old_receipt_lines(d))
@shot('n018', trans='cut', place='CONSOLES receipts', beats=(lambda: K('n018', 'same'), lambda: K('n018', 'again')))
def s018(c, t): inset(c, lambda k: view(k, t, CONSOLES, [(0, 1.3, 1200, 520)]), lambda k: receipts3(k, t))

def scr_lobby(c, r_, t):
    scr_topdown(c, r_, t); x0, y0, x1, y1 = r_; rnd = random.Random(7)
    for i in range(26):
        x, y = rnd.uniform(x0 + 20, x1 - 20), rnd.uniform(y0 + 20, y1 - 20); a = .6 + .4 * math.sin(t * 3 + i)
        glow(c, x, y, 22, PINK, int(120 * a)); c.drawCircle(x, y, 6, P(WHITE))
def tv_view(k, t, p, scr, *a): return view(k, t, LIVING, p, lives={'main': lambda kk: screen_in(kk, TV_RECT, scr, *a)})
@shot('n019', trans='through', place='LIVING TV', beats=(lambda: K('n019', 'GTA'), lambda: K('n019', 'other')))
def s019(c, t):
    t0 = L0('n019'); tv_view(c, t, [(t0, 1.4, 1350, 470), (E('n019'), 2.0, 1350, 445)], scr_lobby, t)
    stag(c, t, K('n019', 'GTA'), 'GTA ONLINE', 960, 130, 40, PINK)
def shop_reveal(c, r_, t, n):
    scr_online_shop(c, r_, t); x0, y0, x1, y1 = r_; w_ = x1 - x0
    for i in range(n, 4):
        bx0 = x0 + 30 + i * (w_ - 60) / 4; bx1 = bx0 + (w_ - 60) / 4 - 20
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx0, y0 + 80, bx1, y1 - 30), 14, 14), P('#2A1450')); txt(c, '?', (bx0 + bx1) / 2, (y0 + y1) / 2 + 30, 90, '#4A2A7A', AL)
@shot('n020', trans='cut', place='LIVING TV (shop)', beats=(lambda: K('n020', 'real'), lambda: K('n020', 'cars.'), lambda: K('n020', 'yachts.'), lambda: K('n020', 'penthouses.')))
def s020(c, t):
    t0 = L0('n020'); tc = K('n020', 'cars.', -.35)
    n = 1 + (t > K('n020', 'cars.', -.1)) + (t > K('n020', 'yachts.', -.1)) + (t > K('n020', 'penthouses.', -.1))
    tv_view(c, t, [(t0, 2.0, 1350, 445), (E('n020'), 2.5, 1350, 445)], (scr_cash_slot if t < tc else shop_reveal), *((t, 1.0) if t < tc else (t, n)))
@shot('n021', trans='cut', place='LIVING TV (jam)', beats=(lambda: K('n021', 'did.'),))
def s021(c, t):
    t0 = L0('n021'); tv_view(c, t, [(t0, 2.6, 1350, 445), (E('n021'), 2.75, 1350, 445)], scr_cash_slot, t, 1.0, t > K('n021', 'did.', -.2))
@shot('n022', trans='dissolve', place='KITCHEN newspaper', beats=(lambda: K('n022', '2018,'), lambda: K('n022', 'six'), lambda: K('n022', 'More')))
def s022(c, t):
    t0 = L0('n022'); v = count(t, K('n022', 'six'), 1.6, 6_000_000_000) if t > K('n022', 'six') else 0
    inset(c, lambda k: view(k, t, KITCHEN, [(0, 1.3, 1150, 600)]), lambda k: newspaper(k, 960, 540, 2, money(v) if v else '$ ...', lin(t, K('n022', 'six'), 1.6)))
    stag(c, t, K('n022', 'MarketWatch'), 'MARKETWATCH ESTIMATE', 960, 150, 38, CYAN); dtag(c, t, K('n022', '2018,'), '2018')
@shot('n023', trans='cut', place='CALENDAR', beats=(lambda: K('n023', 'eight'),))
def s023(c, t):
    t0 = L0('n023'); yr = [2018]
    view(c, t, CALENDAR, [(t0, 1.6, 1200, 460), (E('n023'), 1.8, 1200, 460)],
         lives={'far': lambda k: yr.__setitem__(0, cal_year(k, t, K('n023', 'kept'), max(.8, E('n023') - .45 - K('n023', 'kept')), 2018, 2026, 1200, 470))})
    dtag(c, t, t0, str(yr[0]))
def mountain(k, t, p, v=230_000_000, rivals=0.0, tagf=None):
    return view(k, t, BOX_MOUNTAIN, p, lives={'main': lambda kk: (display(kk, *MOUNT_SIGN, f'{int(v):,}', YEL, 'COPIES', CYAN), rival_boxes(kk, rivals) if rivals else None,
                                                                   tagf(kk) if tagf else None)})
@shot('n024', trans='whip', place='BOX_MOUNTAIN', beats=(lambda: K('n024', 'two'), lambda: K('n024', 'copies.')))
def s024(c, t):
    t0 = L0('n024'); v = count_to(t, K('n024', 'two'), E('n024'), 230_000_000)
    mountain(c, t, [(t0, 1.7, 1200, 800), (K('n024', 'two'), 1.4, 1200, 420), (E('n024'), 1.3, 1200, 395)], v,
             tagf=lambda kk: wtag(kk, t, K('n024', 'Take-Two'), 'TAKE-TWO, SEPT 2026', 1200, 222, 28, CYAN))
@shot('n025', trans='dissolve', place='US map', beats=(lambda: K('n025', 'every'),))
def s025(c, t):
    t0 = L0('n025'); f = lin(t, t0 + .3, L1('n025') - t0 - .3) * .97
    inset(c, lambda k: mountain(k, t, [(0, 1.3, 1200, 520)]), lambda k: us_map(k, 360, 180, 1560, 820, f))
    stag(c, t, K('n025', 'every'), 'ABOUT 1 COPY PER US ADULT', 960, 940, 40, YEL)
@shot('n026', trans='cut', place='BOX_MOUNTAIN top (typed card)', beats=(lambda: K('n026', 'One'), lambda: K('n026', 'Rockstar.')))
def s026(c, t):
    t0 = L0('n026'); p = [(t0, 1.8, 1200, 300)]; mountain(c, t, p)
    typed(c, t, t0, ['ONE GAME.', 'ONE STUDIO.'], behind=lambda k: mountain(k, t, p))
    if t > K('n026', 'Rockstar.'): a = pop(t, K('n026', 'Rockstar.')); c.save(); c.translate(960, 820); c.scale(1.3 * a, 1.3 * a); rockstar_logo(c, 0, 0); c.restore()
@shot('n027', trans='match', place='BOX_MOUNTAIN pull out', beats=(lambda: K('n027', 'nobody'), lambda: K('n027', 'close.')))
def s027(c, t):
    t0 = L0('n027'); mountain(c, t, [(t0, 1.8, 1200, 480), (E('n027'), 1.0, 1200, 540)], rivals=lin(t, K('n027', 'nobody'), 1.2))
