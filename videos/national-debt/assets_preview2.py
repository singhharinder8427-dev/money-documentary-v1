"""Batch 2 preview - places in mixed times + weather (owner, 1 Dec 2026: day / rain / sunny / spring, not only night).
1 Capitol - rainy day (debt limit)      2 Federal Reserve - spring morning, cherry blossoms
3 Silicon Valley Bank - sunny California afternoon, line out the door + guard     4 Tokyo - rainy neon night
5 London - grey drizzly evening, red bus     6 Airport tarmac - golden sunset, jet, podium, flag, reporters
Run: python videos/national-debt/assets_preview2.py [n ...] -> previews/b2_<n>.png"""
import sys, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import (MODE, W, H, R, P, hx, poly, rr, rect, text, font, label, grad, vignette, shadow, sp, act, CAST, ROLES, GUARD, REALP,
                             us_flag, podium, water_tower)
from engine.core import BRASS, BULB, GOLD, LAMP_WARM, OBJ_AMBER_FFB347, OBJ_AMBER_FFB86A, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)
OUT = HERE / 'previews'
def save(s, n):
    if MODE.on: MODE.surf = s; return
    s.makeImageSnapshot().save(str(OUT / f'b2_{n}.png'), skia.kPNG); print('saved b2', n)

# ------------------------------------------------------------------ weather + nature helpers
def rain(c, rnd, n=500, ang=-.18, col='#CFE0FF', a=110, y0=0, y1=H, length=(18, 34)):
    if MODE.on and not MODE.props: return
    for _ in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(y0, y1); L = rnd.uniform(*length)
        c.drawLine(x, y, x + L * ang, y + L, P(col, stroke=rnd.uniform(1.2, 2.2), a=rnd.randint(a // 2, a)))
def splashes(c, rnd, y0, y1, n=60, col='#DCEBFF'):
    if MODE.on and not MODE.props: return
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(y0, y1); w = rnd.uniform(6, 14)
        c.drawOval(skia.Rect(x - w, y - w * .25, x + w, y + w * .25), P(col, stroke=1.5, a=110))
def cloud(r, x, y, s, top='#FFFFFF', bot='#C9CFE8'):
    p = skia.Path()
    for dx, dy, rad in ((-90, 10, 50), (-40, -20, 66), (30, -34, 74), (95, -6, 56), (140, 16, 40), (-130, 26, 34)): p.addCircle(x + dx * s, y + dy * s, rad * s)
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 160 * s, y + 4 * s, x + 175 * s, y + 56 * s), 26 * s, 26 * s)); r.fill(p, top, bot, 0)
def bird(c, x, y, s, flap=1.0, col='#1A1C30'):
    p = skia.Path(); p.moveTo(x - 16 * s, y - 6 * s * flap); p.quadTo(x - 7 * s, y - 9 * s * flap, x, y); p.quadTo(x + 7 * s, y - 9 * s * flap, x + 16 * s, y - 6 * s * flap)
    c.drawPath(p, P(col, stroke=max(2, 3.2 * s)))
def blossom_tree(r, x, y, s, rnd, petals=True):
    c = r.c; r.fill(poly([(x - 14 * s, y), (x + 14 * s, y), (x + 8 * s, y - 150 * s), (x - 6 * s, y - 150 * s)]), '#5A3A2E', '#3A2418', .5)
    for bx, by in ((-60, -200), (70, -190), (0, -230)): c.drawLine(x, y - 140 * s, x + bx * s, y + by * s, P('#5A3A2E', stroke=9 * s))
    p = skia.Path()
    for dx, dy, rad in ((0, -250, 80), (-70, -210, 64), (74, -205, 66), (-30, -300, 56), (40, -290, 58), (-110, -170, 40), (115, -168, 42)): p.addCircle(x + dx * s, y + dy * s, rad * s)
    if MODE.calm: r.fill(p, '#5EAE5E', '#2E6B40', .8); return
    r.fill(p, '#FFD3E2', '#F29BBB', .8)
    for _ in range(40): c.drawCircle(x + rnd.uniform(-130, 130) * s, y + rnd.uniform(-330, -150) * s, rnd.uniform(4, 8) * s, P('#FFFFFF', a=rnd.randint(90, 180)))
    if petals:
        for _ in range(26): px_, py_ = x + rnd.uniform(-260, 260) * s, y + rnd.uniform(-160, 40) * s; c.save(); c.rotate(rnd.uniform(0, 90), px_, py_); c.drawOval(skia.Rect(px_ - 5, py_ - 3, px_ + 5, py_ + 3), P('#FFC0D6', a=200)); c.restore()
def palm(r, x, y, s):
    c = r.c; tr = skia.Path(); tr.moveTo(x - 10 * s, y); tr.quadTo(x + 30 * s, y - 220 * s, x + 10 * s, y - 420 * s); tr.lineTo(x + 26 * s, y - 420 * s); tr.quadTo(x + 46 * s, y - 220 * s, x + 12 * s, y); tr.close()
    r.fill(tr, '#9A7A54', '#6E5232', .5)
    for k in range(8):
        a = -math.pi + k * math.pi / 7; lf = skia.Path(); bx, by = x + 18 * s, y - 420 * s
        lf.moveTo(bx, by); lf.quadTo(bx + 90 * s * math.cos(a), by - 60 * s, bx + 170 * s * math.cos(a), by + 40 * s * (1 - abs(math.sin(a))) + 30 * s)
        lf.quadTo(bx + 80 * s * math.cos(a), by - 10 * s, bx, by); r.fill(lf, '#4E9A5E', '#2E6B40', .4)
def umbrella(r, x, y, s, col, handle=90, hx_=None):
    if MODE.on: return
    c = r.c; p = skia.Path(); p.moveTo(x - 70 * s, y); p.quadTo(x, y - 70 * s, x + 70 * s, y)
    for k in range(4, -1, -1): p.quadTo(x - 70 * s + (k + .5) * 28 * s, y - 12 * s, x - 70 * s + k * 28 * s, y)
    p.close(); r.fill(p, col, col, .3); c.drawLine(x, y, x if hx_ is None else hx_, y + handle, P('#2A2A33', stroke=4 * s))
def puddle(c, x, y, w, col='#9FB8F0', a=60):
    c.drawOval(skia.Rect(x - w, y - w * .12, x + w, y + w * .12), P(col, a=a)); c.drawOval(skia.Rect(x - w * .7, y - w * .06, x + w * .2, y + w * .03), P('#FFFFFF', a=a // 2))
def tag(c, x, y, t):
    if MODE.on: return
    text(c, t, x, y, font('BarlowCondensed-Bold.ttf', 24), '#FFFFFF', 'center')

# ------------------------------------------------------------------ 1 Capitol, rainy day
def b1():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(1)
    if MODE.calm:
        grad(c, skia.Rect(0, 0, W, 760), ['#5FA8E8', '#9CCBF2', '#DCEEFA'])
        for (x, y, sc) in ((300, 120, .8), (1500, 100, .7)): cloud(r, x, y, sc)
        grad(c, skia.Rect(0, 700, W, H), ['#C9CDD8', '#AEB3C0'])   # plaza behind the steps (no black gap)
    else:
        grad(c, skia.Rect(0, 0, W, 760), ['#8A93A8', '#B4BCCC', '#C9CFDA'])
        for (x, y, sc) in ((240, 120, 1.4), (800, 80, 1.6), (1400, 140, 1.5), (1800, 90, 1.2)): cloud(r, x, y, sc, '#9AA2B6', '#6E768C')
    # Capitol: wings, dome, drum, statue
    cx = 960; base = 760
    r.fill(rect(260, 520, 1660, base), '#EEF0F4', '#C4C8D4', 1)
    for i in range(30): x = 290 + i * 46; r.fill(rect(x, 560, x + 14, base - 30), '#FFFFFF', '#D0D4DE', 0); c.drawRect(skia.Rect(x + 16, 580, x + 40, 640), P('#8E96AC'))
    r.fill(rect(240, 500, 1680, 530), '#F6F7FA', '#D9DCE4', .4)
    r.fill(poly([(760, 500), (cx, 410), (1160, 500)]), '#F6F7FA', '#D0D4DE', .6)
    r.fill(rect(780, 300, 1140, 500), '#F2F3F7', '#C9CDD8', .8)
    for i in range(12): x = 800 + i * 29; r.fill(rect(x, 320, x + 12, 490), '#FFFFFF', '#D0D4DE', 0)
    dome = skia.Path(); dome.addArc(skia.Rect(800, 130, 1120, 470), 180, 180); dome.close(); r.fill(dome, '#FFFFFF', '#C4C8D4', 1)
    for k in range(-3, 4): c.drawLine(cx + k * 40, 300, cx + k * 22, 160, P('#C4C8D4', stroke=3))
    r.fill(rect(cx - 30, 120, cx + 30, 160), '#F2F3F7', depth=.4); r.fill(poly([(cx - 8, 120), (cx + 8, 120), (cx + 4, 80), (cx - 4, 80)]), '#7A8098', depth=0)
    for k in range(6): r.fill(rect(500 - k * 20, base - 10 + k * 12, 1420 + k * 20, base + 2 + k * 12), '#E6E8EE', '#C4C8D4', 0)
    # red DEBT LIMIT bar across the building (metaphor beat)
    if not MODE.on: r.fill(rr(330, 600, 1590, 650, 10), '#C0392B', '#8E2A20', 1); text(c, 'DEBT LIMIT  $31.4 TRILLION', cx, 637, font('AlfaSlabOne-Regular.ttf', 34), '#FFFFFF', 'center')
    # wet lawn + plaza with puddles
    grad(c, skia.Rect(0, 840, W, H), ['#5E7A5E', '#3E5A44']); grad(c, skia.Rect(0, 832, W, 880), ['#9A9EAC', '#7A7E8C'])
    for (x, y, w) in (() if MODE.calm else ((300, 900, 120), (900, 960, 180), (1500, 920, 140), (1200, 1040, 110))): puddle(c, x, y, w)
    # people with umbrellas
    for (who, x, y, sc, ucol) in [('reporter2', 520, 960, .5, '#C0392B'), ('analyst', 1340, 990, .55, '#2F5D8C'), ('saver', 1640, 940, .48, GOLD)]:
        shadow(c, x, y, 60, 70); act(CAST[who] if who != 'saver' else ROLES['SAVER'][0], x, y, sc, ('down', 'hold'), face=.3, mouth='flat').draw(c, 1.0); umbrella(r, x + 70 * sc, y - 660 * sc, sc * 2.3, ucol, 450 * sc, x + 120 * sc)
    rain(c, rnd, 700, -.12, '#E6EEFF', 120); splashes(c, rnd, 850, H)
    if not MODE.calm: c.drawRect(skia.Rect(0, 0, W, H), P('#1A2040', a=30))
    label(c, '1  CAPITOL  -  RAINY DAY (debt-limit fight, June 2023)'); save(s, 1)

# ------------------------------------------------------------------ 2 Federal Reserve, spring morning
def b2():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(2)
    grad(c, skia.Rect(0, 0, W, 760), ['#7FC0F0', '#BFE0F8', '#FFF0DA'], [0, .7, 1])
    r.glow(1650, 140, 240, '#FFF2C8', 140); c.drawCircle(1650, 140, 56, P('#FFF8E0'))
    for (x, y, sc) in ((300, 130, .8), (1000, 90, .6)): cloud(r, x, y, sc)
    for i in range(5): bird(c, 760 + i * 30, 200 + abs(i - 2) * 12, .8, .7)
    # Eccles Building: long white marble, recessed centre, eagle over the door
    bx0, bx1, top, base = 360, 1560, 330, 780
    r.fill(rect(bx0, top, bx1, base), '#F6F2EA', '#D6CFC0', 1.2); r.fill(rect(bx0 - 20, top - 20, bx1 + 20, top + 10), '#FFFDF8', '#E6E0D2', .6)
    for i in range(16):
        x = bx0 + 40 + i * 72
        if 6 <= i <= 9: continue
        r.fill(rect(x, top + 60, x + 34, base - 140), '#4E6E96', '#2E4A6E', 0); c.drawRect(skia.Rect(x, top + 60, x + 34, top + 80), P('#FFFFFF', a=90))
        r.fill(rect(x, top + 200, x + 34, base - 60), '#4E6E96', '#2E4A6E', 0)
    r.fill(rect(820, top + 40, 1100, base), '#EEE8DC', '#CFC8B8', .8)
    for i in range(4): x = 845 + i * 70; r.fill(rect(x, top + 120, x + 26, base - 40), '#FFFFFF', '#D9D2C2', .4)
    text(c, 'FEDERAL RESERVE', 960, top + 100, font('AlfaSlabOne-Regular.ttf', 34), '#6E6450', 'center')
    eagle = skia.Path(); eagle.moveTo(960, top - 70); eagle.lineTo(880, top - 40); eagle.lineTo(930, top - 34); eagle.lineTo(960, top - 10); eagle.lineTo(990, top - 34); eagle.lineTo(1040, top - 40); eagle.close(); r.fill(eagle, '#C9A86A', '#8C6E3A', .6)
    for k in range(4): r.fill(rect(780 - k * 20, base - 20 + k * 10, 1140 + k * 20, base - 10 + k * 10), '#F2EEE6', '#D6CFC0', 0)
    # lawn, path, cherry blossoms, petals
    grad(c, skia.Rect(0, 780, W, H), ['#8CCB74', '#5E9E50']); r.fill(poly([(840, 790), (1080, 790), (1400, H), (520, H)]), '#E6DCC8', '#C9BCA0', 0)
    for (x, y, sc) in ((180, 860, 1.1), (560, 830, .8), (1380, 830, .85), (1760, 880, 1.15)): blossom_tree(r, x, y, sc, rnd)
    for _ in range(14): x = rnd.uniform(0, W); y = rnd.uniform(800, H); c.drawCircle(x, y, rnd.uniform(3, 6), P(rnd.choice([BULB, '#FFFFFF', '#F29BBB'])))
    # jogger + Fed staff with coffee
    for (who, x, y, sc, f) in [('grad', 760, 960, .55, .5), ('reporter2', 1160, 1000, .6, -.4)]:
        shadow(c, x, y, 70, 60); act(CAST[who], x, y, sc, ('down', 'hold'), face=f, rim='#FFFFFF', mouth='smile').draw(c, 1.0)
    label(c, '2  FEDERAL RESERVE  -  SPRING MORNING (cherry blossoms)'); save(s, 2)

# ------------------------------------------------------------------ 3 Silicon Valley Bank, sunny California
def b3():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(3)
    grad(c, skia.Rect(0, 0, W, 780), ['#4FA8F0', '#9ED2F8', '#FFE6C0'], [0, .7, 1]); r.glow(260, 140, 260, '#FFF2C8', 160); c.drawCircle(260, 140, 60, P('#FFF8E0'))
    # brown hills far away
    hp = skia.Path(); hp.moveTo(0, 640); hp.cubicTo(300, 520, 600, 600, 900, 560); hp.cubicTo(1200, 520, 1600, 620, W, 560); hp.lineTo(W, 760); hp.lineTo(0, 760); hp.close(); r.fill(hp, '#C9A878', '#9A7A50', 0)
    # glass bank tower
    tx0, tx1 = 760, 1320
    r.fill(rect(tx0, 160, tx1, 820), '#7FB4E0', '#3E6E9E', 1.4)
    for y in range(180, 800, 40): c.drawLine(tx0, y, tx1, y, P('#2E5A86', stroke=3))
    for x in range(tx0 + 70, tx1, 70): c.drawLine(x, 160, x, 820, P('#2E5A86', stroke=2))
    for k in range(4): c.drawPath(poly([(tx0 + 60 + k * 130, 160), (tx0 + 120 + k * 130, 160), (tx0 + k * 130 - 40, 820), (tx0 + k * 130 - 100, 820)]), P('#FFFFFF', a=40))
    r.fill(rect(tx0 - 30, 420, tx1 + 30, 470), '#1E3A5E', depth=.6); text(c, 'SILICON VALLEY BANK', (tx0 + tx1) / 2, 458, font('AlfaSlabOne-Regular.ttf', 34), '#FFFFFF', 'center')
    import nd_props as _N; _N.svb_logo(c, 995, 330, .9, word=False)   # company mark (CLAUDE.md 3b)
    r.fill(rect(960, 680, 1120, 820), '#BFE0F5', '#7FA8CC', .6); c.drawLine(1040, 680, 1040, 820, P('#1E3A5E', stroke=5))
    # gold CLOSED stamp on the door
    if not MODE.on: c.save(); c.rotate(-10, 1040, 750); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(950, 715, 1130, 785), 8, 8), P('#14213D', stroke=10)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(950, 715, 1130, 785), 8, 8), P(GOLD, stroke=5))
    if not MODE.on: text(c, 'CLOSED', 1040, 766, font('AlfaSlabOne-Regular.ttf', 40), GOLD, 'center'); c.restore()
    # low office buildings + palms
    for (x0, x1, col) in ((0, 700, '#E9D3B0'), (1380, W, '#D9CFC0')):
        r.fill(rect(x0, 520, x1, 820), col, '#B4A894', 1)
        for wx in range(x0 + 30, x1 - 60, 110):
            for wy in (560, 660): r.fill(rect(wx, wy, wx + 70, wy + 60), '#CFE6F6', '#8DB2D2', 0)
    for (x, sc) in ((120, 1.0), (640, .85), (1460, .9), (1840, 1.05)): palm(r, x, 840, sc)
    grad(c, skia.Rect(0, 820, W, 900), ['#D9D4CA', '#B8B3AA']); grad(c, skia.Rect(0, 900, W, H), ['#5A5E6E', '#3E4250'])
    # line of anxious customers on phones + the guard at the door
    shadow(c, 1210, 900, 70); act(GUARD, 1210, 900, .5, ('down', 'hip'), face=-.4, hat=True, mouth='flat').draw(c, 1.0)
    line_ = [('grad', 850, .44, ('phone', 'down')), ('investor', 735, .44, ('down', 'down')), ('analyst', 620, .45, ('phone', 'down')), ('saver', 505, .44, ('down', 'facepalm')),
             ('worker', 390, .45, ('phone', 'down')), ('reporter2', 275, .44, ('down', 'down'))]
    for (who, x, sc, arms) in line_:
        shadow(c, x, 905, 60, 70); act(ROLES['SAVER'][0] if who == 'saver' else CAST[who], x, 905, sc, arms, face=.5, rim='#FFFFFF', mouth='o', brow=.5).draw(c, 1.0)
    label(c, '3  SILICON VALLEY BANK  -  SUNNY CALIFORNIA (March 10, 2023) + THE GUARD'); save(s, 3)

# ------------------------------------------------------------------ 4 Tokyo, rainy neon night
def b4():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(4)
    grad(c, skia.Rect(0, 0, W, 760), ['#0E1230', '#2A1E4E', '#4A2A5E'])
    x = 0
    while x < W:   # narrow tall buildings with vertical neon signs
        bw = rnd.uniform(150, 260); bh = rnd.uniform(420, 680); r.fill(rect(x, 820 - bh, x + bw, 820), '#2A2C52', '#1C1E3C', 0)
        for wy in range(int(820 - bh + 20), 800, 34):
            for wx in range(int(x + 16), int(x + bw - 30), 34):
                if rnd.random() < .35: c.drawRect(skia.Rect(wx, wy, wx + 18, wy + 20), P(WINDOW_LIT, a=120))
        col = rnd.choice(['#FF5A8A', '#4FD6FF', BULB, '#7CF0A0', '#C07CFF'])
        sx = x + bw - 44; sy = 820 - bh + 60; r.fill(rr(sx, sy, sx + 34, sy + 220, 6), '#14142A', depth=0)
        for blur, a in ((14, 170), (0, 255)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(sx + 4, sy + 4, sx + 30, sy + 216), 5, 5), P(col, stroke=4, blur=blur, a=a))
        for k in range(5): c.drawRect(skia.Rect(sx + 10, sy + 20 + k * 40, sx + 24, sy + 44 + k * 40), P(col, a=220))
        r.glow(sx + 17, sy + 110, 120, col, 60)
        x += bw + rnd.uniform(4, 14)
    # big screen with a yen chart
    r.fill(rr(700, 180, 1220, 470, 10), '#0E0E1A', depth=1); c.drawRect(skia.Rect(712, 192, 1208, 458), P('#14203A'))
    pts = [(720 + i * 24, 230 + (i ** 1.3) * 5 + rnd.uniform(-10, 10)) for i in range(20)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    c.drawPath(p, P('#FF5A5A', stroke=5)); text(c, 'YEN vs DOLLAR', 730, 230, font('BarlowCondensed-Bold.ttf', 34), '#FFFFFF'); text(c, 'YEN FALLS', 1190, 230, font('AlfaSlabOne-Regular.ttf', 34), '#FF5A5A', 'right')
    r.glow(960, 320, 340, '#4FA3FF', 50)
    # wet street with neon reflections
    grad(c, skia.Rect(0, 820, W, H), ['#22244A', '#14152E'])
    for _ in range(70): x = rnd.uniform(0, W); col = rnd.choice(['#FF5A8A', '#4FD6FF', BULB, '#C07CFF']); c.drawRect(skia.Rect(x, rnd.uniform(830, H), x + rnd.uniform(4, 10), rnd.uniform(830, H) + rnd.uniform(30, 90)), P(col, a=60, blur=4))
    for k in range(8): c.drawRect(skia.Rect(700 + k * 70, 940, 740 + k * 70, 1060), P('#F3EEE2', a=120))   # crosswalk
    for (who, x, y, sc, ucol, f) in [('analyst', 360, 990, .55, '#3A3A48', .4), ('reporter2', 560, 960, .5, '#FFFFFF', -.4), ('grad', 1320, 1000, .56, '#FF5A8A', .4), ('banker', 1560, 970, .52, '#2F5D8C', -.4)]:
        shadow(c, x, y, 60, 70); act(CAST[who], x, y, sc, ('down', 'hold'), face=f, rim='#FF9ACB', mouth='flat').draw(c, 1.0); umbrella(r, x + 70 * sc, y - 660 * sc, sc * 2.3, ucol, 450 * sc, x + 120 * sc)
    rain(c, rnd, 650, -.1, '#C9D8FF', 110); splashes(c, rnd, 830, H, 80, '#C9D8FF'); vignette(c, 130)
    label(c, '4  TOKYO  -  RAINY NEON NIGHT (yen falling, 2026)'); save(s, 4)

# ------------------------------------------------------------------ 5 London, grey drizzle evening
def b5():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(5)
    if MODE.calm:
        grad(c, skia.Rect(0, 0, W, 760), ['#0B1230', '#1E2452', '#2E3470'])
        for _ in range(70): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 300), rnd.uniform(.8, 2), P('#FFFFFF', a=rnd.randint(80, 200)))
        c.drawCircle(300, 120, 40, P('#FFEFC8')); r.glow(300, 120, 100, '#FFD98A', 60)
    else:
        grad(c, skia.Rect(0, 0, W, 760), ['#5A6280', '#8A90A6', '#B4B0B8'])
        for (x, y, sc) in ((300, 110, 1.6), (950, 70, 1.8), (1600, 120, 1.5)): cloud(r, x, y, sc, '#7A8098', '#565C74')
    # clock tower silhouette (generic Gothic tower) + terraced townhouses
    r.fill(rect(1560, 200, 1680, 760), '#4A4E66', '#33374E', .8); r.fill(poly([(1550, 200), (1620, 80), (1690, 200)]), '#3A3E56', depth=0)
    c.drawCircle(1620, 270, 40, P('#FFE9A8')); r.glow(1620, 270, 70, '#FFD27A', 100); c.drawCircle(1620, 270, 40, P('#33374E', stroke=5)); c.drawLine(1620, 270, 1620, 244, P('#1A1A22', stroke=4)); c.drawLine(1620, 270, 1640, 280, P('#1A1A22', stroke=3))
    for i in range(6):
        x0 = 40 + i * 245; col = ['#C9B8A0', '#E6DCC8', '#B8A88C', '#D9CFC0', '#C4B49C', '#E0D4BE'][i]
        r.fill(rect(x0, 380, x0 + 240, 840), col, '#9A8A70', .8); r.fill(poly([(x0 - 6, 380), (x0 + 120, 330), (x0 + 246, 380)]), '#5A4E44', depth=0)
        for wx in (x0 + 30, x0 + 140):
            for wy in (430, 560): r.fill(rect(wx, wy, wx + 70, wy + 90), '#FFE2A0' if rnd.random() < .5 else '#5A6280', GOLD if rnd.random() < .5 else '#3A4060', 0); c.drawRect(skia.Rect(wx - 6, wy + 90, wx + 76, wy + 98), P('#FFFFFF'))
        door = ['#1E2A44', '#7A1F24', '#1E4A34', '#14213D', '#5A2E1E', '#2E2E38'][i]; r.fill(rect(x0 + 90, 700, x0 + 150, 840), door, door, .4); c.drawCircle(x0 + 140, 770, 4, P(BRASS))
    r.fill(rect(0, 840, W, 880), '#8A8E9A', '#6A6E7A', 0); grad(c, skia.Rect(0, 880, W, H), ['#3E4250', '#2A2E3A'])
    for x in range(0, W, 220): c.drawRect(skia.Rect(x + 40, 990, x + 160, 1000), P('#F3EEE2', a=180))
    # red double-decker bus
    bx, by = 1080, 1000
    r.fill(rr(bx - 300, by - 300, bx + 300, by - 20, 26), '#D8262E', '#A01820', 1.2)
    for row, yy in enumerate((by - 270, by - 150)):
        for k in range(6): r.fill(rr(bx - 270 + k * 92, yy, bx - 196 + k * 92, yy + 74, 8), '#FFE2A0', BRASS, 0)
    r.fill(rect(bx - 300, by - 175, bx + 300, by - 160), '#A01820', depth=0); text(c, 'CITY OF LONDON', bx - 120, by - 167, font('BarlowCondensed-Bold.ttf', 14), '#FFFFFF')
    for wx in (-190, 190): c.drawCircle(bx + wx, by - 14, 40, P('#1A1A22')); c.drawCircle(bx + wx, by - 14, 16, P('#9AA0B4'))
    r.glow(bx + 296, by - 60, 60, '#FFF0C0', 160); c.drawCircle(bx + 296, by - 60, 12, P('#FFF0C0'))
    # red phone box + Truss-era newspaper stand
    r.fill(rr(110, 600, 210, 860, 8), '#D8262E', '#A01820', 1); r.fill(rect(126, 640, 194, 800), '#FFE2A0', BRASS, 0)
    text(c, 'TELEPHONE', 160, 628, font('BarlowCondensed-Bold.ttf', 16), '#FFFFFF', 'center')
    shadow(c, 420, 920, 70, 70); act(CAST['worker'], 420, 920, .55, ('down', 'hold'), face=.4, mouth='o', brow=.5).draw(c, 1.0); umbrella(r, 420 + 70 * .55, 920 - 660 * .55, .55 * 2.3, '#14213D', 450 * .55, 420 + 120 * .55)
    if not MODE.calm: rain(c, rnd, 380, -.15, '#E6EEFF', 80, length=(10, 20)); c.drawRect(skia.Rect(0, 0, W, H), P('#2A3048', a=40))
    label(c, '5  LONDON  -  GREY DRIZZLE EVENING (Sept 2022)'); save(s, 5)

# ------------------------------------------------------------------ 6 Tarmac, golden sunset
def jet(r, x, y, s):
    c = r.c; X = lambda v: x + v * s; Y = lambda v: y + v * s
    r.fill(rr(X(-520), Y(-90), X(420), Y(10), 50 * s), '#F6F7FA', '#C4C8D4', 1)
    r.fill(rect(X(-520), Y(-40), X(420), Y(-20)), '#4E8CC4', depth=0)
    r.fill(poly([(X(320), Y(-80)), (X(460), Y(-300)), (X(520), Y(-300)), (X(440), Y(-70))]), '#2F5D8C', '#1E3E66', .4)
    r.fill(poly([(X(-60), Y(-20)), (X(160), Y(-20)), (X(-140), Y(120)), (X(-260), Y(120))]), '#D9DCE6', '#A8ACBC', .4)
    for k in range(20): c.drawCircle(X(-430 + k * 38), Y(-62), 7 * s, P('#2A3462'))
    r.fill(rr(X(-470), Y(-30), X(-420), Y(80), 6 * s), '#E6E8EE', depth=0)   # door + stairs
    for k in range(6): c.drawLine(X(-470 + k * 8), Y(-20 + k * 20), X(-420 + k * 8), Y(-20 + k * 20), P('#8A90A8', stroke=4 * s))
    for wx in (-300, 200): c.drawLine(X(wx), Y(10), X(wx), Y(60), P('#2A2A33', stroke=8 * s)); c.drawCircle(X(wx), Y(68), 16 * s, P('#1A1A22'))
def b6():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(6)
    if MODE.calm:
        grad(c, skia.Rect(0, 0, W, 760), ['#0B1230', '#1E2452', '#34306A'])
        for _ in range(90): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 400), rnd.uniform(.8, 2.2), P('#FFFFFF', a=rnd.randint(80, 220)))
        c.drawCircle(1500, 160, 44, P('#FFEFC8')); r.glow(1500, 160, 110, '#FFD98A', 70)
    else:
        grad(c, skia.Rect(0, 0, W, 760), ['#3A3478', '#B8507A', '#F37A2B', LAMP_WARM], [0, .4, .75, 1])
        r.glow(1500, 650, 420, OBJ_AMBER_FFB347, 160, 1.5, .7); c.drawCircle(1500, 650, 90, P('#FFF0C0'))
        for (x, y, sc) in ((420, 260, 1.1), (1100, 200, .9)): cloud(r, x, y, sc, '#F7A06A', '#7A3E78')
    for i in range(0 if MODE.calm else 7): bird(c, 700 + i * 34, 330 + abs(i - 3) * 14, .9, .6 + (i % 3) * .2, '#3A1E3A')
    grad(c, skia.Rect(0, 700, W, H), ['#5A4E6E', '#2A2440']);
    for x in range(0, W, 200): c.drawRect(skia.Rect(x, 760, x + 100, 768), P(BULB, a=160))
    jet(r, 760, 700, .95)
    for k in range(8): c.drawCircle(80 + k * 240, 720, 5, P('#FF6B5A')); r.glow(80 + k * 240, 720, 16, '#FF6B5A', 140)
    # podium + flag + Trump, reporters with mics
    us_flag(c, 1210, 960, 560, 190); act(CAST['trump'], 1400, 960, .78, ('present', 'down'), face=-.25, rim=OBJ_AMBER_FFB86A, mouth='mid').draw(c, 1.0); (podium(c, r, 1400, 965) if not MODE.on else None)
    for k, (who, x) in enumerate([('reporter2', 980), ('grad', 860), ('analyst', 1760), ('investor', 1640)]):
        sp_ = dict(CAST[who]); sp_['lanyard'] = '#C0392B'
        shadow(c, x, 1040, 70, 80); act(sp_, x, 1040, .66, ('down', 'point') if x < 1400 else ('point', 'down'), face=.5 if x < 1400 else -.5, rim=OBJ_AMBER_FFB86A, mouth='o').draw(c, 1.0)
    vignette(c, 110); label(c, '6  AIRPORT TARMAC  -  GOLDEN SUNSET (Aug 2026)  +  PRESIDENT WITH FLAG'); save(s, 6)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 7): globals()[f'b{n}']()
