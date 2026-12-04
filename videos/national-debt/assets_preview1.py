"""Batch 1 preview - Who's Still Lending America $40 Trillion? (flat-vector test video, branch style/flat-vector).
1 accessories lineup, 2 accessory close-ups, 3 real people (designed from public descriptions) + Trump with flag + SVB guard,
4 hero set: Treasury at night + debt water tower + revolving door, 5 metaphor props.
Run: python videos/national-debt/assets_preview1.py [n ...] -> videos/national-debt/previews/b1_<n>.png"""
import sys, os, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / 'experiments' / 'style-looks')); sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
import detailed
detailed.FONTS = str(REPO / 'fonts')
from detailed import W, H, R, P, hx, poly, rr, rect, text, font, label, MODE
from engine.actor import Actor
from engine.cast import CAST
from engine.core import BRASS, BRASS_OLD, GOLD, LAMP_WARM, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)

def save(s, n):
    if MODE.on: MODE.surf = s; return
    s.makeImageSnapshot().save(str(OUT / f'b1_{n}.png'), skia.kPNG); print('saved b1', n)
def grad(c, r_, cols, pos=None):
    c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(r_.left(), r_.top()), (r_.left(), r_.bottom())], [hx(x) for x in cols], pos)))
def vignette(c, a=150): c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 520), 1150, [hx('#000000', 0), hx('#000000', 0), hx('#050818', a)], [0, .55, 1])))
def shadow(c, x, y, w, a=110): c.drawOval(skia.Rect(x - w, y - w * .12, x + w, y + w * .12), P('#000000', blur=w * .12 + 4, a=a))
def sp(base, **kw): d = dict(CAST[base]); d.update(kw); return d
class _Nob:
    def draw(self, *a, **k): pass
def act(spec, x, y, s, arms=('down', 'down'), face=.2, hat=False, **e):
    if MODE.on: return _Nob()
    a = Actor('x', x, y, s, face=face, rim='#9FB8F0', hat=hat, spec=spec); a.pose(0, arms); a.expression(0, **e); return a
def tag(c, x, y, t1, t2=''):
    if MODE.on: return
    text(c, t1, x, y, font('BarlowCondensed-Bold.ttf', 26), '#FFFFFF', 'center')
    if t2: text(c, t2, x, y + 26, font('BarlowCondensed-SemiBold.ttf', 19), '#C9D2F0', 'center')

# ------------------------------------------------------------------ character specs (roles + accessories, proposed)
ROLES = {
 'TRADER':      (sp('grad', chain='pendant', headset=True), 'gold chain, headset'),
 'ANALYST':     (sp('analyst', tie_clip=True, watch='steel'), 'tie clip, steel watch'),
 'CLERK':       (sp('grad', lanyard='#2B4A7A', outfit='suit', tie='#2B4A7A'), 'ID lanyard'),
 'ACCOUNTANT':  (sp('professor', tie_clip=True, tie='#7A2E3B', bowtie=False), 'tie clip, glasses'),
 'OFFICIAL':    (sp('banker', bowtie=False, tie='#2B4A7A', tie_clip=True, watch='gold', cufflinks=True, pin=True, hanky='#F4EFE2', hanky_style='puff'),
                 'tie clip, gold watch, cufflinks, flag pin, puff hanky'),
 'BUYER':       (sp('investor', watch='gold', earrings=True), 'gold watch, earrings'),
 'SELLER':      (sp('scammer', watch='gold', hanky='#C0392B', chain=True), 'watch, red hanky, chain'),
 'DIPLOMAT':    (sp('agent', pin=True, cufflinks=True), 'lapel pin, cufflinks'),
 'RETIREE':     (sp('retiree', ring=True, watch='leather'), 'wedding ring, leather watch'),
 'SAVER':       (sp('saver', ring=True, earrings=True), 'ring, earrings'),
 'ECONOMIST':   (sp('reporter2', pearls=True, earrings=True, lanyard=None), 'pearls, earrings'),
 'REALTOR':     (sp('ceo', hanky=GOLD, hanky_style='puff', watch='gold', ring=True), 'puff hanky, watch, ring'),
}
GUARD = sp('agent', suit='#1F2A44', suit_d='#141B30', shirt='#BFD3EA', tie='#141B30', badge=True, rank_stars=2, hat_style='peaked', hat_col='#1F2A44',
           watch='steel')
REALP = {
 # Scott Bessent: short silver-grey hair swept to the side, clean-shaven, navy suit, white shirt, light-blue tie, flag pin (public look)
 'bessent': dict(skin='#F0CDB0', skin_d='#D6AE8E', suit='#1E2A4A', suit_d='#121A30', shirt='#FFFFFF', tie='#5B8BD0', hair='silver', hair_col='#D8D8DE',
                 face_shape=(1.04, .98), pin=True, tie_clip=True, watch='steel', hanky='#FFFFFF', hanky_style='points'),
 # Kevin Warsh: dark-brown side-parted hair, lean face, charcoal suit, white shirt, navy tie (public look)
 'warsh': dict(skin='#EFC9A8', skin_d='#D3A887', suit='#2E3240', suit_d='#1E212B', shirt='#FFFFFF', tie='#22304F', hair='slick', hair_col='#3E2A1E',
               hair_part=True, face_shape=(.94, 1.04), cufflinks=True, watch='steel'),
 # Liz Truss: chin-length blonde bob, bright royal-blue jacket, pearl necklace (public look, 2022)
 'truss': dict(skin='#F4D2BC', skin_d='#DDB49B', suit='#2457B8', suit_d='#183E8A', shirt='#FFFFFF', outfit='open', hair='bob', hair_col='#E2C47E',
               pearls=True, earrings=True),
}

# ------------------------------------------------------------------ 1 lineup
def b1():
    s = skia.Surface(W, H); c = s.getCanvas(); grad(c, skia.Rect(0, 0, W, H), ['#2A3166', '#1A1F48'])
    c.drawOval(skia.Rect(100, 150, 1820, 1050), P('#4A55A0', blur=200, a=80))
    names = list(ROLES)
    for i, n in enumerate(names):
        row, col = divmod(i, 6); x = 170 + col * 316; y = 470 + row * 500
        spec, acc = ROLES[n]; shadow(c, x, y, 70, 90)
        arms = ('count', 'down') if i % 3 == 0 else ('down', 'present') if i % 3 == 1 else ('hip', 'down')
        act(spec, x, y, .58, arms, face=.25, mouth='smile').draw(c, 1.0)
        tag(c, x, y + 36, 'THE ' + n, acc)
    label(c, 'BATCH 1  -  CAST + ACCESSORIES (proposed)'); save(s, 1)

# ------------------------------------------------------------------ 2 close-ups
def b2():
    s = skia.Surface(W, H); c = s.getCanvas(); grad(c, skia.Rect(0, 0, W, H), ['#3A3F6E', '#22264A'])
    for k, (spec, x, arms, t1, t2, hat) in enumerate([
            (ROLES['OFFICIAL'][0], 330, ('count', 'present'), 'THE OFFICIAL', 'tie clip  ·  gold watch  ·  cufflinks  ·  flag pin  ·  puff hanky', False),
            (ROLES['TRADER'][0], 960, ('hip', 'count'), 'THE TRADER', 'gold chain + pendant  ·  headset', False),
            (GUARD, 1590, ('down', 'count'), 'THE GUARD (SVB door)', 'peaked cap  ·  shoulder stars  ·  gold badge  ·  watch', True)]):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 290, 110, x + 290, 1040), 24, 24), P('#14183A', a=140))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(x - 290, 110, x + 290, 1040), 24, 24), True)
        act(spec, x, 1150, 1.12, arms, face=.15, hat=hat, mouth='smile').draw(c, 1.0); c.restore()
        c.drawRect(skia.Rect(x - 290, 110, x + 290, 200), P('#0E1230', a=210))
        tag(c, x, 150, t1, t2)
    label(c, 'BATCH 1  -  ACCESSORY CLOSE-UPS'); save(s, 2)

# ------------------------------------------------------------------ 3 real people + Trump with flag
def us_flag(c, x, y, h=420, w=230, wave=0.0):
    c.drawLine(x, y, x, y - h, P(BRASS_OLD, stroke=8)); c.drawCircle(x, y - h - 8, 10, P(BRASS))
    top = y - h + 10
    for k in range(13):
        yy = top + k * 11; c.drawRect(skia.Rect(x + 4, yy, x + 4 + w, yy + 11), P('#B22234' if k % 2 == 0 else '#FFFFFF'))
    c.drawRect(skia.Rect(x + 4, top, x + 4 + w * .42, top + 77), P('#3C3B6E'))
    for i in range(5):
        for j in range(4): c.drawCircle(x + 16 + i * 17, top + 10 + j * 18, 3, P('#FFFFFF'))
    c.drawRect(skia.Rect(x + 4, top, x + 4 + w, top + 143), skia.Paint(Shader=skia.GradientShader.MakeLinear([(x, 0), (x + w, 0)], [hx('#000000', 0), hx('#000000', 60), hx('#000000', 0), hx('#000000', 70)])))
def podium(c, r, x, y, seal=True):
    r.fill(poly([(x - 120, y - 230), (x + 120, y - 230), (x + 100, y), (x - 100, y)]), '#7A4E30', '#4A2E1C', 1.2)
    r.fill(rr(x - 140, y - 250, x + 140, y - 222, 6), '#8A5E3A', depth=.6)
    if seal:
        c.drawCircle(x, y - 130, 54, P('#1E2A6E')); c.drawCircle(x, y - 130, 54, P(BRASS, stroke=5)); c.drawCircle(x, y - 130, 40, P(BRASS, stroke=2))
        r.fill(poly([(x - 22, y - 150), (x + 22, y - 150), (x + 14, y - 108), (x - 14, y - 108)]), BRASS, depth=0)
    for k in (-30, 0, 30): c.drawLine(x, y - 250, x + k, y - 290, P('#2A2A33', stroke=5)); c.drawCircle(x + k, y - 294, 9, P('#1A1A22'))
def b3():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); grad(c, skia.Rect(0, 0, W, H), ['#2A3166', '#1A1F48'])
    c.drawOval(skia.Rect(100, 150, 1820, 1050), P('#4A55A0', blur=200, a=80)); grad(c, skia.Rect(0, 900, W, H), ['#262C5A', '#151A3C'])
    # Trump at a podium with the flag (president = flag beside him)
    us_flag(c, 90, 900, 600, 200); act(CAST['trump'], 360, 900, .82, ('present', 'down'), face=.25, mouth='smile').draw(c, 1.0); podium(c, r, 360, 905)
    tag(c, 300, 950, 'DONALD TRUMP', 'LOCKED + flag & seal')
    for k, (key, x, arms, t1, t2) in enumerate([
            ('bessent', 760, ('count', 'down'), 'SCOTT BESSENT', 'Treasury Secretary'),
            ('warsh', 1120, ('down', 'cross'), 'KEVIN WARSH', 'Fed Chair'),
            ('truss', 1460, ('present', 'down'), 'LIZ TRUSS', 'UK Prime Minister, 2022')]):
        shadow(c, x, 900, 80, 90); act(REALP[key], x, 900, .82, arms, face=.2, mouth='smile').draw(c, 1.0); tag(c, x, 950, t1, t2)
    shadow(c, 1760, 900, 80, 90); act(GUARD, 1760, 900, .82, ('down', 'hip'), face=-.2, hat=True, mouth='flat').draw(c, 1.0); tag(c, 1760, 950, 'THE GUARD', 'SVB door  ·  stars, badge, cap')
    label(c, 'BATCH 1  -  REAL PEOPLE (designed from public descriptions) + PRESIDENT WITH FLAG + GUARD'); save(s, 3)

# ------------------------------------------------------------------ props used in the hero set and the props sheet
def water_tower(r, x, base, s=1.0, fill=.82, label_='$40T', sepia=False):
    c = r.c; X = lambda v: x + v * s; Y = lambda v: base - v * s
    leg = '#5A6078' if not sepia else '#7A6A50'
    for lx in (-150, -55, 55, 150): r.fill(poly([(X(lx * .7), Y(380)), (X(lx * .7 + 12), Y(380)), (X(lx + 14), Y(0)), (X(lx), Y(0))]), leg, depth=.4)
    for yy in (100, 240): c.drawLine(X(-140), Y(yy), X(140), Y(yy), P(leg, stroke=6 * s)); c.drawLine(X(-130), Y(yy), X(120), Y(yy + 130), P(leg, stroke=4 * s, a=180))
    tank = rr(X(-190), Y(760), X(190), Y(380), 40 * s); r.fill(tank, '#C9CFE0' if not sepia else '#D9C9A6', '#7E869E' if not sepia else '#9A8660', 1.4)
    c.save(); c.clipPath(tank, doAntiAlias=True)   # the debt "water" inside (orange = owed money)
    lvl = Y(380 + 380 * fill); r.fill(rect(X(-190), lvl, X(190), Y(380)), '#F37A2B' if not sepia else '#B86A30', '#B84A10' if not sepia else '#7A4420', 0)
    for k in range(3): c.drawLine(X(-190), lvl + 6 + k * 3, X(190), lvl + 6 + k * 3, P(LAMP_WARM, stroke=2, a=120 - k * 30))
    c.restore()
    for k in range(5): yy = Y(420 + k * 70); c.drawLine(X(150), yy, X(186), yy, P('#2A2E44', stroke=3 * s))
    r.fill(poly([(X(-210), Y(760)), (X(0), Y(860)), (X(210), Y(760))]), '#8A90A8' if not sepia else '#A8946C', '#5A6078' if not sepia else '#7A6A50', 1)
    r.fill(rr(X(-120), Y(640), X(120), Y(560), 12 * s), '#14183A', depth=0)
    text(c, label_, x, Y(578), font('AlfaSlabOne-Regular.ttf', 54 * s), GOLD, 'center')
    c.drawLine(X(-196), Y(380), X(196), Y(380), P('#2A2E44', stroke=8 * s))
def revolving_door(r, x, base, s=1.0, angle=0.35, lit=True):
    c = r.c; X = lambda v: x + v * s; Y = lambda v: base - v * s
    r.fill(rr(X(-150), Y(330), X(150), Y(300), 10 * s), BRASS_OLD, '#8C6E14', 1)   # brass canopy
    c.save(); c.clipRect(skia.Rect(X(-140), Y(300), X(140), Y(0)))
    if lit: grad(c, skia.Rect(X(-140), Y(300), X(140), Y(0)), ['#FFE2A0', GOLD])
    else: grad(c, skia.Rect(X(-140), Y(300), X(140), Y(0)), ['#2A2E50', '#1A1E3A'])
    for k in range(4):   # 4 glass wings seen from the front: x = sin(angle + k*90deg)
        a = angle + k * math.pi / 2; wx = 135 * math.sin(a); depth_ = math.cos(a)
        col = ('#BFE0FA' if k % 2 == 0 else '#5E86B8') if depth_ > 0 else ('#7FA4CC' if k % 2 == 0 else '#3E5E8C')
        if abs(wx) > 3:
            r.fill(poly([(X(0), Y(292)), (X(wx), Y(292)), (X(wx), Y(4)), (X(0), Y(4))]), col, col, 0)
            c.drawLine(X(wx * .15), Y(150), X(wx * .85), Y(150), P(BRASS_OLD, stroke=7 * s))   # push bar
            c.drawPath(poly([(X(wx * .2), Y(292)), (X(wx * .45), Y(292)), (X(wx * .3), Y(4)), (X(wx * .05), Y(4))]), P('#FFFFFF', a=int(70 * max(depth_, 0))))
        c.drawLine(X(wx), Y(292), X(wx), Y(4), P(BRASS_OLD, stroke=8 * s))
    c.drawPath(poly([(X(-140), Y(300)), (X(-60), Y(300)), (X(-130), Y(0)), (X(-140), Y(0))]), P('#FFFFFF', a=50))
    c.restore()
    c.drawLine(X(0), Y(300), X(0), Y(0), P(BRASS_OLD, stroke=10 * s))
    for sx in (-1, 1): r.fill(rect(X(sx * 150 - 10), Y(300), X(sx * 150 + 10), Y(0)), BRASS_OLD, '#8C6E14', .6)
    if lit: r.glow(x, base - 40 * s, 180 * s, LAMP_WARM, 90, 1.4, .4)
def envelope(r, x, y, w, kind):
    c = r.c; col = {'BILLS': '#F3EEE2', 'NOTES': '#E2C28A', 'BONDS': '#C9A66A'}[kind]; h = w * .62
    r.fill(rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6), col, '#BDB6A4', .6); c.drawPath(poly([(x - w / 2, y - h / 2), (x, y + h * .08), (x + w / 2, y - h / 2)]), P('#8A7A5A', stroke=2.5))
    r.fill(rr(x - w * .34, y + h * .12, x + w * .34, y + h * .4, 4), '#14213D', depth=0)
    text(c, 'IOU', x, y - h * .12, font('AlfaSlabOne-Regular.ttf', w * .16), '#8A6A3A', 'center')
    text(c, kind, x, y + h * .34, font('BarlowCondensed-Bold.ttf', w * .17), GOLD, 'center')
def receipt(r, x, top, length, s=1.0):
    c = r.c; w = 160 * s; p = skia.Path(); p.moveTo(x - w / 2, top); p.lineTo(x + w / 2, top); p.lineTo(x + w / 2, top + length)
    for k in range(10, -1, -1): p.lineTo(x - w / 2 + k * w / 10, top + length + (8 * s if k % 2 else 0))
    p.close(); r.fill(p, '#FBF8EE', '#E6E0CC', .6)
    text(c, 'GROCERY MART', x, top + 34 * s, font('BarlowCondensed-Bold.ttf', 22 * s), '#3A3A48', 'center')
    rnd = random.Random(3); y = top + 64 * s
    while y < top + length - 50 * s:
        c.drawLine(x - w / 2 + 14 * s, y, x + w * .1, y, P('#9A9AAA', stroke=2 * s)); text(c, f'{rnd.uniform(1.5, 12):.2f}', x + w / 2 - 14 * s, y + 5 * s, font('BarlowCondensed-SemiBold.ttf', 17 * s), '#3A3A48', 'right'); y += 24 * s
    c.drawLine(x - w / 2 + 10 * s, top + length - 40 * s, x + w / 2 - 10 * s, top + length - 40 * s, P('#3A3A48', stroke=2 * s))
    text(c, 'TOTAL  $$$', x, top + length - 14 * s, font('AlfaSlabOne-Regular.ttf', 22 * s), '#C0392B', 'center')
def tug_rope(r, x, y, w, pull=0.0):
    c = r.c; p = skia.Path(); p.moveTo(x - w / 2, y); p.quadTo(x + pull * 40, y + 30, x + w / 2, y)
    c.drawPath(p, P('#8C6A3A', stroke=16)); c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16, Color=hx('#C9A66A'), PathEffect=skia.DashPathEffect.Make([14, 12], 0)))
    r.fill(rr(x - 12 + pull * 40, y - 6, x + 12 + pull * 40, y + 40, 4), '#C0392B', depth=.4)

# ------------------------------------------------------------------ 4 hero set: Treasury at night
def b4():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(44)
    grad(c, skia.Rect(0, 0, W, 760), ['#0B1230', '#2A2860', '#4A3A78'], [0, .7, 1])
    for _ in range(90): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 360), rnd.uniform(.8, 2.2), P('#FFFFFF', a=rnd.randint(80, 220)))
    r.glow(260, 130, 110, '#FFD98A', 60); c.drawCircle(260, 130, 42, P('#FFEFC8'))
    x = -20
    while x < W:   # far DC skyline (low, no skyscrapers)
        bw = rnd.uniform(90, 170); bh = rnd.uniform(90, 200); r.fill(rect(x, 700 - bh, x + bw, 720), '#232660', depth=0)
        for wy in range(int(700 - bh + 14), 700, 20):
            for wx in range(int(x + 10), int(x + bw - 10), 18):
                if rnd.random() < .25: c.drawRect(skia.Rect(wx, wy, wx + 8, wy + 10), P(WINDOW_LIT, a=100))
        x += bw + rnd.uniform(6, 20)
    # Washington Monument silhouette far left
    r.fill(poly([(120, 700), (150, 700), (142, 330), (135, 300), (128, 330)]), '#3A3870', depth=0); c.drawCircle(135, 318, 3, P('#FF6B5A')); r.glow(135, 318, 14, '#FF6B5A', 120)
    # TREASURY building: long granite colonnade
    bx0, bx1, top, base = 300, 1500, 300, 820
    r.fill(rect(bx0, top + 60, bx1, base), '#C9CCD8', '#8E93A8', 1.2)
    r.fill(rect(bx0 - 30, top + 20, bx1 + 30, top + 70), '#D9DCE6', '#B4B8C8', .8); r.fill(rect(bx0 - 40, top, bx1 + 40, top + 24), '#E6E8F0', '#C4C8D6', .6)
    text(c, 'UNITED STATES TREASURY', (bx0 + bx1) / 2, top + 58, font('AlfaSlabOne-Regular.ttf', 34), '#4A4E66', 'center')
    for i in range(14):   # Ionic columns with flutes + lit gaps
        cx = bx0 + 50 + i * 85
        if i < 13: r.fill(rect(cx + 18, top + 100, cx + 67, base - 60), '#3A4270', '#2A3058', 0)
        if i < 13 and i not in (6,):
            for wy in (top + 140, top + 290):
                r.fill(rect(cx + 26, wy, cx + 59, wy + 100), '#FFE2A0' if rnd.random() < .55 else '#4A5280', GOLD if rnd.random() < .55 else '#2E3460', 0)
        r.fill(rect(cx - 18, top + 80, cx + 18, base - 60), '#F0F1F6', '#B8BCCC', .5)
        for f in (-9, 0, 9): c.drawLine(cx + f, top + 96, cx + f, base - 66, P('#A8ACBC', stroke=2))
        r.fill(rr(cx - 26, top + 70, cx + 26, top + 90, 6), '#E6E8F0', depth=0); c.drawCircle(cx - 20, top + 80, 7, P('#C9CCD8')); c.drawCircle(cx + 20, top + 80, 7, P('#C9CCD8'))
        r.fill(rect(cx - 24, base - 66, cx + 24, base - 54), '#E6E8F0', depth=0)
    for k in range(5): r.fill(rect(bx0 - 60 - k * 18, base - 60 + k * 14, bx1 + 60 + k * 18, base - 46 + k * 14), '#D9DCE6', '#B4B8C8', 0)   # steps
    # flag on the roof
    c.drawLine(900, top, 900, top - 120, P(BRASS_OLD, stroke=5))
    for k in range(7): c.drawRect(skia.Rect(904, top - 118 + k * 8, 984, top - 110 + k * 8), P('#B22234' if k % 2 == 0 else '#FFFFFF'))
    c.drawRect(skia.Rect(904, top - 118, 936, top - 86), P('#3C3B6E'))
    # the revolving door at the entrance (metaphor 2)
    if not MODE.on: revolving_door(r, 900, base - 60, 1.0, .5)
    # lamps
    for lx in (380, 1420):
        c.drawLine(lx, 900, lx, 640, P('#2B2E44', stroke=10)); r.glow(lx, 630, 110, '#FFD27A', 120); r.fill(rr(lx - 22, 612, lx + 22, 648, 8), GOLD, depth=0)
    # plaza
    grad(c, skia.Rect(0, 820, W, H), ['#4A4F72', '#262A44'])
    for x in range(-200, W + 200, 140): c.drawLine(x, H, 960 + (x - 960) * .45, 820, P('#3A3F60', stroke=2))
    r.glow(900, 860, 300, LAMP_WARM, 60, 1.6, .3)
    # debt water tower (metaphor 1) behind the right wing
    if not MODE.on: water_tower(r, 1745, 905, .74, .86, '$40T')
    # IOU envelopes stacked by the door + lenders
    for k in range(0 if MODE.on else 4): envelope(r, 1100 + k * 14, 860 - k * 18, 90, ['BILLS', 'NOTES', 'BONDS', 'BILLS'][k])
    for (who, x, y, sc, f) in [('analyst', 760, 905, .5, .5), ('investor', 640, 930, .52, .5), ('banker', 520, 950, .55, .5)]:
        shadow(c, x, y, 60); act(CAST[who], x, y, sc, ('down', 'hold'), face=f, mouth='flat').draw(c, 1.0)
    shadow(c, 1260, 1000, 70); act(ROLES['SAVER'][0], 1260, 1000, .6, ('down', 'down'), face=-.4, mouth='o').draw(c, 1.0)
    if not MODE.on: r.fill(skia.Path().addOval(skia.Rect(1290, 860, 1350, 905)), '#F4A6B8', '#C97A8E', .4); c.drawCircle(1338, 872, 5, P('#3A2416'))   # piggy bank
    vignette(c); label(c, 'HERO SET  -  TREASURY AT NIGHT + DEBT WATER TOWER + REVOLVING DOOR'); save(s, 4)

# ------------------------------------------------------------------ 5 metaphor props
def b5():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); grad(c, skia.Rect(0, 0, W, H), ['#2A3166', '#1A1F48'])
    c.drawOval(skia.Rect(100, 150, 1820, 1050), P('#4A55A0', blur=200, a=80))
    def t(x, y, a, b=''): tag(c, x, y, a, b)
    shadow(c, 260, 900, 170); water_tower(r, 260, 900, .62, .35, '$20T'); t(260, 950, 'DEBT WATER TOWER', 'fills / drains · % gauge · sepia 1946 version')
    shadow(c, 640, 900, 190); water_tower(r, 640, 900, .62, .92, '$40T'); t(640, 950, '... at $40T', 'level animates with the counter')
    shadow(c, 1050, 900, 170); revolving_door(r, 1050, 900, 1.0, .9); t(1050, 950, 'REVOLVING DOOR', 'turns · slows · locks · side door')
    receipt(r, 1400, 330, 520, 1.0); t(1400, 950, 'GROCERY RECEIPT', 'grows longer (inflation)')
    for k, kind in enumerate(('BILLS', 'NOTES', 'BONDS')): envelope(r, 1720, 420 + k * 170, 160 - k * 0 + k * 20, kind)
    t(1720, 950, 'IOU ENVELOPES', 'bills <1 yr · notes 2-10 · bonds 20-30')
    tug_rope(r, 960, 230, 1400, .4); text(c, 'TREASURY', 300, 210, font('AlfaSlabOne-Regular.ttf', 34), '#F3EEE2', 'center'); text(c, 'THE FED', 1620, 210, font('AlfaSlabOne-Regular.ttf', 34), '#F3EEE2', 'center')
    t(960, 300, 'TUG-OF-WAR ROPE', 'Treasury vs the Fed (Bessent vs Warsh)')
    label(c, 'BATCH 1  -  METAPHOR PROPS'); save(s, 5)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 6): globals()[f'b{n}']()
