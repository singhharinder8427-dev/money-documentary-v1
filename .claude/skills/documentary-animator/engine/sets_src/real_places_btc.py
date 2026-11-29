"""REAL PLACES for "The $15 Billion Bitcoin Seizure" (29 Nov 2026). Same method as real_places.py (CLAUDE.md 3d): the real place drawn
flat in REAL colours (fresh shapes, never traced), then looks.real_night brands it.
Sets: mining_farm (a bitcoin mining hall like LuBian's - generic, no real photo of LuBian exists publicly),
      prince_hq (Prince Holding Group HQ, Phnom Penh - ref: NBC News photo Jan 2026: blue-glass cube, a diagonal silver frame with
      planted terraces on the left wing, vertical fins at the far left, dark base storey, big rain trees in front).
Status: PENDING owner approval. Company mark from engine/logos.py (rough 2D, real colours)."""
import skia
from engine.core import W, H, F_LABEL
from engine.sets_src.night_scenes import rect, line, poly, circ, txt, fp
from engine.sets_src.real_places import _night, _pl, LIT, BULB, LAMP
from engine import logos

SKY = ('#2A2F5A', '#363C6E', '#454B80')
LED = '#7FD0FF'          # miner status LEDs (light source)

def _sky(c, horizon):
    for k, (y0, y1) in enumerate(((0, horizon * .45), (horizon * .45, horizon * .75), (horizon * .75, horizon))):
        c.drawRect(skia.Rect(0, y0, W, y1 + 1), fp(SKY[k]))

# ---------- 1. Bitcoin mining hall: one-point aisle between racks of miners, exhaust fans, strip lights, concrete floor
def _miner(c, x0, y0, x1, y1, lit):
    rect(c, x0, y0, x1, y1, '#B8BCC2', 3, r=3)                                     # silver miner box
    r = (y1 - y0) * .32; cx = x0 + (x1 - x0) * .35; cy = (y0 + y1) / 2
    circ(c, cx, cy, r, '#5C6068', 2); line(c, cx - r * .7, cy, cx + r * .7, cy, 2); line(c, cx, cy - r * .7, cx, cy + r * .7, 2)
    circ(c, x1 - (x1 - x0) * .14, y0 + (y1 - y0) * .3, max(2.5, (y1 - y0) * .07), LED if lit else '#3C5A6A', 0)

def draw_mining_farm(c):
    VP = (960, 470)
    rect(c, -10, -10, W + 10, 640, '#7E8A98', 0)                                    # corrugated metal walls
    for x in range(0, W, 28): line(c, x, 0, x, 640, 2, (96, 108, 122), 200)
    poly(c, [(-10, -10), (W + 10, -10), (1300, 300), (620, 300)], '#5E6874', 4)       # roof
    for k in range(7):                                                              # strip lights on the roof, in perspective
        y = 30 + k * 40; hw = 300 - k * 38
        rect(c, VP[0] - hw - 160, y, VP[0] - hw - 40, y + 10 - k, BULB, 2); rect(c, VP[0] + hw + 40, y, VP[0] + hw + 160, y + 10 - k, BULB, 2)
    rect(c, 620, 300, 1300, 640, '#6C7684', 4)                                      # back wall with exhaust fans
    for fx in (760, 960, 1160):
        circ(c, fx, 420, 78, '#3C424C', 4); circ(c, fx, 420, 16, '#8A929C', 3)
        for a in range(4): c.save(); c.translate(fx, 420); c.rotate(a * 90 + 20); poly(c, [(0, 0), (66, -16), (66, 16)], '#5A616C', 2); c.restore()
    poly(c, [(-10, 640), (W + 10, 640), (W + 10, H + 10), (-10, H + 10)], '#8C8C88', 0)   # concrete floor
    poly(c, [(820, 640), (1100, 640), (1360, H + 10), (560, H + 10)], '#9A9A95', 0)        # lighter aisle
    for sx in (-1, 1):                                                              # racks of miners down both sides
        for k in range(6):
            n = k; s = .45 + n * .2   # far racks first, nearest last
            xi = VP[0] + sx * (120 + n * 150); xo = VP[0] + sx * (300 + n * 230)
            x0, x1 = min(xi, xo), max(xi, xo); top = 470 - 150 * s * 1.6; bot = 640 + n * 60
            rect(c, x0, top, x1, bot, '#2E333B', 4)                                 # steel shelf frame
            rows = 5; hh = (bot - top) / rows
            for r_ in range(rows):
                for j in range(3):
                    mx0 = x0 + 8 + j * (x1 - x0 - 16) / 3; mx1 = mx0 + (x1 - x0 - 16) / 3 - 6
                    _miner(c, mx0, top + r_ * hh + 6, mx1, top + (r_ + 1) * hh - 6, (r_ + j + k) % 3 != 0)
    for k in range(4): line(c, 0, 650 + k * 4, W, 650 + k * 4, 2, (60, 64, 72), 90)   # cable tray line at the wall base

def mining_farm_night():
    return _night([_pl(960, 120, 700, .55), _pl(960, 700, 420, .6)], glows=[], src=(BULB, LED))

# ---------- 2. Prince Holding Group HQ, Phnom Penh (night)
def _rain_tree(c, x, base, s):
    line(c, x, base, x, base - 220 * s, 18 * s, (92, 70, 52))
    line(c, x, base - 160 * s, x - 90 * s, base - 260 * s, 12 * s, (92, 70, 52)); line(c, x, base - 170 * s, x + 100 * s, base - 270 * s, 12 * s, (92, 70, 52))
    for dx, dy, r, cl in ((-150, -300, 120, '#3F7A3A'), (0, -340, 150, '#4A8A42'), (150, -300, 120, '#3F7A3A'), (-70, -260, 110, '#356C33'), (90, -255, 110, '#356C33')):
        circ(c, x + dx * s, base + dy * s, r * s, cl, 4)

def draw_prince_hq(c):
    _sky(c, 760)
    for x0, w, h in ((-20, 260, 380), (1650, 300, 330), (240, 150, 250)):                # distant city towers
        rect(c, x0, 760 - h, x0 + w, 760, '#5F6578', 4)
        for yy in range(int(760 - h) + 30, 740, 46):
            for xx in range(x0 + 20, x0 + w - 30, 50): rect(c, xx, yy, xx + 24, yy + 18, LIT if (xx + yy) % 7 == 0 else '#4C5266', 0)
    rect(c, 360, 260, 520, 800, '#D9D6CF', 4)                                         # far-left wing with vertical fins
    for x in range(372, 520, 16): line(c, x, 262, x, 798, 4, (150, 146, 138))
    rect(c, 1000, 120, 1560, 800, '#6C8DB5', 5)                                        # blue-glass cube
    for k in range(1, 12): line(c, 1000 + k * 47, 120, 1000 + k * 47, 800, 2, (70, 95, 130))
    for fl in range(12):
        y = 130 + fl * 56; line(c, 1000, y + 52, 1560, y + 52, 3, (60, 82, 115))
        if fl in (3, 6, 7, 10): rect(c, 1006, y + 6, 1554, y + 48, LIT if fl != 6 else BULB, 0)
    poly(c, [(1500, 140), (1560, 120), (1560, 420), (1520, 400)], '#9DB6D6', 3)          # angled glass corner (ref photo)
    rect(c, 520, 200, 1000, 800, '#4F6A86', 5)                                         # left wing glass behind the frame
    for fl in range(5):                                                                # planted terraces
        y = 230 + fl * 112; rect(c, 530, y + 70, 990, y + 98, '#3F7A3A', 3)
        for px in range(550, 990, 46): circ(c, px, y + 72, 18, ('#4A8A42', '#356C33')[(px // 46) % 2], 2)
        if fl in (1, 3): rect(c, 540, y + 12, 980, y + 66, LIT, 0)
    for k in range(6): line(c, 520 + k * 96, 200, 520 + k * 96, 800, 9, (190, 192, 196))   # silver frame verticals
    poly(c, [(520, 200), (1000, 200), (1000, 214), (520, 214)], '#C4C6CA', 3)
    for x0 in (520, 760): line(c, x0, 800, x0 + 240, 200, 9, (190, 192, 196))          # diagonal frame braces
    rect(c, 300, 800, 1600, 880, '#2F3238', 5)                                         # dark base storey + lobby
    rect(c, 1080, 812, 1480, 876, LIT, 3)
    rect(c, 1110, 60, 1450, 116, '#F4EFE2', 4, r=6)                                    # rooftop sign with the rough crown
    logos.prince_crown(c, 1160, 88, 34)
    txt(c, 'PRINCE', 1320, 104, 44, logos.BRAND['prince'][3], font=F_LABEL, align='center', skew=0)
    rect(c, -10, 880, W + 10, 905, '#A6A39A', 4); rect(c, -10, 905, W + 10, H + 10, '#3A3D4A', 0)   # pavement + street
    for x in range(40, W, 260): rect(c, x, 990, x + 120, 998, '#D8D6CC', 0)
    for tx, ts in ((200, .95), (820, 1.05), (1760, .9)): _rain_tree(c, tx, 890, ts)
    for lx in (520, 1380):
        line(c, lx, 600, lx, 888, 7); line(c, lx, 600, lx + 70, 590, 6); poly(c, [(lx + 50, 586), (lx + 96, 586), (lx + 88, 600), (lx + 58, 600)], LAMP, 4)

def prince_hq_night():
    mr, gd, nv, gy = logos.BRAND['prince']
    return _night([_pl(1280, 850, 420, .8), _pl(1280, 90, 260, .8), _pl(593, 600, 200, .7), _pl(1453, 600, 200, .7)],
                  glows=[(593, 600, 50), (1453, 600, 50)], sky=SKY, keep=(mr, gd, nv), src=(LIT, BULB, LAMP, '#F4EFE2'))
