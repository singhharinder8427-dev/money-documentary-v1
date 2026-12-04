"""Background life in the flat-vector look (owner, 1 Dec 2026): small moving details behind the characters.
Every function draws ONE element at time t (seconds) so it moves when called each frame: f(r, x, y, s, t, ...).
r = detailed.R renderer ('vector'). Groups: STREET, PEOPLE + VEHICLES, ROOFTOPS + SKY, NATURE + SEASONS, INDOOR."""
import math, random, sys, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import P, hx, poly, rr, rect, text, font, shadow, CAST
from engine import kit
from engine.core import BRASS_OLD, BULB, GOLD, OBJ_AMBER_D9A810, OBJ_AMBER_F39A3A, WARM_YELLOW  # theme colours (owner, 4 Dec 2026)

def _path(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p

# =============================================================== STREET
def lamp_post(r, x, y, s=1.0, t=0, lit=True, style='modern'):
    c = r.c; c.drawLine(x, y, x, y - 300 * s, P('#2B2E44', stroke=10 * s))
    if style == 'classic':
        r.fill(rr(x - 18 * s, y - 360 * s, x + 18 * s, y - 300 * s, 6 * s), '#FFE2A0' if lit else '#8A90A8', GOLD if lit else '#5A6078', .4)
        r.fill(_path([(x - 26 * s, y - 360 * s), (x + 26 * s, y - 360 * s), (x, y - 384 * s)]), '#2B2E44', depth=0)
        if lit: r.glow(x, y - 330 * s, 90 * s, '#FFD27A', int(110 + 10 * math.sin(t * 3)))
    else:
        c.drawLine(x, y - 300 * s, x + 50 * s, y - 310 * s, P('#2B2E44', stroke=8 * s)); r.fill(rr(x + 30 * s, y - 318 * s, x + 84 * s, y - 300 * s, 6 * s), GOLD if lit else '#8A90A8', depth=0)
        if lit: r.glow(x + 57 * s, y - 296 * s, 110 * s, '#FFD27A', 110); c.drawPath(_path([(x + 34 * s, y - 300 * s), (x + 80 * s, y - 300 * s), (x + 160 * s, y), (x - 40 * s, y)]), P('#FFD58A', a=26))
def utility_pole(r, x, y, s=1.0):
    c = r.c; c.drawLine(x, y, x, y - 420 * s, P('#6E4A2E', stroke=12 * s))
    for k, w in ((0, 70), (1, 50)): c.drawLine(x - w * s, y - (390 - k * 40) * s, x + w * s, y - (390 - k * 40) * s, P('#5A3A24', stroke=8 * s))
    for k in (-1, 1): c.drawCircle(x + k * 60 * s, y - 396 * s, 5 * s, P('#9FC8F0'))
    return [(x - 60 * s, y - 392 * s), (x + 60 * s, y - 392 * s), (x - 40 * s, y - 352 * s), (x + 40 * s, y - 352 * s)]
def wires(c, a, b, sag=40, t=0):
    p = skia.Path(); p.moveTo(*a); sway = 3 * math.sin(t * 1.3)
    p.quadTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag + sway, *b); c.drawPath(p, P('#1A1C30', stroke=2.4)); return p
def bird_on_wire(c, x, y, s=1.0, t=0, phase=0):
    hop = max(0, math.sin(t * 2 + phase)) ** 12 * 6 * s
    c.drawOval(skia.Rect(x - 10 * s, y - 16 * s - hop, x + 10 * s, y - hop), P('#2A2C44')); c.drawCircle(x + 8 * s, y - 18 * s - hop, 6 * s, P('#2A2C44'))
    c.drawPath(_path([(x + 13 * s, y - 19 * s - hop), (x + 19 * s, y - 17 * s - hop), (x + 13 * s, y - 15 * s - hop)]), P(GOLD)); c.drawLine(x - 10 * s, y - 8 * s - hop, x - 18 * s, y - 4 * s - hop, P('#2A2C44', stroke=4 * s))
def traffic_light(r, x, y, s=1.0, t=0, cycle=6.0):
    c = r.c; c.drawLine(x, y, x, y - 280 * s, P('#2B2E44', stroke=9 * s)); r.fill(rr(x - 24 * s, y - 380 * s, x + 24 * s, y - 260 * s, 8 * s), '#1E2236', depth=.6)
    ph = (t % cycle) / cycle; on = 2 if ph < .45 else (1 if ph < .55 else 0)
    for k, col in enumerate(('#FF4A3A', BULB, '#3EE07A')):
        cy = y - 356 * s + k * 38 * s; c.drawCircle(x, cy, 13 * s, P(col if k == on else '#3A3E50'))
        if k == on: r.glow(x, cy, 30 * s, col, 160)
def bus_stop(r, x, y, s=1.0):
    c = r.c; r.fill(rect(x - 120 * s, y - 230 * s, x + 120 * s, y - 214 * s), '#2F5D8C', depth=.5)
    for k in (-1, 1): c.drawLine(x + k * 110 * s, y, x + k * 110 * s, y - 214 * s, P('#9AA0B4', stroke=6 * s))
    c.drawRect(skia.Rect(x - 110 * s, y - 210 * s, x + 110 * s, y - 40 * s), P('#BFE0F5', a=90)); r.fill(rr(x - 90 * s, y - 70 * s, x + 90 * s, y - 56 * s, 4), '#5A3A24', depth=.3)
    c.drawLine(x + 150 * s, y, x + 150 * s, y - 260 * s, P('#9AA0B4', stroke=5 * s)); r.fill(skia.Path().addCircle(x + 150 * s, y - 270 * s, 22 * s), '#2F5D8C', depth=.3)
    text(c, 'BUS', x + 150 * s, y - 262 * s, font('BarlowCondensed-Bold.ttf', 18 * s), '#FFFFFF', 'center')
def bench(r, x, y, s=1.0):
    c = r.c
    for k in range(3): r.fill(rr(x - 80 * s, y - 70 * s + k * 14 * s, x + 80 * s, y - 60 * s + k * 14 * s, 3), '#8A5E3A', depth=.2)
    for k in (-1, 1): c.drawLine(x + k * 66 * s, y - 40 * s, x + k * 70 * s, y, P('#2B2E44', stroke=6 * s))
def hydrant(r, x, y, s=1.0):
    r.fill(rr(x - 16 * s, y - 60 * s, x + 16 * s, y, 6), '#D8262E', '#A01820', .5); r.fill(rr(x - 20 * s, y - 70 * s, x + 20 * s, y - 58 * s, 5), '#D8262E', depth=0)
    r.fill(rr(x - 26 * s, y - 44 * s, x + 26 * s, y - 34 * s, 4), '#A01820', depth=0)
def mailbox(r, x, y, s=1.0):
    c = r.c; r.fill(rect(x - 4 * s, y - 60 * s, x + 4 * s, y), '#2B2E44', depth=0)
    r.fill(rr(x - 30 * s, y - 120 * s, x + 30 * s, y - 60 * s, 12 * s), '#2F5D8C', '#1E3E66', .5); text(c, 'US MAIL', x, y - 84 * s, font('BarlowCondensed-Bold.ttf', 14 * s), '#FFFFFF', 'center')
def news_box(r, x, y, s=1.0):
    c = r.c; r.fill(rr(x - 28 * s, y - 100 * s, x + 28 * s, y, 4), '#C0392B', '#8E2A20', .5); c.drawRect(skia.Rect(x - 20 * s, y - 90 * s, x + 20 * s, y - 50 * s), P('#F3EEE2'))
    text(c, 'NEWS', x, y - 64 * s, font('BarlowCondensed-Bold.ttf', 13 * s), '#14213D', 'center')
def trash_can(r, x, y, s=1.0): r.fill(_path([(x - 26 * s, y - 80 * s), (x + 26 * s, y - 80 * s), (x + 20 * s, y), (x - 20 * s, y)]), '#3E6B4F', '#2A4A36', .5)
def steam(c, x, y, s=1.0, t=0, n=3, col='#FFFFFF', a=90, h=60):
    for k in range(n):
        ph = (t * .8 + k / n) % 1.0; yy = y - ph * h * s; xx = x + (k - (n - 1) / 2) * 9 * s + 6 * s * math.sin(t * 2 + k)
        c.drawCircle(xx, yy, (5 + ph * 9) * s, P(col, a=int(a * (1 - ph)), blur=3))
def food_cart(r, x, y, s=1.0, t=0):
    c = r.c; r.fill(rr(x - 110 * s, y - 130 * s, x + 110 * s, y - 40 * s, 10), '#F3EEE2', '#C9C4BA', .8); r.fill(rect(x - 110 * s, y - 70 * s, x + 110 * s, y - 56 * s), '#C0392B', depth=0)
    text(c, 'HOT DOGS', x, y - 92 * s, font('AlfaSlabOne-Regular.ttf', 22 * s), '#C0392B', 'center')
    for k in range(6): r.fill(rect(x - 140 * s + k * 50 * s, y - 230 * s, x - 90 * s + k * 50 * s, y - 200 * s), '#C0392B' if k % 2 == 0 else '#FFFFFF', depth=0)
    c.drawLine(x, y - 130 * s, x, y - 200 * s, P('#9AA0B4', stroke=5 * s))
    for k in (-70, 70): c.drawCircle(x + k * s, y - 22 * s, 20 * s, P('#2A2A33'))
    steam(c, x - 50 * s, y - 132 * s, s, t)
def barber_pole(r, x, y, s=1.0, t=0):
    c = r.c; rr_ = skia.Rect(x - 14 * s, y - 120 * s, x + 14 * s, y - 20 * s); c.save(); c.clipRect(rr_)
    c.drawRect(rr_, P('#FFFFFF')); off = (t * 40 * s) % (40 * s)
    for k in range(-2, 8):
        yy = y - 120 * s + k * 20 * s - off; col = '#D8262E' if k % 2 == 0 else '#2F5D8C'
        c.drawPath(_path([(x - 14 * s, yy + 14 * s), (x + 14 * s, yy), (x + 14 * s, yy + 7 * s), (x - 14 * s, yy + 21 * s)]), P(col))
    c.restore(); r.fill(rr(x - 18 * s, y - 132 * s, x + 18 * s, y - 118 * s, 6), '#C9CFE0', depth=0); r.fill(rr(x - 18 * s, y - 22 * s, x + 18 * s, y - 8 * s, 6), '#C9CFE0', depth=0)

# =============================================================== PEOPLE + VEHICLES
def walker(c, who, x0, y, s, t, speed=60, dirn=1, span=(0, 1920), spec=None, arms=('down', 'down'), phase=0.0, mouth='smile'):
    """Pedestrian walking across, wraps around the span. speed px/s; dirn 1 = to the right."""
    w = span[1] - span[0]; x = span[0] + ((x0 - span[0]) + dirn * speed * t) % w; ph = t * speed / 9 + phase
    kit.draw_char(c, x, y, s, spec or CAST[who], face=.55 * dirn, mouth=mouth, arms=arms, legs=kit.walk_legs(ph), bob=7 * abs(math.sin(ph)) * s, rim='#FFFFFF')
    return x
def dog(r, x, y, s=1.0, t=0, col='#C9A06A'):
    c = r.c; ph = t * 9; b = abs(math.sin(ph)) * 3 * s
    r.fill(rr(x - 40 * s, y - 50 * s - b, x + 30 * s, y - 24 * s - b, 12 * s), col, '#8C6A3A', .3); r.fill(skia.Path().addCircle(x + 36 * s, y - 52 * s - b, 15 * s), col, depth=0)
    c.drawOval(skia.Rect(x + 34 * s, y - 70 * s - b, x + 44 * s, y - 50 * s - b), P('#6E4A2A')); c.drawCircle(x + 44 * s, y - 54 * s - b, 2.5 * s, P('#1A1A22'))
    for k, off in enumerate((-30, -18, 12, 24)): c.drawLine(x + off * s, y - 28 * s - b, x + off * s + 6 * s * math.sin(ph + k * 1.6), y, P(col, stroke=6 * s))
    c.drawLine(x - 40 * s, y - 44 * s - b, x - 58 * s, y - 62 * s - b + 6 * math.sin(t * 12), P(col, stroke=5 * s))
def cyclist(r, x, y, s=1.0, t=0, who='grad'):
    c = r.c; a = t * 8
    for wx in (-60, 60):
        c.drawCircle(x + wx * s, y - 34 * s, 32 * s, P('#2A2A33', stroke=5 * s))
        for k in range(4): c.drawLine(x + wx * s, y - 34 * s, x + wx * s + 30 * s * math.cos(a + k * .785), y - 34 * s + 30 * s * math.sin(a + k * .785), P('#9AA0B4', stroke=1.6 * s))
    c.drawPath(_path([(x - 60 * s, y - 34 * s), (x - 10 * s, y - 90 * s), (x + 40 * s, y - 90 * s), (x + 60 * s, y - 34 * s), (x, y - 34 * s)], close=False), P('#C0392B', stroke=6 * s))
    kit.draw_char(c, x - 4 * s, y - 14 * s, s * .5, CAST[who], face=.6, arms=('push', 'push'), legs=((-26, 10 * math.sin(a), 18 + 14 * math.sin(a)), (26, -10 * math.sin(a), 18 - 14 * math.sin(a))), rim='#FFFFFF')
def balloons(r, x, y, s=1.0, t=0, cols=('#E0392B', GOLD, '#4FA3FF', '#3EE07A', '#C07CFF'), n=3):
    c = r.c
    for k in range(n):
        bx = x + (k - (n - 1) / 2) * 30 * s + 6 * s * math.sin(t * 1.5 + k); by = y - 150 * s - k % 2 * 24 * s + 5 * s * math.sin(t * 2 + k)
        c.drawLine(x, y, bx, by + 30 * s, P('#3A3A48', stroke=1.6 * s)); r.fill(skia.Path().addOval(skia.Rect(bx - 22 * s, by - 28 * s, bx + 22 * s, by + 28 * s)), cols[k % len(cols)], depth=.2)
        c.drawOval(skia.Rect(bx - 12 * s, by - 18 * s, bx - 4 * s, by - 4 * s), P('#FFFFFF', a=140))
def vehicle(r, x, y, s=1.0, kind='car', col='#2F5D8C', face=1, t=0):
    c = r.c; X = lambda v: x + v * s * face; Y = lambda v: y + v * s; a = t * 10
    shadow(c, x, y + 4 * s, 170 * s if kind == 'car' else 240 * s, 110)
    if kind in ('car', 'taxi'):
        col = WARM_YELLOW if kind == 'taxi' else col
        r.fill(_path([(X(-170), Y(-20)), (X(-165), Y(-62)), (X(-90), Y(-74)), (X(-50), Y(-122)), (X(70), Y(-122)), (X(115), Y(-74)), (X(168), Y(-62)), (X(172), Y(-20))]), col, col, .6)
        for a0, a1 in ((-42, 8), (18, 64)): r.fill(_path([(X(a0), Y(-112)), (X(a1), Y(-112)), (X(a1 + (32 if a1 > 40 else 0)), Y(-76)), (X(a0 - (30 if a0 < 0 else 0)), Y(-76))]), '#BFE0F5', '#6E9CC4', 0)
        if kind == 'taxi': r.fill(rr(min(X(-24), X(24)), Y(-140), max(X(-24), X(24)), Y(-122), 4), '#FFFFFF', depth=0)
        wheels, L = (-105, 105), 0
    elif kind == 'bus':
        r.fill(rr(min(X(-260), X(260)), Y(-190), max(X(-260), X(260)), Y(-20), 18 * s), WARM_YELLOW, OBJ_AMBER_D9A810, .8)
        for k in range(6): r.fill(rr(min(X(-230 + k * 75), X(-170 + k * 75)), Y(-170), max(X(-230 + k * 75), X(-170 + k * 75)), Y(-110), 6), '#BFE0F5', '#6E9CC4', 0)
        c.drawRect(skia.Rect(min(X(-260), X(260)), Y(-90), max(X(-260), X(260)), Y(-80)), P('#1A1A22')); text(c, 'SCHOOL BUS', x, Y(-56), font('BarlowCondensed-Bold.ttf', 26 * s), '#1A1A22', 'center')
        wheels = (-170, 170)
    elif kind == 'truck':
        r.fill(rr(min(X(-250), X(80)), Y(-220), max(X(-250), X(80)), Y(-20), 8), '#F3EEE2', '#C9C4BA', .8); text(c, 'FAST DELIVERY', (X(-250) + X(80)) / 2, Y(-110), font('AlfaSlabOne-Regular.ttf', 22 * s), '#C0392B', 'center')
        r.fill(_path([(X(90), Y(-20)), (X(90), Y(-160)), (X(170), Y(-160)), (X(210), Y(-90)), (X(210), Y(-20))]), '#C0392B', '#8E2A20', .6); r.fill(_path([(X(105), Y(-145)), (X(165), Y(-145)), (X(195), Y(-95)), (X(105), Y(-95))]), '#BFE0F5', depth=0)
        wheels = (-180, 150)
    elif kind == 'scooter':
        c.drawLine(X(-50), Y(-20), X(50), Y(-20), P('#3A3E50', stroke=8 * s)); c.drawLine(X(50), Y(-20), X(40), Y(-130), P('#3A3E50', stroke=6 * s)); c.drawLine(X(25), Y(-130), X(55), Y(-130), P('#3A3E50', stroke=6 * s))
        wheels = (-50, 50)
    for wx in wheels:
        rad = (30 if kind != 'scooter' else 16) * s; c.drawCircle(X(wx), Y(-16 if kind != 'scooter' else -10), rad, P('#1A1A22')); c.drawCircle(X(wx), Y(-16 if kind != 'scooter' else -10), rad * .45, P('#B8BDCC'))
        c.drawLine(X(wx), Y(-16), X(wx) + rad * .4 * math.cos(a), Y(-16) + rad * .4 * math.sin(a), P('#5A5E70', stroke=3 * s))

# =============================================================== ROOFTOPS + SKY
def chimney(r, x, y, s=1.0, t=0, smoke=True, col='#8A4A3A'):
    c = r.c; r.fill(rect(x - 26 * s, y - 120 * s, x + 26 * s, y), col, '#5E2E24', .5); r.fill(rect(x - 32 * s, y - 132 * s, x + 32 * s, y - 116 * s), '#5E2E24', depth=0)
    for k in range(3): c.drawLine(x - 26 * s, y - 90 * s + k * 30 * s, x + 26 * s, y - 90 * s + k * 30 * s, P('#5E2E24', stroke=2))
    if smoke:
        for k in range(6):
            ph = (t * .25 + k / 6) % 1.0; sx = x + ph * 120 * s + 10 * s * math.sin(t + k); sy = y - 140 * s - ph * 200 * s
            c.drawCircle(sx, sy, (14 + ph * 34) * s, P('#D9DCE6', a=int(150 * (1 - ph)), blur=4))
def roof_tank(r, x, y, s=1.0):
    c = r.c
    for lx in (-40, 40): c.drawLine(x + lx * s, y, x + lx * .8 * s, y - 70 * s, P('#5A3A24', stroke=6 * s))
    r.fill(rr(x - 55 * s, y - 180 * s, x + 55 * s, y - 70 * s, 8), '#8A5E3A', '#5A3A24', .6); r.fill(_path([(x - 62 * s, y - 180 * s), (x, y - 220 * s), (x + 62 * s, y - 180 * s)]), '#5A3A24', depth=0)
    for k in range(4): c.drawLine(x - 55 * s, y - 160 * s + k * 26 * s, x + 55 * s, y - 160 * s + k * 26 * s, P('#4A2E1C', stroke=2))
def antenna(c, x, y, s=1.0, t=0):
    c.drawLine(x, y, x, y - 160 * s, P('#4A4E66', stroke=4 * s))
    for k in range(4): w = (50 - k * 10) * s; c.drawLine(x - w, y - 60 * s - k * 26 * s, x + w, y - 60 * s - k * 26 * s, P('#4A4E66', stroke=3 * s))
    if int(t * 1.5) % 2 == 0: c.drawCircle(x, y - 164 * s, 5 * s, P('#FF5A5A'))
def dish(r, x, y, s=1.0):
    c = r.c; c.drawLine(x, y, x, y - 40 * s, P('#9AA0B4', stroke=5 * s)); r.fill(skia.Path().addOval(skia.Rect(x - 40 * s, y - 90 * s, x + 30 * s, y - 30 * s)), '#E6E8EE', '#B8BDCC', .4)
def pigeon(c, x, y, s=1.0, t=0, phase=0):
    peck = max(0, math.sin(t * 3 + phase)) ** 6 * 8 * s
    c.drawOval(skia.Rect(x - 16 * s, y - 22 * s, x + 14 * s, y), P('#8A90A8')); c.drawCircle(x + 14 * s, y - 24 * s + peck, 8 * s, P('#6E748C'))
    c.drawCircle(x + 16 * s, y - 26 * s + peck, 1.8 * s, P('#FFFFFF')); c.drawPath(_path([(x + 20 * s, y - 25 * s + peck), (x + 27 * s, y - 22 * s + peck), (x + 20 * s, y - 20 * s + peck)]), P(GOLD))
    c.drawArc(skia.Rect(x - 12 * s, y - 20 * s, x + 6 * s, y - 6 * s), 180, 180, False, P('#6E748C', stroke=3 * s))
def hot_air_balloon(r, x, y, s=1.0, t=0, cols=('#E0392B', GOLD, WARM_YELLOW, '#3EE07A', '#4FA3FF')):
    c = r.c; y = y + 8 * s * math.sin(t * .8)
    env = skia.Path(); env.moveTo(x - 30 * s, y + 100 * s); env.cubicTo(x - 130 * s, y + 20 * s, x - 120 * s, y - 120 * s, x, y - 120 * s)
    env.cubicTo(x + 120 * s, y - 120 * s, x + 130 * s, y + 20 * s, x + 30 * s, y + 100 * s); env.close(); c.save(); c.clipPath(env, True)
    for k in range(5): c.drawRect(skia.Rect(x - 130 * s + k * 52 * s, y - 130 * s, x - 78 * s + k * 52 * s, y + 110 * s), P(cols[k]))
    c.drawRect(skia.Rect(x - 130 * s, y - 130 * s, x + 130 * s, y + 110 * s), skia.Paint(Shader=skia.GradientShader.MakeLinear([(x - 130 * s, 0), (x + 130 * s, 0)], [hx('#FFFFFF', 70), hx('#000000', 0), hx('#000000', 70)])))
    c.restore()
    for k in (-1, 1): c.drawLine(x + k * 30 * s, y + 100 * s, x + k * 22 * s, y + 140 * s, P('#5A3A24', stroke=2 * s))
    r.fill(rr(x - 24 * s, y + 140 * s, x + 24 * s, y + 176 * s, 4), '#8A5E3A', '#5A3A24', .4)
def kite(r, x, y, s=1.0, t=0, col='#E0392B', anchor=None):
    c = r.c; dx = 10 * s * math.sin(t * 1.4); dy = 6 * s * math.cos(t * 1.1); x += dx; y += dy
    r.fill(_path([(x, y - 50 * s), (x + 36 * s, y), (x, y + 60 * s), (x - 36 * s, y)]), col, depth=.2); c.drawLine(x, y - 50 * s, x, y + 60 * s, P('#FFFFFF', stroke=2)); c.drawLine(x - 36 * s, y, x + 36 * s, y, P('#FFFFFF', stroke=2))
    tail = skia.Path(); tail.moveTo(x, y + 60 * s)
    for k in range(1, 7): tail.lineTo(x + 14 * s * math.sin(t * 3 + k), y + 60 * s + k * 18 * s)
    c.drawPath(tail, P('#3A3A48', stroke=2))
    for k in (2, 4, 6): c.drawCircle(x + 14 * s * math.sin(t * 3 + k), y + 60 * s + k * 18 * s, 5 * s, P(GOLD))
    if anchor: c.drawLine(x, y + 10 * s, anchor[0], anchor[1], P('#3A3A48', stroke=1.2))
def banner_plane(r, x0, y, s=1.0, t=0, msg='SALE! 50% OFF', speed=90, span=1920):
    c = r.c; x = (x0 + speed * t) % (span + 600) - 300
    r.fill(rr(x - 70 * s, y - 14 * s, x + 50 * s, y + 10 * s, 10 * s), '#F3EEE2', '#C9C4BA', .3); r.fill(_path([(x - 10 * s, y - 2 * s), (x + 20 * s, y - 2 * s), (x - 20 * s, y + 30 * s)]), '#C0392B', depth=0)
    c.drawLine(x - 70 * s, y, x - 100 * s, y, P('#3A3A48', stroke=1.5)); w = font('BarlowCondensed-Bold.ttf', 30 * s).measureText(msg) + 30 * s
    wv = skia.Path(); wv.moveTo(x - 100 * s, y - 18 * s)
    for k in range(9): wv.lineTo(x - 100 * s - w * k / 8, y - 18 * s + 4 * s * math.sin(t * 6 + k))
    for k in range(8, -1, -1): wv.lineTo(x - 100 * s - w * k / 8, y + 18 * s + 4 * s * math.sin(t * 6 + k))
    wv.close(); c.drawPath(wv, P('#FFFFFF')); text(c, msg, x - 100 * s - w / 2, y + 10 * s, font('BarlowCondensed-Bold.ttf', 30 * s), '#C0392B', 'center')
def helicopter(r, x, y, s=1.0, t=0, col='#2F5D8C'):
    c = r.c; y += 4 * s * math.sin(t * 2)
    r.fill(rr(x - 60 * s, y - 30 * s, x + 50 * s, y + 24 * s, 24 * s), col, depth=.3); r.fill(_path([(x + 40 * s, y - 12 * s), (x + 150 * s, y - 6 * s), (x + 150 * s, y + 4 * s), (x + 40 * s, y + 8 * s)]), col, depth=0)
    r.fill(skia.Path().addOval(skia.Rect(x - 56 * s, y - 24 * s, x - 10 * s, y + 10 * s)), '#BFE0F5', depth=0)
    blade = 140 * s * abs(math.cos(t * 40)); c.drawLine(x - blade, y - 40 * s, x + blade, y - 40 * s, P('#2A2A33', stroke=4 * s)); c.drawLine(x, y - 30 * s, x, y - 40 * s, P('#2A2A33', stroke=4 * s))
    c.drawLine(x - 50 * s, y + 36 * s, x + 40 * s, y + 36 * s, P('#2A2A33', stroke=4 * s))
def blimp(r, x, y, s=1.0, t=0, msg='GOODTIMES'):
    c = r.c; x += 30 * s * math.sin(t * .2)
    r.fill(skia.Path().addOval(skia.Rect(x - 200 * s, y - 60 * s, x + 200 * s, y + 60 * s)), '#C9CFE0', '#8E96B0', .6)
    for k in (-1, 1): r.fill(_path([(x - 170 * s, y + k * 20 * s), (x - 240 * s, y + k * 70 * s), (x - 210 * s, y)]), '#2F5D8C', depth=0)
    r.fill(rr(x - 40 * s, y + 54 * s, x + 40 * s, y + 80 * s, 8), '#2B2E3A', depth=0); text(c, msg, x, y + 14 * s, font('AlfaSlabOne-Regular.ttf', 36 * s), '#2F5D8C', 'center')

# =============================================================== NATURE + SEASONS
SEASON = {'spring': ('#FFD3E2', '#F29BBB'), 'summer': ('#5EAE5E', '#2E6B40'), 'autumn': (OBJ_AMBER_F39A3A, '#B8501A'), 'winter': ('#F3F6FF', '#C9D2E8')}
def sway_tree(r, x, y, s=1.0, t=0, season='summer'):
    c = r.c; sw = 6 * s * math.sin(t * 1.2 + x * .01)
    r.fill(_path([(x - 14 * s, y), (x + 14 * s, y), (x + 8 * s + sw * .3, y - 160 * s), (x - 6 * s + sw * .3, y - 160 * s)]), '#5A3A2E', '#3A2418', .5)
    for bx, by in ((-60, -210), (70, -200), (0, -240)): c.drawLine(x + sw * .3, y - 150 * s, x + bx * s + sw, y + by * s, P('#5A3A2E', stroke=8 * s))
    if season == 'winter':
        for bx, by in ((-60, -210), (70, -200), (0, -240)): c.drawCircle(x + bx * s + sw, y + by * s, 10 * s, P('#FFFFFF'))
        return
    a, b = SEASON[season]; p = skia.Path()
    for dx, dy, rad in ((0, -250, 80), (-70, -210, 64), (74, -205, 66), (-30, -300, 56), (40, -290, 58)): p.addCircle(x + dx * s + sw, y + dy * s, rad * s)
    r.fill(p, a, b, .8)
def falling_leaves(c, rnd_seed, t, area=(0, 0, 1920, 1080), n=40, cols=(OBJ_AMBER_F39A3A, '#E0592B', WARM_YELLOW, '#B8501A')):
    rnd = random.Random(rnd_seed); x0, y0, x1, y1 = area
    for k in range(n):
        bx, sp, ph = rnd.uniform(x0, x1), rnd.uniform(40, 90), rnd.uniform(0, 100); y = y0 + (ph + t * sp) % (y1 - y0); x = bx + 30 * math.sin(t * 1.4 + k)
        c.save(); c.rotate((t * 90 + k * 40) % 360, x, y); c.drawOval(skia.Rect(x - 9, y - 5, x + 9, y + 5), P(cols[k % len(cols)])); c.drawLine(x - 9, y, x + 9, y, P('#7A3A10', stroke=1)); c.restore()
def snowfall(c, rnd_seed, t, area=(0, 0, 1920, 1080), n=200):
    rnd = random.Random(rnd_seed); x0, y0, x1, y1 = area
    for k in range(n):
        bx, sp, ph, rad = rnd.uniform(x0, x1), rnd.uniform(25, 60), rnd.uniform(0, 100), rnd.uniform(1.5, 4.5)
        c.drawCircle(bx + 14 * math.sin(t + k), y0 + (ph + t * sp) % (y1 - y0), rad, P('#FFFFFF', a=200))
def butterfly(c, x, y, s=1.0, t=0, col=GOLD):
    x += 60 * s * math.sin(t * .7); y += 30 * s * math.sin(t * 1.3); f = abs(math.sin(t * 14))
    for k in (-1, 1): c.drawOval(skia.Rect(x + min(0, k * 22 * s * f), y - 16 * s, x + max(0, k * 22 * s * f), y + 4 * s), P(col)); c.drawOval(skia.Rect(x + min(0, k * 14 * s * f), y, x + max(0, k * 14 * s * f), y + 14 * s), P(col, a=200))
    c.drawLine(x, y - 14 * s, x, y + 12 * s, P('#2A2A33', stroke=2.5 * s))
def fireflies(c, r, rnd_seed, t, area=(0, 600, 1920, 1080), n=30):
    rnd = random.Random(rnd_seed); x0, y0, x1, y1 = area
    for k in range(n):
        x = rnd.uniform(x0, x1) + 20 * math.sin(t * .6 + k); y = rnd.uniform(y0, y1) + 14 * math.cos(t * .8 + k); a = max(0, math.sin(t * 2 + k * 1.7))
        if a > .1: r.glow(x, y, 14, '#E8FF7A', int(200 * a)); c.drawCircle(x, y, 2.5, P('#F8FFC0', a=int(255 * a)))
def pond(r, x, y, w=420, t=0):
    c = r.c; r.fill(skia.Path().addOval(skia.Rect(x - w, y - w * .22, x + w, y + w * .22)), '#4FA3D8', '#2E6E9E', 0)
    for k in range(4): rr_ = ((t * .4 + k / 4) % 1.0) * w * .5; c.drawOval(skia.Rect(x - rr_, y - rr_ * .22, x + rr_, y + rr_ * .22), P('#BFE0F5', stroke=2, a=int(150 * (1 - rr_ / (w * .5)))))
def duck(r, x, y, s=1.0, t=0, phase=0):
    c = r.c; x += 40 * s * math.sin(t * .4 + phase); bob = 2 * s * math.sin(t * 3 + phase)
    r.fill(skia.Path().addOval(skia.Rect(x - 30 * s, y - 22 * s + bob, x + 24 * s, y + bob)), '#F3EEE2', '#C9C4BA', .2); c.drawCircle(x + 20 * s, y - 30 * s + bob, 12 * s, P('#2E7A4E'))
    c.drawPath(_path([(x + 30 * s, y - 32 * s + bob), (x + 42 * s, y - 28 * s + bob), (x + 30 * s, y - 25 * s + bob)]), P(GOLD)); c.drawCircle(x + 23 * s, y - 33 * s + bob, 2 * s, P('#1A1A22'))
def fountain(r, x, y, s=1.0, t=0):
    c = r.c; r.fill(skia.Path().addOval(skia.Rect(x - 160 * s, y - 40 * s, x + 160 * s, y + 20 * s)), '#C9CFE0', '#8E96B0', .6); r.fill(skia.Path().addOval(skia.Rect(x - 140 * s, y - 34 * s, x + 140 * s, y + 6 * s)), '#4FA3D8', depth=0)
    r.fill(rect(x - 14 * s, y - 140 * s, x + 14 * s, y - 20 * s), '#C9CFE0', depth=.3); r.fill(skia.Path().addOval(skia.Rect(x - 60 * s, y - 150 * s, x + 60 * s, y - 126 * s)), '#C9CFE0', depth=0)
    for k in range(10):
        ph = (t * .9 + k / 10) % 1.0; side = -1 if k % 2 else 1; d = 30 + (k % 5) * 18
        px = x + side * d * s * ph * 2; py = y - 160 * s - 80 * s * math.sin(ph * math.pi) + ph * 120 * s
        c.drawCircle(px, py, 4 * s, P('#DCEBFF', a=220))
    r.glow(x, y - 170 * s, 40 * s, '#FFFFFF', 60)

# =============================================================== INDOOR
def ceiling_fan(r, x, y, s=1.0, t=0):
    c = r.c; c.drawLine(x, y - 60 * s, x, y, P('#2B2E44', stroke=6 * s)); a = t * 6
    for k in range(4):
        ang = a + k * math.pi / 2; L = 150 * s; ex = x + L * math.cos(ang); ey = y + L * .18 * math.sin(ang)
        c.drawPath(_path([(x, y - 4 * s), (ex, ey - 6 * s), (ex, ey + 6 * s), (x, y + 4 * s)]), P('#8A5E3A'))
    r.fill(skia.Path().addOval(skia.Rect(x - 26 * s, y - 12 * s, x + 26 * s, y + 18 * s)), BRASS_OLD, depth=.2)
def wall_clock(r, x, y, s=1.0, t=0, base=(10, 10)):
    c = r.c; r.fill(skia.Path().addCircle(x, y, 60 * s), '#F3EEE2', depth=1); c.drawCircle(x, y, 60 * s, P('#5A4A2A', stroke=7 * s))
    for k in range(12): a = k * math.pi / 6; c.drawLine(x + 48 * s * math.cos(a), y + 48 * s * math.sin(a), x + 54 * s * math.cos(a), y + 54 * s * math.sin(a), P('#3A2E1A', stroke=3 * s))
    hh, mm = base; mins = mm + t * .5; sec = t
    for ang, L, w in ((((hh % 12) + mins / 60) / 12, 28, 6), (mins / 60, 42, 4), (sec / 60, 46, 1.6)):
        a = ang * 2 * math.pi - math.pi / 2; c.drawLine(x, y, x + L * s * math.cos(a), y + L * s * math.sin(a), P('#C0392B' if w < 2 else '#1A1A1A', stroke=w * s))
    c.drawCircle(x, y, 5 * s, P('#C0392B'))
def tv(r, x, y, w=360, h=220, t=0, headline='BREAKING NEWS'):
    c = r.c; r.fill(rr(x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12, 10), '#121218', depth=1); fl = 30 * math.sin(t * 9) * math.sin(t * 2.3)
    c.drawRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y - h / 2), (0, y + h / 2)], [hx('#1E3A6E'), hx('#0E1A36')])))
    c.drawRect(skia.Rect(x - w / 2, y + h / 2 - 50, x + w / 2, y + h / 2), P('#C0392B')); text(c, headline, x, y + h / 2 - 16, font('BarlowCondensed-Bold.ttf', 30), '#FFFFFF', 'center')
    r.glow(x, y, w * .7, '#4FA3FF', int(60 + fl))
def fish_tank(r, x, y, s=1.0, t=0):
    c = r.c; tank = skia.Rect(x - 120 * s, y - 160 * s, x + 120 * s, y); r.fill(rr(x - 130 * s, y - 6 * s, x + 130 * s, y + 20 * s, 4), '#3A2A22', depth=.5)
    c.drawRect(tank, skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, tank.top()), (0, tank.bottom())], [hx('#7FD0F0'), hx('#2E8AB8')])))
    c.save(); c.clipRect(tank)
    for k in range(3): c.drawLine(x - 80 * s + k * 60 * s, y, x - 80 * s + k * 60 * s + 10 * s * math.sin(t * 2 + k), y - 90 * s, P('#3E9A5E', stroke=7 * s))
    for k, col in enumerate((GOLD, '#E0392B', WARM_YELLOW)):
        fx = x + 90 * s * math.sin(t * .6 + k * 2); fy = y - 50 * s - k * 30 * s + 6 * s * math.sin(t * 1.5 + k); d = 1 if math.cos(t * .6 + k * 2) > 0 else -1
        c.drawOval(skia.Rect(fx - 16 * s, fy - 9 * s, fx + 16 * s, fy + 9 * s), P(col)); c.drawPath(_path([(fx - d * 14 * s, fy), (fx - d * 28 * s, fy - 10 * s), (fx - d * 28 * s, fy + 10 * s)]), P(col))
    for k in range(5): ph = (t * .6 + k / 5) % 1.0; c.drawCircle(x + 70 * s, y - ph * 160 * s, 4 * s, P('#FFFFFF', stroke=1.5, a=180))
    c.restore(); c.drawRect(tank, P('#DCEBFF', stroke=4, a=200))
def cat(r, x, y, s=1.0, t=0, col='#E9A060'):
    c = r.c; r.fill(skia.Path().addOval(skia.Rect(x - 60 * s, y - 50 * s, x + 50 * s, y)), col, '#B86E30', .4); r.fill(skia.Path().addCircle(x + 44 * s, y - 50 * s, 26 * s), col, depth=0)
    for ex in (30, 58): c.drawPath(_path([(x + (ex - 10) * s, y - 66 * s), (x + ex * s, y - 90 * s), (x + (ex + 10) * s, y - 66 * s)]), P(col))
    blink = (t % 3.2) < .15
    for ex in (36, 54): c.drawLine(x + (ex - 5) * s, y - 54 * s, x + (ex + 5) * s, y - 54 * s, P('#3A2416', stroke=3 * s)) if blink else c.drawCircle(x + ex * s, y - 54 * s, 4 * s, P('#2A3A10'))
    tail = skia.Path(); tail.moveTo(x - 56 * s, y - 20 * s); sw = 30 * s * math.sin(t * 2.2); tail.cubicTo(x - 100 * s, y - 20 * s, x - 100 * s + sw, y - 70 * s, x - 80 * s + sw, y - 90 * s); c.drawPath(tail, P(col, stroke=12 * s))
def plant(r, x, y, s=1.0, t=0):
    r.fill(_path([(x - 40 * s, y - 80 * s), (x + 40 * s, y - 80 * s), (x + 30 * s, y), (x - 30 * s, y)]), '#B85C3A', '#8C4028', .5)
    for k in range(9):
        a = -2.8 + k * .5 + .06 * math.sin(t * 1.6 + k); lf = skia.Path(); bx, by = x, y - 80 * s; lf.moveTo(bx, by)
        lf.quadTo(bx + 60 * s * math.cos(a), by - 100 * s + 30 * s * math.sin(a), bx + 100 * s * math.cos(a), by - 70 * s + 50 * s * math.sin(a)); lf.quadTo(bx + 30 * s * math.cos(a), by - 30 * s, bx, by); r.fill(lf, '#3E7D55', '#25543A', .3)
def window_drops(c, rect_, t, seed=3, n=40):
    rnd = random.Random(seed); x0, y0, x1, y1 = rect_; c.save(); c.clipRect(skia.Rect(*rect_))
    for k in range(n):
        bx, sp, ph, rad = rnd.uniform(x0, x1), rnd.uniform(30, 90), rnd.uniform(0, 100), rnd.uniform(3, 7); y = y0 + (ph + t * sp) % (y1 - y0)
        c.drawLine(bx, y - rad * 6, bx, y, P('#DCEBFF', stroke=1.5, a=90)); c.drawCircle(bx, y, rad, P('#DCEBFF', a=150)); c.drawCircle(bx - rad * .3, y - rad * .3, rad * .35, P('#FFFFFF', a=200))
    c.restore()
def phone_blink(r, x, y, s=1.0, t=0):
    c = r.c; on = (t % 1.2) < .6; r.fill(rr(x - 26 * s, y - 10 * s, x + 26 * s, y + 10 * s, 6), '#15151C', depth=.3)
    c.drawRect(skia.Rect(x - 20 * s, y - 6 * s, x + 20 * s, y + 6 * s), P('#4FA3FF' if on else '#1E2A44'))
    if on: r.glow(x, y, 40 * s, '#4FA3FF', 120)
