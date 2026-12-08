"""CHAPTER 2 "Nobody Comes Close" (n028-n048) + CHAPTER 3 "The Billion-Dollar Bet" (n049-n064) - shot_plan.md shots 28-64."""
from gta_core import *                                            # noqa: F401,F403
from places_hook import STORE, MIAMI_SUNSET, PRINT_SLOT, RX, REG, st_tv
from places_all import (ARENA, jumbotron, SCORE_ROWS, DUNDEE, LOFT, STORE2013, CRT_SALES, RELEASE_ROW, BILLBOARDS, BIG_SCREEN, scr_trailer,
                        BUDGET, ledger, STUDIO, STUDIO_FIRED, server_alert, COURTROOM, court_paper, CALENDAR, calendar_pages, KITCHEN,
                        k401, phone_stand, scr_stock, screen_bg)
from places_extra import CITY_MODEL, city_model, STORE2008, payroll_pile, coming_soon_shelf
from gta_shots_a import inset, desk_top, lit_windows, two
import random

# ================================================================== CHAPTER 2 - NOBODY COMES CLOSE
def board(k, t, shown, rows=SCORE_ROWS, extra=None):
    view_lives = lambda kk: (jumbotron(kk, t, rows, shown), extra(kk) if extra else None)
    return view_lives
ROW_Y = [200 + 110 + i * (440 - 130) / 4 for i in range(4)]          # jumbotron row tops (world, far layer)
# Board framing (far layer k=.9, board x 1050-1950, y 200-640): fx 1560 centres it; zoom 1.7-1.92 keeps it whole (sk <= 1.83 ->
# 1650 px wide); fy ~400 puts its top at screen ~150 and its bottom at ~930, above the captions. Tags go above the board (y 110).
AFX, AFY, TAG_Y = 1560, 400, 110
def arena(k, t, p, shown, rows=SCORE_ROWS, extra=None): return view(k, t, ARENA, p, lives={'far': board(k, t, shown, rows, extra)})
@shot('n028', trans='dissolve', place='ARENA', beats=(lambda: K('n028', 'scoreboard'), lambda: K('n028', 'time.')))
def s028(c, t):
    t0 = L0('n028'); p = [(t0, 1.6, 1500, 820), (K('n028', 'scoreboard'), 1.55, AFX, 520), (E('n028'), 1.75, AFX, AFY)]
    arena(c, t, p, 0); chap(c, t, t0, 'Nobody Comes Close', 'the best-sellers of all time', lambda k: arena(k, t, p, 0), 1.8)
@shot('n029', trans='cut', place='ARENA jumbotron row 1', beats=(lambda: K('n029', 'Minecraft,'), lambda: K('n029', 'three')))
def s029(c, t):
    t0 = L0('n029'); arena(c, t, [(t0, 1.75, AFX, AFY), (E('n029'), 1.86, AFX, AFY - 5)], 1 if t > K('n029', 'Minecraft,', -.1) else 0)
    stag(c, t, K('n029', 'block-building'), 'THE BLOCK-BUILDING GAME', 960, TAG_Y, 34, CYAN)
@shot('n030', trans='match', place='ARENA row 2', beats=(lambda: K('n030', 'GTA'),))
def s030(c, t):
    t0 = L0('n030'); arena(c, t, [(t0, 1.86, AFX, AFY - 5), (E('n030'), 1.92, AFX, AFY)], 1 + (t > K('n030', 'GTA', -.1)))
def hat(k, t, t0):
    if t < t0: return
    a = pop(t, t0); k.save(); k.translate(1820, 204); k.scale(a, a)
    k.drawPath(poly([(-110, 0), (110, 0), (80, -16), (-80, -16)]), P('#8A5A34')); k.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-56, -78, 56, -10), 20, 20), P('#9A6A3E'))
    k.drawRect(skia.Rect(-56, -30, 56, -18), P('#3A2418')); k.restore()
@shot('n031', trans='cut', place='ARENA row 3 + hat', beats=(lambda: K('n031', 'Rockstar'), lambda: K('n031', 'Red'), lambda: K('n031', 'cowboy'), lambda: K('n031', 'eighty-five')))
def s031(c, t):
    t0 = L0('n031'); arena(c, t, [(t0, 1.9, AFX, AFY), (K('n031', 'Red'), 1.85, AFX, AFY), (E('n031'), 1.75, AFX, 380)],      # hat on the board's top edge stays in
                           2 + (t > K('n031', 'Red', -.1)), extra=lambda k: hat(k, t, K('n031', 'cowboy')))
    stag(c, t, K('n031', '2018.'), '2018', 960, TAG_Y, 36, CYAN)
def rockstar_bracket(k, t, t0):
    if t < t0: return
    a = u(t, t0, .4); y0, y1 = ROW_Y[1] + 5, ROW_Y[2] + 70
    k.saveLayerAlpha(None, int(255 * a))
    for y in (ROW_Y[1], ROW_Y[2]): neon_rect(k, 1080, y, 1920, y + 66, YEL, 4, 8)
    p = skia.Path(); p.moveTo(1960, y0); p.lineTo(1990, y0); p.lineTo(1990, y1); p.lineTo(1960, y1); neon_path(k, p, YEL, 5)
    rockstar_logo(k, 2080, (y0 + y1) / 2, .8); k.restore()
@shot('n032', trans='dissolve', place='ARENA Rockstar rows', beats=(lambda: K('n032', 'Two'), lambda: K('n032', 'Same')))
def s032(c, t):
    t0 = L0('n032'); arena(c, t, [(t0, 1.74, 1665, 405), (E('n032'), 1.7, 1665, 410)], 3, extra=lambda k: rockstar_bracket(k, t, K('n032', 'Same', -.2)))   # board + bracket + logo (1050-2140)
@shot('n033', trans='cut', place='ARENA slide down', beats=(lambda: K('n033', 'everybody'), lambda: K('n033', 'open')))
def s033(c, t):
    t0 = L0('n033'); arena(c, t, [(t0, 1.72, 1640, 410), (E('n033'), 1.88, AFX, AFY)], 3)
    stag(c, t, K('n033', 'open'), 'OTHER OPEN-WORLD GAMES', 960, TAG_Y, 34, CYAN)
@shot('n034', trans='match', place='ARENA row 4', beats=(lambda: K('n034', 'Cyberpunk'), lambda: K('n034', 'biggest'), lambda: K('n034', 'forty')))
def s034(c, t):
    t0 = L0('n034'); arena(c, t, [(t0, 1.88, AFX, AFY), (E('n034'), 1.92, AFX, AFY + 5)], 3 + (t > K('n034', 'Cyberpunk', -.1)))
    stag(c, t, K('n034', 'biggest'), 'ONE OF THE BIGGEST HITS OF THE DECADE', 960, TAG_Y, 34, CYAN)
def stacks(k, t, t0, d):
    """Screen-space close-up: two stacks of game cases on a floor strip: GTA 5 (230M, 36 cases) and Cyberpunk 2077 (40M, 6 cases);
    a dashed line at 1/5 of the GTA 5 stack shows the Cyberpunk stack stays under it."""
    base = 900; k.drawRect(skia.Rect(380, base, 1540, base + 16), P('#8A5A34')); glow(k, 960, base, 520, YEL_G, 40)
    for x, n_full, col, lab in ((760, 36, '#C9C3B0', 'GTA 5  230M+'), (1180, 6, '#F2E14C', 'CYBERPUNK 2077  40M+')):
        n = int(n_full * clamp((t - t0) / d)) if lab.startswith('CY') else n_full
        shadow(k, x, base, 170, 120)
        for i in range(n): y = base - 17 - i * 17; box(k, x - 130, y, x + 130, y + 15, col, mix(col, '#000000', .25), 3)
        tag(k, lab, x, base - 17 * n - 34, 34, YEL if lab.startswith('GTA') else WHITE)
    if t > t0 + d:                                                       # 1/5 of 36 cases = 7.2 cases high
        y5 = base - 17 * 7.2; a = u(t, t0 + d, .4); p = skia.Path(); p.moveTo(600, y5); p.lineTo(1360, y5)
        k.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(255, 46, 136, int(255 * a)), Style=skia.Paint.kStroke_Style, StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([18, 12], 0)))
        tag(k, '1/5 OF GTA 5', 1400, y5 + 12, 30, PINK, 'left')
@shot('n035', trans='whip', place='ARENA floor stacks', beats=(lambda: K('n035', 'massive'), lambda: K('n035', 'fifth')))
def s035(c, t):
    t0 = L0('n035'); sk_ = 1 + .04 * lin(t, t0, L1('n035') - t0)
    inset(c, lambda k: arena(k, t, [(0, 1.3, 1500, 640)], 4), lambda k: (k.save(), k.translate(960, 560), k.scale(sk_, sk_), k.translate(-960, -560),
                                                                       stacks(k, t, K('n035', 'massive'), K('n035', 'fifth') - K('n035', 'massive')), k.restore()))
@shot('n036', trans='through', place='DUNDEE 1997 (flashback)', beats=(lambda: K('n036', '1997.'), lambda: K('n036', 'Dundee,'), lambda: K('n036', 'DMA'), lambda: K('n036', 'looked')))
def s036(c, t):
    t0 = L0('n036')
    view(c, t, DUNDEE, [(t0, 3.2, 1400, 400), (K('n036', 'Dundee,'), 1.4, 1050, 450), (K('n036', 'DMA'), 1.7, 1300, 450), (K('n036', 'looked'), 2.5, 1400, 410), (E('n036'), 2.9, 1400, 400)],
         lives={'far': lambda k: wtag(k, t, K('n036', 'DMA'), 'DMA DESIGN', 1700, 520, 40, YEL, t1=K('n036', 'looked', -.3))}, fb=True)
    dtag(c, t, K('n036', '1997.'), '1997'); stag(c, t, K('n036', 'Dundee,'), 'DUNDEE, SCOTLAND', 960, 150, 38, CYAN, t1=K('n036', 'looked'))
    stag(c, t, K('n036', 'looked'), 'TOP-DOWN CITY', 960, 150, 34, CYAN)
def t2_deed(k, t, t0):
    if t < t0: return
    a = pop(t, t0); k.save(); k.translate(300, 670); k.scale(a, a); paper.card(k, 0, 0, 200, 130, -4); taketwo_logo(k, 100, 62, .34, '#1B1030'); paper.T(k, 'ACQUIRED', 100, 108, 22, paper.INK, align='center'); k.restore(); k.restore()
@shot('n037', trans='dissolve', place='LOFT 1998 (flashback)', beats=(lambda: K('n037', 'bought'), lambda: K('n037', 'Rockstar'), lambda: K('n037', 'York')))
def s037(c, t):
    t0 = L0('n037')
    view(c, t, LOFT, [(t0, 1.3, 800, 450), (K('n037', 'bought'), 1.7, 450, 560), (K('n037', 'Rockstar'), 1.9, 2050, 470), (E('n037'), 2.2, 2050, 470)],
         lives={'main': lambda k: t2_deed(k, t, K('n037', 'bought'))}, fb=True)
    dtag(c, t, t0, '1998'); stag(c, t, K('n037', 'York'), 'ROCKSTAR GAMES, NEW YORK', 960, 150, 38, CYAN)
def cmodel(k, t, p, stage): return view(k, t, CITY_MODEL, p, lives={'main': lambda kk: city_model(kk, t, stage)})
@shot('n038', trans='through', place='CITY_MODEL', beats=(lambda: K('n038', 'anywhere'), lambda: K('n038', 'hardest'), lambda: K('n038', 'expensive')))
def s038(c, t):
    t0 = L0('n038'); cmodel(c, t, [(t0, 1.3, 900, 520), (E('n038'), 1.6, 1600, 500)], .15 + .65 * lin(t, t0, L1('n038') - t0))
    stag(c, t, K('n038', 'Open'), 'OPEN WORLD = GO ANYWHERE', 960, 150, 36, CYAN, t1=K('n038', 'hardest'))
    stag(c, t, K('n038', 'hardest'), 'HARDEST + MOST EXPENSIVE TO MAKE', 960, 150, 36, PINK)
@shot('n039', trans='cut', place='CITY_MODEL grows', beats=(lambda: K('n039', 'GTA'), lambda: K('n039', '2001.')))
def s039(c, t):
    t0 = L0('n039'); st = .8 + 1.2 * lin(t, K('n039', 'GTA'), E('n039') - K('n039', 'GTA') + .3)
    cmodel(c, t, [(t0, 1.6, 1500, 500), (E('n039'), 1.2, 1300, 520)], st)
    dtag(c, t, K('n039', 'back'), '2001')
def s2008(k, t, p, top=None): return view(k, t, STORE2008, p, top=top, fb=True)
@shot('n040', trans='flash', place='STORE2008 (flashback)', beats=(lambda: K('n040', '2008,'), lambda: K('n040', 'five'), lambda: K('n040', 'record')))
def s040(c, t):
    t0 = L0('n040'); v = count_to(t, K('n040', 'five'), E('n040', 'week.'), 500_000_000)
    s2008(c, t, [(t0, 1.6, 1800, 560), (K('n040', 'five'), 1.8, 860, 520), (E('n040'), 2.0, 830, 520)],
          top={'main': lambda k: (display(k, *CRT_SALES, money(v), YEL, 'FIRST WEEK', CYAN), wtag(k, t, K('n040', 'record'), 'RECORD', 800, 420, 40, PINK))})
    dtag(c, t, K('n040', '2008,'), '2008')
def rrow(k, t, p, drop=None, glows=()):
    def live(kk):
        for i, tt in glows:
            if t > tt: glow(kk, 500 + i * 520, 480, 260, YEL, int(90 * u(t, tt, .3)))
        if drop is not None and drop > 0: gta_box(kk, 2060, lerp(80, 561, ease(drop)), 100)
    return view(k, t, RELEASE_ROW, p, lives={'main': live})
@shot('n041', trans='match', place='RELEASE_ROW', beats=(lambda: K('n041', 'broke'), lambda: K('n041', 'bigger')))
def s041(c, t):
    t0 = L0('n041'); rrow(c, t, [(t0, 1.6, 700, 520), (K('n041', 'broke'), 1.6, 1540, 520), (E('n041'), 1.4, 1600, 500)],
                         glows=((0, t0), (1, K('n041', 'Each')), (2, K('n041', 'broke'))))
    stag(c, t, K('n041', 'bigger'), 'EACH ONE OPENED BIGGER', 960, 150, 36, YEL)
@shot('n042', trans='cut', place='RELEASE_ROW slot', beats=(lambda: K('n042', 'GTA'), lambda: K('n042', 'thirteen')))
def s042(c, t):
    t0 = L0('n042'); rrow(c, t, [(t0, 1.6, 1800, 520), (E('n042'), 2.2, 2000, 580)], lin(t, K('n042', 'GTA', -.2), .5), glows=((3, K('n042', 'GTA')),))
    stag(c, t, K('n042', 'thirteen'), '2013  ->  2026: 13 YEARS', 960, 150, 38, PINK)
@shot('n043', trans='through', place='RELEASE_ROW cover -> MIAMI_SUNSET', beats=(lambda: K('n043', 'Vice'), lambda: K('n043', 'Miami.')))
def s043(c, t):
    t0 = L0('n043'); tm = t0 + .6
    a = lambda k, t: rrow(k, t, [(t0, 2.2, 2060, 520), (tm, 4.0, 2060, 540)], 1.0)
    b = lambda k, t: view(k, t, MIAMI_SUNSET, [(tm, 2.0, 1900, 520), (E('n043'), 1.15, 1700, 540)],
                          lives={'main': lambda kk: lit_windows(kk, t, K('n043', 'Vice'), 1.5, 70, 60, 3600, 560, 800, 12, col=PINK, size=12)})
    two(c, t, tm, a, b); stag(c, t, K('n043', 'Miami.'), 'VICE CITY = ROCKSTAR\'S MIAMI', 960, 150, 38, CYAN)
def bb(k, t, p, scr=None, lights=0.0):
    def live(kk):
        if scr: screen_in(kk, BIG_SCREEN, *scr)
        if lights > 0:
            rnd = random.Random(5)
            for i in range(30):
                if i / 30 < lights: x, y = rnd.uniform(40, 2960), rnd.uniform(110, 760); glow(kk, x, y, 120, rnd.choice((PINK, CYAN, YEL)), 70)
    return view(k, t, BILLBOARDS, p, lives={'far': live})
def coming_soon(c, r_, t):
    screen_bg(c, r_); x0, y0, x1, y1 = r_; txt(c, 'TRAILER 1', (x0 + x1) / 2, (y0 + y1) / 2 - 20, 80, WHITE, AL); txt(c, 'COMING SOON', (x0 + x1) / 2, (y0 + y1) / 2 + 60, 50, CYAN, BC)
@shot('n044', trans='match', place='BILLBOARDS', beats=(lambda: K('n044', 'waited.'), lambda: K('n044', 'trailer'), lambda: K('n044', 'ninety')))
def s044(c, t):
    t0 = L0('n044'); v = count_to(t, K('n044', 'ninety'), E('n044'), 90_000_000)
    bb(c, t, [(t0, 1.15, 1500, 470), (K('n044', 'trailer'), 1.5, 1510, 470), (E('n044'), 1.75, 1510, 475)],
       (coming_soon, t) if t < K('n044', 'trailer') else (scr_trailer, t, v, False))
    dtag(c, t, K('n044', 'December'), 'DEC 2023')
@shot('n045', trans='cut', place='BILLBOARDS record', beats=(lambda: K('n045', 'record'),))
def s045(c, t):
    t0 = L0('n045'); bb(c, t, [(t0, 1.75, 1510, 475), (E('n045'), 1.95, 1510, 470)], (scr_trailer, t, 90_000_000, t > K('n045', 'record', -.1)))
    stag(c, t, K('n045', "isn't"), 'BIGGEST EVER, EXCEPT MUSIC VIDEOS', 960, 948, 30, CYAN)
def clock_face(k, x, y, r, hour, minute):
    k.drawCircle(x, y, r, P('#F4F1FA')); k.drawCircle(x, y, r, P('#2A1E3E', stroke=r * .14)); glow(k, x, y, r * 2, YEL_G, 50)
    for hnd, ln, wd in ((math.radians((hour % 12 + minute / 60) * 30 - 90), .5, .12), (math.radians(minute * 6 - 90), .8, .08)):
        k.drawLine(x, y, x + r * ln * math.cos(hnd), y + r * ln * math.sin(hnd), P('#1B1030', stroke=r * wd))
@shot('n046', trans='dissolve', place='BILLBOARDS leak + clock', beats=(lambda: K('n046', 'leaked'), lambda: K('n046', 'half')))
def s046(c, t):
    t0 = L0('n046'); jump = lin(t, K('n046', 'half'), .8); hour = 19 + 12 * ease(jump)
    def clk(k): k.drawRect(skia.Rect(2388, 700, 2412, 960), P('#8A7AAE')); shadow(k, 2400, 960, 50, 90); clock_face(k, 2400, 640, 70, hour, (hour % 1) * 60)
    view(c, t, BILLBOARDS, [(t0, 1.5, 1600, 520), (K('n046', 'half'), 1.9, 2250, 620), (E('n046'), 1.4, 1900, 480)],
         lives={'far': lambda k: screen_in(k, BIG_SCREEN, *((coming_soon, t) if t < K('n046', 'early.', -.3) else (scr_trailer, t, 90_000_000, True))), 'main': clk})
    stag(c, t, K('n046', 'leaked'), 'LEAKED THE NIGHT BEFORE', 960, 930, 38, LOSS)
@shot('n047', trans='cut', place='BILLBOARDS all screens', beats=(lambda: K('n047', 'four'), lambda: K('n047', 'platform.')))
def s047(c, t):
    t0 = L0('n047'); v = count_to(t, K('n047', 'four'), E('n047', 'day,'), 475_000_000)
    bb(c, t, [(t0, 1.6, 1510, 470), (E('n047'), 1.0, 1500, 540)], (scr_trailer, t, v, False, 2), lights=lin(t, K('n047', 'four'), E('n047') - K('n047', 'four')))
    stag(c, t, K('n047', 'second'), 'TRAILER 2', 960, 930, 36, PINK, t1=K('n047', 'Rockstar', .4)); stag(c, t, K('n047', 'Rockstar', .4), 'TRAILER 2 - ROCKSTAR SAYS', 960, 930, 36, PINK)
VI_ROWS = [('GTA VI', '?', True, '*')] + SCORE_ROWS[:3]
@shot('n048', trans='through', place='ARENA jumbotron GTA VI ?', beats=(lambda: K('n048', 'sell.'), lambda: K('n048', 'cost.')))
def s048(c, t):
    t0 = L0('n048'); rows = VI_ROWS if t > K('n048', 'sell.', -.2) else SCORE_ROWS
    arena(c, t, [(t0, 1.92, AFX, AFY), (E('n048'), 1.85, AFX, AFY + 5)], 4, rows,
          extra=lambda k: neon_rect(k, 1080, ROW_Y[0], 1920, ROW_Y[0] + 66, PINK, 5, 8, on=.4 + .6 * (int(t * 3) % 2)) if t > K('n048', 'cost.', -.2) else None)

# ================================================================== CHAPTER 3 - THE BILLION-DOLLAR BET
def price_tags(k, t, t0, t_q):
    for i, (s, x, y) in enumerate((('$1B', 380, 560), ('$2B', 540, 640))):
        tt = t0 + i * .4
        if t < tt: continue
        ang = 14 * math.sin((t - tt) * 5) * math.exp(-(t - tt) * 1.6); k.save(); k.translate(x, y - 120); k.rotate(ang)
        k.drawLine(0, 0, 0, 100, P('#C9C2D6', stroke=3)); k.drawPath(poly([(-70, 100), (50, 100), (90, 140), (50, 180), (-70, 180)]), P('#FFFFFF'))
        k.drawCircle(52, 140, 8, P('#C9C2D6')); txt(k, s, -12, 158, 50, '#1B1030', AL)
        if i == 1 and t > t_q: paper.round_stamp(k, 'DISPUTED', '?', 150, 130, r=48, col=STAMP, rot=-10)
        k.restore()
def budget(k, t, p, extra=None): return view(k, t, BUDGET, p, lives={'main': lambda kk: extra(kk) if extra else None})
@shot('n049', trans='dissolve', place='BUDGET cabinet', beats=(lambda: K('n049', 'never'), lambda: K('n049', 'cost')))
def s049(c, t):
    t0 = L0('n049'); sh = 6 * math.sin((t - K('n049', 'never')) * 30) * math.exp(-(t - K('n049', 'never')) * 5) if t > K('n049', 'never') else 0
    p = [(t0, 1.5, 700, 500), (E('n049'), 2.4, 450 + sh, 470)]; budget(c, t, p)
    chap(c, t, t0, 'The Billion-Dollar Bet', 'what GTA 6 cost to make', lambda k: budget(k, t, p), 1.8)
    stag(c, t, K('n049', 'cost'), 'COST: NEVER SAID', 960, 930, 36, PINK)
@shot('n050', trans='cut', place='BUDGET tags', beats=(lambda: K('n050', 'one'), lambda: K('n050', 'pushed')))
def s050(c, t):
    t0 = L0('n050'); budget(c, t, [(t0, 2.3, 470, 540), (E('n050'), 2.2, 500, 540)], lambda k: price_tags(k, t, K('n050', 'one'), K('n050', 'pushed')))   # $2B tag bottom (700) -> screen ~900
    stag(c, t, K('n050', 'Reports'), 'REPORTS SAY', 960, 150, 38, CYAN)
@shot('n051', trans='match', place='BUDGET ledger + cabinet', beats=(lambda: K('n051', 'several'),))
def s051(c, t):
    t0 = L0('n051')
    budget(c, t, [(t0, 2.0, 600, 480), (E('n051'), 1.25, 1000, 470)],
           lambda k: (ledger(k, 1050, 600), price_tags(k, t, -9, -9), wtag(k, t, K('n051', 'several'), 'GTA 6: $1-2B? (REPORTS)', 450, 180, 34, PINK)))
def studio(k, t, p, fired=False, extra_far=None):
    return view(k, t, STUDIO_FIRED if fired else STUDIO, p, lives={'far': lambda kk: extra_far(kk) if extra_far else None})
def red_alert(c, t, t0):
    if t > t0: c.drawRect(skia.Rect(0, 0, W, H), P(LOSS, a=int(40 + 30 * (int(t * 4) % 2))))
@shot('n052', trans='whip', place='STUDIO hacked', beats=(lambda: K('n052', 'September'), lambda: K('n052', 'hacked.')))
def s052(c, t):
    t0 = L0('n052'); studio(c, t, [(t0, 1.25, 1300, 520), (E('n052'), 1.45, 1950, 480)], extra_far=lambda k: server_alert(k, t) if t > K('n052', 'hacked.', -.2) else None)
    red_alert(c, t, K('n052', 'hacked.', -.2)); dtag(c, t, K('n052', 'September'), 'SEP 2022')
def clips(k, t, t0, x=2350, y=450):
    if t < t0: return
    rnd = random.Random(9)
    for i in range(90):
        ti = t0 + i * .03
        if t < ti: break
        d = (t - ti) * 520; ang = rnd.uniform(-2.6, -.5); xx, yy = x + math.cos(ang) * d, y + math.sin(ang) * d * .6 + (t - ti) ** 2 * 90
        k.drawRect(skia.Rect(xx - 26, yy - 16, xx + 26, yy + 16), P('#1A0B3B')); k.drawRect(skia.Rect(xx - 22, yy - 12, xx + 22, yy + 12), P(rnd.choice((PINK, CYAN, VIOLET)), a=200))
        k.drawPath(poly([(xx - 5, yy - 7), (xx - 5, yy + 7), (xx + 7, yy)]), P(WHITE))
@shot('n053', trans='cut', place='STUDIO server room', beats=(lambda: K('n053', 'broke'), lambda: K('n053', 'ninety')))
def s053(c, t):
    t0 = L0('n053'); studio(c, t, [(t0, 1.6, 2350, 450), (E('n053'), 1.3, 2100, 450)], extra_far=lambda k: (server_alert(k, t), clips(k, t, K('n053', 'ninety', -.3))))
    stag(c, t, K('n053', 'teenager'), 'A TEENAGE HACKER', 960, 930, 38, LOSS, t1=K('n053', 'ninety', -.3)); stag(c, t, K('n053', 'ninety'), '90+ CLIPS LEAKED', 960, 930, 38, LOSS)
@shot('n054', trans='through', place='COURTROOM', beats=(lambda: K('n054', 'London'), lambda: K('n054', 'five'), lambda: K('n054', 'staff')))
def s054(c, t):
    t0 = L0('n054')
    view(c, t, COURTROOM, [(t0, 1.15, 1400, 500), (K('n054', 'five', -.6), 2.6, 1400, 520), (E('n054'), 2.8, 1400, 510)],
         lives={'main': lambda k: court_paper(k, 1400, 640) if t > K('n054', 'told', -.2) else None})
    stag(c, t, K('n054', 'London'), 'LONDON COURT', 960, 150, 38, CYAN, t1=K('n054', 'five', -.6)); stag(c, t, K('n054', 'five', -.6), 'ROCKSTAR TOLD THE COURT', 960, 150, 38, CYAN)
def cal(k, t, p, state, extra=None):
    return view(k, t, CALENDAR, p, lives={'far': lambda kk: (calendar_pages(kk, t, state), extra(kk) if extra else None)})
@shot('n055', trans='dissolve', place='CALENDAR wait', beats=(lambda: K('n055', 'waiting.'),))
def s055(c, t):
    t0 = L0('n055'); cal(c, t, [(t0, 1.1, 1200, 480), (E('n055'), 1.25, 1200, 470)], 0)
    stag(c, t, K('n055', 'waiting.'), 'THE WAIT', 960, 150, 40, PINK)
@shot('n056', trans='cut', place='CALENDAR fall 2025', beats=(lambda: K('n056', 'fall'),))
def s056(c, t):
    t0 = L0('n056'); cal(c, t, [(t0, 1.25, 1000, 470), (E('n056'), 1.9, 620, 460)], 1 if t > K('n056', 'fall', -.1) else 0)
@shot('n057', trans='match', place='CALENDAR May 2026', beats=(lambda: K('n057', 'May'),))
def s057(c, t):
    t0 = L0('n057'); cal(c, t, [(t0, 1.9, 620, 460), (E('n057'), 1.9, 1200, 460)], 2 if t > K('n057', 'May', -.2) else 1)
@shot('n058', trans='cut', place='CALENDAR Nov 19 2026', beats=(lambda: K('n058', 'November', n=1), lambda: K('n058', 'November', n=2), lambda: K('n058', '2026.')))
def s058(c, t):
    t0 = L0('n058'); st = 3 if t > K('n058', 'November', n=2) else 2
    cal(c, t, [(t0, 1.9, 1200, 460), (K('n058', 'pushed', .5), 1.9, 1200, 470), (K('n058', 'November', n=2), 1.9, 1780, 460), (E('n058'), 1.4, 1500, 470)], st,
        extra=lambda k: paper.round_stamp(k, 'RELEASE', 'DELAYED', 1200, 590, r=95, col=STAMP, rot=-12) if t > K('n058', 'pushed') else None)
    dtag(c, t, K('n058', 'November', n=1), 'NOV 2025')
def phone_screen_reveal(c, r_, t, k):
    scr_stock(c, r_, t)
    if k < 1: x0, y0, x1, y1 = r_; xc = x0 + 40 + (x1 - x0 - 80) * (.8 + .2 * k); screen_bg(c, (xc, y0 + (y1 - y0) * .25, x1, y1))
def kitchen(k, t, p, rv=1.0):
    return view(k, t, KITCHEN, p, lives={'fore': lambda kk: phone_stand(kk, 1450, 830, 130, lambda c2, r_, tt: phone_screen_reveal(c2, r_, tt, rv))})
@shot('n059', trans='through', place='KITCHEN phone stock', beats=(lambda: K('n059', 'stock'), lambda: K('n059', 'fell')))
def s059(c, t):
    t0 = L0('n059'); kitchen(c, t, [(t0, 1.6, 1300, 560), (K('n059', 'stock'), 2.6, 1450, 620), (E('n059'), 2.9, 1450, 620)], lin(t, K('n059', 'fell'), 1.0))
    stag(c, t, K('n059', 'fell'), "TAKE-TWO STOCK  -8%", 960, 150, 40, LOSS)
def k401_big(k, t, hi, dip):
    k.save(); k.translate(960, 540); k.scale(1.7, 1.7); k.translate(-960, -540); k401(k, 960, 540, dip)
    if hi > 0: k.drawRect(skia.Rect(960 - 190, 540 - 150 + 76, 960 - 190 + 380 * hi, 540 - 150 + 108), P(YEL, a=110))
    k.restore()
@shot('n060', trans='cut', place='KITCHEN 401(k)', beats=(lambda: K('n060', 'S&P'), lambda: K('n060', 'index'), lambda: K('n060', '401(k).')))
def s060(c, t):
    t0 = L0('n060')
    inset(c, lambda k: kitchen(k, t, [(0, 1.4, 1150, 600)]), lambda k: k401_big(k, t, lin(t, K('n060', 'index'), .7), t > K('n060', '401(k).', -.3)))
    stag(c, t, K('n060', 'S&P'), 'TAKE-TWO IS IN THE S&P 500', 960, 150, 38, CYAN)
@shot('n061', trans='whip', place='STUDIO_FIRED', beats=(lambda: K('n061', 'fired'), lambda: K('n061', 'thirty')))
def s061(c, t):
    t0 = L0('n061'); studio(c, t, [(t0, 1.3, 600, 520), (E('n061'), 1.5, 2200, 560)], fired=True)
    stag(c, t, K('n061', 'thirty'), '30+ FIRED', 960, 150, 42, LOSS)
def statement(k, x, y, rot, head, body, col):
    paper.card(k, x, y, 560, 380, rot); paper.T(k, head, 280, 80, 46, col, paper.F_TITLE, 'center')
    for i, ln in enumerate(body): paper.T(k, ln, 280, 170 + i * 56, 40, paper.INK, align='center')
    paper.bars(k, 60, 300, 500, 2, gap=30, seed=3); k.restore()
@shot('n062', trans='dissolve', place='desk: two statements', beats=(lambda: K('n062', 'Rockstar', n=1), lambda: K('n062', 'union'), lambda: K('n062', 'denies')))
def s062(c, t):
    t0 = L0('n062')
    def papers(k):
        if t > K('n062', 'Rockstar', -.2, n=1): statement(k, 560, 520, -3, 'ROCKSTAR SAYS', ('they leaked', 'secrets'), '#1B1030')
        if t > K('n062', 'union', -.2): statement(k, 1360, 540, 3, 'UNION SAYS', ('fired for', 'organizing'), '#1B1030')
    desk_top(c, t, t0, L1('n062') - t0, papers); stag(c, t, K('n062', 'denies'), 'ROCKSTAR DENIES THAT', 960, 930, 40, LOSS)
@shot('n063', trans='cut', place='STUDIO payroll vs empty shelf', beats=(lambda: K('n063', 'salaries'), lambda: K('n063', 'no')))
def s063(c, t):
    t0 = L0('n063')
    def props(k):
        k.drawRect(skia.Rect(160, 820, 900, 850), P('#7A4E3A')); box(k, 170, 850, 890, 1080, '#5E3A2A', '#3E2418')
        n_ = 3 + int(14 * lin(t, K('n063', 'salaries'), 2.2)); payroll_pile(k, 530, 820, n_, 260); tag(k, 'SALARIES', 530, 820 - 14 - (n_ - 1) * 13 - 44, 40, LOSS)
        coming_soon_shelf(k, 1100, 640, 1780); tag(k, 'NOTHING TO SELL', 1440, 380, 40, CYAN) if t > K('n063', 'no', -.2) else None
    inset(c, lambda k: studio(k, t, [(0, 1.2, 1500, 520)]), props)
@shot('n064', trans='whip', place='STORE midnight again', beats=(lambda: K('n064', 'November'), lambda: K('n064', 'monster'), lambda: K('n064', 'got')))
def s064(c, t):
    t0 = L0('n064')
    view(c, t, STORE, [(t0, 1.3, 1500, 480), (K('n064', 'monster'), 2.3, 1710, 470), (K('n064', 'got', -.1), 2.5, RX, 520), (E('n064'), 2.9, RX, 560)],
         lives={'far': lambda k: st_tv(k, t - K('n064', 'November') + .2), 'main': lambda k: (display(k, *REG, '$0', YEL, 'GTA VI SALES', CYAN) if t > K('n064', 'monster', -.2) else None,
                                                                                                    glow(k, PRINT_SLOT[0] + 90, 660, 90, MINT, int(140 * u(t, K('n064', 'got'), .3))),
                                                                                                    receipt_printing(k, PRINT_SLOT[0], PRINT_SLOT[1], 190, lin(t, K('n064', 'got'), 1.6)))})
    dtag(c, t, K('n064', 'November'), 'NOV 19, 2026')
