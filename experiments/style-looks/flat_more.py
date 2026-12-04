"""More flat-vector test scenes (owner, 1 Dec 2026): busy day street, sunset sky with birds, busy office floor,
cozy living room, airport terminal, interior-elements sheet. Our LOCKED cast unchanged.
Run: D:\\pyenv\\Scripts\\python.exe experiments\\style-looks\\flat_more.py [n ...] -> flat_<n>.png (n = 5..10)"""
import sys, os, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
import detailed
detailed.FONTS = str(REPO / 'fonts')
from detailed import W, H, R, P, hx, poly, rr, rect, text, font, label, MODE
from engine.actor import Actor
from engine.core import BRASS, BRASS_OLD, GOLD, LAMP_WARM, OBJ_AMBER_B8892E, OBJ_AMBER_C97A10, OBJ_AMBER_C99A10, OBJ_AMBER_D9A810, OBJ_AMBER_FFB347, OBJ_AMBER_FFB86A, WARM_YELLOW, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)

def save(s, n):
    if MODE.on: MODE.surf = s; return
    s.makeImageSnapshot().save(str(HERE / f'flat_{n}.png'), skia.kPNG); print('saved flat', n)
def grad(c, r_, cols, pos=None, vertical=True):
    pts = [(r_.left(), r_.top()), (r_.left(), r_.bottom())] if vertical else [(r_.left(), r_.top()), (r_.right(), r_.top())]
    c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(pts, [hx(x) for x in cols], pos)))
def vignette(c, a=150, col='#050818'): c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 520), 1150, [hx('#000000', 0), hx('#000000', 0), hx(col, a)], [0, .55, 1])))
class _Nob:
    def draw(self, *a, **k): pass
def actor(who, x, y, s, arms=('down', 'down'), face=.3, rim='#9FB8F0', **e):
    if MODE.on: return _Nob()
    a = Actor(who, x, y, s, face=face, rim=rim); a.pose(0, arms); a.expression(0, **e); return a
def shadow(c, x, y, w, a=110): c.drawOval(skia.Rect(x - w, y - w * .12, x + w, y + w * .12), P('#000000', blur=w * .12 + 4, a=a))
def cloud(r, x, y, s, top='#FFFFFF', bot='#C9CFE8'):
    p = skia.Path()
    for dx, dy, rad in ((-90, 10, 50), (-40, -20, 66), (30, -34, 74), (95, -6, 56), (140, 16, 40), (-130, 26, 34)): p.addCircle(x + dx * s, y + dy * s, rad * s)
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 160 * s, y + 4 * s, x + 175 * s, y + 56 * s), 26 * s, 26 * s))
    r.fill(p, top, bot, 0)
def bird(c, x, y, s, flap=1.0, col='#1A1C30'):
    p = skia.Path(); p.moveTo(x - 16 * s, y - 6 * s * flap); p.quadTo(x - 7 * s, y - 9 * s * flap, x, y)
    p.quadTo(x + 7 * s, y - 9 * s * flap, x + 16 * s, y - 6 * s * flap); c.drawPath(p, P(col, stroke=max(2, 3.2 * s)))
def tree(r, x, y, s, a='#4E9A5E', b='#2E6B40'):
    r.fill(rr(x - 9 * s, y - 120 * s, x + 9 * s, y, 4), '#6E4A2E', '#4A3020', .5)
    p = skia.Path()
    for dx, dy, rad in ((0, -190, 70), (-50, -150, 52), (52, -148, 54), (-20, -230, 46), (30, -220, 44)): p.addCircle(x + dx * s, y + dy * s, rad * s)
    r.fill(p, a, b, .8)
def car(r, x, y, s, col=WARM_YELLOW, col2=OBJ_AMBER_C99A10, taxi=False, face=1):
    c = r.c; X = lambda v: x + v * s * face; Y = lambda v: y + v * s
    shadow(c, x, y + 4 * s, 170 * s, 120)
    b = poly([(X(-170), Y(-20)), (X(-165), Y(-62)), (X(-90), Y(-74)), (X(-50), Y(-122)), (X(70), Y(-122)), (X(115), Y(-74)), (X(168), Y(-62)), (X(172), Y(-20))])
    r.fill(b, col, col2, .6)
    for a0, a1 in ((-42, 8), (18, 64)):
        r.fill(poly([(X(a0), Y(-112)), (X(a1), Y(-112)), (X(a1 + (32 if a1 > 40 else 0)), Y(-76)), (X(a0 - (30 if a0 < 0 else 0)), Y(-76))]), '#BFE0F5', '#6E9CC4', 0)
    c.drawLine(X(-150), Y(-46), X(150), Y(-46), P(col2, stroke=3 * s))
    if taxi:
        r.fill(rr(min(X(-24), X(24)), Y(-140), max(X(-24), X(24)), Y(-122), 4), '#FFFFFF', '#DDDDDD', 0)
        text(c, 'TAXI', x, Y(-125), font('BarlowCondensed-Bold.ttf', 16 * s), '#1A1A22', 'center')
        for k in range(8): c.drawRect(skia.Rect(min(X(-120 + k * 30), X(-105 + k * 30)), Y(-40), max(X(-120 + k * 30), X(-105 + k * 30)), Y(-30)), P('#1A1A22'))
    c.drawCircle(X(158), Y(-52), 8 * s, P('#FFF4C8')); c.drawRect(skia.Rect(min(X(-170), X(-160)), Y(-58), max(X(-170), X(-160)), Y(-44)), P('#E0392B'))
    for wx in (-105, 105): c.drawCircle(X(wx), Y(-16), 30 * s, P('#1A1A22')); c.drawCircle(X(wx), Y(-16), 13 * s, P('#B8BDCC'))

# ---------------------------------------------------------------------------------------------------- 5 busy day street
def flat5():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(5)
    grad(c, skia.Rect(0, 0, W, 760), ['#5FA8E8', '#9CCBF2', '#FFE2B8'], [0, .65, 1])
    r.glow(1700, 120, 220, '#FFE08A', 150); c.drawCircle(1700, 120, 54, P('#FFE9A8'))
    for (x, y, sc) in ((300, 120, .9), (900, 70, .7), (1350, 180, .6)): cloud(r, x, y, sc)
    for i in range(7): bird(c, 1050 + i * 34 + (i % 2) * 10, 150 + abs(i - 3) * 16, .9, 1 - (i % 3) * .3)
    # far towers (glass) + near buildings
    x = -30
    while x < W:
        bw = rnd.uniform(110, 190); bh = rnd.uniform(300, 520); col = rnd.choice([('#8FB4D8', '#5E86B0'), ('#A9C2DC', '#7896B8'), ('#C9B8A8', '#9C8878')])
        r.fill(rect(x, 700 - bh, x + bw, 700), col[0], col[1], 0)
        for wy in range(int(700 - bh + 18), 690, 26):
            c.drawRect(skia.Rect(x + 8, wy, x + bw - 8, wy + 12), P('#FFFFFF', a=50))
        c.drawPath(poly([(x + bw * .2, 700 - bh), (x + bw * .45, 700 - bh), (x + bw * .1, 700), (x - bw * .15, 700)]), P('#FFFFFF', a=30))
        x += bw + rnd.uniform(6, 24)
    shops = [(0, 420, '#E9D3B0', '#C8AE88', 'CORNER CAFE', '#2E6B40'), (430, 830, '#7A8BB0', '#566690', 'BOOKS', '#C0392B'),
             (850, 1300, '#B85C3A', '#8C4028', 'CITY BANK', '#14213D'), (1320, 1920, '#D9CFC0', '#B4A894', 'MARKET  &  DELI', GOLD)]
    for (x0, x1, a, b, name, accent) in shops:
        r.fill(rect(x0, 330, x1, 830), a, b, 0)
        for wy in (370, 450):
            for wx in range(int(x0 + 30), int(x1 - 60), 95):
                r.fill(rect(wx, wy, wx + 60, wy + 56), '#CFE6F6', '#8DB2D2', 0); c.drawLine(wx + 30, wy, wx + 30, wy + 56, P(b, stroke=4))
        r.fill(rect(x0 + 10, 540, x1 - 10, 590), '#1E2236', depth=0); text(c, name, (x0 + x1) / 2, 578, font('AlfaSlabOne-Regular.ttf', 34), '#F6E7C0', 'center')
        aw = poly([(x0 + 10, 595), (x1 - 10, 595), (x1 + 10, 640), (x0 - 10, 640)]); r.fill(aw, accent, accent, .4)
        for k in range(int((x1 - x0) / 60)):
            if k % 2: c.drawPath(poly([(x0 + 10 + k * 60, 595), (x0 + 70 + k * 60, 595), (x0 + 72 + k * 60, 640), (x0 + 12 + k * 60, 640)]), P('#FFFFFF', a=170))
        r.fill(rect(x0 + 30, 650, x1 - 150, 820), '#BFE0F5', '#7FA8CC', 0); r.fill(rect(x1 - 130, 650, x1 - 40, 830), '#3A2A22', depth=0)
        c.drawPath(poly([(x0 + 60, 650), (x0 + 120, 650), (x0 + 60, 820), (x0, 820)]), P('#FFFFFF', a=45))
    # shop window contents
    for k in range(5): r.fill(rect(470 + k * 50, 700 - (k % 3) * 12, 505 + k * 50, 815), rnd.choice(['#8C2F39', '#2F5D8C', BRASS_OLD, '#3E6B4F']), depth=0)
    r.fill(rr(1160, 690, 1250, 800, 6), '#2B2E3A', '#16181F', .4); c.drawRect(skia.Rect(1172, 702, 1238, 740), P('#4FA3FF')); text(c, 'ATM', 1205, 728, font('BarlowCondensed-Bold.ttf', 22), '#FFFFFF', 'center')
    for k in range(4): r.fill(skia.Path().addCircle(1380 + k * 80, 760, 26), ['#E0392B', WARM_YELLOW, '#4E9A5E', '#F37A2B'][k], depth=0)
    # sidewalk, road, crosswalk
    grad(c, skia.Rect(0, 830, W, 905), ['#C9C4BC', '#A8A39A']); c.drawRect(skia.Rect(0, 828, W, 836), P('#E6E1D8'))
    for x in range(0, W, 150): c.drawLine(x, 836, x - 30, 905, P('#8E8980', stroke=2))
    grad(c, skia.Rect(0, 905, W, H), ['#5A5E6E', '#3E4250']); c.drawRect(skia.Rect(0, 905, W, 914), P('#D9D4CA'))
    for k in range(9): r.fill(poly([(820 + k * 60, 925), (860 + k * 60, 925), (880 + k * 70, H), (830 + k * 70, H)]), '#F3EEE2', depth=0)
    for x in range(0, 760, 220): c.drawRect(skia.Rect(x + 30, 1030, x + 150, 1040), P(WARM_YELLOW))
    # street furniture
    for tx in (380, 1330): tree(r, tx, 850, 1.0)
    c.drawLine(800, 900, 800, 560, P('#2B2E44', stroke=10)); r.fill(rr(778, 560, 822, 680, 8), '#1E2236', depth=.6)
    for k, col in enumerate(('#5A2020', '#5A4A10', '#3EE07A')): c.drawCircle(800, 582 + k * 38, 13, P(col))
    r.glow(800, 658, 30, '#3EE07A', 160)
    r.fill(rr(1840, 830, 1880, 900, 6), '#2F5D8C', depth=.5); r.fill(rr(30, 840, 70, 900, 8), '#C0392B', depth=.5)
    # cars
    car(r, 1500, 1010, 1.0, taxi=True); car(r, 300, 1060, .95, '#2F5D8C', '#1E3E66', face=-1)
    # crowd (our cast, small)
    crowd = [('banker', 330, 862, .27, .5), ('reporter', 520, 858, .26, -.6), ('worker', 900, 864, .27, .6), ('saver', 1040, 860, .26, -.5),
             ('analyst', 1420, 862, .27, .6), ('retiree', 1600, 858, .26, -.5), ('ceo', 1760, 864, .27, .4),
             ('saver', 110, 902, .32, .6), ('grad', 230, 905, .33, -.6), ('investor', 640, 900, .32, .6), ('agent', 1150, 906, .33, -.6),
             ('reporter', 1280, 900, .32, .6), ('scammer', 1880, 904, .33, -.5)]
    for k, (who, x, y, sc, f) in enumerate(crowd):
        shadow(c, x, y, 50 * sc / .3, 70)
        arms = ('phone', 'down') if who == 'grad' else ('down', 'hold') if k == 1 else ('wave', 'down') if k == 9 else ('down', 'down')
        actor(who, x, y, sc, arms, face=f, rim='#FFFFFF', mouth='smile' if k % 3 == 0 else 'flat').draw(c, 1.0)
        if k in (3, 10):   # shopping bag / briefcase
            bx = x + (40 if f > 0 else -40) * sc / .3; r.fill(rr(bx - 14 * sc / .3, y - 70 * sc / .3, bx + 14 * sc / .3, y - 36 * sc / .3, 4), BRASS if k == 3 else '#3A2A22', depth=.3)
    vignette(c, 110, '#1A2040'); label(c, 'BUSY DOWNTOWN STREET (day)  +  crowd from our cast'); save(s, 5)

# ---------------------------------------------------------------------------------------------------- 6 sunset sky + birds
def flat6():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(6)
    grad(c, skia.Rect(0, 0, W, H), ['#141C4A', '#3A3478', '#B8507A', '#F37A2B', LAMP_WARM], [0, .3, .55, .75, .9])
    for _ in range(40): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 220), rnd.uniform(.8, 2), P('#FFFFFF', a=rnd.randint(60, 200)))
    r.glow(1180, 700, 520, OBJ_AMBER_FFB347, 140, 1.4, .8); r.glow(1180, 700, 200, '#FFE08A', 220); c.drawCircle(1180, 700, 110, P('#FFF0C0'))
    for (x, y, sc) in ((300, 300, 1.3), (900, 220, 1.0), (1600, 330, 1.2), (620, 480, .9), (1500, 520, .8)):
        cloud(r, x, y, sc, '#F7A06A', '#7A3E78')
    # plane + contrail
    c.drawLine(200, 140, 1300, 70, P('#FFFFFF', stroke=5, blur=3, a=120)); pl = poly([(1300, 70), (1340, 66), (1352, 70), (1340, 74)]); r.fill(pl, '#F3EEE2', depth=0)
    c.drawPath(poly([(1318, 69), (1308, 56), (1314, 56), (1330, 69)]), P('#E6E1D8'))
    # flocks
    for i in range(11):
        row = abs(i - 5); bird(c, 520 + (i - 5) * 46, 380 + row * 22, 1.3, .6 + (i % 3) * .25)
    for _ in range(14): bird(c, rnd.uniform(1300, 1850), rnd.uniform(380, 600), rnd.uniform(.6, 1.0), rnd.uniform(.3, 1.1), '#2A1E3A')
    # skyline silhouettes (2 layers) with a few lit windows
    for layer, (col, base, hmin, hmax) in enumerate([('#6A3A6E', 900, 120, 300), ('#2A1E44', 940, 80, 260)]):
        x = -20
        while x < W:
            bw = rnd.uniform(70, 150); bh = rnd.uniform(hmin, hmax); r.fill(rect(x, base - bh, x + bw, H), col, depth=0)
            if layer and rnd.random() < .3: c.drawLine(x + bw / 2, base - bh, x + bw / 2, base - bh - 50, P(col, stroke=4)); c.drawCircle(x + bw / 2, base - bh - 52, 4, P('#FF6B5A'))
            for wy in range(int(base - bh + 14), H, 22):
                for wx in range(int(x + 8), int(x + bw - 8), 16):
                    if rnd.random() < (.12 if layer == 0 else .25): c.drawRect(skia.Rect(wx, wy, wx + 7, wy + 10), P(WINDOW_LIT, a=150 + layer * 60))
            x += bw + rnd.uniform(0, 10)
    # rooftop foreground: parapet, water tank, AC unit, string lights
    r.fill(rect(0, 930, W, H), '#3A2E48', '#1E1828', 0); r.fill(rect(0, 915, W, 935), '#4E405E', depth=0)
    r.fill(rect(120, 760, 330, 900), '#6E4A3A', '#3E2A22', 1); r.fill(poly([(100, 760), (225, 700), (350, 760)]), '#5A3A2E', depth=0)
    for k in range(4): c.drawLine(120, 790 + k * 28, 330, 790 + k * 28, P('#3A2418', stroke=3))
    for lx in (150, 300): c.drawLine(lx, 900, lx, 935, P('#2A1E2E', stroke=10))
    r.fill(rr(1600, 830, 1820, 925, 8), '#7A7E90', '#4A4E60', 1); c.drawCircle(1670, 878, 34, P('#3A3E50')); c.drawCircle(1670, 878, 30, P('#5A5E70', stroke=4))
    for k in range(6): c.drawLine(1730, 846 + k * 12, 1800, 846 + k * 12, P('#3A3E50', stroke=3))
    lights = skia.Path(); lights.moveTo(380, 760); lights.quadTo(900, 860, 1560, 770); c.drawPath(lights, P('#1A1422', stroke=3))
    m = skia.PathMeasure(lights, False)
    for k in range(24):
        pos, _ = m.getPosTan(m.getLength() * k / 23); r.glow(pos.x(), pos.y() + 8, 18, '#FFD27A', 140); c.drawCircle(pos.x(), pos.y() + 8, 6, P('#FFF0C0'))
    # the grad on the roof, looking at the sunset
    shadow(c, 960, 935, 80, 90); actor('grad', 960, 935, .58, ('down', 'phone'), face=.6, rim=OBJ_AMBER_FFB86A, mouth='smile').draw(c, 1.0)
    vignette(c, 120, '#10081E'); label(c, 'SUNSET SKY + BIRDS + ROOFTOP  +  THE GRAD'); save(s, 6)

# ---------------------------------------------------------------------------------------------------- 7 busy office floor
def monitor(r, x, y, w, h, kind, rnd):
    c = r.c; r.fill(rr(x - w / 2, y - h, x + w / 2, y, 6), '#1A1A22', depth=.5); scr = skia.Rect(x - w / 2 + 5, y - h + 5, x + w / 2 - 5, y - 5)
    c.drawRect(scr, P('#0E1A2E')); c.save(); c.clipRect(scr)
    if kind == 0:
        pts = [(scr.left() + i * scr.width() / 12, scr.bottom() - 6 - rnd.uniform(.1, .9) * scr.height() * .8) for i in range(13)]
        p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(rnd.choice(['#3EE07A', GOLD, '#FF5A5A']), stroke=2.5))
    elif kind == 1:
        for k in range(6): c.drawRect(skia.Rect(scr.left() + 6 + k * scr.width() / 6.5, scr.bottom() - rnd.uniform(.2, .9) * scr.height(), scr.left() + 4 + (k + .7) * scr.width() / 6.5, scr.bottom()), P('#4FA3FF'))
    else:
        for k in range(5): c.drawRect(skia.Rect(scr.left() + 6, scr.top() + 6 + k * 9, scr.right() - rnd.uniform(8, 30), scr.top() + 10 + k * 9), P('#BFD7FF', a=150))
    c.restore(); r.glow(x, y - h / 2, w * .6, '#4FA3FF', 40); r.fill(rect(x - 4, y, x + 4, y + 14), '#2A2A33', depth=0)

def flat7():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(7)
    grad(c, skia.Rect(0, 0, W, 620), ['#2A3166', '#1E2452'])
    # glass wall with the city
    c.save(); c.clipRect(skia.Rect(0, 90, W, 520)); grad(c, skia.Rect(0, 90, W, 520), ['#0C1430', '#3A2E6E'])
    x = 0
    while x < W:
        bw = rnd.uniform(60, 120); bh = rnd.uniform(120, 360); r.fill(rect(x, 520 - bh, x + bw, 520), '#20245A', depth=0)
        for wy in range(int(520 - bh + 12), 515, 18):
            for wx in range(int(x + 8), int(x + bw - 8), 14):
                if rnd.random() < .35: c.drawRect(skia.Rect(wx, wy, wx + 7, wy + 9), P(WINDOW_LIT, a=160))
        x += bw + 6
    c.restore()
    for x in range(0, W + 1, 240): r.fill(rect(x - 6, 90, x + 6, 520), '#3D3A55', depth=0)
    r.fill(rect(0, 80, W, 96), '#3D3A55', depth=0); r.fill(rect(0, 515, W, 530), '#3D3A55', depth=0)
    # big ticker screen
    r.fill(rr(640, 130, 1280, 380, 12), '#121420', depth=1.2); c.drawRect(skia.Rect(656, 146, 1264, 364), P('#0E1A2E'))
    pts = [(670 + i * 30, 340 - (i ** 1.2) * 6 + rnd.uniform(-12, 12)) for i in range(20)]
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; area = skia.Path(p); area.lineTo(pts[-1][0], 360); area.lineTo(670, 360); area.close()
    c.drawPath(area, P('#3EE07A', a=50)); c.drawPath(p, P('#3EE07A', stroke=4)); r.glow(960, 255, 360, '#4FA3FF', 50)
    text(c, 'MARKET  +2.4%', 676, 182, font('BarlowCondensed-Bold.ttf', 34), '#BFD7FF')
    r.fill(rect(0, 384, W, 420), '#0E1020', depth=0)
    tick = '  NVDA +3.1   AAPL -0.4   TSLA +5.2   GOLD +0.8   BTC -2.3   OIL +1.1   EUR -0.2  '
    text(c, tick * 3, -40, 412, font('BarlowCondensed-Bold.ttf', 28), GOLD)
    # ceiling lights
    for x in range(120, W, 300): r.glow(x, 40, 120, '#FFF0C0', 90, 1.4, .4); r.fill(rr(x - 80, 30, x + 80, 46, 6), '#F3EEE2', depth=0)
    grad(c, skia.Rect(0, 600, W, H), ['#3E4470', '#24284A'])
    for k in range(-10, 20): c.drawLine(960 + k * 160, H, 960 + k * 40, 600, P('#2E335A', stroke=2))
    # rows of desks with people (back row smaller)
    people = ['analyst', 'reporter', 'grad', 'investor', 'agent', 'saver', 'worker', 'banker', 'ceo', 'scammer']
    for row, (y, sc, n) in enumerate([(660, .34, 7), (800, .46, 5), (1010, .64, 3)]):
        span = W + 200; step = span / n
        for i in range(n):
            x = -100 + step * (i + .5) + (row % 2) * step * .25
            who = people[(i * 3 + row * 2) % len(people)]
            f = .35 if x < 960 else -.35
            arms = rnd.choice([('down', 'down'), ('chin', 'down'), ('phone', 'down'), ('down', 'point'), ('hip', 'down')])
            if who != 'ceo': actor(who, x, y - 30 * sc, sc, arms, face=f, rim='#9FB8F0', mouth=rnd.choice(['flat', 'smile', 'o'])).draw(c, 1.0)
            dw = 300 * sc / .46; top = y - 60 * sc / .46
            r.fill(poly([(x - dw / 2, top), (x + dw / 2, top), (x + dw / 2 + 30 * sc, top + 30 * sc), (x - dw / 2 - 30 * sc, top + 30 * sc)]), '#E2DCCB', '#BDB6A4', .6)
            r.fill(rect(x - dw / 2 - 30 * sc, top + 30 * sc, x + dw / 2 + 30 * sc, top + 120 * sc), '#4A4E66', '#33374E', 0)
            for k in (-1, 1): monitor(r, x + k * dw * .22, top - 6 * sc, 120 * sc / .46, 80 * sc / .46, rnd.randint(0, 2), rnd)
            r.fill(rr(x + dw * .38, top + 4, x + dw * .38 + 16 * sc / .46, top + 24 * sc / .46, 4), '#F3EEE2', depth=0)
    # water cooler + plant
    for k in range(9):
        a = -2.6 + k * .45; lf = skia.Path(); bx, by = 1860, 700; lf.moveTo(bx, by)
        lf.quadTo(bx + 70 * math.cos(a), by - 120 + 40 * math.sin(a), bx + 110 * math.cos(a), by - 90 + 60 * math.sin(a)); lf.quadTo(bx + 30 * math.cos(a), by - 30, bx, by); r.fill(lf, '#3E7D55', '#25543A', .5)
    r.fill(rr(1820, 690, 1900, 760, 8), '#B85C3A', depth=.6)
    vignette(c); label(c, 'BUSY OFFICE / TRADING FLOOR (night)  +  our cast at desks'); save(s, 7)

# ---------------------------------------------------------------------------------------------------- 8 cozy living room
def flat8():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(8)
    grad(c, skia.Rect(0, 0, W, 780), ['#4A3E6E', '#2E2A52'])
    for x in range(0, W, 60): c.drawLine(x, 0, x, 780, P('#3E3462', stroke=2, a=120))   # wallpaper stripes
    r.fill(rect(0, 700, W, 790), '#E9E1D0', '#C9BFA8', 0)   # skirting
    # rainy window with curtains
    wx0, wy0, wx1, wy1 = 120, 120, 640, 600; r.fill(rect(wx0 - 20, wy0 - 20, wx1 + 20, wy1 + 30), '#E9E4D6', '#BDB6A4', 1.2)
    c.save(); c.clipRect(skia.Rect(wx0, wy0, wx1, wy1)); grad(c, skia.Rect(wx0, wy0, wx1, wy1), ['#1A2448', '#3A4878'])
    for (x, h) in [(120, 180), (220, 260), (330, 150), (420, 300), (540, 200)]:
        r.fill(rect(x, wy1 - h, x + 90, wy1), '#2A3462', depth=0)
        for wy in range(int(wy1 - h + 12), wy1 - 6, 20):
            for xx in range(x + 10, x + 80, 16):
                if rnd.random() < .35: c.drawRect(skia.Rect(xx, wy, xx + 7, wy + 10), P(WINDOW_LIT, a=130))
    for _ in range(0 if MODE.calm else 120): x, y = rnd.uniform(wx0, wx1), rnd.uniform(wy0, wy1); c.drawLine(x, y, x - 6, y + 26, P('#BFD7FF', stroke=1.5, a=110))
    for _ in range(0 if MODE.calm else 30): x, y = rnd.uniform(wx0, wx1), rnd.uniform(wy0, wy1); c.drawCircle(x, y, rnd.uniform(2, 5), P('#DCEBFF', a=120))
    c.restore(); c.drawRect(skia.Rect(374, wy0, 386, wy1), P('#E9E4D6')); c.drawRect(skia.Rect(wx0, 355, wx1, 365), P('#E9E4D6'))
    for side in (-1, 1):
        x0 = wx0 - 60 if side < 0 else wx1 - 20; cur = skia.Path(); cur.moveTo(x0, 90); cur.lineTo(x0 + 80, 90)
        cur.cubicTo(x0 + 60 + side * 20, 300, x0 + 100, 500, x0 + 70, 690); cur.lineTo(x0, 690); cur.close(); r.fill(cur, '#C0392B', '#7A1F24', 1.2, vertical=False)
    r.fill(rect(wx0 - 90, 80, wx1 + 90, 94), OBJ_AMBER_B8892E, depth=.6)
    # framed photos + clock
    for (x, y, w, h, col) in ((760, 170, 150, 110, BRASS), (940, 140, 110, 150, '#8C6A3A'), (1080, 190, 140, 100, BRASS)):
        r.fill(rect(x, y, x + w, y + h), col, depth=1); grad(c, skia.Rect(x + 10, y + 10, x + w - 10, y + h - 10), ['#9CCBF2', '#4E9A5E'])
        c.drawCircle(x + w / 2, y + h * .45, h * .14, P('#F0C29C')); c.drawRect(skia.Rect(x + w / 2 - h * .16, y + h * .6, x + w / 2 + h * .16, y + h - 10), P('#2F5D8C'))
    r.fill(skia.Path().addCircle(1330, 220, 52), '#F3EEE2', depth=1); c.drawCircle(1330, 220, 52, P('#5A4A2A', stroke=6))
    c.drawLine(1330, 220, 1330, 186, P('#1A1A1A', stroke=5)); c.drawLine(1330, 220, 1350, 238, P('#1A1A1A', stroke=4))
    # bookshelf right
    r.fill(rect(1480, 120, 1880, 760), '#6E4A2E', '#4A3020', 1.6)
    for sy in (260, 400, 540, 690):
        r.fill(rect(1496, sy, 1864, sy + 14), '#8A5E3A', depth=.4); x = 1504
        while x < 1850:
            bw = rnd.uniform(16, 32); bh = rnd.uniform(80, 116); col = rnd.choice(['#8C2F39', '#2F5D8C', BRASS_OLD, '#3E6B4F', '#6B4E8C', '#D9CBB0'])
            if rnd.random() < .1: r.fill(skia.Path().addOval(skia.Rect(x, sy - 60, x + 56, sy)), '#3E7D55', '#25543A', .4); x += 64; continue
            r.fill(rect(x, sy - bh, x + bw, sy), col, depth=.3); x += bw + 2
    # floor + rug
    grad(c, skia.Rect(0, 790, W, H), ['#8A5E3A', '#5A3A24'])
    for x in range(-200, W + 200, 110): c.drawLine(x, H, x + 60, 790, P('#6E4A2E', stroke=2))
    r.fill(skia.Path().addOval(skia.Rect(380, 880, 1540, 1070)), '#2F5D8C', '#1E3E66', 0)
    c.drawOval(skia.Rect(430, 900, 1490, 1050), P(BRASS, stroke=6))
    # floor lamp (light source)
    c.drawLine(300, 1000, 300, 420, P('#2B2E44', stroke=8)); r.fill(rr(250, 990, 350, 1006, 6), '#2B2E44', depth=.6)
    r.glow(300, 520, 330, LAMP_WARM, 120, 1, 1.1); r.fill(poly([(240, 360), (360, 360), (390, 450), (210, 450)]), '#FFE2A0', GOLD, .4)
    c.drawPath(poly([(210, 450), (390, 450), (560, 1000), (40, 1000)]), P('#FFD58A', a=34))
    # TV on a stand (light source)
    r.fill(rect(780, 620, 1160, 720), '#3A2A22', '#24180F', 1); r.fill(rr(760, 340, 1180, 600, 10), '#121218', depth=1.2)
    scr = skia.Rect(776, 356, 1164, 584); grad(c, scr, ['#1E3A6E', '#0E1A36']); r.glow(970, 470, 260, '#4FA3FF', 60)
    c.drawRect(skia.Rect(776, 520, 1164, 584), P('#C0392B')); text(c, 'BREAKING: RATES CUT', 970, 562, font('BarlowCondensed-Bold.ttf', 34), '#FFFFFF', 'center')
    r.fill(rr(1060, 380, 1150, 440, 6), GOLD, depth=0); text(c, 'LIVE', 1105, 422, font('BarlowCondensed-Bold.ttf', 30), '#14213D', 'center')
    r.fill(rect(950, 600, 990, 622), '#2A2A33', depth=0)
    # sofa (in front) with cushions + cat
    sofa = rr(560, 760, 1420, 900, 30); r.fill(sofa, '#7A4A8C', '#4E2E5E', 1.4)
    r.fill(rr(520, 800, 640, 960, 26), '#6A3E7A', '#3E2450', 1.2); r.fill(rr(1340, 800, 1460, 960, 26), '#6A3E7A', '#3E2450', 1.2)
    r.fill(rr(600, 860, 1380, 960, 20), '#8A5A9C', '#5E3A6E', 1); c.drawLine(990, 865, 990, 955, P('#4E2E5E', stroke=4))
    for (x, col) in ((680, GOLD), (1260, BRASS)): c.save(); c.rotate(-8 if x < 900 else 8, x, 820); r.fill(rr(x - 60, 770, x + 60, 870, 18), col, OBJ_AMBER_C97A10, .8); c.restore()
    cat = skia.Path(); cat.addOval(skia.Rect(1120, 815, 1250, 870)); cat.addCircle(1240, 820, 28); r.fill(cat, '#E9A060', '#B86E30', .6)
    for ex in (1226, 1254): c.drawPath(poly([(ex - 10, 800), (ex, 780), (ex + 10, 800)]), P('#E9A060'))
    c.drawLine(1230, 822, 1238, 822, P('#3A2416', stroke=3)); c.drawLine(1246, 822, 1254, 822, P('#3A2416', stroke=3))
    tail = skia.Path(); tail.moveTo(1122, 850); tail.cubicTo(1080, 860, 1080, 820, 1100, 810); c.drawPath(tail, P('#E9A060', stroke=12))
    # coffee table with laptop, mug, remote
    r.fill(poly([(700, 990), (1240, 990), (1290, 1040), (650, 1040)]), '#B8895A', '#8C6038', 1.2); r.fill(rect(650, 1040, 1290, 1062), '#6E4A2E', depth=0)
    r.fill(poly([(760, 930), (900, 930), (910, 995), (750, 995)]), '#2B2E3A', depth=.4); c.drawRect(skia.Rect(768, 936, 892, 982), P('#4FA3FF', a=200)); r.glow(830, 960, 80, '#4FA3FF', 60); r.fill(poly([(740, 995), (920, 995), (930, 1008), (730, 1008)]), '#3A3E50', depth=0)
    r.fill(rr(1080, 960, 1120, 1010, 6), '#F3EEE2', depth=.4)
    for k in range(3): r.stroke(skia.Path().moveTo(1090 + k * 10, 950).cubicTo(1084 + k * 10, 935, 1098 + k * 10, 925, 1092 + k * 10, 910), '#FFFFFF', 3, 60)
    # the retiree, standing by the sofa on the phone
    shadow(c, 1560, 1040, 90); actor('retiree', 1560, 1040, .66, ('down', 'phone'), face=-.4, mouth='o', brow=.4).draw(c, 1.0)
    vignette(c); label(c, 'COZY LIVING ROOM (rainy night)  +  THE RETIREE'); save(s, 8)

# ---------------------------------------------------------------------------------------------------- 9 airport terminal
def flat9():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(9)
    grad(c, skia.Rect(0, 0, W, H), ['#2A3166', '#1A1F48'])
    # huge window wall at dusk with a plane on the apron
    c.save(); c.clipRect(skia.Rect(0, 120, W, 640)); grad(c, skia.Rect(0, 120, W, 640), ['#1E2A6E', '#7A4A7C', '#F3934A'], [0, .7, 1])
    for _ in range(40): c.drawCircle(rnd.uniform(0, W), rnd.uniform(120, 300), rnd.uniform(.8, 2), P('#FFFFFF', a=170))
    r.fill(rect(0, 560, W, 640), '#3A3550', depth=0)
    for x in range(0, W, 140): c.drawRect(skia.Rect(x, 596, x + 70, 602), P(WARM_YELLOW, a=160))
    # plane
    px, py = 1150, 520
    r.fill(rr(px - 420, py - 60, px + 360, py + 30, 45), '#F3F3F6', '#B8BDCC', 0)
    r.fill(poly([(px + 300, py - 50), (px + 420, py - 200), (px + 470, py - 200), (px + 400, py - 40)]), '#2F5D8C', depth=0)
    r.fill(poly([(px - 60, py), (px + 140, py), (px - 100, py + 110), (px - 200, py + 110)]), '#D9DCE6', '#A8ACBC', 0)
    for k in range(18): c.drawCircle(px - 330 + k * 34, py - 26, 7, P('#2A3462'))
    r.fill(rr(px - 160, py + 50, px - 60, py + 90, 16), '#B8BDCC', depth=0); c.drawCircle(px - 470 + 60, py - 20, 4, P('#FF6B5A'))
    for wx in (-300, 200): c.drawLine(px + wx, py + 30, px + wx, py + 70, P('#2A2A33', stroke=8)); c.drawCircle(px + wx, py + 78, 14, P('#1A1A22'))
    r.glow(px + 470, py - 200, 30, '#FF6B5A', 180)
    c.restore()
    for x in range(0, W + 1, 192): r.fill(rect(x - 8, 120, x + 8, 640), '#4A4E66', depth=0)
    r.fill(rect(0, 110, W, 130), '#4A4E66', depth=0); r.fill(rect(0, 630, W, 650), '#4A4E66', depth=0)
    # roof trusses + hanging lights
    for x in range(0, W, 240): c.drawLine(x, 0, x + 120, 110, P('#3A3F70', stroke=6)); c.drawLine(x + 240, 0, x + 120, 110, P('#3A3F70', stroke=6))
    for x in range(120, W, 240): c.drawLine(x, 0, x, 50, P('#1A1A22', stroke=3)); r.glow(x, 62, 70, '#FFF0C0', 120); r.fill(rr(x - 26, 50, x + 26, 66, 6), '#F3EEE2', depth=0)
    # departures board
    r.fill(rr(140, 160, 820, 540, 12), '#121420', depth=1.4); text(c, 'DEPARTURES', 170, 212, font('BarlowCondensed-Bold.ttf', 40), GOLD)
    rows = [('08:15', 'NEW YORK', 'BOARDING', '#3EE07A'), ('08:40', 'LONDON', 'ON TIME', '#BFD7FF'), ('09:05', 'SINGAPORE', 'DELAYED', '#FF5A5A'),
            ('09:30', 'DUBAI', 'ON TIME', '#BFD7FF'), ('10:10', 'TOKYO', 'GATE 12', GOLD), ('10:45', 'MIAMI', 'CANCELLED', '#FF5A5A')]
    for k, (t, city, st, col) in enumerate(rows):
        y = 262 + k * 46; c.drawRect(skia.Rect(160, y - 32, 800, y + 8), P('#1C2030'))
        text(c, t, 175, y, font('BarlowCondensed-Bold.ttf', 32), '#F3EEE2'); text(c, city, 300, y, font('BarlowCondensed-Bold.ttf', 32), '#F3EEE2'); text(c, st, 785, y, font('BarlowCondensed-Bold.ttf', 32), col, 'right')
    r.glow(480, 350, 340, '#4FA3FF', 40)
    # hanging gate sign
    c.drawLine(1500, 0, 1500, 150, P('#1A1A22', stroke=3)); c.drawLine(1700, 0, 1700, 150, P('#1A1A22', stroke=3))
    r.fill(rr(1440, 150, 1760, 220, 8), WARM_YELLOW, OBJ_AMBER_D9A810, 1); text(c, 'GATES 10-24  >', 1600, 200, font('BarlowCondensed-Bold.ttf', 40), '#14213D', 'center')
    # floor (shiny) + reflections
    grad(c, skia.Rect(0, 650, W, H), ['#5A6088', '#2E3358'])
    for x in range(-400, W + 400, 160): c.drawLine(960 + (x - 960) * 2.2, H, x, 650, P('#4A5078', stroke=2))
    c.drawRect(skia.Rect(0, 650, W, 760), P('#FFFFFF', a=12))
    # check-in counter (back right)
    r.fill(rect(1300, 640, 1900, 760), '#E9E4D6', '#BDB6A4', 1); r.fill(rect(1300, 640, 1900, 660), '#2F5D8C', depth=0)
    for k in range(3): r.fill(rr(1360 + k * 190, 600, 1460 + k * 190, 640, 4), '#1A1A22', depth=0); c.drawRect(skia.Rect(1366 + k * 190, 606, 1454 + k * 190, 634), P('#4FA3FF', a=180))
    text(c, 'CHECK-IN', 1375, 720, font('BarlowCondensed-Bold.ttf', 34), '#2F5D8C', 'center')
    # bench row
    for k in range(5): r.fill(rr(160 + k * 110, 820, 255 + k * 110, 860, 10), '#3A4485', '#24306A', .8)
    r.fill(rect(150, 860, 720, 874), '#9AA0B4', depth=.4)
    for lx in (190, 680): c.drawLine(lx, 874, lx, 920, P('#6A7090', stroke=8))
    # travelers with suitcases (our cast)
    trav = [('investor', 360, 820, .42, .5, '#C0392B'), ('banker', 980, 790, .38, -.4, '#2F5D8C'), ('reporter', 1180, 800, .40, .5, BRASS),
            ('agent', 1500, 860, .48, -.5, '#3A3A48'), ('saver', 760, 960, .56, .5, GOLD), ('grad', 1300, 1020, .62, -.5, '#3E6B4F'),
            ('worker', 1760, 1000, .58, -.5, '#8C2F39')]
    for (who, x, y, sc, f, bag) in trav:
        shadow(c, x, y, 70 * sc / .4, 90)
        bx = x + (95 if f > 0 else -95) * sc / .5
        actor(who, x, y, sc, ('down', 'down'), face=f, mouth=rnd.choice(['flat', 'smile'])).draw(c, 1.0)
        bw, bh = 70 * sc / .5, 100 * sc / .5
        c.drawLine(bx, y - bh, bx, y - bh - 60 * sc / .5, P('#2A2A33', stroke=5)); r.fill(rr(bx - bw / 2, y - bh, bx + bw / 2, y - 6, 10), bag, '#1A1A22', .6)
        c.drawCircle(bx - bw / 3, y - 2, 6 * sc / .5, P('#1A1A22')); c.drawCircle(bx + bw / 3, y - 2, 6 * sc / .5, P('#1A1A22'))
    vignette(c); label(c, 'BUSY AIRPORT TERMINAL (dusk)  +  travelers from our cast'); save(s, 9)

# ---------------------------------------------------------------------------------------------------- 10 interior elements
def flat10():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, H), ['#2A3166', '#1A1F48']); c.drawOval(skia.Rect(200, 200, 1720, 1000), P('#4A55A0', blur=200, a=90))
    lab = font('BarlowCondensed-Bold.ttf', 26)
    def tag(x, y, t): text(c, t, x, y, lab, '#C9D2F0', 'center')
    # row 1 (base y = 420)
    b = 420
    x = 200; shadow(c, x, b, 150)   # office chair + desk
    r.fill(poly([(x - 170, b - 170), (x + 170, b - 170), (x + 190, b - 150), (x - 190, b - 150)]), '#9A6A44', '#7A4E30', .8)
    for lx in (-170, 170): r.fill(rect(x + lx - 8, b - 150, x + lx + 8, b), '#5A3A24', depth=0)
    r.fill(rr(x - 40, b - 300, x + 40, b - 175, 10), '#2B2E3A', depth=.4); c.drawRect(skia.Rect(x - 32, b - 292, x + 32, b - 190), P('#4FA3FF', a=200)); r.glow(x, b - 240, 70, '#4FA3FF', 60)
    r.fill(rr(x - 150, b - 230, x - 70, b - 172, 8), '#1F6B4F', '#14483A', .4)
    tag(x, b + 50, 'DESK + COMPUTER')
    x = 560; shadow(c, x, b, 160)   # sofa
    r.fill(rr(x - 170, b - 200, x + 170, b - 90, 30), '#7A4A8C', '#4E2E5E', 1); r.fill(rr(x - 190, b - 150, x - 120, b - 20, 24), '#6A3E7A', depth=.8)
    r.fill(rr(x + 120, b - 150, x + 190, b - 20, 24), '#6A3E7A', depth=.8); r.fill(rr(x - 140, b - 110, x + 140, b - 30, 18), '#8A5A9C', '#5E3A6E', .8)
    r.fill(rr(x - 110, b - 180, x - 30, b - 110, 14), GOLD, depth=.5); tag(x, b + 50, 'SOFA')
    x = 900; shadow(c, x, b, 90)   # floor lamp
    c.drawLine(x, b, x, b - 260, P('#2B2E44', stroke=8)); r.glow(x, b - 260, 130, LAMP_WARM, 110)
    r.fill(poly([(x - 60, b - 320), (x + 60, b - 320), (x + 85, b - 250), (x - 85, b - 250)]), '#FFE2A0', GOLD, .4); tag(x, b + 50, 'FLOOR LAMP')
    x = 1200; shadow(c, x, b, 110)   # fridge
    r.fill(rr(x - 90, b - 330, x + 90, b, 14), '#E3E6EE', '#B8BDCC', 1); c.drawLine(x - 90, b - 200, x + 90, b - 200, P('#9AA0B4', stroke=3))
    c.drawRect(skia.Rect(x - 74, b - 300, x - 64, b - 220), P('#7A8098')); c.drawRect(skia.Rect(x - 74, b - 180, x - 64, b - 100), P('#7A8098'))
    for (dx, dy, col) in ((10, -290, GOLD), (40, -250, '#C0392B')): r.fill(rr(x + dx, b + dy, x + dx + 36, b + dy + 44, 3), '#F3EEE2', depth=0); c.drawCircle(x + dx + 18, b + dy + 5, 5, P(col))
    tag(x, b + 50, 'FRIDGE')
    x = 1490; shadow(c, x, b, 100)   # coffee machine + mug
    r.fill(rr(x - 80, b - 200, x + 60, b, 12), '#2B2E3A', '#16181F', .8); r.fill(rr(x - 60, b - 180, x + 40, b - 120, 6), '#3A3E50', depth=0)
    c.drawCircle(x + 20, b - 150, 8, P('#3EE07A')); r.fill(rr(x - 30, b - 60, x + 10, b - 10, 6), '#F3EEE2', depth=.3)
    for k in range(2): r.stroke(skia.Path().moveTo(x - 18 + k * 14, b - 70).cubicTo(x - 24 + k * 14, b - 90, x - 10 + k * 14, b - 100, x - 16 + k * 14, b - 120), '#FFFFFF', 3, 70)
    tag(x, b + 50, 'COFFEE MACHINE')
    x = 1760; shadow(c, x, b, 80)   # plant
    r.fill(poly([(x - 50, b - 100), (x + 50, b - 100), (x + 38, b), (x - 38, b)]), '#B85C3A', '#8C4028', .6)
    for k in range(10):
        a = -2.8 + k * .5; lf = skia.Path(); bx, by = x, b - 100; lf.moveTo(bx, by)
        lf.quadTo(bx + 60 * math.cos(a), by - 110 + 30 * math.sin(a), bx + 100 * math.cos(a), by - 80 + 50 * math.sin(a)); lf.quadTo(bx + 30 * math.cos(a), by - 30, bx, by); r.fill(lf, '#3E7D55', '#25543A', .4)
    tag(x, b + 50, 'HOUSE PLANT')
    # row 2 (base y = 960)
    b = 960
    x = 200; shadow(c, x, b, 110)   # ATM
    r.fill(rr(x - 100, b - 320, x + 100, b, 12), '#C9CFE0', '#8E96B0', 1); r.fill(rr(x - 70, b - 290, x + 70, b - 190, 6), '#121420', depth=0)
    grad(c, skia.Rect(x - 62, b - 282, x + 62, b - 198), ['#1E3A6E', '#0E1A36']); text(c, 'ENTER PIN', x, b - 232, font('BarlowCondensed-Bold.ttf', 26), '#BFD7FF', 'center')
    for i in range(3):
        for j in range(3): r.fill(rr(x - 50 + j * 36, b - 170 + i * 30, x - 22 + j * 36, b - 148 + i * 30, 4), '#E9E4D6', depth=0)
    c.drawRect(skia.Rect(x - 60, b - 66, x + 60, b - 56), P('#1A1A22')); r.glow(x, b - 240, 90, '#4FA3FF', 50); tag(x, b + 50, 'ATM')
    x = 520; shadow(c, x, b, 120)   # TV
    r.fill(rr(x - 160, b - 300, x + 160, b - 100, 10), '#121218', depth=1); grad(c, skia.Rect(x - 146, b - 286, x + 146, b - 114), ['#1E3A6E', '#0E1A36'])
    c.drawRect(skia.Rect(x - 146, b - 160, x + 146, b - 114), P('#C0392B')); text(c, 'BREAKING NEWS', x, b - 128, font('BarlowCondensed-Bold.ttf', 28), '#FFFFFF', 'center')
    r.glow(x, b - 200, 180, '#4FA3FF', 50); r.fill(rect(x - 120, b - 80, x + 120, b), '#3A2A22', '#24180F', .6); r.fill(rect(x - 12, b - 100, x + 12, b - 80), '#2A2A33', depth=0)
    tag(x, b + 50, 'TV + STAND')
    x = 860; shadow(c, x, b, 90)   # door
    r.fill(rect(x - 90, b - 340, x + 90, b), '#5A3A24', '#3A2416', .4); r.fill(rect(x - 75, b - 330, x + 75, b), '#8A5A38', '#6A4228', .8)
    for (y0, y1) in ((b - 310, b - 190), (b - 160, b - 30)): c.drawRect(skia.Rect(x - 55, y0, x + 55, y1), P('#5A3A24', stroke=4))
    c.drawCircle(x + 52, b - 170, 9, P(BRASS)); text(c, '4B', x, b - 240, font('AlfaSlabOne-Regular.ttf', 30), BRASS, 'center'); tag(x, b + 50, 'DOOR')
    x = 1160; shadow(c, x, b, 110)   # filing cabinet
    r.fill(rr(x - 80, b - 300, x + 80, b, 8), '#7A8098', '#4E5468', .9)
    for k in range(4): r.fill(rr(x - 66, b - 288 + k * 72, x + 66, b - 228 + k * 72, 6), '#8E94AC', depth=0); c.drawRect(skia.Rect(x - 20, b - 266 + k * 72, x + 20, b - 258 + k * 72), P('#2A2E3A'))
    r.fill(rr(x - 40, b - 330, x + 50, b - 300, 4), '#E2C28A', depth=0); tag(x, b + 50, 'FILING CABINET')
    x = 1460; shadow(c, x, b, 80)   # safe
    r.fill(rr(x - 100, b - 220, x + 100, b, 10), '#3A3A40', '#1E1E22', 1); c.drawRect(skia.Rect(x - 86, b - 206, x + 86, b - 14), P('#55555E', stroke=4))
    c.drawCircle(x, b - 110, 36, P('#9A9AA6')); c.drawCircle(x, b - 110, 26, P('#55555E', stroke=4))
    for k in range(8): a = k * math.pi / 4; c.drawLine(x + 28 * math.cos(a), b - 110 + 28 * math.sin(a), x + 34 * math.cos(a), b - 110 + 34 * math.sin(a), P('#2A2A30', stroke=3))
    text(c, 'SAFE', x, b - 170, font('BarlowCondensed-Bold.ttf', 26), BRASS_OLD, 'center'); tag(x, b + 50, 'SAFE')
    x = 1760; shadow(c, x, b, 70)   # wall clock + window shown as a small detail
    r.fill(skia.Path().addCircle(x, b - 220, 80), '#F3EEE2', depth=1); c.drawCircle(x, b - 220, 80, P('#5A4A2A', stroke=8))
    for k in range(12): a = k * math.pi / 6; c.drawLine(x + 62 * math.cos(a), b - 220 + 62 * math.sin(a), x + 70 * math.cos(a), b - 220 + 70 * math.sin(a), P('#3A2E1A', stroke=4))
    c.drawLine(x, b - 220, x, b - 270, P('#1A1A1A', stroke=6)); c.drawLine(x, b - 220, x + 36, b - 200, P('#1A1A1A', stroke=5)); c.drawCircle(x, b - 220, 6, P('#C0392B'))
    tag(x, b + 50, 'WALL CLOCK')
    label(c, 'INTERIOR ELEMENTS  -  flat vector + soft shading'); save(s, 10)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(5, 11): globals()[f'flat{n}']()
