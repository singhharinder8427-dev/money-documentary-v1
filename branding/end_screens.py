"""Dirty Dollar - CHANNEL end screens (10 s), one style to lock for every video (owner, 2 Dec 2026).
Fixed layout so YouTube Studio elements always land in the same place: ONE 'watch next' video LEFT (960x540, 16:9) +
the subscribe circle RIGHT. Both slots stay empty; YouTube puts the real elements on top. Brand: navy + gold, the
Dirty Dollar coin, dotted print background, Alfa Slab / Barlow. draw_<x>(c, t) is animated (t = seconds into the 10 s).
Run: python branding/end_screens.py -> branding/end_screen_<a|b|c>.png (frame at t = 3 s)"""
import sys, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from make_branding import dotted_bg, coin
from engine.core import NAVY, GOLD, WHITE, F_TITLE, F_LABEL
from engine.kit import fp, ink, circ, rect, ease, ease_out, K, lerp, pop
from engine.core import GOLD_DEEP  # theme colours (owner, 4 Dec 2026)
W, H = 1920, 1080
VIDEO = (130, 300, 1090, 840)        # 16:9 'watch next' slot (YouTube: one video element)
SUB = (1490, 570, 150)               # subscribe circle (YouTube: subscribe element)
_BG = {}
def _bg(key, **kw):
    if key not in _BG: _BG[key] = dotted_bg(W, H, **kw)
    return _BG[key]
def _text(c, s, x, y, size, col, font=F_TITLE, align='center', a=255):
    f = skia.Font(font, size); w = f.measureText(s); x = x - w / 2 if align == 'center' else x
    c.drawString(s, x, y, f, fp(col, a))
def _wordmark(c, x, y, size, a=255):
    f = skia.Font(F_TITLE, size); w1 = f.measureText('DIRTY '); w = w1 + f.measureText('DOLLAR')
    c.drawString('DIRTY ', x - w / 2, y, f, fp(WHITE, a)); c.drawString('DOLLAR', x - w / 2 + w1, y, f, fp(GOLD, a))
def _slots(c, t, frame=GOLD, label='WATCH NEXT', sub_label_y=None):
    x0, y0, x1, y1 = VIDEO; k = ease_out(K(t, .2, .6)); yo = (1 - k) * 40
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 10, y0 + 14 + yo, x1 + 10, y1 + 14 + yo), 20, 20), fp((0, 0, 0), int(110 * k), blur=14))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0 + yo, x1, y1 + yo), 20, 20), fp('#0B1230', int(200 * k)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0 + yo, x1, y1 + yo), 20, 20), ink(8, frame, int(255 * k)))
    _text(c, label, (x0 + x1) / 2, y0 - 28 + yo, 46, WHITE, F_LABEL, a=int(255 * k))
    x, y, r = SUB; kk = pop(K(t, .6, .5))
    if kk > 0:
        c.save(); c.translate(x, y); c.scale(kk, kk)
        c.drawCircle(0, 0, r + 26, fp(GOLD, 40, blur=24)); c.drawCircle(0, 0, r + 12, ink(10, GOLD))
        for i in range(48): a = i / 48 * 2 * math.pi + t * .25; c.drawLine(math.cos(a) * (r + 20), math.sin(a) * (r + 20), math.cos(a) * (r + 30), math.sin(a) * (r + 30), ink(3, GOLD_DEEP))
        c.restore()
        _text(c, 'SUBSCRIBE', x, sub_label_y or (y + r + 86), 52, GOLD, a=int(255 * min(kk, 1)))

# ------------------------------------------------------------------ A  THE COIN (logo on the print background)
def draw_a(c, t):
    c.drawImage(_bg('a'), 0, 0)
    k = ease_out(K(t, 0, .6)); s = .9 + .1 * k
    # spinning brand coin above the wordmark, top centre (between the two slots)
    c.save(); c.translate(1490, 140); sx = abs(math.cos(t * 1.2)) * .85 + .15; c.scale(sx * s, s); coin(c, 0, 0, 66); c.restore()
    _wordmark(c, 1490, 268, 58, int(255 * k))
    _text(c, 'True money stories', 1490, 312, 32, '#9DB0DA', F_LABEL, a=int(255 * k))
    rnd = random.Random(3); c.save(); c.clipRect(skia.Rect(*VIDEO), skia.ClipOp.kDifference); c.clipRect(skia.Rect(SUB[0] - 200, SUB[1] - 200, SUB[0] + 200, SUB[1] + 200), skia.ClipOp.kDifference)
    for i in range(14):   # a few gold coins drifting down behind everything
        x = rnd.uniform(40, W - 40); sp = rnd.uniform(40, 90); y = (rnd.uniform(0, H) + t * sp) % (H + 120) - 60
        c.save(); c.translate(x, y); c.scale(abs(math.cos(t * 2 + i)) * .8 + .2, 1); circ(c, 0, 0, 14, GOLD, 3, v=GOLD_DEEP); c.restore()
    c.restore(); _slots(c, t)

# ------------------------------------------------------------------ B  THE VAULT (money behind a vault door)
def draw_b(c, t):
    c.drawImage(_bg('b', centre=(40, 58, 104), edge=(8, 14, 34)), 0, 0)
    # big vault door on the right, the subscribe circle sits in its centre (the wheel)
    x, y, r = SUB
    c.drawCircle(x + 10, y + 14, 330, fp((0, 0, 0), 120, blur=20)); circ(c, x, y, 330, '#3A4466', 10, v='#0B1230')
    circ(c, x, y, 300, '#4A5680', 6, v='#0B1230')
    for i in range(12):   # bolts
        a = i / 12 * 2 * math.pi; circ(c, x + math.cos(a) * 270, y + math.sin(a) * 270, 13, '#9DB0DA', 3, v='#0B1230')
    for i in range(6):    # turning wheel spokes around the subscribe circle
        a = i / 6 * 2 * math.pi + ease(K(t, .2, 1.6)) * math.pi; c.drawLine(x + math.cos(a) * 180, y + math.sin(a) * 180, x + math.cos(a) * 250, y + math.sin(a) * 250, ink(16, GOLD))
    circ(c, x, y, 172, '#0B1230', 6, v=GOLD)
    # gold bars stacked under the video slot
    for row in range(2):
        for i in range(6 - row):
            bx = 210 + i * 140 + row * 70; by = 960 - row * 46
            c.drawPath(skia.Path().addPoly([(bx, by), (bx + 120, by), (bx + 104, by - 40), (bx + 16, by - 40)], True), fp(GOLD)); c.drawPath(skia.Path().addPoly([(bx, by), (bx + 120, by), (bx + 104, by - 40), (bx + 16, by - 40)], True), ink(3, GOLD_DEEP))
    _wordmark(c, 610, 140, 64, int(255 * ease_out(K(t, 0, .6)))); _text(c, 'True money stories', 610, 194, 32, '#9DB0DA', F_LABEL)
    _slots(c, t, sub_label_y=SUB[1] + 400)

# ------------------------------------------------------------------ C  THE CASE FILE (detective board)
def draw_c(c, t):
    c.drawImage(_bg('c', centre=(46, 52, 96), edge=(10, 14, 36)), 0, 0)
    # cork board behind the video slot, red strings to the subscribe 'seal'
    rect(c, 70, 230, 1150, 1010, '#8A5E3A', 10, r=14, v='#3A2416'); rect(c, 92, 252, 1128, 988, '#B08050', 0, r=8)
    rnd = random.Random(5)
    for _ in range(900): c.drawCircle(rnd.uniform(92, 1128), rnd.uniform(252, 988), rnd.uniform(.8, 2.2), fp('#8A5E3A', 140))
    for (px, py, rot) in ((150, 900, -8), (1000, 930, 6)):   # sticky notes
        c.save(); c.rotate(rot, px, py); rect(c, px - 60, py - 50, px + 60, py + 50, GOLD, 3, r=4); c.restore()
    x, y, r = SUB; k = ease(K(t, 1.0, 1.0))
    for (sx, sy) in ((1090, 300), (1090, 840)):
        c.drawLine(sx, sy, lerp(sx, x - r * .7, k), lerp(sy, y + (-r * .7 if sy < 500 else r * .7), k), ink(4, '#C0392B'))
        circ(c, sx, sy, 12, '#C0392B', 3, v='#5A1A12')
    _text(c, 'CASE CLOSED?', 610, 150, 62, WHITE); _wordmark(c, 1490, 150, 54)
    _slots(c, t, label='NEXT CASE')

if __name__ == '__main__':
    for k, fn in (('a', draw_a), ('b', draw_b), ('c', draw_c)):
        s = skia.Surface(W, H); fn(s.getCanvas(), 3.0); s.makeImageSnapshot().save(str(HERE / f'end_screen_{k}.png'), skia.kPNG); print('saved', k)
