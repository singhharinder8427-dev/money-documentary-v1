"""Batch 3 preview - remaining places, mixed light + weather.
1 Treasury cash room (morning light)  2 Auction room (sunny day)  3 Fed vault (cool light)  4 Fed boardroom (overcast day) + Warsh
5 Beijing meeting room (night)  6 Social Security office (rainy afternoon)  7 Data center (night)  8 Economist's desk, Paris (snowy night)
9 Bessent's office + two levers (golden hour)  10 Oval Office (morning sun) + Trump  11 Open house (sunny spring)  12 1946 parade (sepia)
13 Supermarket checkout (bright day)
Run: python videos/national-debt/assets_preview3.py [n ...] -> previews/b3_<n>.png"""
import sys, math, random, pathlib
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import (MODE, W, H, R, P, hx, poly, rr, rect, text, font, label, grad, vignette, shadow, sp, act, CAST, ROLES, GUARD, REALP,
                             us_flag, water_tower, envelope, receipt)
from assets_preview2 import rain, cloud, bird, blossom_tree, umbrella
from engine.core import BRASS, BRASS_OLD, BULB, GOLD, LAMP_WARM, OBJ_AMBER_B8892E, OBJ_AMBER_B8964E, OBJ_AMBER_FCD34E, OBJ_AMBER_FFB347, OBJ_AMBER_FFB86A, OBJ_AMBER_FFE14A, WARM_YELLOW, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)
OUT = HERE / 'previews'
def save(s, n):
    if MODE.on: MODE.surf = s; return
    s.makeImageSnapshot().save(str(OUT / f'b3_{n}.png'), skia.kPNG); print('saved b3', n)
F = lambda n, sz: font(n, sz)
def window(r, x0, y0, x1, y1, sky=('#9ED2F8', '#FFF0DA'), frame='#E9E4D6', mull=2, beam=True):
    c = r.c; r.fill(rect(x0 - 16, y0 - 16, x1 + 16, y1 + 16), frame, '#BDB6A4', 1); grad(c, skia.Rect(x0, y0, x1, y1), list(sky))
    for k in range(1, mull + 1): xx = x0 + (x1 - x0) * k / (mull + 1); c.drawRect(skia.Rect(xx - 5, y0, xx + 5, y1), P(frame))
    c.drawRect(skia.Rect(x0, (y0 + y1) / 2 - 5, x1, (y0 + y1) / 2 + 5), P(frame))
    if beam: c.drawPath(poly([(x0, y1), (x1, y1), (x1 + 260, H), (x0 + 120, H)]), P('#FFF2C8', a=36))
def floor(c, y, a='#8A5E3A', b='#5A3A24', lines='#6E4A2E'):
    grad(c, skia.Rect(0, y, W, H), [a, b])
    for x in range(-600, W + 600, 120): c.drawLine(960 + (x - 960) * 2.2, H, x, y, P(lines, stroke=2))
def table(r, x0, x1, y, depth=70, col=('#7A4E30', '#5E3A22')):
    r.fill(poly([(x0 + 40, y), (x1 - 40, y), (x1, y + depth), (x0, y + depth)]), col[0], col[1], 1.2); r.fill(rect(x0, y + depth, x1, y + depth + 24), '#4A2E1C', depth=0)
def seal(c, x, y, rad, ring=BRASS, fill='#1E2A6E', txt=''):
    c.drawCircle(x, y, rad, P(fill)); c.drawCircle(x, y, rad, P(ring, stroke=rad * .09)); c.drawCircle(x, y, rad * .76, P(ring, stroke=rad * .03))
    if txt: text(c, txt, x, y + rad * .12, F('AlfaSlabOne-Regular.ttf', rad * min(.34, 1.25 / max(len(txt), 1))), ring, 'center')
def tagline(c, n, s_): label(c, f'{n}  {s_}')
def _fin(s): MODE.surf = s

def b1():   # Treasury cash room: vault door open on a plain checkbook
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 800), ['#D9D2C0', '#B8AE96']); window(r, 120, 120, 520, 620)
    for x in (620, 1840): r.fill(rect(x, 80, x + 40, 800), '#E9E4D6', '#C4BCA8', .6)
    # round vault door swung open
    r.fill(skia.Path().addCircle(1080, 420, 300), '#6E7488', '#3E4458', 1.6); r.fill(skia.Path().addCircle(1080, 420, 250), '#1E2236', depth=0)
    r.fill(poly([(1380, 140), (1540, 190), (1540, 650), (1380, 700)]), '#9AA0B4', '#5E6478', 1.2)
    for k in range(8): a = k * math.pi / 4; c.drawLine(1460 + 50 * math.cos(a), 420 + 50 * math.sin(a), 1460 + 90 * math.cos(a), 420 + 90 * math.sin(a), P('#C9CFE0', stroke=10))
    c.drawCircle(1460, 420, 40, P('#C9CFE0')); r.glow(1080, 440, 200, '#FFE2A0', 90)
    # inside: just a checkbook + bank statement
    r.fill(rr(950, 470, 1210, 560, 8), '#2F5D8C', '#1E3E66', .8); text(c, 'TREASURY GENERAL ACCOUNT', 1080, 525, F('BarlowCondensed-Bold.ttf', 24), '#F3EEE2', 'center')
    r.fill(rr(980, 300, 1180, 450, 6), '#FBF8EE', '#E6E0CC', .6); text(c, 'BALANCE', 1080, 340, F('BarlowCondensed-Bold.ttf', 26), '#3A3A48', 'center')
    if not MODE.on: text(c, '$22.9B', 1080, 410, F('AlfaSlabOne-Regular.ttf', 48), '#C0392B', 'center')
    floor(c, 800, '#B89A70', '#8A6E48', '#9A7E58')
    for (x, lbl, col) in (() if MODE.on else ((300, 'TAXES  IN', '#3E9A5E'), (1700, 'PAYCHECKS  OUT', '#C0392B'))):
        r.fill(rr(x - 110, 860, x + 110, 910, 10), col, col, .6); text(c, lbl, x, 896, F('BarlowCondensed-Bold.ttf', 30), '#FFFFFF', 'center')
    shadow(c, 720, 1000, 80); act(sp('grad', lanyard='#2B4A7A', outfit='suit', tie='#2B4A7A'), 720, 1000, .62, ('present', 'down'), face=.4, mouth='smile').draw(c, 1.0)
    tagline(c, 1, 'TREASURY CASH ROOM  -  MORNING LIGHT (the "checking account", June 1, 2023)'); save(s, 1)

def b2():   # auction room, sunny
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(2)
    grad(c, skia.Rect(0, 0, W, 760), ['#E6DCC8', '#C9BCA0'])
    for x in (100, 1520): window(r, x, 110, x + 300, 560)
    r.fill(rr(560, 90, 1360, 470, 12), '#14183A', depth=1.4)   # tally board
    text(c, 'TREASURY AUCTION', 960, 150, F('AlfaSlabOne-Regular.ttf', 40), GOLD, 'center')
    for k, (t_, v) in enumerate([('10-YEAR NOTE', '$42B'), ('30-YEAR BOND', '$25B'), ('13-WEEK BILL', '$80B')]):
        y = 220 + k * 72; c.drawRect(skia.Rect(600, y - 40, 1320, y + 14), P('#1E2448')); text(c, t_, 620, y, F('BarlowCondensed-Bold.ttf', 36), '#F3EEE2'); text(c, v, 1300, y, F('BarlowCondensed-Bold.ttf', 36), '#3EE07A', 'right')
    if not MODE.on: text(c, 'AUCTIONS IN 2025:  444', 960, 448, F('BarlowCondensed-Bold.ttf', 30), '#BFD7FF', 'center')
    floor(c, 760, '#7A2E3B', '#4E1A26', '#5E2230')
    # auctioneer podium with gavel
    act(ROLES['OFFICIAL'][0], 960, 760, .5, ('down', 'count'), face=0, mouth='mid').draw(c, 1.0)
    if MODE.on: return _fin(s)
    r.fill(poly([(860, 640), (1060, 640), (1040, 880), (880, 880)]), '#7A4E30', '#4A2E1C', 1.2); r.fill(rr(840, 620, 1080, 650, 6), '#8A5E3A', depth=.6)
    seal(c, 960, 760, 50, txt='USA')
    c.save(); c.rotate(-30, 1040, 610); r.fill(rr(1000, 596, 1080, 624, 8), '#5A3A24', depth=.4); r.fill(rect(1036, 624, 1046, 680), '#5A3A24', depth=.3); c.restore()
    for i in range(6):   # bidders in rows, paddles up
        x = 230 + i * 300 if i < 3 else 230 + (i - 3) * 300 + 1000 - 230
        x = [230, 450, 670, 1250, 1470, 1690][i]; y = 1040 if i % 2 == 0 else 990
        who = ['analyst', 'investor', 'banker', 'agent', 'reporter2', 'worker'][i]
        shadow(c, x, y, 60, 70); act(CAST[who], x, y, .55, ('cheer', 'down') if i in (1, 4) else ('down', 'down'), face=.4 if x < 960 else -.4, mouth='flat').draw(c, 1.0)
        if i in (1, 4): px = x - 66 if True else x; r.fill(skia.Path().addCircle(x - 70, y - 600 * .55 + 10, 26), '#F3EEE2', depth=.3); text(c, str(10 + i), x - 70, y - 600 * .55 + 20, F('BarlowCondensed-Bold.ttf', 26), '#14213D', 'center')
    tagline(c, 2, 'TREASURY AUCTION ROOM  -  SUNNY DAY'); save(s, 2)

def b3():   # Fed vault, cool light
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, H), ['#3E4E6E', '#22304A'])
    for x in range(160, W, 400): r.glow(x, 40, 160, '#DCEBFF', 90, 1.6, .3); r.fill(rr(x - 110, 30, x + 110, 46, 6), '#F3F6FF', depth=0)
    for k in range(5):   # shelves of Treasury envelopes (cages)
        x0 = 80 + k * 360; r.fill(rect(x0, 160, x0 + 320, 860), '#2E3A56', '#1E2840', 1)
        for sy in (300, 450, 600, 750):
            r.fill(rect(x0 + 10, sy, x0 + 310, sy + 12), '#8A90A8', depth=.3)
            for j in range(0 if MODE.on else (6 if k != 2 else 2)): envelope(r, x0 + 40 + j * 48, sy - 40, 60, ['BILLS', 'NOTES', 'BONDS'][(j + k) % 3])
        for bx in range(x0, x0 + 330, 40): c.drawLine(bx, 160, bx, 860, P('#9AA0B4', stroke=3, a=150))
    seal(c, 960, 110, 50, '#C9A86A', '#2E3A56', 'FED')
    floor(c, 860, '#5A6078', '#3A4058', '#4A5068')
    shadow(c, 960, 1020, 80); act(ROLES['CLERK'][0], 960, 1020, .6, ('down', 'hold'), face=.2, mouth='o').draw(c, 1.0)
    tagline(c, 3, 'FEDERAL RESERVE VAULT  -  COOL LIGHT (shelves empty out from 2022)'); save(s, 3)

def b4():   # Fed boardroom, overcast day + Warsh
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(4)
    grad(c, skia.Rect(0, 0, W, 760), ['#E9E1D0', '#C9BFA8'])
    for x in (120, 700, 1280): window(r, x, 120, x + 480, 560, ('#7FC0F0', '#DCEEFA') if MODE.calm else ('#A8B0C4', '#D9DCE6'), '#F3EEE2', 2, beam=False)
    for x in (120, 700, 1280):
        for (cx, cy, sc) in (() if MODE.calm else ((x + 140, 220, .45), (x + 360, 300, .4))): c.save(); c.clipRect(skia.Rect(x, 120, x + 480, 560)); cloud(r, cx, cy, sc, '#C4C8D4', '#9AA0B4'); c.restore()
    seal(c, 960, 640, 70, '#C9A86A', '#2E3A56', 'FED')
    floor(c, 760, '#3E5A8C', '#24385E', '#2E4670')
    shadow(c, 960, 900, 90); act(REALP['warsh'], 960, 900, .72, ('down', 'cross'), face=0, mouth='flat', brow=-.2).draw(c, 1.0)
    if MODE.on: return _fin(s)
    table(r, 260, 1660, 860, 90, ('#8A5E3A', '#5E3A22'))
    for x in (420, 640, 1280, 1500): r.fill(rr(x - 60, 760, x + 60, 870, 18), '#2A2A33', depth=.6)
    for x in (560, 1360): r.fill(rr(x - 40, 880, x + 40, 900, 4), '#F3EEE2', depth=.2)
    tagline(c, 4, 'FED BOARDROOM  -  OVERCAST DAY  +  KEVIN WARSH'); save(s, 4)

def b5():   # Beijing meeting room, night
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(5)
    grad(c, skia.Rect(0, 0, W, 760), ['#5A1E24', '#3A1218'])
    window(r, 560, 110, 1360, 520, ('#0E1230', '#3A2A5E'), '#C9A86A', 3, beam=False)
    c.save(); c.clipRect(skia.Rect(560, 110, 1360, 520)); x = 560
    while x < 1360:
        bw = rnd.uniform(50, 110); bh = rnd.uniform(100, 300); r.fill(rect(x, 520 - bh, x + bw, 520), '#22265A', depth=0)
        for wy in range(int(520 - bh + 10), 515, 18):
            for wx in range(int(x + 6), int(x + bw - 6), 14):
                if rnd.random() < .35: c.drawRect(skia.Rect(wx, wy, wx + 7, wy + 9), P(WINDOW_LIT, a=160))
        x += bw + 4
    c.restore()
    for x in (300, 1620): c.drawLine(x, 0, x, 140, P('#3A1218', stroke=3)); r.glow(x, 200, 120, OBJ_AMBER_FFB347, 120); r.fill(skia.Path().addOval(skia.Rect(x - 50, 140, x + 50, 260)), '#E0392B', '#A01820', .6)
    floor(c, 760, '#6E2A2E', '#3A1218', '#5A2024')
    shadow(c, 700, 880, 80); act(CAST['agent'] if False else ROLES['DIPLOMAT'][0], 700, 880, .7, ('down', 'chin'), face=.3, mouth='flat', brow=.4).draw(c, 1.0)
    shadow(c, 1220, 880, 80); act(ROLES['ADVISER'][0] if 'ADVISER' in ROLES else ROLES['ANALYST'][0], 1220, 880, .7, ('present', 'down'), face=-.3, mouth='mid').draw(c, 1.0)
    if MODE.on: return _fin(s)
    table(r, 200, 1720, 840, 100, ('#5A2E1E', '#3A1A10'))
    for k in range(3): r.fill(poly([(900 + k * 50, 900), (950 + k * 50, 900), (960 + k * 50, 920), (890 + k * 50, 920)]), OBJ_AMBER_FCD34E, BRASS_OLD, .5)   # gold bars
    r.glow(950, 905, 120, BULB, 80)
    r.fill(rr(1180, 880, 1340, 920, 4), '#F3EEE2', depth=.3); text(c, 'RESERVES FROZEN', 1260, 908, F('BarlowCondensed-Bold.ttf', 20), '#C0392B', 'center')
    tagline(c, 5, 'BEIJING MEETING ROOM  -  NIGHT (gold bars on the table)'); save(s, 5)

def b6():   # Social Security office, rainy afternoon
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(6)
    grad(c, skia.Rect(0, 0, W, 760), ['#C9D2E0', '#A8B4C8'])
    window(r, 1240, 120, 1800, 560, ('#7FC0F0', '#DCEEFA') if MODE.calm else ('#7A8498', '#A8B0C4'), '#E6E8EE', 2, beam=False)
    if not MODE.calm: c.save(); c.clipRect(skia.Rect(1240, 120, 1800, 560)); rain(c, rnd, 160, -.1, '#E6EEFF', 120); c.restore()
    r.fill(rr(160, 140, 1120, 230, 10), '#2F5D8C', '#1E3E66', .8); text(c, 'SOCIAL SECURITY ADMINISTRATION', 640, 200, F('AlfaSlabOne-Regular.ttf', 32), '#FFFFFF', 'center')
    # trust fund jar on a shelf, draining
    jar = rr(240, 300, 520, 640, 30); r.fill(jar, '#DCEBFF', '#9FB8D8', 1)
    c.save(); c.clipPath(jar, True); (r.fill(rect(240, 520, 520, 640), '#E2C28A', OBJ_AMBER_B8964E, 0) if not MODE.on else None)
    for k in range(0 if MODE.on else 5): envelope(r, 300 + k * 50, 600 - (k % 2) * 30, 60, 'BONDS')
    c.restore(); r.fill(rr(220, 280, 540, 310, 8), '#8A5E3A', depth=.4); text(c, 'TRUST FUND', 380, 690, F('BarlowCondensed-Bold.ttf', 32), '#14213D', 'center')
    r.fill(rr(600, 330, 1100, 640, 12), '#FBF8EE', '#E6E0CC', .8); text(c, 'NOW SERVING', 850, 400, F('BarlowCondensed-Bold.ttf', 34), '#3A3A48', 'center'); text(c, 'A-117', 850, 520, F('AlfaSlabOne-Regular.ttf', 96), '#C0392B', 'center')
    floor(c, 760, '#9AA0B4', '#7A8098', '#8A90A4')
    r.fill(rect(0, 820, W, 900), '#B8A88C', '#8A7A5E', 1)   # counter
    shadow(c, 860, 1040, 80); act(sp('retiree', ring=True, watch='leather'), 860, 1040, .66, ('down', 'hold'), face=.4, mouth='o', brow=.4).draw(c, 1.0)
    for x in (1100, 1300, 1500):
        r.fill(rr(x - 70, 950, x + 70, 990, 10), '#2F5D8C', depth=.4); r.fill(rect(x - 60, 990, x - 50, 1060), '#5A6078', depth=0); r.fill(rect(x + 50, 990, x + 60, 1060), '#5A6078', depth=0)
    shadow(c, 1300, 1000, 70); act(ROLES['SAVER'][0], 1300, 1000, .55, ('down', 'phone'), face=-.3, mouth='flat').draw(c, 1.0)
    tagline(c, 6, 'SOCIAL SECURITY OFFICE  -  RAINY AFTERNOON (trust-fund jar)'); save(s, 6)

def b7():   # data center, night
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(7)
    grad(c, skia.Rect(0, 0, W, H), ['#0E1430', '#1A2448'])
    for side in (-1, 1):   # racks in one-point perspective
        for k in range(6):
            t0, t1 = k / 6, (k + 1) / 6; xo = lambda t: 960 + side * (60 + 900 * (1 - t) ** 1.6)
            x0, x1 = xo(t0), xo(t1); y0 = 80 + 260 * t0; y1 = 80 + 260 * t1; b0 = 1000 - 360 * t0; b1_ = 1000 - 360 * t1
            r.fill(poly([(x0, y0), (x1, y1), (x1, b1_), (x0, b0)]), '#2A3050', '#1A1F38', 0)
            for j in range(10):
                f = j / 10; ya = y0 + (b0 - y0) * f; yb = y1 + (b1_ - y1) * f
                for q in range(3): u = .2 + q * .25; px_ = x0 + (x1 - x0) * u; py_ = ya + (yb - ya) * u; c.drawCircle(px_, py_, 3 * (1 - t0 * .6), P(rnd.choice(['#4FA3FF', '#3EE07A', GOLD]), a=220))
    r.glow(960, 500, 300, '#4FA3FF', 50)
    floor(c, 640, '#2A3050', '#141A30', '#3A4268')
    for k in range(0 if MODE.on else 4): r.fill(rr(560 + k * 70, 940, 620 + k * 70, 990, 10), '#C9A66A', depth=.4); text(c, '$', 590 + k * 70, 980, F('AlfaSlabOne-Regular.ttf', 26), '#5A3E14', 'center')
    shadow(c, 960, 1000, 80); act(sp('grad', headset=True, lanyard='#4FA3FF'), 960, 1000, .6, ('down', 'present'), face=0, rim='#7FC0FF', mouth='smile').draw(c, 1.0)
    tagline(c, 7, 'AI DATA CENTER  -  NIGHT'); save(s, 7)

def b8():   # economist's desk in Paris, snowy night
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(8)
    grad(c, skia.Rect(0, 0, W, 800), ['#3A3462', '#2A2650'])
    window(r, 980, 110, 1820, 640, ('#141A40', '#3A3A70'), '#D9D2C0', 2, beam=False)
    c.save(); c.clipRect(skia.Rect(980, 110, 1820, 640))
    for x in range(980, 1820, 90):
        h_ = rnd.uniform(120, 220); r.fill(rect(x, 640 - h_, x + 86, 640), '#2A2E5A', depth=0); r.fill(poly([(x - 4, 640 - h_), (x + 43, 640 - h_ - 40), (x + 90, 640 - h_)]), '#3A3E6A', depth=0)
        for wy in range(int(640 - h_ + 14), 630, 26): c.drawRect(skia.Rect(x + 14, wy, x + 30, wy + 16), P(WINDOW_LIT, a=150)); c.drawRect(skia.Rect(x + 52, wy, x + 68, wy + 16), P(WINDOW_LIT, a=90))
    tw = poly([(1560, 640), (1640, 640), (1612, 420), (1604, 260), (1596, 420)]); r.fill(tw, '#4A4E7A', depth=0)   # generic iron tower silhouette
    r.glow(1600, 300, 30, '#FFD27A', 160)
    for _ in range(0 if MODE.on else 220): c.drawCircle(rnd.uniform(980, 1820), rnd.uniform(110, 640), rnd.uniform(1.5, 4), P('#FFFFFF', a=rnd.randint(120, 230)))
    (r.fill(rect(980, 600, 1820, 640), '#F3F6FF', depth=0) if not MODE.calm else None); c.restore()
    floor(c, 800, '#5A3A2E', '#3A241A', '#4A2E22')
    r.glow(420, 700, 360, LAMP_WARM, 120, 1.3, .6)
    table(r, 120, 1000, 740, 80, ('#7A4E30', '#5E3A22'))
    c.drawLine(300, 740, 280, 560, P('#2B2E44', stroke=8)); r.fill(poly([(230, 500), (330, 500), (360, 570), (200, 570)]), '#1F6B4F', '#14483A', .6); r.glow(280, 580, 60, '#FFF0C0', 200)
    for k in range(4): c.save(); c.rotate(-6 + k * 4, 600, 770); r.fill(rect(520 + k * 30, 700, 700 + k * 30, 780), '#FBF8EE', '#E6E0CC', .3); c.restore()
    for k in range(5): c.drawLine(560, 712 + k * 12, 760, 712 + k * 12, P('#9A9AAA', stroke=2))
    c.drawRect(skia.Rect(560, 735, 760, 746), P(OBJ_AMBER_FFE14A, a=170)); text(c, 'FED Z.1 TABLES', 660, 706, F('BarlowCondensed-Bold.ttf', 18), '#3A3A48', 'center')
    r.fill(rr(780, 715, 810, 765, 6), '#F3EEE2', depth=.3)
    shadow(c, 1180, 1020, 80); act(ROLES['ECONOMIST'][0], 1180, 1020, .64, ('chin', 'down'), face=-.4, mouth='o', brow=.3).draw(c, 1.0)
    tagline(c, 8, "ECONOMIST'S DESK, PARIS  -  SNOWY NIGHT (BNP Paribas research)"); save(s, 8)

def b9():   # Bessent's office, golden hour, two levers
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 780), ['#3E4A7A', '#2A3462'])
    window(r, 140, 120, 760, 620, ('#7FC0F0', '#DCEEFA') if MODE.calm else ('#F7A06A', '#FFE0A0'), '#C9A86A', 2)
    c.save(); c.clipRect(skia.Rect(140, 120, 760, 620)); (c.drawCircle(560, 520, 70, P('#FFF0C0')) if not MODE.calm else None); r.fill(poly([(140, 560), (300, 500), (420, 540), (600, 480), (760, 540), (760, 620), (140, 620)]), '#7A4A5E', depth=0); c.restore()
    c.drawPath(poly([(140, 620), (760, 620), (1100, H), (300, H)]), P('#FFF2C8' if MODE.calm else LAMP_WARM, a=40))
    seal(c, 1240, 260, 90, '#C9A86A', '#1E2A6E', 'TREASURY')
    us_flag(c, 1600, 780, 560, 170)
    floor(c, 780, '#3E4E7E', '#24305A', '#2E3A68')
    for k, (x, lbl, col) in enumerate(() if MODE.on else ((1000, 'BUYBACKS', GOLD), (1420, 'YEN', '#C0392B'))):   # two big levers
        r.fill(rr(x - 60, 880, x + 60, 960, 12), '#3A3E50', '#22252F', 1); c.save(); c.rotate(-24 if k == 0 else 18, x, 900)
        c.drawLine(x, 900, x, 640, P('#9AA0B4', stroke=18)); r.fill(skia.Path().addCircle(x, 630, 32), col, col, .6); c.restore()
        text(c, lbl, x, 1000, F('AlfaSlabOne-Regular.ttf', 30), col, 'center')
    shadow(c, 760, 1000, 90); act(REALP['bessent'], 760, 1000, .72, ('down', 'present'), face=.4, rim=OBJ_AMBER_FFB86A, mouth='smirk').draw(c, 1.0)
    tagline(c, 9, "BESSENT'S OFFICE  -  GOLDEN HOUR  +  THE TWO LEVERS"); save(s, 9)

def b10():   # Oval Office, morning sun + Trump
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 780), ['#F3EAD3', '#E2D6B8'])
    for x in (520, 860, 1200):
        r.fill(rect(x - 20, 100, x + 220, 640), BRASS, OBJ_AMBER_B8892E, .8); window(r, x + 20, 140, x + 180, 600, ('#9ED2F8', '#FFF6E0'), '#FFFFFF', 1)
    us_flag(c, 330, 800, 640, 180)
    c.drawLine(1600, 800, 1600, 160, P(BRASS_OLD, stroke=8)); r.fill(rect(1604, 170, 1784, 310), '#1E2A6E', '#14204E', 0); seal(c, 1694, 240, 48, BRASS, '#1E2A6E')
    grad(c, skia.Rect(0, 780, W, H), ['#C9B88C', '#A8946C'])
    r.fill(skia.Path().addOval(skia.Rect(260, 820, 1660, 1100)), '#1E3E8C', '#14286A', 0); seal(c, 960, 960, 90, BRASS, '#1E3E8C')
    shadow(c, 960, 880, 90); act(CAST['trump'], 960, 880, .72, ('present', 'down'), face=0, rim='#FFFFFF', mouth='mid').draw(c, 1.0)
    r.fill(poly([(640, 760), (1280, 760), (1320, 820), (600, 820)]), '#7A4E30', '#5E3A22', 1.2); r.fill(rect(620, 820, 1300, 980), '#6E4428', '#4A2E1C', 1)
    for (x0, x1) in ((660, 880), (1040, 1260)): c.drawRect(skia.Rect(x0, 850, x1, 950), P('#4A2E1C', stroke=4))
    seal(c, 960, 900, 44, BRASS, '#5A3A24')
    tagline(c, 10, 'OVAL OFFICE  -  MORNING SUN  +  PRESIDENT WITH FLAGS'); save(s, 10)

def b11():   # open house, sunny spring
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(11)
    grad(c, skia.Rect(0, 0, W, 720), ['#5FB0F0', '#BFE4FA']); r.glow(1700, 120, 200, '#FFF2C8', 140); c.drawCircle(1700, 120, 50, P('#FFF8E0'))
    for (x, y, sc) in ((400, 120, .8), (1100, 160, .6)): cloud(r, x, y, sc)
    for i in range(4): bird(c, 1300 + i * 30, 250 + abs(i - 1.5) * 10, .7, .7)
    grad(c, skia.Rect(0, 700, W, H), ['#7CC36A', '#4E9A50'])
    # house
    r.fill(rect(560, 400, 1360, 820), '#F3E6CC', '#D6C4A0', 1.2); r.fill(poly([(520, 410), (960, 180), (1400, 410)]), '#7A3E2E', '#5A2A1E', 1)
    r.fill(rect(1200, 220, 1260, 330), '#8A4A3A', depth=.4)
    for (x, y) in ((620, 470), (1140, 470), (620, 640), (1140, 640)): r.fill(rect(x, y, x + 150, y + 110), '#BFE0F5', '#7FA8CC', .4); c.drawRect(skia.Rect(x, y, x + 150, y + 110), P('#FFFFFF', stroke=8)); c.drawLine(x + 75, y, x + 75, y + 110, P('#FFFFFF', stroke=5))
    r.fill(rect(890, 620, 1030, 820), '#2F5D8C', '#1E3E66', .6); c.drawCircle(1010, 720, 6, P(BRASS))
    r.fill(poly([(900, 820), (1020, 820), (1100, H), (820, H)]), '#D9D0BC', '#B8AE96', 0)
    for x in range(0, W, 46): r.fill(rect(x, 780, x + 30, 860), '#FFFFFF', '#DCDCE4', 0); r.fill(poly([(x, 780), (x + 15, 760), (x + 30, 780)]), '#FFFFFF', depth=0)
    c.drawRect(skia.Rect(0, 800, W, 812), P('#FFFFFF')); c.drawRect(skia.Rect(0, 836, W, 846), P('#FFFFFF'))
    blossom_tree(r, 260, 900, .9, rnd); blossom_tree(r, 1680, 900, .8, rnd, petals=False)
    c.drawLine(1500, 1000, 1500, 820, P('#FFFFFF', stroke=8)); c.drawLine(1500, 830, 1640, 830, P('#FFFFFF', stroke=6))
    r.fill(rr(1530, 840, 1630, 920, 6), '#C0392B', depth=.4); text(c, 'OPEN', 1580, 872, F('BarlowCondensed-Bold.ttf', 26), '#FFFFFF', 'center'); text(c, 'HOUSE', 1580, 904, F('BarlowCondensed-Bold.ttf', 26), '#FFFFFF', 'center')
    shadow(c, 720, 1030, 80); act(ROLES['SAVER'][0], 720, 1030, .62, ('down', 'facepalm'), face=.4, rim='#FFFFFF', mouth='o', brow=.5).draw(c, 1.0)
    shadow(c, 1200, 1030, 80); act(ROLES['REALTOR'][0], 1200, 1030, .64, ('present', 'down'), face=-.4, rim='#FFFFFF', mouth='smile').draw(c, 1.0)
    r.fill(rr(1270, 760, 1320, 790, 6), BRASS, depth=.3)   # keys
    tagline(c, 11, 'OPEN HOUSE  -  SUNNY SPRING DAY  +  HOME BUYER & REALTOR'); save(s, 11)

def sepia_grade(surf):
    a = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3].astype(np.float32)
    L = a @ np.array([.299, .587, .114]); out = np.stack([L * 1.07 + 18, L * .92 + 8, L * .72], -1)
    rng = np.random.default_rng(1); out += rng.normal(0, 7, out.shape[:2])[..., None]
    yy, xx = np.mgrid[0:H, 0:W]; v = np.clip(1 - (np.hypot((xx - W / 2) / W, (yy - H / 2) / H) - .3) * 1.2, .55, 1)[..., None]
    out = np.clip(out * v, 0, 255).astype(np.uint8); rgba = np.dstack([out, np.full(out.shape[:2], 255, np.uint8)]).copy()
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)
def b12():   # 1946 parade, sepia
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(12)
    grad(c, skia.Rect(0, 0, W, 700), ['#BFD8F0', '#F0E8D8'])
    for (x, y, sc) in ((300, 120, .9), (1300, 90, .8)): cloud(r, x, y, sc)
    if not MODE.on: water_tower(r, 1700, 640, .55, .95, '106%')
    for i in range(7):
        x0 = -20 + i * 260; h_ = 260 + (i % 3) * 60; col = ['#B85C3A', '#C9B48C', '#8A4A3A', '#D9CFC0', '#A8643A', '#C4B49C', '#9A5A3A'][i]
        r.fill(rect(x0, 700 - h_, x0 + 250, 820), col, col, 1)
        for wx in range(x0 + 30, x0 + 220, 70):
            for wy in range(700 - h_ + 30, 760, 80): r.fill(rect(wx, wy, wx + 40, wy + 50), '#E6E0CC', '#BDB6A4', 0)
    for k in range(12): c.drawLine(k * 170, 380, k * 170 + 170, 420, P('#3A3A48', stroke=2));
    for k in range(40): x = k * 48; c.drawPath(poly([(x, 395 + (k % 2) * 6), (x + 24, 395 + (k % 2) * 6), (x + 12, 425)]), P(['#B22234', '#FFFFFF', '#3C3B6E'][k % 3]))
    text(c, 'WELCOME HOME!', 960, 330, F('AlfaSlabOne-Regular.ttf', 56), '#7A1F24', 'center')
    grad(c, skia.Rect(0, 820, W, H), ['#9A9488', '#6E685E'])
    for _ in range(160): c.save(); x, y = rnd.uniform(0, W), rnd.uniform(0, H); c.rotate(rnd.uniform(0, 90), x, y); c.drawRect(skia.Rect(x, y, x + 10, y + 6), P(rnd.choice(['#FFFFFF', '#B22234', '#3C3B6E', BRASS]))); c.restore()
    for (who, x, y, sc, arms) in [('worker', 400, 980, .6, ('cheer', 'down')), ('saver', 700, 1000, .58, ('wave', 'down')), ('retiree', 1250, 990, .6, ('cheer', 'cheer')), ('banker', 1550, 1000, .6, ('down', 'wave'))]:
        shadow(c, x, y, 70, 70); act(CAST[who] if who != 'saver' else ROLES['SAVER'][0], x, y, sc, arms, face=.2, mouth='open', hat=(who == 'worker')).draw(c, 1.0)
    if MODE.on: return _fin(s)
    out = skia.Surface(W, H); oc = out.getCanvas(); oc.drawImage(sepia_grade(s), 0, 0)
    label(oc, '12  1946 VICTORY PARADE  -  SEPIA FLASHBACK (debt 106% of GDP tower)'); save(out, 12)

def b13():   # supermarket checkout, bright day
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(13)
    grad(c, skia.Rect(0, 0, W, 700), ['#F3F6FA', '#DCE2EA'])
    for x in range(140, W, 320): r.glow(x, 40, 140, '#FFFFFF', 120, 1.6, .3); r.fill(rr(x - 100, 30, x + 100, 44, 6), '#FFFFFF', depth=0)
    for k in range(3):   # shelves
        x0 = 60 + k * 620; r.fill(rect(x0, 160, x0 + 560, 680), '#E6E8EE', '#C4C8D4', .8)
        for sy in (280, 400, 520, 640):
            r.fill(rect(x0 + 10, sy, x0 + 550, sy + 10), '#9AA0B4', depth=.2); x = x0 + 20
            while x < x0 + 530:
                w_ = rnd.uniform(26, 48); h_ = rnd.uniform(50, 90); r.fill(rr(x, sy - h_, x + w_, sy, 4), rnd.choice(['#C0392B', GOLD, '#3E9A5E', '#2F5D8C', WARM_YELLOW, '#8C2F39', '#F3EEE2']), depth=.2); x += w_ + 4
    r.fill(rr(1500, 90, 1820, 150, 8), '#C0392B', depth=.6); text(c, 'CHECKOUT 3', 1660, 133, F('AlfaSlabOne-Regular.ttf', 32), '#FFFFFF', 'center')
    grad(c, skia.Rect(0, 700, W, H), ['#D9D4CA', '#B8B3AA'])
    for x in range(0, W, 120):
        for y in range(700, H, 120): c.drawRect(skia.Rect(x, y, x + 116, y + 116), P('#C9C4BA', stroke=2))
    # checkout counter + belt + register + long receipt
    act(sp('grad', lanyard='#C0392B'), 1250, 900, .5, ('down', 'present'), face=-.3, rim='#FFFFFF', mouth='smile').draw(c, 1.0)
    r.fill(rect(300, 760, 1700, 900), '#3A3E50', '#22252F', 1.2); r.fill(rect(320, 740, 1300, 770), '#1A1A22', depth=0)
    for k in range(6): r.fill(rr(380 + k * 140, 680, 470 + k * 140, 742, 8), [WARM_YELLOW, '#C0392B', '#F3EEE2', '#3E9A5E', GOLD, '#2F5D8C'][k], depth=.4)
    r.fill(rr(1380, 620, 1600, 760, 10), '#2B2E3A', '#16181F', 1); c.drawRect(skia.Rect(1400, 640, 1580, 700), P('#0E1A2E')); text(c, '$187.43', 1490, 684, F('BarlowCondensed-Bold.ttf', 40), '#3EE07A', 'center')
    if not MODE.on: receipt(r, 1640, 640, 420, .8)
    shadow(c, 1000, 1060, 90); act(ROLES['SAVER'][0], 1000, 1060, .66, ('down', 'facepalm'), face=.3, rim='#FFFFFF', mouth='o', brow=.6).draw(c, 1.0)
    tagline(c, 13, 'SUPERMARKET CHECKOUT  -  BRIGHT DAY (the grocery-receipt payoff)'); save(s, 13)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 14): globals()[f'b{n}']()
