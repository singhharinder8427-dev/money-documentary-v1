"""Props for "The Race for the Ocean Floor" (30 Nov 2026) - batch 1 LOCKED by the owner 30 Nov 2026. Brand style: flat shapes, one ink outline,
gold = money/brand, orange = losses only (and counter digits). Real colours for real things (metals, flags, sediment).
All draw at (x, y) centre, scale s; u / *_k = 0..1 animation, t = seconds.
Metaphor objects (script.json "metaphors"): rock with a battery inside (nodule + hand_rock + battery + metal_chips),
depth_gauge, chessboard (seabed chess, China vs US + Nauru piece), bubbles (dark oxygen). Story prop: collector (Kunpeng)."""
import math, random
from engine.kit import rect, poly, circ, line, label, fp, ink, skia, ease_out, lerp
from engine.core import NAVY, NAVY2, GOLD, GOLD_D, WHITE, ORANGE, PAPER, F_TITLE, F_TYPE, F_LABEL, F_COUNTER
from engine.sets_src.real_places_ocean import nodule_shape, ROCK, ROCK_HI, ROCK_D

SKIN, SKIN_D = '#E9B98F', '#C99F70'
METALS = (('NICKEL', '#B9BCB6'), ('COBALT', '#2F5DA8'), ('MANGANESE', '#77727C'), ('COPPER', '#B87333'))
CHINA_RED, US_BLUE, NAURU_BLUE, NAURU_GOLD = '#DE2910', '#2B4C9B', '#002B7F', '#FFC61E'

# ---------- 1. the rock with a battery inside
def battery(c, x, y, s=1.0, glow=1.0):
    """Battery cell standing upright: navy body, gold cap + band, gold lightning bolt; soft gold glow."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: c.drawCircle(0, 0, 150, fp(GOLD, int(90 * glow), blur=40))
    rect(c, -48, -86, 48, 92, NAVY2, 6, r=14); rect(c, -22, -106, 22, -86, GOLD, 5, r=4); rect(c, -48, 40, 48, 58, GOLD, 0)
    poly(c, [(8, -66), (-24, 4), (0, 4), (-10, 60), (26, -16), (2, -16)], GOLD, 4)
    c.restore()

def nodule(c, x, y, r, seed=5, crack=0.0, glow=0.0, rot=0.0):
    """A potato-sized nodule. crack 0..1 splits it open (halves swing apart) to show the battery inside."""
    c.save(); c.translate(x, y); c.rotate(rot)
    p = nodule_shape(0, 0, r, seed, squash=.78)
    def body(clip_l):
        c.save(); c.clipRect(skia.Rect(-r * 2, -r * 2, 0, r * 2) if clip_l else skia.Rect(0, -r * 2, r * 2, r * 2))
        c.drawPath(p, fp(ROCK)); rnd = random.Random(seed)
        c.save(); c.clipPath(p, doAntiAlias=True)
        for _ in range(16):
            a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(.1, .8) * r
            circ(c, d * math.cos(a), d * math.sin(a) * .78, rnd.uniform(.08, .18) * r, ROCK_HI, max(1.5, r * .02), v=ROCK_D)
        c.restore(); c.drawPath(p, ink(max(3, r * .05)))
        if crack > 0:                                                    # the broken face: dark grey layers (growth rings)
            for k in range(4): line(c, 0, -r * .7 + k * r * .45, 0, -r * .5 + k * r * .45, max(2, r * .03), (90, 82, 74))
        c.restore()
    if crack <= 0: body(True); body(False)
    else:
        k = ease_out(crack); gap = r * .95 * k
        battery(c, 0, 0, r / 150, glow=max(glow, k))
        for side, sgn in ((True, -1), (False, 1)):
            c.save(); c.translate(sgn * gap, r * .1 * k); c.rotate(sgn * 16 * k); body(side); c.restore()
    c.restore()

def hand_rock(c, x, y, s=1.0, crack=0.0, glow=0.0, t=0.0):
    """Close-up: a hand (navy sleeve, white cuff) holding the nodule in the palm. (x, y) = rock centre."""
    c.save(); c.translate(x, y + 2 * math.sin(t * 1.6)); c.scale(s, s)
    poly(c, [(260, 150), (620, 330), (620, 620), (180, 420)], '#2B3348', 6)              # sleeve from the bottom right
    poly(c, [(200, 150), (290, 150), (220, 430), (130, 400)], PAPER, 5)                  # cuff
    c.drawOval(skia.Rect(-230, 40, 230, 250), fp(SKIN)); c.drawOval(skia.Rect(-230, 40, 230, 250), ink(6))   # palm
    nodule(c, 0, -10, 150, seed=5, crack=crack, glow=glow)
    for i, fx in enumerate((-170, -95, -20, 55)):                                        # curled fingers in front of the rock
        rect(c, fx, 120 - abs(i - 1.5) * 10, fx + 70, 205, SKIN, 5, r=30)
    c.save(); c.translate(185, 60); c.rotate(-28); rect(c, -36, -110, 36, 60, SKIN, 5, r=34); c.drawOval(skia.Rect(-20, -100, 20, -60), fp(SKIN_D)); c.restore()   # thumb along the rock
    c.restore()

def metal_chips(c, x, y, s=1.0, u=1.0):
    """The four metals pop out one by one: flat chips in their real metal colours with Barlow labels."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (name, col) in enumerate(METALS):
        k = ease_out(min(max(u * 4 - i, 0), 1))
        if k <= 0: continue
        cx = -390 + i * 260; cy = lerp(60, 0, k)
        c.save(); c.translate(cx, cy); c.scale(k, k)
        poly(c, [(-80, -40), (-20, -70), (70, -50), (90, 20), (30, 64), (-70, 50)], col, 6)
        poly(c, [(-50, -30), (-10, -50), (40, -36), (10, -10)], WHITE if name != 'COBALT' else '#6E93D6', 0)   # shine
        rect(c, -116, 92, 116, 146, PAPER, 4, r=6); label(c, name, 0, 132, 40, NAVY, font=F_LABEL, align='center', skew=0)
        c.restore()
    c.restore()

# ---------- 2. depth gauge
def depth_gauge(c, x, y, s=1.0, depth=0.0, maxd=20000, title='DEPTH'):
    """Vertical gauge, 0 ft at the top. The water column darkens down to `depth`; a gold arrow + an orange readout follow it."""
    c.save(); c.translate(x, y); c.scale(s, s)
    top, bot = -420, 420; rect(c, -120, top - 90, 120, bot + 40, NAVY, 6, r=18)
    label(c, title + ' (FT)', 0, top - 40, 40, GOLD, font=F_LABEL, align='center', skew=0)
    rect(c, -40, top, 40, bot, '#0D1630', 4, r=10)
    dy = top + (bot - top) * min(depth / maxd, 1)
    for k in range(12):                                                  # water darkens with depth (light fades)
        y0 = top + (dy - top) * k / 12; y1 = top + (dy - top) * (k + 1) / 12
        c.drawRect(skia.Rect(-36, y0, 36, y1 + 1), fp((int(255 * (.33 - k * .025)), int(255 * (.55 - k * .04)), int(255 * (.85 - k * .05)))))
    for v in range(0, maxd + 1, 2500):
        ty = top + (bot - top) * v / maxd; line(c, 40, ty, 70 if v % 5000 == 0 else 58, ty, 4, WHITE)
        if v % 5000 == 0: label(c, f'{v:,}', 78, ty + 12, 32, WHITE, font=F_LABEL, skew=0)
    poly(c, [(-44, dy), (-92, dy - 26), (-92, dy + 26)], GOLD, 4)
    txt = f'{int(depth)}'; fnt = skia.Font(F_COUNTER, 46); tw = fnt.measureText(txt)
    bx1 = -100; bx0 = bx1 - tw - 56; rect(c, bx0, dy - 40, bx1, dy + 40, '#0D1630', 4, r=8)   # box sized to the digits, padding kept
    label(c, txt, (bx0 + bx1) / 2, dy + 23, 46, ORANGE, font=F_COUNTER, align='center', skew=0)
    c.restore()

# ---------- 3. seabed chessboard
def _sq(i, j, w, d):
    """Perspective point of board coordinate (i across 0..8, j deep 0..8); front edge width w, depth d."""
    k = j / 8; sc = lerp(1, .55, k); return ((i / 8 - .5) * w * sc, -d * (1 - (1 - k) ** 1.15))

def _piece(c, x, y, h, col, kind='pawn', stroke=4):
    if kind == 'pawn':
        rect(c, x - h * .32, y - h * .16, x + h * .32, y, col, stroke, r=h * .05)
        poly(c, [(x - h * .2, y - h * .16), (x + h * .2, y - h * .16), (x + h * .1, y - h * .62), (x - h * .1, y - h * .62)], col, stroke)
        circ(c, x, y - h * .74, h * .18, col, stroke)
    else:                                                                # rook (castle)
        rect(c, x - h * .32, y - h * .16, x + h * .32, y, col, stroke, r=h * .05); rect(c, x - h * .2, y - h * .78, x + h * .2, y - h * .16, col, stroke)
        for k in (-1, 0, 1): rect(c, x + k * h * .15 - h * .06, y - h * .95, x + k * h * .15 + h * .06, y - h * .78, col, stroke)

RED_SQ = ((2, 5), (4, 6), (5, 3), (3, 2), (6, 5))
BLUE_SQ = ((6, 1), (4, 1), (3, 0))

def chessboard(c, x, y, s=1.0, red=0.0, blue=0.0, nauru=0.0, door=0.0):
    """Chessboard lying on the seabed (front edge at y). red / blue 0..1 = how many of the China / US pieces have landed (they
    drop in one by one), nauru 0..1 pops in a small Nauru piece, door 0..1 opens the little door it holds."""
    c.save(); c.translate(x, y); c.scale(s, s); w, d = 900, 420
    corners = [_sq(0, 0, w, d), _sq(8, 0, w, d), _sq(8, 8, w, d), _sq(0, 8, w, d)]
    poly(c, [(px * 1.06, py + 26) for px, py in corners[:2]] + [(px * 1.06, py - 14) for px, py in corners[2:]], '#5A3E26', 6)   # wood rim
    for i in range(8):
        for j in range(8):
            q = [_sq(i, j, w, d), _sq(i + 1, j, w, d), _sq(i + 1, j + 1, w, d), _sq(i, j + 1, w, d)]
            poly(c, q, '#E2D3B0' if (i + j) % 2 == 0 else '#6B4B2E', 2)
    todo = []                                                            # all pieces drawn back to front
    for lst, k, col, kind in ((BLUE_SQ, blue, US_BLUE, 'rook'), (RED_SQ, red, CHINA_RED, 'pawn')):
        n = len(lst) * k
        for idx, (i, j) in enumerate(lst):
            a = min(max(n - idx, 0), 1)
            if a > 0: todo.append((j, i, a, col, kind))
    for j, i, a, col, kind in sorted(todo, key=lambda e: -e[0]):
        px, py = _sq(i + .5, j + .5, w, d); h = 120 * lerp(1, .6, j / 8)
        _piece(c, px, py - (1 - ease_out(a)) * 300, h, col, kind)
    if nauru > 0:                                                        # small Nauru piece holding a door open
        k = ease_out(nauru); px, py = _sq(1.5, 2.5, w, d); h = 100 * k
        dk = ease_out(door); rect(c, px + 20, py - 150 * k, px + 90, py, '#3B2A1C', 4)       # door frame
        poly(c, [(px + 26, py - 144 * k), (px + 26 + 58 * (1 - dk * .75), py - 144 * k - 10 * dk), (px + 26 + 58 * (1 - dk * .75), py + 8 * dk), (px + 26, py)], '#C9A273', 3)
        _piece(c, px - 20, py, h, NAURU_BLUE); rect(c, px - 20 - h * .3, py - h * .1, px - 20 + h * .3, py - h * .05, NAURU_GOLD, 0)
        circ(c, px - 20, py - h * .74, h * .07, WHITE, 0)
    c.restore()

# ---------- 4. dark oxygen bubbles
def bubbles(c, x, y, s=1.0, t=0.0, n=9, height=520, spark=0.0):
    """Bubbles rising from a point (a nodule top). spark 0..1 = a small gold spark at the source (the 'battery')."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if spark > 0: c.drawCircle(0, 0, 50, fp(GOLD, int(160 * spark), blur=16)); poly(c, [(0, -26), (8, -6), (26, 0), (8, 6), (0, 26), (-8, 6), (-26, 0), (-8, -6)], GOLD, 0)
    for k in range(n):
        p = (t * .35 + k / n) % 1; r = 10 + (k * 7) % 16 + p * 8
        bx = 18 * math.sin(t * 2 + k * 1.7) * p + ((k % 3) - 1) * 14; by = -p * height
        a = int(255 * min(1, (1 - p) * 2.2))
        c.drawCircle(bx, by, r, fp('#BFD9F2', int(a * .18))); c.drawCircle(bx, by, r, ink(3, '#BFD9F2', a))
        c.drawCircle(bx - r * .35, by - r * .35, r * .22, fp(WHITE, a))
    c.restore()

# ---------- 5. collector (Kunpeng)
def collector(c, x, y, s=1.0, t=0.0, livery='kunpeng', intake=0.0, plume=0.0, lamps=True, face=-1):
    """Seabed nodule collector seen from the side: two tracks, box body, lamp mast, wide intake at the front.
    livery 'kunpeng' = yellow body + KUNPENG + small China flag (Minmetals logo NOT drawn until its colours are verified);
    'generic' = white/grey body, no name (CH4 'a mining machine'). intake 0..1 = suction lines + nodules flying in;
    plume 0..1 = brown sediment cloud behind; face -1 = intake on the left. (x, y) = ground point under the middle."""
    body, dark = ('#F2C230', '#B88F1C') if livery == 'kunpeng' else ('#E4E4DF', '#A9AAA5')
    c.save(); c.translate(x, y); c.scale(s * face * -1, s)                # face=-1: intake left (default drawing faces left)
    if plume > 0:
        for k in range(7):
            p = (t * .25 + k / 7) % 1; r = 90 + p * 260
            c.drawCircle(300 + p * 560, -60 - p * 180 + 30 * math.sin(k), r * .8, fp('#CBB994', int(200 * plume * (1 - p) ** .7), blur=14))
    for tx in (-1, 1):                                                   # tracks (far one darker)
        rect(c, -300, -110 if tx < 0 else -100, 300, 0, '#2E3138' if tx > 0 else '#1E2026', 5, r=50)
        if tx > 0:
            for k in range(6): circ(c, -240 + k * 96, -50, 32, '#5A5E66', 4); circ(c, -240 + k * 96, -50, 8, '#2E3138', 3)
            off = (t * 120) % 40
            for k in range(16): line(c, -280 + k * 38 + off * 0, -2, -270 + k * 38, -14, 3, (20, 20, 24))
    rect(c, -260, -300, 260, -100, body, 6, r=18); rect(c, -260, -150, 260, -110, dark, 4)   # body + lower band
    for k in range(3): rect(c, -200 + k * 150, -270, -100 + k * 150, -180, dark, 3, r=8)     # access panels
    if livery == 'kunpeng':
        label(c, 'KUNPENG', 120, -200, 52, NAVY, font=F_LABEL, align='center', skew=0)
        rect(c, 170, -284, 236, -240, CHINA_RED, 3); poly(c, [(184, -276), (188, -266), (198, -266), (190, -260), (193, -250), (184, -256), (175, -250), (178, -260), (170, -266), (180, -266)], NAURU_GOLD, 0)
    poly(c, [(-260, -230), (-380, -260), (-400, -40), (-300, -20), (-260, -110)], '#3C4048', 6)   # intake head
    rect(c, -410, -60, -380, 6, '#2E3138', 4)
    line(c, -180, -300, -180, -380, 8, (60, 64, 72)); rect(c, -230, -420, -130, -380, '#3C4048', 5, r=6)   # lamp mast
    if lamps:
        for lx in (-215, -145): circ(c, lx, -400, 14, '#FFE2A0', 3)
        cone = skia.Path(); cone.moveTo(-180, -400); cone.lineTo(-760, -40); cone.lineTo(-420, 80); cone.close()
        c.drawPath(cone, fp('#FFE9B8', 95, blur=22))
    if intake > 0:
        for k in range(6):
            p = (t * 1.4 + k / 6) % 1; px = lerp(-760, -400, p); py = lerp(-10 + (k % 3) * 18, -60, p)
            c.drawCircle(px, py, 18 - p * 8, fp(ROCK)); c.drawCircle(px, py, 18 - p * 8, ink(3))
            line(c, px - 40, py, px - 10, py, 3, (230, 220, 200), int(200 * intake * (1 - p)))
    c.restore()

# ---------- batch 2 (LOCKED by the owner 30 Nov 2026): winch + lander
def winch(c, x, y, s=1.0, t=0.0, pay=0.0, cable=400):
    """Big deep-sea winch (Haiwei GD11000 type, generic), three-quarter view: a horizontal drum wound with cable between two
    round flanges on a steel base. pay > 0 turns the drum (cable wraps slide, flange spokes turn) and runs the cable out to
    the right and down. (x, y) = drum centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -380, 150, 380, 200, '#3C424C', 6)                                                               # base
    for fx in (-330, 330): poly(c, [(fx - 50, 150), (fx - 20, -40), (fx + 20, -40), (fx + 50, 150)], '#5A616C', 5)   # stands
    rect(c, -300, -120, 300, 120, '#2A2E36', 5)                                                              # drum core
    off = (t * pay * 40) % 22
    for k in range(28):                                                                                      # cable wraps
        xx = -290 + k * 21.5 + off
        if xx < 290: c.drawLine(xx, -116, xx + 8, 116, ink(7, '#8C9098'))
    for fx in (-320, 320):                                                                                   # flanges with turning spokes
        c.drawOval(skia.Rect(fx - 40, -170, fx + 40, 170), fp('#5A616C')); c.drawOval(skia.Rect(fx - 40, -170, fx + 40, 170), ink(6))
        for a in range(4):
            ang = math.radians(a * 45 + t * pay * 90); c.drawLine(fx, 0, fx + 34 * math.cos(ang), 150 * math.sin(ang), ink(4, '#2E3138'))
        circ(c, fx, 0, 16, '#8C9098', 4)
    line(c, 280, -116, 420, -180, 8, (30, 30, 34)); line(c, 420, -180, 470, cable, 8, (30, 30, 34))       # cable to the sheave, then down
    circ(c, 430, -180, 30, '#5A616C', 5)
    if pay > 0:
        for k in range(4):
            yy = -150 + ((t * 300 + k * 90) % (cable + 150)); xx = 420 + (yy + 180) / (cable + 180) * 50
            line(c, xx + 10, yy, xx + 12, yy + 22, 3, '#C9CBD0')
    c.restore()

def lander(c, x, y, s=1.0, t=0.0, lamp=1.0, sensor=0.0):
    """Science lander on the seabed: tripod frame, yellow float spheres on top, sensor chambers pushed into the mud,
    a lamp (beam if lamp > 0); sensor 0..1 = a small readout screen whose line climbs (oxygen reading). (x, y) = ground centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if lamp > 0:
        beam = skia.Path(); beam.moveTo(120, -330); beam.lineTo(420, 30); beam.lineTo(-60, 30); beam.close(); c.drawPath(beam, fp('#FFE9B8', int(80 * lamp), blur=22))
    for lx, rx in ((-190, -60), (190, 60)): line(c, lx, 0, rx, -380, 10, (150, 156, 164))
    line(c, 0, 0, 0, -380, 10, (130, 136, 144)); rect(c, -150, -400, 150, -370, '#9AA0A8', 5)
    for k in range(3): circ(c, -100 + k * 100, -440, 46, '#E8B92E', 5)                                       # floats
    for k in range(3):                                                                                       # sensor chambers in the mud
        rect(c, -120 + k * 90, -120, -70 + k * 90, 10, '#C9CBD0', 4, r=6); rect(c, -120 + k * 90, -30, -70 + k * 90, 10, '#9AA0A8', 0)
    rect(c, 90, -350, 150, -310, '#3C424C', 4); circ(c, 120, -330, 14, '#FFE2A0', 3)                        # lamp
    if sensor > 0:
        rect(c, -260, -300, -110, -200, '#0D1630', 4, r=6)
        pts = [(-250 + i * 14, -215 - (i * i * .9) * min(sensor * 1.2, 1)) for i in range(11)]
        for a_, b_ in zip(pts, pts[1:]): line(c, a_[0], a_[1], b_[0], max(b_[1], -295), 3, '#BFD9F2')
        label(c, 'O2', -185, -305, 26, GOLD, font=F_LABEL, align='center', skew=0)
    c.restore()
