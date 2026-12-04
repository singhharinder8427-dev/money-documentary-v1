"""Detailed style-look samples. Same story moment in every look: the adviser in his office at night, an "AI trading"
screen, cash on the desk, the city behind him. Looks 1/3/4/5 render the SAME scene through different renderers.
Run: D:\\pyenv\\Scripts\\python.exe experiments\\style-looks\\detailed.py [n ...]  -> experiments/style-looks/detail_<n>.png"""
import math, random, sys, os
import numpy as np, skia
from engine.core import BRASS, BRASS_OLD, GOLD, LAMP_WARM, OBJ_AMBER_B8892E, OBJ_AMBER_B9771F, OBJ_AMBER_C98A2A, OBJ_AMBER_C99A3A, OBJ_AMBER_E8A33D, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)

W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.path.join(HERE, '..', '..', 'fonts')
_tf = {}
def font(name, size):
    if name not in _tf: from engine.core import typeface; _tf[name] = typeface(name)   # channel fonts from the theme
    return skia.Font(_tf[name], size)
def hx(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def P(color, stroke=0, blur=0, a=255, aa=True):
    p = skia.Paint(AntiAlias=aa, Color=hx(color, a) if isinstance(color, str) else color)
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def rr(x0, y0, x1, y1, r): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r))
def rect(x0, y0, x1, y1): return skia.Path().addRect(skia.Rect(x0, y0, x1, y1))
def text(c, s, x, y, f, color, align='left', a=255):
    w = f.measureText(s); x = x - w / 2 if align == 'center' else x - w if align == 'right' else x
    c.drawString(s, x, y, f, P(color, a=a))
def to_np(surf): return surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3].astype(np.float32)
def from_np(arr):
    a = np.clip(arr, 0, 255).astype(np.uint8); rgba = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]).copy()
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)
def save_img(img, n): img.save(os.path.join(HERE, f'detail_{n}.png'), skia.kPNG); print('saved detail', n)
class _Mode:   # set mode (engine sets for videos): no labels / characters / story props; default off = previews unchanged
    on = False; surf = None; props = True; calm = False   # calm: no rain / snow / blossoms / sunset (owner, 2 Dec 2026: night + day only)
MODE = _Mode()
def label(c, s, dark=False):
    if MODE.on: return
    f = font('BarlowCondensed-Bold.ttf', 40); w = f.measureText(s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(40, 34, 40 + w + 40, 96), 10, 10), P('#000000' if not dark else '#FFFFFF', a=150))
    text(c, s, 60, 80, f, '#FFFFFF' if not dark else '#14213D')

# ===================================================================================================================
# Renderer: one scene, several looks. 'vector' = gradients + glows; 'paper' = flat cut paper with drop shadows.
class R:
    def __init__(self, c, mode): self.c, self.mode = c, mode
    def fill(self, path, col, col2=None, depth=1.0, vertical=True):
        c = self.c
        if self.mode == 'paper' and depth > 0:
            c.save(); c.translate(depth * 5, depth * 8); c.drawPath(path, P('#0A0610', blur=2 + depth * 5, a=150)); c.restore()
        if col2 and self.mode == 'vector':
            b = path.getBounds(); pts = [(b.left(), b.top()), (b.left(), b.bottom())] if vertical else [(b.left(), b.top()), (b.right(), b.top())]
            c.drawPath(path, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(pts, [hx(col), hx(col2)])))
        else: c.drawPath(path, P(col))
    def glow(self, x, y, r, col, a=120, sx=1.0, sy=1.0):
        if self.mode == 'paper':
            for k in (1.0, .7, .45): self.c.drawOval(skia.Rect(x - r * k * sx, y - r * k * sy, x + r * k * sx, y + r * k * sy), P(col, a=int(a * .28)))
        else: self.c.drawOval(skia.Rect(x - r * sx, y - r * sy, x + r * sx, y + r * sy), P(col, blur=r * .45, a=a))
    def stroke(self, path, col, w, a=255): self.c.drawPath(path, P(col, stroke=w, a=a))

def character(r, cx, top, s=1.0, mood='smug'):
    """The adviser: our own design - side-parted hair, sharp suit, gold tie, smug half-smile, one hand on the cash."""
    c = r.c; S = lambda v: v * s; X = lambda v: cx + v * s; Y = lambda v: top + v * s
    sk, skd, suit, suitd, hair = '#F0C29C', '#C98E68', '#2C3A7A', '#1B2452', '#2A1A12'
    # torso + lapels
    torso = skia.Path(); torso.moveTo(X(-150), Y(420)); torso.cubicTo(X(-150), Y(250), X(-110), Y(205), X(0), Y(200)); torso.cubicTo(X(110), Y(205), X(150), Y(250), X(150), Y(420)); torso.close()
    r.fill(torso, '#34459A', suitd, 2)
    c.save(); c.clipPath(torso, doAntiAlias=True); c.drawPath(poly([(X(40), Y(200)), (X(160), Y(230)), (X(160), Y(420)), (X(70), Y(420))]), P(suitd, a=150)); c.restore()
    r.fill(poly([(X(-40), Y(204)), (X(0), Y(300)), (X(40), Y(204))]), '#F4F1EA', depth=.5)
    r.fill(poly([(X(-11), Y(222)), (X(11), Y(222)), (X(9), Y(320)), (X(0), Y(334)), (X(-9), Y(320))]), OBJ_AMBER_E8A33D, OBJ_AMBER_B9771F, .5)
    r.fill(poly([(X(-12), Y(206)), (X(12), Y(206)), (X(9), Y(224)), (X(-9), Y(224))]), OBJ_AMBER_C98A2A, depth=.3)
    for sg in (-1, 1):
        lap = poly([(X(sg * 40), Y(204)), (X(sg * 4), Y(330)), (X(sg * 62), Y(262)), (X(sg * 52), Y(232)), (X(sg * 78), Y(214))])
        r.fill(lap, '#24306A', depth=.6); r.stroke(lap, '#121A3D', S(2.2), 120)
    r.fill(rr(X(70), Y(250), X(105), Y(262), S(3)), '#F4F1EA', depth=.2)   # pocket square
    # neck + head
    r.fill(rr(X(-30), Y(150), X(30), Y(215), S(14)), skd, depth=.5)
    head = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(X(-82), Y(10), X(82), Y(190)), S(70), S(76)))
    for sg in (-1, 1): r.fill(skia.Path().addOval(skia.Rect(X(sg * 82 - 16), Y(92), X(sg * 82 + 16), Y(130))), skd, depth=.5)
    r.fill(head, sk, depth=1.2)
    c.save(); c.clipPath(head, doAntiAlias=True); c.drawOval(skia.Rect(X(10), Y(0), X(160), Y(220)), P(skd, a=120 if r.mode == 'vector' else 70)); c.restore()
    hp = skia.Path(); hp.moveTo(X(-86), Y(100)); hp.cubicTo(X(-96), Y(20), X(-40), Y(-14), X(10), Y(-10)); hp.cubicTo(X(70), Y(-8), X(96), Y(30), X(86), Y(98))
    hp.cubicTo(X(80), Y(60), X(66), Y(44), X(40), Y(40)); hp.cubicTo(X(0), Y(56), X(-40), Y(44), X(-60), Y(34)); hp.cubicTo(X(-70), Y(56), X(-76), Y(78), X(-86), Y(100)); hp.close()
    r.fill(hp, '#3B261A', hair, 1.0)
    r.stroke(skia.Path().moveTo(X(-34), Y(8)).cubicTo(X(-10), Y(20), X(30), Y(18), X(60), Y(30)), '#6A4630', S(4), 160)   # hair shine
    # face
    for sg in (-1, 1):
        ex = X(sg * 34)
        r.stroke(skia.Path().moveTo(ex - S(24), Y(78 - (6 if sg > 0 else 0))).lineTo(ex + S(22), Y(84 - (12 if sg > 0 else 0))), hair, S(8))
        c.drawOval(skia.Rect(ex - S(17), Y(92), ex + S(17), Y(118)), P('#FFFFFF'))
        c.drawCircle(ex + S(4), Y(106), S(8.5), P('#3A2416')); c.drawCircle(ex + S(6), Y(103), S(2.8), P('#FFFFFF'))
        r.stroke(skia.Path().moveTo(ex - S(17), Y(96)).quadTo(ex, Y(88), ex + S(17), Y(96)), '#3A2416', S(3.5))
    r.stroke(skia.Path().moveTo(X(2), Y(108)).quadTo(X(-10), Y(140), X(6), Y(146)), skd, S(4))
    r.stroke(skia.Path().moveTo(X(-26), Y(160)).quadTo(X(8), Y(172), X(36), Y(152)), '#8A3E2C', S(6))
    r.stroke(skia.Path().moveTo(X(30), Y(150)).lineTo(X(40), Y(146)), '#8A3E2C', S(4))
    # arms: left hand flat on the cash, right hand raised palm-up ("trust me")
    la = skia.Path(); la.moveTo(X(-140), Y(270)); la.cubicTo(X(-200), Y(340), X(-210), Y(400), X(-150), Y(430)); la.lineTo(X(-110), Y(410)); la.cubicTo(X(-150), Y(380), X(-140), Y(330), X(-100), Y(290)); la.close()
    r.fill(la, '#34459A', suitd, 1.2)
    ra = skia.Path(); ra.moveTo(X(130), Y(260)); ra.cubicTo(X(200), Y(300), X(240), Y(280), X(250), Y(220)); ra.lineTo(X(210), Y(205)); ra.cubicTo(X(200), Y(250), X(180), Y(262), X(120), Y(230)); ra.close()
    r.fill(ra, '#34459A', suitd, 1.2)
    r.fill(rr(X(205), Y(196), X(256), Y(214), S(6)), '#F4F1EA', depth=.3)
    hand = skia.Path(); hand.addOval(skia.Rect(X(198), Y(150), X(262), Y(206)))
    for i, fx in enumerate((204, 218, 232, 246)): hand.addRRect(skia.RRect.MakeRectXY(skia.Rect(X(fx), Y(118 + abs(i - 1.5) * 6), X(fx + 13), Y(170)), S(6), S(6)))
    hand.addRRect(skia.RRect.MakeRectXY(skia.Rect(X(176), Y(160), X(206), Y(178)), S(8), S(8)))
    r.fill(hand, sk, depth=1)
    r.fill(rr(X(208), Y(200), X(250), Y(210), S(3)), BRASS, depth=.2)   # gold watch
    return (X(-150), Y(430))   # left hand position (on the cash)

def cash_stack(r, x, y, n=4, w=150, h=22, shade=1.0):
    for i in range(n):
        yy = y - i * (h + 1); band = rr(x - w / 2, yy - h, x + w / 2, yy, 5)
        r.fill(band, '#4C9A6A', '#2F6E48', .7); r.c.drawRect(skia.Rect(x - w / 2 + 3, yy - h, x + w / 2 - 3, yy - h + 5), P('#8FD3A8', a=200))
        r.fill(rect(x - 14, yy - h, x + 14, yy), '#F2E3B0', depth=0)

def office(mode='vector', actor=None):
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, mode); rnd = random.Random(21)
    # back wall + wainscot panels
    r.fill(rect(0, 0, W, 640), '#2E3770', '#20285A', 0)
    for x in range(0, W, 240): c.drawLine(x, 0, x, 640, P('#1A2150', stroke=2, a=70))
    r.fill(rect(0, 600, W, 780), '#1C2350', '#151B40', 0); c.drawRect(skia.Rect(0, 598, W, 610), P('#3A4485'))
    for x in range(30, W, 200): c.drawRect(skia.Rect(x, 630, x + 160, 760), P('#141A3C', stroke=3, a=160))
    # window with the night city
    wx0, wy0, wx1, wy1 = 130, 90, 880, 580
    r.fill(rect(wx0 - 22, wy0 - 22, wx1 + 22, wy1 + 34), '#3D3A55', '#24223A', 1.5)
    c.save(); c.clipRect(skia.Rect(wx0, wy0, wx1, wy1))
    c.drawRect(skia.Rect(wx0, wy0, wx1, wy1), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, wy0), (0, wy1)], [hx('#0C1430'), hx('#3A2E6E'), hx('#7A4A7C')], [0, .7, 1])))
    for _ in range(70): c.drawCircle(rnd.uniform(wx0, wx1), rnd.uniform(wy0, wy0 + 230), rnd.uniform(.8, 2.2), P('#FFFFFF', a=rnd.randint(90, 230)))
    r.glow(760, 170, 110, '#FFD98A', 70); c.drawCircle(760, 170, 42, P('#FFEFC8'))
    for layer, (col, base, hmin, hmax, wa) in enumerate([('#2A2C62', 600, 170, 330, 120), ('#1E1F4C', 600, 90, 250, 200)]):
        x = wx0 - 30
        while x < wx1:
            bw = rnd.uniform(50, 110); bh = rnd.uniform(hmin, hmax); r.fill(rect(x, base - bh, x + bw, base), col, depth=0)
            if layer == 1 and rnd.random() < .3: c.drawLine(x + bw / 2, base - bh, x + bw / 2, base - bh - 40, P(col, stroke=4)); c.drawCircle(x + bw / 2, base - bh - 42, 3, P('#FF6B5A'))
            for wy in range(int(base - bh + 14), base - 8, 18):
                for wx in range(int(x + 8), int(x + bw - 8), 14):
                    if rnd.random() < .38: c.drawRect(skia.Rect(wx, wy, wx + 7, wy + 9), P(WINDOW_LIT, a=wa))
            x += bw + rnd.uniform(2, 12)
    for k in range(3): c.drawPath(poly([(wx0 + 120 + k * 230, wy0), (wx0 + 200 + k * 230, wy0), (wx0 + 40 + k * 230, wy1), (wx0 - 40 + k * 230, wy1)]), P('#FFFFFF', a=14))
    c.restore()
    for x in (wx0 + (wx1 - wx0) / 3, wx0 + 2 * (wx1 - wx0) / 3): r.fill(rect(x - 7, wy0, x + 7, wy1), '#3D3A55', depth=.6)
    r.fill(rect(wx0, (wy0 + wy1) / 2 - 6, wx1, (wy0 + wy1) / 2 + 6), '#3D3A55', depth=.6)
    # curtain
    cur = skia.Path(); cur.moveTo(60, 50); cur.lineTo(200, 50); cur.cubicTo(170, 250, 220, 420, 180, 640); cur.lineTo(60, 640); cur.close(); r.fill(cur, '#7A2E3B', '#4E1A26', 1.5, vertical=False)
    for k in range(4): r.stroke(skia.Path().moveTo(80 + k * 28, 60).cubicTo(70 + k * 28, 300, 90 + k * 28, 450, 75 + k * 26, 630), '#3E1420', 3, 120)
    r.fill(rect(40, 40, 960, 56), OBJ_AMBER_B8892E, depth=.8)
    # framed licence + clock
    r.fill(rect(990, 150, 1210, 330), OBJ_AMBER_C99A3A, '#8C6420', 1.4); r.fill(rect(1006, 166, 1194, 314), '#F3EAD3', depth=0)
    text(c, 'LICENSED', 1100, 205, font('AlfaSlabOne-Regular.ttf', 26), '#3A2E1A', 'center'); text(c, 'FINANCIAL ADVISER', 1100, 232, font('SpecialElite-Regular.ttf', 17), '#3A2E1A', 'center')
    for k in range(3): c.drawLine(1030, 252 + k * 12, 1170, 252 + k * 12, P('#8C7A5A', stroke=1.5))
    c.drawCircle(1160, 290, 16, P('#C0392B')); c.drawCircle(1160, 290, 9, P('#E25B4C'))
    r.fill(skia.Path().addCircle(1330, 220, 58), '#E9E4D6', depth=1.2); c.drawCircle(1330, 220, 58, P('#5A4A2A', stroke=6))
    for k in range(12): a = k * math.pi / 6; c.drawLine(1330 + 46 * math.cos(a), 220 + 46 * math.sin(a), 1330 + 52 * math.cos(a), 220 + 52 * math.sin(a), P('#3A2E1A', stroke=3))
    c.drawLine(1330, 220, 1330, 186, P('#1A1A1A', stroke=5)); c.drawLine(1330, 220, 1356, 236, P('#1A1A1A', stroke=4))
    # bookshelf
    r.fill(rect(1460, 110, 1860, 700), '#5A3A24', '#3A2416', 1.8)
    for sy in (230, 360, 490, 620):
        r.fill(rect(1478, sy, 1842, sy + 14), '#6E4A2E', depth=.5); x = 1484
        while x < 1830:
            bw = rnd.uniform(16, 34); bh = rnd.uniform(70, 110); col = rnd.choice(['#8C2F39', '#2F5D8C', BRASS_OLD, '#3E6B4F', '#6B4E8C', '#D9CBB0', '#A0522D'])
            if rnd.random() < .12: c.save(); c.rotate(-14, x, sy); r.fill(rect(x, sy - bh, x + bw, sy), col, depth=.4); c.restore(); x += bw + 22; continue
            r.fill(rect(x, sy - bh, x + bw, sy), col, depth=.4); c.drawRect(skia.Rect(x + 3, sy - bh + 12, x + bw - 3, sy - bh + 16), P('#E8D9A0', a=150)); x += bw + 2
    r.fill(rect(1690, 520, 1790, 620), '#2B2B2B', depth=.8); c.drawCircle(1740, 570, 22, P('#9A9A9A', stroke=4)); text(c, 'SAFE', 1740, 545, font('BarlowCondensed-Bold.ttf', 18), BRASS_OLD, 'center')
    # plant
    for k in range(9):
        a = -1.9 + k * .45; lf = skia.Path(); bx, by = 1880, 720
        lf.moveTo(bx, by); lf.quadTo(bx + 90 * math.cos(a) - 30, by + 160 * math.sin(a), bx + 140 * math.cos(a), by + 200 * math.sin(a) - 40); lf.quadTo(bx + 60 * math.cos(a) + 30, by + 100 * math.sin(a), bx, by); r.fill(lf, '#3E7D55', '#25543A', .8)
    # floor
    r.fill(rect(0, 760, W, H), '#3A2A22', '#24180F', 0)
    # the adviser (behind the desk)
    hand = character(r, 960, 330, 1.0) if actor is None else (actor(c) or (810, 760))
    # desk
    top = poly([(250, 770), (1670, 770), (1800, 880), (120, 880)]); r.fill(top, '#7A4E30', '#5E3A22', 1.5)
    c.drawLine(120, 880, 1800, 880, P('#9A6A44', stroke=5))
    r.fill(rect(140, 880, 1780, H + 10), '#5A3A24', '#3A2416', 0)
    for x0 in (180, 980): r.fill(rect(x0, 910, x0 + 760, H + 10), '#4E321F', depth=0); c.drawRect(skia.Rect(x0, 910, x0 + 760, H + 10), P('#2E1C10', stroke=4, a=200))
    r.fill(rr(860, 950, 1060, 1010, 6), BRASS_OLD, '#8C6E14', .6); text(c, 'THE ADVISER', 960, 990, font('BarlowCondensed-Bold.ttf', 30), '#2E2410', 'center')
    # lamp + warm light
    r.glow(420, 800, 260, LAMP_WARM, 110, 1.3, .45)
    r.fill(rr(360, 820, 470, 836, 6), OBJ_AMBER_B8892E, depth=.8); r.stroke(skia.Path().moveTo(415, 822).lineTo(380, 700).lineTo(450, 610), OBJ_AMBER_B8892E, 9)
    shade = poly([(400, 600), (500, 600), (530, 660), (370, 660)]); r.fill(shade, '#1F6B4F', '#14483A', 1.0)
    c.drawPath(poly([(380, 660), (520, 660), (640, 830), (260, 830)]), P('#FFD58A', a=50 if mode == 'vector' else 35))
    r.glow(450, 662, 60, '#FFF0C0', 200, 1.3, .4)
    # monitor with the AI trading chart
    r.fill(rect(1390, 720, 1440, 790), '#2A2A33', depth=.8); r.fill(rr(1330, 785, 1500, 800, 5), '#2A2A33', depth=.6)
    r.fill(rr(1240, 470, 1590, 730, 14), '#1A1A22', depth=1.6); scr = skia.Rect(1256, 486, 1574, 714)
    c.drawRect(scr, P('#0E1A2E')); c.save(); c.clipRect(scr); r.glow(1415, 600, 200, '#4FA3FF', 50)
    for k in range(5): c.drawLine(1270, 520 + k * 40, 1560, 520 + k * 40, P('#28406A', stroke=1))
    pts = [(1270 + i * 14.5, 700 - (i ** 1.35) * 3.4 - rnd.uniform(0, 14)) for i in range(21)]
    ch = skia.Path(); ch.moveTo(*pts[0]); [ch.lineTo(*p) for p in pts[1:]]
    area = skia.Path(ch); area.lineTo(pts[-1][0], 700); area.lineTo(pts[0][0], 700); area.close(); c.drawPath(area, P(GOLD, a=60))
    c.drawPath(ch, P(GOLD, stroke=4)); c.drawCircle(*pts[-1], 7, P('#FFE08A')); c.restore()
    text(c, 'AI TRADING', 1270, 515, font('BarlowCondensed-Bold.ttf', 28), '#BFD7FF'); text(c, '+6.0% / MONTH', 1560, 515, font('BarlowCondensed-Bold.ttf', 28), GOLD, 'right')
    # props on the desk: cash pile, coffee, phone, papers
    for (x, y, n) in [(620, 860, 4), (790, 864, 3), (700, 830, 3)]: cash_stack(r, x, y, n)
    cash_stack(r, hand[0] + 40, hand[1] + 6, 2, 170)
    paper = poly([(1450, 830), (1640, 815), (1660, 865), (1462, 880)]); r.fill(paper, '#F3EEE2', depth=.6)
    for k in range(4): c.drawLine(1475, 838 + k * 9, 1630, 826 + k * 9, P('#8A8A9A', stroke=2))
    text(c, 'RETURNS GUARANTEED', 1470, 872, font('BarlowCondensed-Bold.ttf', 15), '#C0392B')
    r.fill(rr(1080, 832, 1180, 856, 8), '#15151C', depth=.6); c.drawRect(skia.Rect(1088, 836, 1172, 852), P('#3B6FD4', a=180))
    r.fill(rr(310, 800, 360, 862, 8), '#E9E4D6', depth=.8); c.drawOval(skia.Rect(310, 794, 360, 808), P('#4A2E1E'))
    for k in range(3): r.stroke(skia.Path().moveTo(325 + k * 10, 785).cubicTo(318 + k * 10, 770, 334 + k * 10, 760, 326 + k * 10, 745), '#FFFFFF', 3, 60)
    # finish: bottom vignette
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 520), 1150, [hx('#000000', 0), hx('#000000', 0), hx('#050818', 150)], [0, .55, 1])))
    return s

# ===================================================================================================================
def look1():
    s = office('vector'); c = s.getCanvas(); label(c, '1  FLAT VECTOR + SOFT SHADING'); save_img(s.makeImageSnapshot(), 1)

def look4():
    s = office('paper'); c = s.getCanvas()
    g = np.random.default_rng(3).normal(0, 1, (H // 2, W // 2)); g = np.kron(g, np.ones((2, 2)))[:H, :W]
    fib = (np.clip(g * 18 + 128, 0, 255)).astype(np.uint8); rgba = np.dstack([fib, fib, fib, np.full_like(fib, 90)]).copy()
    p = skia.Paint(BlendMode=skia.BlendMode.kOverlay); c.drawImage(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType), 0, 0, skia.SamplingOptions(), p)
    label(c, '4  PAPERCUT LAYERS'); save_img(s.makeImageSnapshot(), 4)

def look3():
    """Engraving: the same scene's light/dark turned into banknote-style line engraving by a rule (line width = darkness)."""
    rgb = to_np(office('vector')); L = (rgb @ np.array([.299, .587, .114])) / 255.0
    lo, hi = np.percentile(L, 3), np.percentile(L, 99.5); L = np.clip((L - lo) / (hi - lo), 0, 1) ** .55                                   # stretch the dark night scene so mid-tones engrave
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); per = 6.0
    v1 = (yy + 4 * np.sin(xx / 70) + 2 * np.sin(xx / 23)) / per; d1 = np.abs((v1 % 1) - .5) * 2          # wavy horizontal lines
    v2 = (xx * .7 + yy * .7) / per; d2 = np.abs((v2 % 1) - .5) * 2                                        # 45-degree cross-hatch
    v3 = (xx * .7 - yy * .7) / (per * .9); d3 = np.abs((v3 % 1) - .5) * 2
    dark = 1 - L
    ink = (d1 < dark * 1.05) | ((d2 < (dark - .45) * 1.6) & (dark > .45)) | ((d3 < (dark - .7) * 2.2) & (dark > .7))
    gx = np.abs(np.diff(L, axis=1, append=L[:, -1:])); gy = np.abs(np.diff(L, axis=0, append=L[-1:, :])); ink |= (gx + gy) > .22   # crisp outlines
    paper = np.array([239, 230, 207], np.float32); inkc = np.array([30, 42, 34], np.float32)
    rng = np.random.default_rng(5); out = np.where(ink[..., None], inkc, paper) + rng.normal(0, 5, (H, W, 1))
    # keep only the money accents in colour (gold screen line, cash) - a "one spot colour" banknote touch
    gold = (rgb[..., 0] > 200) & (rgb[..., 1] > 130) & (rgb[..., 2] < 90); out[gold] = [200, 140, 30]
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawImage(from_np(out), 0, 0)
    for k, w in ((0, 5), (14, 2)): c.drawRect(skia.Rect(18 + k, 18 + k, W - 18 - k, H - 18 - k), P('#1E2A22', stroke=w))
    label(c, '3  ENGRAVING / BANKNOTE'); save_img(s.makeImageSnapshot(), 3)

def look5():
    """Pixel art: the scene on a 384x216 grid, limited palette, dark pixel outlines, scaled up with hard edges."""
    rgb = to_np(office('vector')); k = 5; small = rgb.reshape(H // k, k, W // k, k, 3).mean(axis=(1, 3))
    pal = np.array([[12, 16, 40], [24, 30, 70], [40, 48, 104], [62, 70, 140], [100, 92, 170], [150, 110, 160], [122, 74, 124], [60, 30, 40], [122, 46, 59],
                    [58, 40, 30], [94, 58, 34], [122, 78, 48], [160, 110, 70], [240, 194, 156], [201, 142, 104], [44, 58, 122], [255, 200, 92], [252, 163, 17],
                    [255, 239, 200], [243, 238, 226], [76, 154, 106], [47, 110, 72], [143, 211, 168], [190, 215, 255], [79, 163, 255], [26, 26, 34], [200, 60, 50], [233, 228, 214]], np.float32)
    d = ((small[:, :, None, :] - pal[None, None]) ** 2).sum(-1); q = pal[d.argmin(-1)]
    lum = q @ np.array([.299, .587, .114]); edge = np.zeros_like(lum, bool)
    edge[:, 1:] |= (lum[:, 1:] - lum[:, :-1]) < -45; edge[1:, :] |= (lum[1:, :] - lum[:-1, :]) < -45
    q[edge] = q[edge] * .45
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawImageRect(from_np(q), skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kNearest))
    label(c, '5  PIXEL ART'); save_img(s.makeImageSnapshot(), 5)

# ===================================================================================================================
def look2():
    """Isometric diorama: the office as a cut-away room seen from above at 30 degrees, with the city outside."""
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(8)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [hx('#0F1533'), hx('#262E63')])))
    k = 74; ox, oy = 940, 250
    def I(x, y, z): return (ox + (x - y) * k * .866, oy + (x + y) * k * .5 - z * k)
    def box(x, y, z, w, d, h, top, left, right, dep=0):
        r.fill(poly([I(x, y + d, z), I(x + w, y + d, z), I(x + w, y + d, z + h), I(x, y + d, z + h)]), left, depth=dep)
        r.fill(poly([I(x + w, y, z), I(x + w, y + d, z), I(x + w, y + d, z + h), I(x + w, y, z + h)]), right, depth=dep)
        r.fill(poly([I(x, y, z + h), I(x + w, y, z + h), I(x + w, y + d, z + h), I(x, y + d, z + h)]), top, depth=dep)
    # room: floor slab + two walls
    box(0, 0, -.3, 8, 7, .3, '#6B4A33', '#4A3020', '#3A2418')
    for i in range(8):   # floor planks
        c.drawLine(*I(i, 0, 0), *I(i, 7, 0), P('#5A3C28', stroke=2))
    r.fill(poly([I(1.5, 2, 0), I(5.5, 2, 0), I(5.5, 5.5, 0), I(1.5, 5.5, 0)]), '#7A2E3B', depth=0)   # rug
    r.fill(poly([I(1.8, 2.3, 0), I(5.2, 2.3, 0), I(5.2, 5.2, 0), I(1.8, 5.2, 0)]), '#8E3A48', depth=0)
    # back-left wall (along x at y=0) with the big window
    r.fill(poly([I(0, 0, 0), I(8, 0, 0), I(8, 0, 4), I(0, 0, 4)]), '#3A4485', '#2B3366', 0)
    win = poly([I(1, 0, 1.2), I(6.6, 0, 1.2), I(6.6, 0, 3.6), I(1, 0, 3.6)])
    c.drawPath(win, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([I(3, 0, 3.6), I(3, 0, 1.2)], [hx('#0E1636'), hx('#5A3A78')])))
    c.save(); c.clipPath(win, doAntiAlias=True)
    for _ in range(30): px, py = I(rnd.uniform(1, 6.6), 0, rnd.uniform(2.6, 3.6)); c.drawCircle(px, py, rnd.uniform(1, 2), P('#FFFFFF', a=180))
    x = 1
    while x < 6.6:
        bw = rnd.uniform(.3, .6); bh = rnd.uniform(.4, 1.6); r.fill(poly([I(x, 0, 1.2), I(x + bw, 0, 1.2), I(x + bw, 0, 1.2 + bh), I(x, 0, 1.2 + bh)]), '#20245A', depth=0)
        for zz in np.arange(1.3, 1.2 + bh - .1, .16):
            for xx in np.arange(x + .06, x + bw - .06, .12):
                if rnd.random() < .4: c.drawPath(poly([I(xx, 0, zz), I(xx + .06, 0, zz), I(xx + .06, 0, zz + .08), I(xx, 0, zz + .08)]), P(WINDOW_LIT, a=200))
        x += bw + .04
    mx, my = I(5.6, 0, 3.2); c.drawCircle(mx, my, 22, P('#FFEFC8')); r.glow(mx, my, 70, '#FFD98A', 60)
    c.restore()
    for xx in (2.87, 4.73): r.fill(poly([I(xx - .05, 0, 1.2), I(xx + .05, 0, 1.2), I(xx + .05, 0, 3.6), I(xx - .05, 0, 3.6)]), '#2A2840', depth=0)
    r.fill(poly([I(.9, 0, 1.1), I(6.7, 0, 1.1), I(6.7, .25, 1.1), I(.9, .25, 1.1)]), '#4A4470', depth=0)
    # back-right wall (along y at x=8) with shelf, licence, safe
    r.fill(poly([I(8, 0, 0), I(8, 7, 0), I(8, 7, 4), I(8, 0, 4)]), '#2B3366', '#222A55', 0)
    def wall_r(y0, z0, y1, z1, col): r.fill(poly([I(8, y0, z0), I(8, y1, z0), I(8, y1, z1), I(8, y0, z1)]), col, depth=0)
    wall_r(.6, 2.3, 1.9, 3.3, OBJ_AMBER_C99A3A); wall_r(.7, 2.4, 1.8, 3.2, '#F3EAD3')
    for zz in (2.6, 2.8, 3.0): c.drawLine(*I(8, .85, zz), *I(8, 1.65, zz), P('#8C7A5A', stroke=2))
    for sh in range(4):
        z = .1 + sh * .9; box(7.55, 2.6, z, .45, 3.6, .08, '#6E4A2E', '#5A3A24', '#4A2E1C')
        yy = 2.7
        while yy < 6.1 and sh < 3:
            bw = rnd.uniform(.12, .24); col = rnd.choice(['#8C2F39', '#2F5D8C', BRASS_OLD, '#3E6B4F', '#6B4E8C', '#D9CBB0'])
            box(7.62, yy, z + .08, .36, bw, rnd.uniform(.45, .7), col, col, col); yy += bw + .02
    box(7.3, 6.2, 0, .7, .7, .9, '#3A3A3A', '#2B2B2B', '#1E1E1E')
    # chair + seated man (drawn first: the desk sits in front of him)
    box(3.4, 1.6, 0, 1.2, 1.2, .6, '#2A2A33', '#1E1E26', '#16161C'); box(3.4, 1.6, .6, 1.2, .25, 1.5, '#2A2A33', '#1E1E26', '#16161C')
    px, py = I(4.0, 2.4, 1.0); sc_ = .42; character(r, px, py - 400 * sc_, sc_)
    box(3.0, 3.2, 0, .12, 2.6, 1.0, '#4E321F', '#4E321F', '#3A2416'); box(4.9, 3.2, 0, .12, 2.6, 1.0, '#4E321F', '#4E321F', '#3A2416')
    box(2.4, 3.0, 1.0, 3.2, 3.0, .14, '#8A5A38', '#6A4228', '#5A3620')
    box(4.4, 3.4, 1.14, .5, .1, .1, '#1A1A22', '#1A1A22', '#1A1A22')
    m0 = [I(3.6, 3.5, 1.3), I(5.2, 3.5, 1.3), I(5.2, 3.5, 2.2), I(3.6, 3.5, 2.2)]; r.fill(poly(m0), '#15151C', depth=0)
    sc = [I(3.68, 3.52, 1.36), I(5.12, 3.52, 1.36), I(5.12, 3.52, 2.14), I(3.68, 3.52, 2.14)]; r.fill(poly(sc), '#0E1A2E', depth=0)
    pts = [I(3.75 + i * .07, 3.53, 1.45 + (i ** 1.3) * .022) for i in range(20)]; ch = skia.Path(); ch.moveTo(*pts[0]); [ch.lineTo(*p) for p in pts[1:]]; c.drawPath(ch, P(GOLD, stroke=3))
    r.glow(*I(4.4, 3.6, 1.7), 120, '#4FA3FF', 50)
    for (x, y, n) in [(2.7, 5.2, 4), (3.3, 5.4, 3), (2.8, 4.6, 2)]:
        for i in range(n): box(x, y, 1.14 + i * .07, .5, .25, .065, '#5DAA78', '#3E7D55', '#2F6E48')
    # lamp
    box(2.6, 3.3, 1.14, .25, .25, .05, OBJ_AMBER_B8892E, '#8C6420', '#6E4E18'); c.drawLine(*I(2.72, 3.42, 1.19), *I(2.72, 3.42, 1.9), P(OBJ_AMBER_B8892E, stroke=5))
    box(2.5, 3.3, 1.85, .45, .45, .2, '#1F6B4F', '#1F6B4F', '#14483A'); r.glow(*I(2.72, 3.6, 1.2), 200, LAMP_WARM, 100, 1.2, .6)
    # plant
    box(.4, 5.8, 0, .6, .6, .5, '#B85C3A', '#8C4028', '#6E3020')
    for kk in range(10):
        bx, by = I(.7, 6.1, .5); a = -2.6 + kk * .52; lf = skia.Path(); lf.moveTo(bx, by); lf.quadTo(bx + 60 * math.cos(a), by - 90 + 30 * math.sin(a), bx + 90 * math.cos(a), by - 70 + 50 * math.sin(a)); lf.quadTo(bx + 30 * math.cos(a), by - 30, bx, by); r.fill(lf, '#3E7D55', depth=0)
    label(c, '2  ISOMETRIC DIORAMA'); save_img(s.makeImageSnapshot(), 2)

# ===================================================================================================================
def look6():
    """Low-poly 3D: a real 3D room (camera, perspective, a warm point light + cool screen light), flat-shaded faces."""
    s = skia.Surface(W, H); c = s.getCanvas(); rnd = random.Random(4)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [hx('#0C1230'), hx('#3A2E6E')])))
    cam = np.array([6.8, -4.6, 4.0]); tgt = np.array([4.0, 4.0, 1.5]); f = 1250
    fwd = (tgt - cam) / np.linalg.norm(tgt - cam); right = np.cross(fwd, [0, 0, 1]); right /= np.linalg.norm(right); up = np.cross(right, fwd)
    lamps = [(np.array([2.6, 3.4, 2.2]), np.array([1.0, .78, .45]), 9.0), (np.array([4.6, 3.3, 1.8]), np.array([.35, .6, 1.0]), 3.0), (np.array([4, -6, 9]), np.array([.35, .4, .7]), 60.0)]
    def proj(p): v = p - cam; z = v @ fwd; return (W / 2 + f * (v @ right) / z, H / 2 - f * (v @ up) / z)
    faces = []
    def shade(ctr, n, rgb, emis):
        if emis: return tuple(int(v) for v in rgb)
        lit = np.array([.12, .13, .22])
        for lp, lc, pw in lamps:
            d = lp - ctr; dist = np.linalg.norm(d); lit = lit + lc * max(0, np.dot(n, d / dist)) * pw / (1 + dist * dist)
        return tuple(int(min(255, ch * l)) for ch, l in zip(rgb, lit))
    def quad(pts, rgb, emis=False, two=False):
        pts = [np.array(p, float) for p in pts]; n = np.cross(pts[1] - pts[0], pts[2] - pts[0]); n /= np.linalg.norm(n); ctr = sum(pts) / len(pts)
        if np.dot(n, cam - ctr) <= 0:
            if not two: return
            n = -n
        faces.append((np.linalg.norm(ctr - cam), [proj(p) for p in pts], shade(ctr, n, rgb, emis)))
    def box(x, y, z, w, d, h, rgb, emis=False):
        v = [(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z), (x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)]
        for idx in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)): quad([v[i] for i in idx], rgb, emis)
    # room: floor, back wall (y=7) with window opening, left wall (x=0)
    for i in range(8):
        for j in range(7): quad([(i, j, 0), (i + 1, j, 0), (i + 1, j + 1, 0), (i, j + 1, 0)], (150, 100, 66) if (i + j) % 2 else (140, 92, 60))
    quad([(0, 7, 0), (8, 7, 0), (8, 7, 1.1), (0, 7, 1.1)], (70, 80, 150), two=True); quad([(0, 7, 3.6), (8, 7, 3.6), (8, 7, 4.5), (0, 7, 4.5)], (70, 80, 150), two=True)
    quad([(0, 7, 1.1), (1, 7, 1.1), (1, 7, 3.6), (0, 7, 3.6)], (70, 80, 150), two=True); quad([(6.6, 7, 1.1), (8, 7, 1.1), (8, 7, 3.6), (6.6, 7, 3.6)], (70, 80, 150), two=True)
    quad([(0, 0, 0), (0, 7, 0), (0, 7, 4.5), (0, 0, 4.5)], (60, 68, 130), two=True)
    for x in (2.87, 4.73): box(x - .05, 6.95, 1.1, .1, .1, 2.5, (60, 56, 80))
    # city outside the window (boxes far behind y=7, glowing windows as emissive tiles)
    for _ in range(40):
        x, y = rnd.uniform(-4, 12), rnd.uniform(10, 24); h = rnd.uniform(2, 9); box(x, y, -2, rnd.uniform(1, 2), 1.2, h, (60, 64, 130), emis=True)
        for zz in np.arange(-1.5, -2 + h - .4, .7):
            if rnd.random() < .5: quad([(x + .3, y - .01, zz), (x + .7, y - .01, zz), (x + .7, y - .01, zz + .35), (x + .3, y - .01, zz + .35)], (255, 200, 92), emis=True)
    # desk, chair, monitor (emissive screen), cash, lamp, shelf, safe, plant
    box(2.4, 3.0, 1.0, 3.2, 1.6, .12, (160, 104, 66)); box(2.5, 3.1, 0, .12, 1.4, 1.0, (120, 78, 50)); box(5.38, 3.1, 0, .12, 1.4, 1.0, (120, 78, 50))
    box(2.6, 4.45, .1, 2.8, .05, .85, (110, 70, 44))
    box(3.6, 5.0, 0, 1.0, 1.0, .55, (44, 44, 56)); box(3.6, 5.85, .55, 1.0, .18, 1.4, (44, 44, 56))
    box(4.3, 3.3, 1.12, .9, .06, .55, (25, 25, 32)); quad([(4.33, 3.29, 1.16), (5.17, 3.29, 1.16), (5.17, 3.29, 1.63), (4.33, 3.29, 1.63)], (60, 140, 230), emis=True)
    for i, (x, y) in enumerate([(2.7, 3.2), (3.1, 3.3), (2.9, 3.6)]):
        for kk in range(3 - i % 2): box(x, y, 1.12 + kk * .07, .38, .2, .065, (80, 160, 108))
    box(2.6, 3.9, 1.12, .2, .2, .05, (200, 150, 60)); box(2.67, 3.97, 1.17, .06, .06, .7, (200, 150, 60)); box(2.45, 3.8, 1.85, .5, .5, .22, (40, 120, 90))
    box(7.4, 1.5, 0, .5, 3.0, 3.2, (100, 66, 40))
    for sh in range(4):
        z = .3 + sh * .75; yy = 1.6
        while yy < 4.4:
            bw = rnd.uniform(.12, .25); box(7.3, yy, z, .4, bw, rnd.uniform(.4, .6), rnd.choice([(150, 50, 60), (50, 95, 150), (200, 160, 40), (60, 110, 80)])); yy += bw + .03
    box(6.6, 5.8, 0, .7, .7, .9, (50, 50, 55))
    box(.5, 1.0, 0, .6, .6, .5, (180, 90, 60))
    for kk in range(6): a = kk * math.pi / 3; quad([(.8, 1.3, .5), (.8 + .55 * math.cos(a), 1.3 + .55 * math.sin(a), 1.2), (.8 + .4 * math.cos(a + .5), 1.3 + .4 * math.sin(a + .5), 1.5)], (60, 130, 85), two=True)
    # the adviser, low-poly (boxes + a faceted head)
    box(3.8, 5.0, .55, .6, .4, .9, (50, 66, 150)); box(3.7, 4.95, 1.2, .8, .5, .35, (50, 66, 150))
    box(4.02, 5.0, 1.55, .16, .16, .12, (230, 180, 140)); box(3.88, 4.98, 1.66, .44, .44, .5, (240, 196, 160)); box(3.86, 4.96, 2.08, .48, .48, .14, (60, 38, 26))
    box(4.06, 4.94, 1.1, .08, .02, .4, (230, 160, 60))
    box(3.55, 4.6, 1.15, .2, .55, .14, (50, 66, 150)); box(4.45, 4.6, 1.15, .2, .55, .14, (50, 66, 150))
    for _, pts, rgb in sorted(faces, key=lambda t: -t[0]):
        p = poly(pts); c.drawPath(p, P(skia.Color(*rgb))); c.drawPath(p, P(skia.Color(0, 0, 0, 35), stroke=1))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 560), 1150, [hx('#000000', 0), hx('#000000', 0), hx('#050818', 160)], [0, .55, 1])))
    label(c, '6  LOW-POLY 3D'); save_img(s.makeImageSnapshot(), 6)

# ===================================================================================================================
def look7():
    """Blueprint / infographic: the same office as a technical drawing, plus the money-flow diagram it hides."""
    s = skia.Surface(W, H); c = s.getCanvas(); BL, LN, OR = '#123A73', '#DCEBFF', '#FFB37A'
    c.clear(hx(BL))
    for x in range(0, W, 30): c.drawLine(x, 0, x, H, P(LN, stroke=1, a=28 if x % 150 else 70))
    for y in range(0, H, 30): c.drawLine(0, y, W, y, P(LN, stroke=1, a=28 if y % 150 else 70))
    lab = font('BarlowCondensed-SemiBold.ttf', 26); mono = font('SpecialElite-Regular.ttf', 21); big = font('BarlowCondensed-Bold.ttf', 34)
    L = lambda *a, w=2.5, col=LN: c.drawLine(*a, P(col, stroke=w))
    def box(x0, y0, x1, y1, w=2.5, col=LN): c.drawRect(skia.Rect(x0, y0, x1, y1), P(col, stroke=w))
    def dim(x0, y0, x1, y1, t):
        L(x0, y0, x1, y1, w=1.5); a = math.atan2(y1 - y0, x1 - x0)
        for (px, py, s_) in ((x0, y0, 1), (x1, y1, -1)): c.drawPath(poly([(px, py), (px + s_ * 14 * math.cos(a - .3), py + s_ * 14 * math.sin(a - .3)), (px + s_ * 14 * math.cos(a + .3), py + s_ * 14 * math.sin(a + .3))]), P(LN))
        c.save(); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(math.degrees(a)); text(c, t, 0, -8, mono, LN, 'center'); c.restore()
    # floor plan (left)
    text(c, 'FLOOR PLAN  -  OFFICE 4B', 110, 160, big, LN)
    box(110, 190, 830, 700, 5)
    L(110, 190, 830, 190, w=10); [L(x, 186, x + 160, 186, w=4, col='#9EC5FF') for x in (200, 420)]; text(c, 'WINDOW', 470, 225, mono, LN, 'center')
    box(330, 380, 610, 520); text(c, 'DESK', 470, 458, lab, LN, 'center')
    c.drawCircle(470, 580, 46, P(LN, stroke=2.5)); text(c, 'CHAIR', 470, 588, mono, LN, 'center')
    box(760, 260, 820, 620); text(c, 'SHELF', 790, 440, mono, LN, 'center') if False else None
    c.save(); c.rotate(-90, 795, 440); text(c, 'BOOKSHELF', 795, 448, mono, LN, 'center'); c.restore()
    box(700, 620, 800, 690, 2.5, OR); text(c, 'SAFE', 750, 663, lab, OR, 'center')
    box(360, 395, 430, 430, 2, OR); text(c, '$', 395, 424, lab, OR, 'center')
    box(520, 395, 590, 425, 2); text(c, 'PC', 555, 418, mono, LN, 'center')
    c.drawArc(skia.Rect(110 - 120, 580, 110 + 120, 820), -90, 90, True, P(LN, stroke=1.5)); L(110, 580, 110, 700, w=6, col=BL)
    dim(110, 740, 830, 740, '24 FT'); dim(70, 190, 70, 700, '18 FT')
    for (x, y, t) in ((330, 360, 'A'), (760, 240, 'B'), (700, 600, 'C')):
        c.drawCircle(x, y, 16, P(BL)); c.drawCircle(x, y, 16, P(LN, stroke=2)); text(c, t, x, y + 8, lab, LN, 'center')
    text(c, 'A  "AI trading" desk   B  license on the wall   C  where the money went', 110, 800, mono, LN)
    # money flow (right)
    text(c, 'WHERE THE MONEY WENT', 1010, 160, big, LN)
    def node(x, y, w, t1, t2, col=LN):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - 50, x + w / 2, y + 50), 10, 10), P(BL)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - 50, x + w / 2, y + 50), 10, 10), P(col, stroke=3))
        text(c, t1, x, y - 6, lab, col, 'center'); text(c, t2, x, y + 26, mono, col, 'center')
    def arrow(pts, col=LN, t='', tp=None, dash=False):
        p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; pt = P(col, stroke=3)
        if dash: pt.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawPath(p, pt); (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0)
        c.drawPath(poly([(x1, y1), (x1 - 20 * math.cos(a - .4), y1 - 20 * math.sin(a - .4)), (x1 - 20 * math.cos(a + .4), y1 - 20 * math.sin(a + .4))]), P(col))
        if t: text(c, t, *(tp or ((x0 + x1) / 2 + 12, (y0 + y1) / 2)), mono, col)
    node(1400, 250, 330, 'INVESTORS', 'money in')
    node(1400, 470, 330, 'THE "AI" FUND', 'trading? (check below)', OR)
    node(1160, 700, 280, 'OLDER INVESTORS', 'paid "returns"'); node(1640, 700, 280, 'THE FOUNDERS', 'personal spending', OR)
    arrow([(1400, 300), (1400, 418)], t='deposits'); arrow([(1330, 520), (1200, 648)]); arrow([(1470, 520), (1600, 648)], OR)
    arrow([(1020, 700), (980, 700), (980, 250), (1233, 250)], t='"6% a month"', tp=(990, 470), dash=True)
    # trading activity "chart" - flat line
    box(1040, 800, 1760, 1010, 2); text(c, 'REAL TRADING ACTIVITY (ILLUSTRATIVE)', 1060, 835, mono, LN)
    L(1070, 980, 1740, 980, w=1.5); L(1070, 850, 1070, 980, w=1.5)
    p = skia.Path(); p.moveTo(1070, 960); [p.lineTo(1070 + i * 33, 960 - (i ** 1.4) * 1.6) for i in range(21)]; c.drawPath(p, P('#9EC5FF', stroke=3, a=120))
    text(c, 'promised', 1640, 900, mono, '#9EC5FF')
    L(1070, 972, 1740, 970, w=4, col=OR); text(c, 'actual', 1660, 960, mono, OR)
    box(1520, 1030, 1880, 1070, 2); text(c, 'SHEET 07  /  DRAWN IN CODE', 1700, 1058, mono, LN, 'center')
    label(c, '7  BLUEPRINT / INFOGRAPHIC'); save_img(s.makeImageSnapshot(), 7)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 8): globals()[f'look{n}']()
