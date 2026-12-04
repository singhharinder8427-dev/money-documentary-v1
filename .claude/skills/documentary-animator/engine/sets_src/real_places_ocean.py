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
from engine.core import F_LABEL
from engine.sets_src.real_places import _night, _pl
from engine.core import OBJ_AMBER_E8B92E, OBJ_AMBER_F2C230  # theme colours (owner, 4 Dec 2026)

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
AFRAME = OBJ_AMBER_E8B92E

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

# =====================================================================================================================
# Batch 4 (LOCKED by the owner 30 Nov 2026): places. ISA hall + Nauru + refinery + marine lab in the real-colour night look; showroom and
# nickel mine in the DAY look (ordinary life / "TMC's view", CLAUDE.md 4a). Generic drawings, no real photo copied.
ISA_BLUE = '#1F3F7A'            # ISA flag: emblem on a dark blue field (ISBA/8/A/12; FOTW)

def isa_emblem(c, x, y, r):
    """Rough ISA emblem (drawn fresh): light oval with a balance scale (post, beam, two hanging pans) over wavy sea lines,
    framed by two olive branches."""
    lw = max(2, r * .045); B = '#1F3F7A'
    c.drawOval(skia.Rect(x - r * .8, y - r, x + r * .8, y + r), fp('#E9EEF6')); c.drawOval(skia.Rect(x - r * .8, y - r, x + r * .8, y + r), ink(lw))
    line(c, x, y - r * .62, x, y + r * .02, lw * 1.3, B); poly(c, [(x - r * .14, y + r * .06), (x + r * .14, y + r * .06), (x, y - r * .08)], B, 0)   # post + foot
    line(c, x - r * .46, y - r * .55, x + r * .46, y - r * .55, lw * 1.3, B); circ(c, x, y - r * .66, r * .05, B, 0)                               # beam + knob
    for sx in (-1, 1):
        bx = x + sx * r * .46
        line(c, bx, y - r * .55, bx - r * .14, y - r * .25, lw * .7, B); line(c, bx, y - r * .55, bx + r * .14, y - r * .25, lw * .7, B)      # strings
        p = skia.Path(); p.moveTo(bx - r * .2, y - r * .25); p.quadTo(bx, y - r * .08, bx + r * .2, y - r * .25); p.close(); c.drawPath(p, fp(B))   # pan
    for k in range(3):
        p = skia.Path(); yy = y + r * (.25 + k * .19); p.moveTo(x - r * .55, yy)
        for i in range(4): p.quadTo(x - r * .55 + (i + .5) * r * .275, yy - r * .08 * (1 if i % 2 == 0 else -1), x - r * .55 + (i + 1) * r * .275, yy)
        c.drawPath(p, ink(lw, '#5B92E5'))
    for sx in (-1, 1):                                                   # olive branches hugging the oval
        stem = skia.Path(); stem.moveTo(x + sx * r * .2, y + r * 1.08); stem.quadTo(x + sx * r * 1.12, y + r * .7, x + sx * r * .92, y - r * .7)
        c.drawPath(stem, ink(lw, '#E9EEF6'))
        for k in range(6):
            tk = (k + .5) / 6; px = (1 - tk) ** 2 * (x + sx * r * .2) + 2 * (1 - tk) * tk * (x + sx * r * 1.12) + tk * tk * (x + sx * r * .92)
            py = (1 - tk) ** 2 * (y + r * 1.08) + 2 * (1 - tk) * tk * (y + r * .7) + tk * tk * (y - r * .7)
            c.save(); c.translate(px + sx * r * .08, py); c.rotate(sx * 35); c.drawOval(skia.Rect(-r * .06, -r * .13, r * .06, r * .13), fp('#E9EEF6')); c.restore()

def _plate(c, x, y, s, name):
    rect(c, x - 60 * s, y - 22 * s, x + 60 * s, y + 8 * s, '#F4EFE2', 3 * s)
    if name:
        f = skia.Font(F_LABEL, 22 * s); c.drawString(name, x - f.measureText(name) / 2, y - 1 * s, f, fp('#14213D'))

def _isa_podium(c):
    """Podium on the right, drawn IN FRONT of the speaker (real_fg)."""
    rect(c, 1560, 520, 1740, 760, '#6E5236', 5); rect(c, 1540, 500, 1760, 530, '#8A6A48', 4)
    c.drawOval(skia.Rect(1610, 600, 1690, 680), fp(ISA_BLUE)); c.drawOval(skia.Rect(1610, 600, 1690, 680), ink(3))

def draw_isa_hall(c):
    """UN-style assembly room (Kingston conference centre, generic): wood back wall, dais with the ISA emblem panel, podium on the
    right, curved rows of delegate desks with microphones and name plates in front. Spots: podium / floor."""
    rect(c, -10, -10, W + 10, 560, '#9A7A58', 0)                                                       # wood panelling
    for x in range(0, W, 96): line(c, x, 0, x, 560, 3, (130, 100, 72))
    for k in range(6): rect(c, 160 + k * 300, 30, 260 + k * 300, 70, BULB, 3)                          # ceiling lights
    rect(c, 700, 90, 1220, 470, ISA_BLUE, 6); isa_emblem(c, 960, 260, 120)                              # emblem panel
    f = skia.Font(F_LABEL, 34); txt_ = 'INTERNATIONAL SEABED AUTHORITY'; c.drawString(txt_, 960 - f.measureText(txt_) / 2, 440, f, fp('#E9EEF6'))
    rect(c, 300, 470, 1620, 600, '#6E5236', 5); rect(c, 300, 470, 1620, 500, '#8A6A48', 4)              # dais table
    for k in range(7): circ(c, 420 + k * 180, 462, 8, '#2A2E36', 2); line(c, 420 + k * 180, 462, 410 + k * 180, 430, 3, (40, 40, 46))
    rect(c, -10, 600, W + 10, H + 10, '#2F4E86', 0)                                                    # blue carpet
    _isa_podium(c)
    names = ('NAURU', '', 'CHINA', '', 'JAMAICA', '', 'TONGA', '', 'KIRIBATI', '', 'FRANCE', '', 'INDIA', '', 'BELGIUM', '')
    for row, (y, s) in enumerate(((790, .8), (930, 1.0))):                                              # curved desk rows
        p = skia.Path(); p.moveTo(-40, y + 40 * s); p.quadTo(960, y - 60 * s, W + 40, y + 40 * s); p.lineTo(W + 40, y + 120 * s); p.quadTo(960, y + 20 * s, -40, y + 120 * s); p.close()
        c.drawPath(p, fp('#7A5A3C')); c.drawPath(p, ink(5))
        for k in range(8):
            x = 120 + k * 240 + row * 60; yy = y + 40 * s - 100 * s * (1 - ((x - 960) / 1000) ** 2)
            line(c, x + 30 * s, yy, x + 46 * s, yy - 50 * s, 3, (40, 40, 46)); circ(c, x + 46 * s, yy - 52 * s, 6 * s, '#2A2E36', 2)
            _plate(c, x - 30 * s, yy + 6 * s, s, names[k + row * 8])

def isa_hall_night():
    return _night([_pl(960, 300, 600, .6), _pl(1650, 620, 300, .7), _pl(960, 900, 700, .45)], glows=[], src=(BULB, '#E9EEF6'), keep=(ISA_BLUE,))

def draw_nauru_air(c):
    """Nauru from the air at night: small round island, reef ring, beach, ring road with street lights and coast-side homes,
    green coastal belt, grey mined-out phosphate plateau ("Topside") inland, airstrip on the south-west coast."""
    _waves(c, -10, H + 10, seed=12); cx, cy = 980, 540
    for r_, col_ in ((430, '#3E8C9C'), (380, '#5FB3B0'), (330, '#E8DCB0'), (312, '#4E7A3A')): c.drawOval(skia.Rect(cx - r_ * 1.05, cy - r_, cx + r_ * 1.05, cy + r_), fp(col_))
    c.drawOval(skia.Rect(cx - 330 * 1.05, cy - 330, cx + 330 * 1.05, cy + 330), ink(4))
    p = nodule_shape(cx + 20, cy - 10, 230, 41, squash=.9); c.drawPath(p, fp('#9C9584')); c.drawPath(p, ink(3))   # phosphate plateau
    rnd = random.Random(4)
    for _ in range(40): circ(c, cx + rnd.uniform(-180, 200), cy + rnd.uniform(-180, 170), rnd.uniform(6, 16), '#7E776A', 0)   # pinnacles
    c.drawOval(skia.Rect(cx - 292 * 1.05, cy - 292, cx + 292 * 1.05, cy + 292), ink(6, '#C9CBD0'))           # ring road
    for k in range(48):
        a = k / 48 * 2 * math.pi; rx, ry = cx + 292 * 1.05 * math.cos(a), cy + 292 * math.sin(a)
        circ(c, rx, ry, 4, LIT, 0)
        if k % 2 == 0: rect(c, cx + 308 * 1.05 * math.cos(a) - 7, cy + 308 * math.sin(a) - 5, cx + 308 * 1.05 * math.cos(a) + 7, cy + 308 * math.sin(a) + 5, LIT if k % 4 else '#D9D6CF', 1)
    c.save(); c.translate(cx - 60, cy + 262); c.rotate(-10); rect(c, -140, -12, 140, 12, '#6E7078', 3); c.restore()   # airstrip

def nauru_air_night():
    return _night([(980, 540, 520, .55, 1.0)], src=(LIT,))

def draw_refinery(c):
    """Metal refinery at night (generic): tall stacks with red aviation lights, round tanks, pipe racks, a conveyor, sodium lights, steam."""
    hz = 760; _sky(c, hz)
    for x0, w_, h_ in ((180, 70, 520), (330, 60, 440), (1500, 80, 560)):
        rect(c, x0, hz - h_, x0 + w_, hz, '#8A8F98', 4); rect(c, x0, hz - h_ + 30, x0 + w_, hz - h_ + 60, '#C9CBD0', 3); circ(c, x0 + w_ / 2, hz - h_ - 8, 7, '#FF5A6E', 2)
        for k in range(3): c.drawCircle(x0 + w_ / 2 + 30 * k, hz - h_ - 60 - 70 * k, 50 + 20 * k, fp('#C9CDD6', 160))
    for x, r_ in ((700, 140), (1000, 120), (1260, 100)):
        rect(c, x - r_, hz - 230, x + r_, hz, '#B8BCC2', 5); c.drawOval(skia.Rect(x - r_, hz - 260, x + r_, hz - 200), fp('#CDD0D5')); c.drawOval(skia.Rect(x - r_, hz - 260, x + r_, hz - 200), ink(5))
        for k in range(3): line(c, x - r_, hz - 180 + k * 60, x + r_, hz - 180 + k * 60, 2, (140, 146, 154))
    for k in range(3): line(c, 0, hz - 300 + k * 26, W, hz - 300 + k * 26, 8, (110, 116, 124))           # pipe rack
    for x in range(60, W, 180): line(c, x, hz - 300, x, hz, 6, (90, 96, 104))
    poly(c, [(1350, hz - 60), (1900, hz - 330), (1920, hz - 300), (1370, hz - 30)], '#5A616C', 4)       # conveyor
    rect(c, -10, hz, W + 10, H + 10, '#4A4E56', 0)
    for x in (480, 1120, 1720): line(c, x, hz + 40, x, hz - 260, 6, (60, 64, 72)); rect(c, x - 30, hz - 280, x + 30, hz - 256, LAMP, 3)

def refinery_night():
    return _night([_pl(480, 760, 380, .8), _pl(1120, 760, 380, .8), _pl(1720, 760, 360, .8)], glows=[(480, 492, 26), (1120, 492, 26), (1720, 492, 26)],
                  src=(LAMP, '#FF5A6E'), sky=NSKY)

def _lab_bench(c):
    rect(c, -10, 780, W + 10, 830, '#E4E2DC', 5); rect(c, 40, 830, W - 40, H + 10, '#5A616C', 5)
    for k in range(4): rect(c, 120 + k * 450, 860, 520 + k * 450, 1040, '#6A717C', 3); circ(c, 320 + k * 450, 950, 8, '#C9CBD0', 2)

def draw_marine_lab(c):
    """Marine lab at night: shelves of sample jars, a window on the dark harbour, a monitor with an oxygen graph, bench in front
    (real_fg) with a microscope and jars holding nodules. Spots behind the bench."""
    rect(c, -10, -10, W + 10, 790, '#D9DCDF', 0)
    rect(c, 1240, 90, 1800, 470, '#0F1A30', 6); line(c, 1520, 90, 1520, 470, 8, (120, 126, 134)); circ(c, 1660, 170, 20, '#DCE6F2', 2)   # window + moon
    for row in range(3):
        rect(c, 80, 150 + row * 170, 1080, 166 + row * 170, '#B8BCC2', 3)
        for k in range(11):
            x = 110 + k * 88; rect(c, x, 90 + row * 170, x + 54, 150 + row * 170, '#CFE3EA', 2, r=6); rect(c, x, 120 + row * 170, x + 54, 150 + row * 170, ('#8E7F66', '#5F8FA8', '#C98BA8')[(k + row) % 3], 0)
    rect(c, 1240, 540, 1640, 760, '#1C2028', 5, r=6); c.drawRect(skia.Rect(1256, 556, 1624, 744), fp(SCREEN))   # monitor
    pts = [(1270 + i * 30, 730 - (i ** 1.8) * 2.4) for i in range(11)]
    for a_, b_ in zip(pts, pts[1:]): c.drawLine(*a_, *b_, ink(4, '#E6F4FF'))
    f = skia.Font(F_LABEL, 30); c.drawString('O2', 1580, 590, f, fp('#E6F4FF'))
    rect(c, 1420, 760, 1460, 780, '#1C2028', 3)
    _lab_bench(c)
    rect(c, 300, 690, 360, 780, '#3C424C', 4); circ(c, 330, 680, 26, '#3C424C', 4); line(c, 330, 690, 400, 620, 10, (60, 64, 72))   # microscope
    for k in range(3): rect(c, 640 + k * 110, 700, 720 + k * 110, 780, '#CFE3EA', 3, r=8); draw_nodule(c, 680 + k * 110, 755, 22, 60 + k, w=2)

def marine_lab_night():
    return _night([_pl(700, 300, 600, .7), _pl(960, 820, 700, .6)], glows=[(1660, 170, 16)], src=(SCREEN, '#DCE6F2', '#CFE3EA'))

# ---- DAY look sets (registered with draw=, day print)
def draw_showroom(c):
    """Electric-car showroom (ordinary life, day look): big front windows on a street, an EV on a low platform, price stand, ceiling lights."""
    rect(c, -10, -10, W + 10, 640, '#E8E6E0', 0)
    rect(c, 80, 80, W - 80, 560, '#BFD6E6', 6)                                                        # windows
    for x in range(80, W, 352): line(c, x, 80, x, 560, 10, (90, 96, 104))
    for k, (x0, w_, h_) in enumerate(((140, 260, 300), (520, 200, 220), (1500, 300, 260))): rect(c, x0, 560 - h_, x0 + w_, 560, '#9AA3AE', 3)   # street buildings
    for k in range(5): rect(c, 200 + k * 360, 20, 320 + k * 360, 44, '#FFFFFF', 3)
    rect(c, -10, 640, W + 10, H + 10, '#D2D0CA', 0); c.drawOval(skia.Rect(520, 820, 1400, 960), fp('#BDBAB2')); c.drawOval(skia.Rect(520, 820, 1400, 960), ink(4))   # floor + platform
    car = skia.Path(); car.moveTo(600, 860); car.lineTo(620, 780); car.quadTo(760, 700, 960, 690); car.quadTo(1160, 690, 1260, 760); car.lineTo(1320, 790); car.lineTo(1320, 860); car.close()
    c.drawPath(car, fp('#3E6BB0')); c.drawPath(car, ink(5))
    poly(c, [(760, 760), (840, 712), (1080, 708), (1160, 760)], '#CFE3EA', 4); line(c, 960, 708, 960, 762, 4)
    for wx in (740, 1180): circ(c, wx, 860, 54, '#2A2E36', 5); circ(c, wx, 860, 24, '#C9CBD0', 4)
    rect(c, 1460, 760, 1480, 900, '#5A616C', 3); rect(c, 1400, 700, 1540, 780, '#FFFFFF', 4)          # price stand
    f = skia.Font(F_LABEL, 30); c.drawString('ELECTRIC', 1412, 750, f, fp('#14213D'))

def draw_nickel_mine(c):
    """Open-pit nickel mine cut into rainforest ("TMC's view", day look): forested hills on the horizon, a terraced red-earth pit
    (light tones so the day print keeps the steps readable), a muddy pond at the bottom, haul trucks on a ramp, forest edge."""
    rect(c, -10, -10, W + 10, 300, '#EAF1F5', 0)
    for x, r_ in ((150, 300), (700, 240), (1250, 320), (1800, 260)):
        p = skia.Path(); p.addOval(skia.Rect(x - r_ * 1.4, 260 - r_ * .45, x + r_ * 1.4, 260 + r_ * .45)); c.drawPath(p, fp('#9CC888')); c.drawPath(p, ink(4))
    rect(c, -10, 280, W + 10, H + 10, '#9CC888', 0); line(c, -10, 280, W + 10, 280, 4)
    tones = ('#E6B48E', '#DDA47C', '#E6B48E', '#DDA47C', '#E6B48E')
    for k in range(5):                                                                                 # irregular terraces (not rings)
        r_ = 820 - k * 150; p = nodule_shape(960 + k * 22, 660 + k * 10, r_, 70, squash=.42)
        c.drawPath(p, fp(tones[k])); c.drawPath(p, ink(4))
        q = nodule_shape(960 + k * 22, 652 + k * 10, r_ - 26, 70, squash=.42); c.save(); c.clipRect(skia.Rect(0, 0, W, 620 + k * 10)); c.drawPath(q, ink(3, '#C98A62')); c.restore()   # bench edge
    p = nodule_shape(1060, 700, 110, 5, squash=.35); c.drawPath(p, fp('#B9CCD6')); c.drawPath(p, ink(3))   # muddy pond
    rnd = random.Random(9)
    for _ in range(90):                                                                                # tree crowns outside the pit
        x, y = rnd.uniform(0, W), rnd.uniform(300, H)
        if ((x - 960) / 880) ** 2 + ((y - 660) / 370) ** 2 > 1:
            cr = nodule_shape(x, y, rnd.uniform(30, 52), rnd.randint(0, 999), squash=.8); c.drawPath(cr, fp('#B6D9A2')); c.drawPath(cr, ink(3))   # leafy crown
    poly(c, [(1240, 560), (1500, 420), (1540, 440), (1280, 580)], '#D2C2A8', 3)                           # haul ramp
    for x, y in ((1330, 520), (1450, 455)):
        rect(c, x - 44, y - 24, x + 26, y + 8, OBJ_AMBER_F2C230, 3); rect(c, x + 26, y - 14, x + 50, y + 8, OBJ_AMBER_F2C230, 3)
        for wx in (x - 26, x + 36): circ(c, wx, y + 12, 10, '#8A8F98', 3)

# =====================================================================================================================
# Batch 6 (LOCKED by the owner 30 Nov 2026): more seabed angles + the water column + ISA headquarters, so no composition repeats.
WATER_FULL = ('#1C2850', '#1F2C56', '#22305C')

def draw_midwater(c):
    """The water column on the way down: no floor, no surface - deep navy water (real_night 'sky' = navy + specks = marine snow),
    a few pale far-off jellies, the winch cable running down the middle. The robot + depth gauge are added per shot."""
    for k, (y0, y1) in enumerate(((0, 360), (360, 720), (720, H))): c.drawRect(skia.Rect(0, y0, W, y1 + 1), fp(WATER_FULL[k]))
    line(c, 960, -10, 960, 700, 4, (60, 64, 72))
    for x, y, s in ((300, 260, 1.0), (1600, 420, .7), (520, 820, .6), (1380, 860, .9)):
        c.drawOval(skia.Rect(x - 40 * s, y - 26 * s, x + 40 * s, y + 10 * s), fp('#C9D6EA'))
        for k in range(4): line(c, x - 24 * s + k * 16 * s, y + 6 * s, x - 28 * s + k * 16 * s, y + 60 * s, 2 * s, (190, 204, 226))

def midwater_night():
    yy = [(960, 620, 420, .55, 1.0)]
    return _night(yy, src=('#FFFFFE',), sky=WATER_FULL)

def draw_seabed_top(c):
    """Seabed from straight above: sediment fills the frame, round nodules seen from the top, a sea cucumber, a brittle star,
    a sponge stalk shadow. For the ruler / growth and species beats."""
    c.drawRect(skia.Rect(0, 0, W, H), fp(SED)); rnd = random.Random(31)
    for _ in range(300): circ(c, rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1, 3), SED_D, 0)
    pts = []
    while len(pts) < 70:
        x, y, r = rnd.uniform(40, W - 40), rnd.uniform(40, H - 40), rnd.uniform(26, 62)
        if all((x - a) ** 2 + (y - b) ** 2 > (r + q + 14) ** 2 for a, b, q in pts): pts.append((x, y, r))
    for i, (x, y, r) in enumerate(pts):
        c.drawCircle(x + r * .15, y + r * .18, r, fp(SED_D)); p = nodule_shape(x, y, r, 500 + i, squash=.92); c.drawPath(p, fp(ROCK)); c.drawPath(p, ink(3))
        for k in range(4): circ(c, x - r * .3 + k * r * .2, y - r * .35 + (k % 2) * r * .2, r * .14, ROCK_HI, 0)
    _cucumber(c, 1220, 560, 1.3)
    for k in range(5):                                                                   # brittle star
        a = math.radians(k * 72 + 10); line(c, 640, 380, 640 + 90 * math.cos(a), 380 + 90 * math.sin(a), 8, (226, 190, 160))
    circ(c, 640, 380, 18, '#E2BEA0', 3)

def seabed_top_night():
    return _night([(960, 540, 760, 1.0, 1.2)], src=('#FFFFFE',))

def draw_seabed_close(c):
    """Macro close-up of the floor: a few big nodules, one carrying a white sponge, an anemone and a tiny pink worm - life ON the rocks."""
    hz = 260
    for k, (y0, y1) in enumerate(((0, hz * .5), (hz * .5, hz))): c.drawRect(skia.Rect(0, y0, W, y1 + 1), fp(WATER[k]))
    c.drawRect(skia.Rect(0, hz, W, H), fp(SED))
    for k in range(8): y = hz + 40 + k * k * 11; line(c, 0, y, W, y + (k % 2) * 6, 2, (160, 146, 120), 140)
    _field(c, hz, 60, 6, 30, 44, y_from=hz + 4)
    for x, y, r, sd in ((420, 760, 190, 11), (1080, 700, 150, 12), (1560, 860, 220, 13), (760, 1010, 140, 14)): draw_nodule(c, x, y, r, sd, w=6)
    _sponge(c, 1090, 620, 1.3); _anemone(c, 420, 640, 1.8)
    p = skia.Path(); p.moveTo(1500, 700); p.cubicTo(1540, 660, 1600, 720, 1640, 680); c.drawPath(p, ink(12, '#D98AA8')); c.drawPath(p, ink(2))

def seabed_close_night():
    return _night([(1000, 760, 760, 1.0, 1.4)], src=('#FFFFFE',), sky=WATER)

def draw_isa_hq(c):
    """ISA headquarters, Kingston waterfront at night (generic modern office block - shape approximate, no photo copied): pale
    walls, blue-glass window bands, lit entrance, the ISA flag (emblem on dark blue) on a pole, palm trees, street lamps, harbour water."""
    hz = 820; _sky(c, hz)
    rect(c, 1500, 640, W + 10, hz, '#1E3A5C', 0)                                            # harbour on the right
    for k in range(6): line(c, 1520 + k * 60, 680 + k * 22, 1600 + k * 60, 680 + k * 22, 2, (52, 88, 128))
    rect(c, 360, 220, 1440, hz, '#E8E3D6', 6)                                              # building
    for fl in range(6):
        y = 250 + fl * 90; rect(c, 390, y, 1410, y + 56, '#5E87B5', 3)
        for k in range(1, 12): line(c, 390 + k * 85, y, 390 + k * 85, y + 56, 2, (70, 95, 130))
        if fl in (1, 3, 4): rect(c, 390 + (fl * 3 % 7) * 85, y + 4, 390 + (fl * 3 % 7 + 3) * 85, y + 52, LIT, 0)
    rect(c, 820, 700, 980, hz, LIT, 5); line(c, 900, 700, 900, hz, 3)                        # lit entrance
    rect(c, 760, 680, 1040, 700, '#C9C3B4', 4)
    line(c, 1180, hz, 1180, 470, 6, (180, 180, 186)); rect(c, 1186, 470, 1346, 570, ISA_BLUE, 3); isa_emblem(c, 1266, 520, 36)   # flag
    for x, s in ((200, 1.1), (1520, .9)):                                                   # palms
        p = skia.Path(); p.moveTo(x, hz); p.quadTo(x + 30 * s, hz - 200 * s, x + 10 * s, hz - 380 * s); c.drawPath(p, ink(16 * s, (110, 86, 60)))
        for k in range(6):
            a = math.radians(-160 + k * 28); fx, fy = x + 10 * s, hz - 380 * s
            q = skia.Path(); q.moveTo(fx, fy); q.quadTo(fx + 120 * s * math.cos(a), fy + 60 * s * math.sin(a) - 30 * s, fx + 190 * s * math.cos(a), fy + 120 * s * math.sin(a) + 40 * s)
            c.drawPath(q, ink(14 * s, (60, 120, 60)))
    rect(c, -10, hz, W + 10, H + 10, '#5A5E66', 0)
    for x in (560, 1300): line(c, x, hz + 30, x, hz - 230, 6, (60, 64, 72)); rect(c, x - 26, hz - 250, x + 26, hz - 228, LAMP, 3)

def isa_hq_night():
    return _night([_pl(900, 780, 380, .8), _pl(560, 820, 300, .7), _pl(1300, 820, 300, .7)], glows=[(560, 581, 24), (1300, 581, 24)],
                  src=(LIT, LAMP), keep=(ISA_BLUE,), sky=NSKY)
