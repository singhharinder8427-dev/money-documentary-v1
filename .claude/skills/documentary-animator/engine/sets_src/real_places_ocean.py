"""REAL PLACES for "The Race for the Ocean Floor" (30 Nov 2026). Same method as real_places.py (CLAUDE.md 3d): drawn flat in REAL
colours (fresh shapes, never traced), then looks.real_night brands it.
Seabed look (owner OK 30 Nov 2026): three miles down there is no sky - the "sky" is black-navy water (real_night's navy + dots,
its specks read as marine snow); the ONLY light is a robot / lander lamp, so real colours show only inside the lamp pool.
Real colours (CCZ photos, e.g. ISA / NOAA / Smithsonian): pale brown-grey sediment, black-brown knobbly nodules lying half
buried, white glass sponges on stalks, pink-purple sea cucumbers, pale sea anemones.
Sets: seabed (wide, horizon), seabed_low (low angle, big nodules in front).
Status: seabed + seabed_low LOCKED by the owner 30 Nov 2026."""
import math, random
import skia
from engine.core import W, H
from engine.sets_src.night_scenes import rect, line, poly, circ, fp, ink
from engine.sets_src.real_places import _night, _pl

WATER = ('#1C2850', '#22305C', '#2A3A6A')      # treated as "sky" by real_night (navy gradient + specks = marine snow)
SED, SED_FAR, SED_D = '#B4A486', '#9A8B70', '#8A7C62'
ROCK, ROCK_HI, ROCK_D = '#2F2A25', '#4E453C', '#1E1A17'

def nodule_shape(cx, cy, r, seed, squash=.62):
    """Knobbly potato outline (many small bumps), as a skia Path."""
    rnd = random.Random(seed); n = 22; pts = []
    lobes = [rnd.uniform(-.12, .12) for _ in range(5)]
    for i in range(n):
        a = i / n * 2 * math.pi
        rr = r * (1 + sum(l * math.cos((k + 2) * a + k) for k, l in enumerate(lobes)) + rnd.uniform(-.05, .05))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * squash))
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(n):                                    # bumps: quad curves bulging out between points
        x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % n]; mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = mx - cx, (my - cy) / squash; d = math.hypot(dx, dy) or 1
        p.quadTo(mx + dx / d * r * .07, my + dy / d * r * .07 * squash, x1, y1)
    p.close(); return p

def draw_nodule(c, cx, cy, r, seed, w=None):
    """One nodule lying on the sediment: shadow, dark body, lighter knobs on top."""
    w = w if w is not None else max(1.5, r * .07)
    c.drawOval(skia.Rect(cx - r * 1.05, cy + r * .1, cx + r * 1.05, cy + r * .62), fp(SED_D))
    p = nodule_shape(cx, cy, r, seed); c.drawPath(p, fp(ROCK)); c.drawPath(p, ink(w))
    rnd = random.Random(seed + 7)
    c.save(); c.clipPath(p, doAntiAlias=True)
    for _ in range(int(5 + r / 6)):
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95); d = rnd.uniform(.15, .75) * r
        circ(c, cx + d * math.cos(a), cy + d * math.sin(a) * .62, rnd.uniform(.1, .22) * r, ROCK_HI, 0)
    c.drawRect(skia.Rect(cx - r * 1.2, cy + r * .28, cx + r * 1.2, cy + r), fp(ROCK_D))   # half buried: dark lower edge
    c.restore()

def _sponge(c, x, y, s):
    line(c, x, y, x + 6 * s, y - 120 * s, 4 * s, (226, 222, 210))
    p = skia.Path(); p.moveTo(x - 30 * s, y - 120 * s); p.quadTo(x + 6 * s, y - 230 * s, x + 44 * s, y - 120 * s); p.quadTo(x + 6 * s, y - 140 * s, x - 30 * s, y - 120 * s); p.close()
    c.drawPath(p, fp('#EAE6DA')); c.drawPath(p, ink(3 * s))
    for k in range(3): line(c, x - 18 * s + k * 18 * s, y - 128 * s, x - 4 * s + k * 12 * s, y - 190 * s, 2 * s, (180, 176, 166))

def _cucumber(c, x, y, s, col='#C98BA8'):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 60 * s, y - 22 * s, x + 60 * s, y + 10 * s), 20 * s, 20 * s))
    c.drawPath(p, fp(col)); c.drawPath(p, ink(3 * s))
    for k in range(5): circ(c, x - 44 * s + k * 22 * s, y - 22 * s, 5 * s, col, 2 * s)

def _anemone(c, x, y, s):
    circ(c, x, y - 14 * s, 16 * s, '#E7D8C8', 3 * s)
    for k in range(9):
        a = math.radians(200 + k * 17.5); line(c, x, y - 20 * s, x + 46 * s * math.cos(a), y - 20 * s + 46 * s * math.sin(a), 3 * s, (231, 216, 200))

def _field(c, horizon, n, rmin, rmax, seed, y_from=None):
    """Nodules scattered in perspective: smaller and denser near the horizon."""
    rnd = random.Random(seed); y0 = horizon + 6 if y_from is None else y_from; items = []
    for i in range(n):
        k = rnd.random() ** 1.7; y = y0 + (H + 40 - y0) * k
        r = rmin + (rmax - rmin) * k * rnd.uniform(.7, 1.2); items.append((y, rnd.uniform(-60, W + 60), r, seed * 1000 + i))
    for y, x, r, sd in sorted(items): draw_nodule(c, x, y, r, sd)

def draw_seabed(c):
    """Wide: dark water above a low horizon, pale sediment plain carpeted with nodules, a sponge, sea cucumbers, an anemone."""
    hz = 470
    for k, (y0, y1) in enumerate(((0, hz * .45), (hz * .45, hz * .78), (hz * .78, hz))): c.drawRect(skia.Rect(0, y0, W, y1 + 1), fp(WATER[k]))
    c.drawRect(skia.Rect(0, hz, W, H), fp(SED))
    c.drawRect(skia.Rect(0, hz, W, hz + 60), fp(SED_FAR))
    for k in range(9):                                                    # soft ripples in the sediment
        y = hz + 70 + k * k * 9; line(c, 0, y, W, y + (k % 2) * 6, 2, (160, 146, 120), 140)
    _field(c, hz, 230, 5, 62, 11)
    _sponge(c, 1460, 720, 1.0); _sponge(c, 380, 600, .55)
    _cucumber(c, 640, 930, 1.0); _cucumber(c, 1300, 640, .5, '#B97F9C'); _anemone(c, 1720, 1000, 1.1)

def seabed_night():
    return _night([(900, 880, 640, 1.0, 1.9), _pl(1460, 700, 220, .45)], src=('#FFFFFE',), sky=WATER)

def draw_seabed_low(c):
    """Low angle: horizon high, big nodules close to the lens at the bottom (for the rock / chessboard / collector shots)."""
    hz = 330
    for k, (y0, y1) in enumerate(((0, hz * .45), (hz * .45, hz * .78), (hz * .78, hz))): c.drawRect(skia.Rect(0, y0, W, y1 + 1), fp(WATER[k]))
    c.drawRect(skia.Rect(0, hz, W, H), fp(SED)); c.drawRect(skia.Rect(0, hz, W, hz + 40), fp(SED_FAR))
    for k in range(10):
        y = hz + 50 + k * k * 8; line(c, 0, y, W, y + (k % 2) * 6, 2, (160, 146, 120), 140)
    _field(c, hz, 170, 4, 40, 23, y_from=hz + 4)
    _sponge(c, 300, 560, .8); _cucumber(c, 1560, 620, .7)
    for x, y, r, sd in ((180, 1010, 150, 1), (1720, 980, 170, 2), (520, 1070, 110, 3), (1400, 1080, 100, 4)): draw_nodule(c, x, y, r, sd, w=6)

def seabed_low_night():
    return _night([(960, 800, 720, 1.0, 1.7)], src=('#FFFFFE',), sky=WATER)

# =====================================================================================================================
# Batch 2 (LOCKED by the owner 30 Nov 2026): the ship. A generic deep-sea research / mining support vessel (no real ship copied):
# white superstructure, dark-blue hull, red-brown antifouling at the waterline, yellow A-frame + big winch at the stern,
# deck floodlights. National flags are added per shot with anim.flag (China in CH2), never baked in.
from engine.sets_src.real_places import LIT, BULB, LAMP, SCREEN
NSKY = ('#2A2F5A', '#363C6E', '#454B80')
SEA, SEA2 = '#1E3A5C', '#28496E'
HULL, HULL_D, BOTTOM, SUPER = '#33507F', '#1A2846', '#A84A36', '#E9E7E1'
AFRAME = '#E8B92E'

def _sky(c, hz):
    for k, (y0, y1) in enumerate(((0, hz * .45), (hz * .45, hz * .78), (hz * .78, hz))): c.drawRect(skia.Rect(0, y0, W, y1 + 1), fp(NSKY[k]))

def _waves(c, y0, y1, seed=3):
    rnd = random.Random(seed)
    c.drawRect(skia.Rect(0, y0, W, y1), fp(SEA))
    for k in range(40):
        y = y0 + (y1 - y0) * (k / 40) ** 1.4; x = rnd.uniform(-100, W); L = 40 + 140 * (k / 40)
        line(c, x, y, x + L, y, 2 + k / 14, (52, 88, 128), 200)

def draw_ship_sea(c):
    """Wide: the ship side-on, alone on a dark Pacific at night, deck floodlights on, light streaks on the water."""
    hz = 600; _sky(c, hz); _waves(c, hz, H)
    x0, x1, wl = 260, 1640, 720                                          # bow on the left, stern on the right
    p = skia.Path(); p.moveTo(x0, wl - 150); p.lineTo(x1, wl - 130); p.lineTo(x1 - 20, wl + 10); p.lineTo(x0 + 140, wl + 10); p.close()
    c.drawPath(p, fp(HULL)); c.drawPath(p, ink(5))
    poly(c, [(x0 + 110, wl - 20), (x1 - 18, wl - 20), (x1 - 20, wl + 10), (x0 + 140, wl + 10)], BOTTOM, 4)   # antifouling band
    for k in range(9): circ(c, x0 + 260 + k * 110, wl - 90, 9, LIT if k % 3 else '#3A4A6A', 3)              # portholes
    line(c, x0 + 40, wl - 128, x1 - 4, wl - 110, 5, (220, 222, 226))                                        # white sheer line along the deck edge
    rect(c, 520, wl - 330, 1080, wl - 145, SUPER, 5); rect(c, 600, wl - 430, 960, wl - 330, SUPER, 5)        # superstructure
    rect(c, 640, wl - 470, 920, wl - 430, SUPER, 5)                                                          # bridge
    for k in range(6): rect(c, 655 + k * 44, wl - 462, 690 + k * 44, wl - 440, LIT, 2)                       # bridge windows
    for r_ in range(2):
        for k in range(8): rect(c, 545 + k * 64, wl - 300 + r_ * 70, 590 + k * 64, wl - 268 + r_ * 70, LIT if (k + r_) % 3 else '#B9B6AE', 2)
    line(c, 780, wl - 470, 780, wl - 620, 6, (60, 64, 72)); line(c, 740, wl - 580, 820, wl - 580, 4, (60, 64, 72))   # mast
    circ(c, 780, wl - 626, 8, BULB, 3)
    rect(c, 1080, wl - 175, x1, wl - 145, '#C9CBD0', 4)                                                     # aft working deck
    poly(c, [(1470, wl - 175), (1530, wl - 470), (1560, wl - 470), (1520, wl - 175)], AFRAME, 5)            # A-frame legs
    poly(c, [(1580, wl - 175), (1620, wl - 470), (1650, wl - 470), (1630, wl - 175)], AFRAME, 5)
    rect(c, 1520, wl - 490, 1670, wl - 455, AFRAME, 5); line(c, 1650, wl - 455, 1720, wl + 60, 3, (30, 30, 34))   # top beam + cable into the sea
    circ(c, 1230, wl - 230, 60, '#5A616C', 5); circ(c, 1230, wl - 230, 18, '#2E3138', 4)                    # winch drum
    for fx in (1140, 1380): line(c, fx, wl - 175, fx, wl - 300, 5, (60, 64, 72)); rect(c, fx - 26, wl - 316, fx + 26, wl - 296, LAMP, 3)   # floodlight poles
    for k in range(6):                                                                                       # light streaks on the water
        y = wl + 40 + k * 46; rect(c, 1100 + k * 12, y, 1500 - k * 20, y + 8 - k, '#E8D49A', 0)

def ship_sea_night():
    return _night([_pl(1250, 600, 420, .7), _pl(800, 300, 260, .4), (950, 680, 820, .75, 3.2)], glows=[(1140, 413, 24), (1380, 413, 24), (780, 94, 14)],
                  src=(LIT, BULB, LAMP, '#E8D49A'), sky=NSKY)

def draw_ship_deck(c):
    """On deck at the stern, looking aft: A-frame over the open sea, the winch drum on the left, rail, floodlights.
    Actors stand on the steel deck (spots left / right / rail)."""
    hz = 470; _sky(c, hz); _waves(c, hz, 700, seed=8)
    rect(c, -10, 690, W + 10, H + 10, '#9AA0A8', 0)                                                          # steel deck
    for k in range(12): line(c, 0, 700 + k * k * 3.2, W, 700 + k * k * 3.2, 2, (120, 126, 134), 200)
    for x in range(-200, W + 400, 160): line(c, 960 + (x - 960) * .35, 700, x, H, 2, (120, 126, 134), 160)
    rect(c, -10, 560, W + 10, 580, '#C9CBD0', 4)                                                             # rail
    for x in range(20, W, 110): rect(c, x, 580, x + 10, 700, '#C9CBD0', 3)
    rect(c, -10, 630, W + 10, 642, '#C9CBD0', 3)
    poly(c, [(700, 700), (780, 140), (830, 140), (770, 700)], AFRAME, 6); poly(c, [(1150, 700), (1090, 140), (1140, 140), (1220, 700)], AFRAME, 6)
    rect(c, 760, 100, 1160, 160, AFRAME, 6); circ(c, 960, 180, 34, '#5A616C', 5)                             # A-frame + sheave
    line(c, 960, 214, 960, 560, 4, (30, 30, 34))                                                             # cable down to the sea
    rect(c, 60, 760, 520, 1010, '#5A616C', 6, r=10)                                                          # winch housing
    c.drawOval(skia.Rect(150, 700, 430, 900), fp('#3C424C')); c.drawOval(skia.Rect(150, 700, 430, 900), ink(6))   # drum
    for k in range(9): c.drawArc(skia.Rect(170 + k * 4, 720 + k * 3, 410 - k * 4, 880 - k * 3), 200, 140, False, ink(3, '#2A2E36'))
    rect(c, 230, 1010, 350, 1060, '#2E3138', 4)
    for fx in (520, 1420):
        line(c, fx, 690, fx, 300, 8, (60, 64, 72)); rect(c, fx - 40, 270, fx + 40, 304, LAMP, 4)              # floodlights
    rect(c, 1500, 740, 1820, 960, '#E8E7E2', 5)                                                              # sample bench / box

def ship_deck_night():
    return _night([_pl(520, 820, 520, .9), _pl(1420, 820, 520, .9), _pl(960, 760, 360, .5)], glows=[(520, 287, 34), (1420, 287, 34)],
                  src=(LAMP,), sky=NSKY)

def draw_control_room(c):
    """Ship control room at night: wide windows on the dark sea, a row of consoles with sonar / positioning / camera screens."""
    rect(c, -10, -10, W + 10, 640, '#4E5866', 0)                                                             # walls
    rect(c, 80, 90, W - 80, 420, '#0F1A30', 6)                                                               # window band (night sea)
    c.drawRect(skia.Rect(84, 300, W - 84, 416), fp('#16284A'))
    for k in range(8): line(c, 120 + k * 230, 330 + (k % 3) * 22, 220 + k * 230, 330 + (k % 3) * 22, 2, (52, 88, 128))   # waves
    circ(c, 1500, 170, 26, '#DCE6F2', 3)                                                                   # moon
    for k in range(4): rect(c, 1470 + k * 6, 310 + k * 24, 1530 - k * 6, 316 + k * 24, '#DCE6F2', 0)       # moon path on the sea
    for x in range(80, W, 352): line(c, x, 90, x, 420, 10, (60, 68, 80))
    rect(c, -10, 640, W + 10, H + 10, '#3C4450', 0)                                                          # floor
    for x in range(-200, W + 400, 200): line(c, 960 + (x - 960) * .4, 640, x, H, 2, (70, 78, 90), 140)
    poly(c, [(60, 640), (W - 60, 640), (W - 20, 780), (20, 780)], '#2E3440', 6)                             # console desk
    rect(c, 20, 780, W - 20, 820, '#232831', 5)
    scr = [(180, 460, 520, 640, 'sonar'), (600, 450, 960, 640, 'pos'), (1040, 450, 1400, 640, 'cam'), (1480, 460, 1760, 640, 'data')]
    for x0, y0, x1, y1, kind in scr:
        rect(c, x0 - 10, y0 - 10, x1 + 10, y1 + 6, '#1C2028', 5, r=6); c.drawRect(skia.Rect(x0, y0, x1, y1), fp(SCREEN))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if kind == 'sonar':
            for r_ in (30, 60, 85): c.drawCircle(cx, cy, r_, ink(2, '#BFE0FF'))
            c.drawLine(cx, cy, cx + 80, cy - 40, ink(3, '#E6F4FF'))
        elif kind == 'pos':
            for gx in range(int(x0) + 30, int(x1), 40): c.drawLine(gx, y0 + 6, gx, y1 - 6, ink(1, '#9CC8F2'))
            for gy in range(int(y0) + 30, int(y1), 40): c.drawLine(x0 + 6, gy, x1 - 6, gy, ink(1, '#9CC8F2'))
            c.drawCircle(cx + 40, cy - 10, 26, ink(3, '#E6F4FF')); c.drawCircle(cx + 40, cy - 10, 6, fp('#E6F4FF'))
        elif kind == 'cam':
            c.drawRect(skia.Rect(x0 + 8, cy + 30, x1 - 8, y1 - 8), fp('#7FA6CF'))
            for k in range(7): c.drawOval(skia.Rect(x0 + 30 + k * 46, cy + 46 + (k % 2) * 16, x0 + 62 + k * 46, cy + 64 + (k % 2) * 16), fp('#2A3550'))
        else:
            for k in range(7): c.drawRect(skia.Rect(x0 + 20, y0 + 20 + k * 24, x0 + 40 + (k * 53) % 200, y0 + 32 + k * 24), fp('#D6ECFF'))
    for k in range(5): rect(c, 300 + k * 300, 700, 360 + k * 300, 720, '#4A5260', 3)                         # keyboards / joysticks

def control_room_night():
    return _night([_pl(960, 560, 700, .55)], glows=[(1500, 170, 20)], src=(SCREEN, '#DCE6F2'))
