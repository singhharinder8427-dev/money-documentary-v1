"""REAL PLACES for "The $15 Billion Bitcoin Seizure" (29 Nov 2026). Same method as real_places.py (CLAUDE.md 3d): the real place drawn
flat in REAL colours (fresh shapes, never traced), then looks.real_night brands it.
Sets: mining_farm (a bitcoin mining hall like LuBian's - generic, no real photo of LuBian exists publicly),
      prince_hq (Prince Holding Group HQ, Phnom Penh - ref: NBC News photo Jan 2026: blue-glass cube, a diagonal silver frame with
      planted terraces on the left wing, vertical fins at the far left, dark base storey, big rain trees in front).
More sets: compound (scam compound outside), scam_floor, phone_farm, brooklyn_court (EDNY courthouse), courtroom (+ claimant tables in front), auction (NY auction room, generic), gala (Phnom Penh hotel ballroom - replaces the codex charity gala, owner 29 Nov).
Status: LOCKED by the owner 29 Nov 2026. Company mark from engine/logos.py (rough 2D, real colours)."""
import skia
from engine.core import W, H, F_LABEL
from engine.sets_src.night_scenes import rect, line, poly, circ, txt, fp, ink
from engine.sets_src.real_places import _night, _pl, LIT, BULB, LAMP
from engine import logos
from engine.core import OBJ_AMBER_C9A24A  # theme colours (owner, 4 Dec 2026)

SKY = ('#2A2F5A', '#363C6E', '#454B80')
LED = '#7FD0FF'          # miner status LEDs (light source)
SCREEN_C = '#8FC4F0'     # scam-floor monitors (light source)
PHONE_C = '#A9D8FF'      # phone screens (light source)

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


# ---------- 3. Scam compound, outside (Cambodia, night): high wall + razor wire, guard tower + searchlight, dormitory blocks with barred windows
def _wire(c, x0, x1, y):
    for x in range(int(x0), int(x1), 34): c.drawCircle(x + 17, y, 17, ink(3, (150, 150, 158)))       # razor-wire coils
    line(c, x0, y + 17, x1, y + 17, 2, (120, 120, 128))

def draw_compound(c):
    _sky(c, 720)
    for i, (x0, x1, top) in enumerate(((120, 760, 230), (820, 1420, 170), (1460, 1880, 280))):          # dormitory blocks
        rect(c, x0, top, x1, 760, ('#C9C2B2', '#BDB5A4', '#C9C2B2')[i], 5)
        for fy in range(int(top) + 30, 600, 70):
            for fx in range(x0 + 30, x1 - 40, 64):
                lit = (fx * 7 + fy * 3) % 5 == 0
                rect(c, fx, fy, fx + 36, fy + 40, LIT if lit else '#3E4452', 3)
                for b in (1, 2): line(c, fx + b * 12, fy, fx + b * 12, fy + 40, 2, (70, 70, 78))          # window bars
    for px in (60, 1880): line(c, px, 760, px - 20, 420, 12, (110, 86, 60)); circ(c, px - 20, 410, 70, '#3F7A3A', 4)   # trees
    rect(c, -10, 640, W + 10, 860, '#B8B0A0', 5)                                                       # the wall
    for x in range(0, W, 120): line(c, x, 640, x, 860, 3, (150, 142, 128))
    _wire(c, -10, W + 10, 618)
    rect(c, 820, 700, 1100, 860, '#4A4E58', 5)                                                         # steel gate
    for x in range(840, 1100, 40): line(c, x, 700, x, 860, 4, (40, 42, 50))
    rect(c, 1500, 240, 1640, 860, '#8E8676', 5); rect(c, 1470, 200, 1670, 260, '#6E675A', 5)           # guard tower + cabin
    poly(c, [(1460, 200), (1680, 200), (1570, 150)], '#5A544A', 4)
    circ(c, 1520, 270, 18, BULB, 3)                                                                     # searchlight head
    rect(c, 1120, 760, 1160, 860, '#2F3238', 3); circ(c, 1140, 740, 14, LAMP, 3)                       # gate lamp
    rect(c, -10, 860, W + 10, H + 10, '#6E6252', 0)                                                     # dirt road
    for x in range(0, W, 180): line(c, x, 930 + (x % 360) // 10, x + 90, 932 + (x % 360) // 10, 3, (90, 80, 66))

def compound_night():
    return _night([_pl(1140, 760, 220, .8), _pl(1200, 720, 520, .35)], glows=[(1140, 740, 40), (1520, 270, 40)], sky=SKY, src=(LIT, BULB, LAMP))

# ---------- 4. Scam floor inside a compound: rows of desks, glowing monitors, phones in holders, strip lights, barred windows
def draw_scam_floor(c):
    rect(c, -10, -10, W + 10, 620, '#B9B4A6', 0)                                                        # bare painted walls
    for k in range(6): rect(c, 140 + k * 300, 70, 300 + k * 300, 82, BULB, 2)                          # strip lights
    for wx in (220, 860, 1500):                                                                         # barred windows, night outside
        rect(c, wx, 150, wx + 220, 360, '#1A1F33', 5)
        for b in range(1, 6): line(c, wx + b * 36, 150, wx + b * 36, 360, 4, (60, 60, 66))
    rect(c, 1240, 380, 1700, 560, '#F4F2EC', 5)                                                         # whiteboard with a tally chart (no words)
    for i, h in enumerate((60, 90, 70, 120, 100, 140)): rect(c, 1280 + i * 66, 540 - h, 1320 + i * 66, 540, '#3D5A80', 2)
    rect(c, -10, 620, W + 10, H + 10, '#7D776C', 0)                                                     # concrete floor
    for row, (y, s) in enumerate(((650, .55), (760, .75), (900, 1.0))):                                 # three rows of desks, far to near
        n = int(9 / s); step = (W + 200) / n
        for k in range(n):
            x = -60 + k * step + (row % 2) * step / 2; dw = 150 * s
            rect(c, x, y, x + dw, y + 18 * s, '#9C7A55', 3)                                             # desk top
            for lx in (x + 6, x + dw - 12): rect(c, lx, y + 18 * s, lx + 6 * s, y + 90 * s, '#5A5E66', 2)
            rect(c, x + dw * .2, y - 70 * s, x + dw * .7, y - 12 * s, '#2A2E36', 3)                    # monitor
            rect(c, x + dw * .23, y - 66 * s, x + dw * .67, y - 16 * s, SCREEN_C, 0)
            rect(c, x + dw * .42, y - 12 * s, x + dw * .5, y, '#3A3E46', 0)
            rect(c, x + dw * .78, y - 34 * s, x + dw * .9, y, '#1E2128', 2)                             # phone in a holder
            rect(c, x + dw * .8, y - 31 * s, x + dw * .88, y - 6 * s, PHONE_C, 0)

def scam_floor_night():
    return _night([_pl(960, 120, 800, .55), _pl(960, 760, 600, .5)], src=(BULB, SCREEN_C, PHONE_C))

# ---------- 5. Phone farm: a wall of racks holding hundreds of lit phones, cables to the floor
def draw_phone_farm(c):
    rect(c, -10, -10, W + 10, 860, '#8A8F98', 0)
    for k in range(4): rect(c, 200 + k * 420, 40, 360 + k * 420, 52, BULB, 2)
    for rx in range(60, 1860, 300):                                                                     # racks
        rect(c, rx, 120, rx + 270, 860, '#2E333B', 5)
        for ry in range(140, 800, 70):
            for px in range(rx + 14, rx + 240, 32):
                lit = (px * 13 + ry * 7) % 9 != 0
                rect(c, px, ry, px + 24, ry + 52, '#15171C', 2, r=3)
                rect(c, px + 3, ry + 5, px + 21, ry + 45, PHONE_C if lit else '#2A3A4A', 0)
            line(c, rx + 10, ry + 60, rx + 260, ry + 60, 3, (60, 64, 72))
    rect(c, -10, 860, W + 10, H + 10, '#6E6A62', 0)
    for k in range(8): c.drawLine(80 + k * 230, 860, 60 + k * 230, 940, ink(4, (40, 40, 46)))           # cables to the floor

def phone_farm_night():
    return _night([_pl(960, 500, 900, .45)], src=(BULB, PHONE_C))

# ---------- 6. Brooklyn federal courthouse (Theodore Roosevelt US Courthouse, Cadman Plaza East): pale granite tower, grid windows,
# glass entrance pavilion, flagpole, plaza trees (ref: public photos of the EDNY courthouse; shape approximate)
def draw_brooklyn_court(c):
    _sky(c, 760)
    rect(c, 1500, 360, 1940, 800, '#6B6455', 4); rect(c, -20, 420, 420, 800, '#76705F', 4)              # neighbouring buildings
    for x0, x1, y0 in ((1500, 1940, 400), (-20, 420, 450)):
        for yy in range(y0, 780, 50):
            for xx in range(x0 + 20, x1 - 30, 46): rect(c, xx, yy, xx + 22, yy + 26, LIT if (xx + yy) % 6 == 0 else '#4A4E5C', 0)
    rect(c, 560, 60, 1360, 820, '#CFC6B4', 5)                                                           # granite tower
    for fy in range(90, 620, 44):
        for fx in range(590, 1340, 50):
            rect(c, fx, fy, fx + 30, fy + 30, LIT if (fx * 3 + fy) % 11 == 0 else '#5E6A7E', 2)
    rect(c, 480, 700, 1440, 880, '#7E93AA', 5)                                                          # glass entrance pavilion
    for x in range(480, 1440, 80): line(c, x, 700, x, 880, 3, (90, 104, 122))
    rect(c, 820, 760, 1100, 880, LIT, 3)                                                                # lit lobby doors
    rect(c, 640, 640, 1280, 690, '#B8AE9A', 4)
    txt(c, 'UNITED STATES COURTHOUSE', 960, 678, 34, '#3A3528', font=F_LABEL, align='center', skew=0)
    line(c, 380, 880, 380, 320, 6, (200, 200, 205))                                                     # flagpole + US flag (simple)
    rect(c, 384, 330, 520, 410, '#B22234', 3)
    for k in range(1, 7, 2): rect(c, 384, 330 + k * 11.4, 520, 330 + (k + 1) * 11.4, '#FFFFFF', 0)
    rect(c, 384, 330, 440, 376, '#3C3B6E', 0)
    rect(c, -10, 880, W + 10, 905, '#A6A39A', 4); rect(c, -10, 905, W + 10, H + 10, '#3A3D4A', 0)
    for tx in (160, 1700): _rain_tree(c, tx, 890, .7)
    for lx in (700, 1220):
        line(c, lx, 640, lx, 888, 7); line(c, lx, 640, lx + 70, 630, 6); poly(c, [(lx + 50, 626), (lx + 96, 626), (lx + 88, 640), (lx + 58, 640)], LAMP, 4)

def brooklyn_court_night():
    return _night([_pl(960, 840, 420, .8), _pl(793, 640, 180, .7), _pl(1313, 640, 180, .7)], glows=[(793, 640, 45), (1313, 640, 45)],
                  sky=SKY, keep=('#B22234', '#3C3B6E', '#FFFFFF'), src=(LIT, LAMP))


# ---------- 7. Federal courtroom (EDNY-style, night): wood panelling, raised judge's bench, gold seal, US flag, claimant tables + chairs in front
def draw_courtroom(c, tables=True):   # fg items must be in the base too: sets._build cuts them out of the finished picture
    rect(c, -10, -10, W + 10, 760, '#8A6A4A', 0)                                                        # wood-panelled walls
    for x in range(0, W, 160): rect(c, x + 14, 60, x + 146, 700, '#7A5C3E', 3, r=4)
    for k in range(5): rect(c, 220 + k * 340, 20, 360 + k * 340, 34, BULB, 2)                          # ceiling lights
    circ(c, 960, 210, 110, OBJ_AMBER_C9A24A, 6); circ(c, 960, 210, 80, '#1F2E52', 4)                            # gold seal (generic eagle-less roundel)
    for k in range(8): import math as _m; a = _m.radians(k * 45); circ(c, 960 + 52 * _m.cos(a), 210 + 52 * _m.sin(a), 8, OBJ_AMBER_C9A24A, 2)
    _bench(c)
    line(c, 1500, 640, 1500, 140, 6, (200, 200, 205))                                                   # US flag on a pole
    rect(c, 1506, 150, 1650, 236, '#B22234', 3)
    for k in range(1, 7, 2): rect(c, 1506, 150 + k * 12.3, 1650, 150 + (k + 1) * 12.3, '#FFFFFF', 0)
    rect(c, 1506, 150, 1566, 200, '#3C3B6E', 0)
    rect(c, -10, 760, W + 10, H + 10, '#5A4636', 0)                                                     # floor
    rect(c, -10, 640, W + 10, 760, '#6E5038', 4)                                                        # bar rail / well
    for x in range(40, W, 60): rect(c, x, 650, x + 14, 750, '#5A3F2A', 2)
    if tables: courtroom_fg(c)

def _bench(c):
    rect(c, 560, 380, 1360, 640, '#6A4A30', 6)                                                          # raised bench
    rect(c, 540, 360, 1380, 392, '#7E5A3A', 5)
    for x in range(600, 1340, 120): rect(c, x, 420, x + 90, 610, '#5C3F28', 3, r=4)
    rect(c, 1160, 330, 1220, 360, '#2A2E36', 3)                                                         # bench microphone (off to the side, never over the judge's face)

def courtroom_bench_fg(c): _bench(c)

def courtroom_fg(c):
    """Claimant tables + chairs in FRONT of actors (real_fg)."""
    for tx in (160, 1060):
        rect(c, tx, 830, tx + 700, 860, '#9A6E46', 5); rect(c, tx + 20, 860, tx + 680, 1000, '#7E5A3A', 5)       # table with a modesty panel (covers legs)
        for k in range(3): rect(c, tx + 80 + k * 210, 1000, tx + 200 + k * 210, 1090, '#2E3340', 4, r=10)

def courtroom_night():
    return _night([_pl(960, 300, 600, .55), _pl(960, 900, 700, .45)], keep=('#B22234', '#3C3B6E', '#FFFFFF'), src=(BULB,))

# ---------- 8. New York auction room (generic, no real house named): warm walls, painting on an easel under a spotlight,
# auctioneer's rostrum, phone-bidding desk, rows of chairs
def draw_auction(c):
    rect(c, -10, -10, W + 10, 780, '#7A2E2E', 0)                                                        # deep red gallery walls
    rect(c, -10, 700, W + 10, 780, '#5E2424', 3)
    for k in range(4): rect(c, 260 + k * 420, 20, 400 + k * 420, 34, BULB, 2)
    line(c, 860, 190, 820, 620, 8, (120, 90, 60)); line(c, 1060, 190, 1100, 620, 8, (120, 90, 60)); line(c, 960, 180, 960, 640, 8, (120, 90, 60))   # easel
    rect(c, 790, 160, 1130, 600, OBJ_AMBER_C9A24A, 6); rect(c, 820, 190, 1100, 570, '#E9DFC8', 4)            # framed painting (simple placeholder; painting prop goes on top in shots)
    for pts, cl in (([(820, 190), (980, 190), (900, 380), (820, 360)], '#3D5A80'), ([(980, 190), (1100, 190), (1100, 400), (900, 380)], '#C9A66B'),
                    ([(820, 360), (900, 380), (940, 570), (820, 570)], '#7A3B2E'), ([(900, 380), (1100, 400), (1100, 570), (940, 570)], '#E3C27A')):
        poly(c, pts, cl, 3)
    rect(c, 1360, 420, 1600, 700, '#6A4A30', 6); rect(c, 1340, 400, 1620, 430, '#7E5A3A', 5)          # rostrum
    rect(c, 80, 520, 640, 700, '#3A3E48', 5)                                                            # phone-bidding desk
    for k in range(4): rect(c, 120 + k * 130, 480, 190 + k * 130, 520, '#1E2128', 3, r=6); circ(c, 155 + k * 130, 470, 16, '#2A2E36', 3)
    rect(c, -10, 780, W + 10, H + 10, '#4A3A30', 0)                                                     # carpet
    for row, y in enumerate((800, 880, 960)):
        for k in range(10): x = 80 + k * 180 + (row % 2) * 60; rect(c, x, y, x + 110, y + 50, '#B8A27A', 3, r=8); rect(c, x + 6, y - 46, x + 104, y, '#2E2A30', 3, r=8)

def auction_night():
    return _night([_pl(960, 380, 330, 1.0), _pl(1480, 420, 260, .6), _pl(960, 100, 900, .35)], src=(BULB,))


# ---------- 9. Gala ballroom (Phnom Penh hotel, night): cream walls, gold chandeliers, stage banner, round tables with white cloths
def _chandelier(c, x, y, s=1.0):
    line(c, x, 0, x, y - 30 * s, 3)
    poly(c, [(x - 90 * s, y), (x + 90 * s, y), (x + 60 * s, y + 40 * s), (x - 60 * s, y + 40 * s)], OBJ_AMBER_C9A24A, 4)
    for k in range(-3, 4): circ(c, x + k * 26 * s, y + 52 * s, 9 * s, BULB, 2)

def _gala_table(c, x, y, s):
    for dx in (-150, 150): rect(c, x + (dx - 30) * s, y - 70 * s, x + (dx + 30) * s, y + 40 * s, OBJ_AMBER_C9A24A, 3, r=8)   # gold chair backs
    c.drawOval(skia.Rect(x - 170 * s, y - 30 * s, x + 170 * s, y + 30 * s), fp('#F4F2EC')); c.drawOval(skia.Rect(x - 170 * s, y - 30 * s, x + 170 * s, y + 30 * s), ink(4))
    rect(c, x - 160 * s, y, x + 160 * s, y + 90 * s, '#E8E4DA', 4)                                         # tablecloth drop
    for dx in (-60, 0, 60): line(c, x + dx * s, y - 10 * s, x + dx * s, y - 60 * s, 3); circ(c, x + dx * s, y - 66 * s, 7 * s, LIT, 2)   # candles

def draw_gala(c):
    rect(c, -10, -10, W + 10, 720, '#E6D8B8', 0)                                                        # cream ballroom walls
    for x in range(0, W, 240): rect(c, x + 20, 120, x + 220, 640, '#D9C9A4', 3, r=6)                  # wall panels
    rect(c, 560, 150, 1360, 470, '#7A2E2E', 5); rect(c, 590, 180, 1330, 440, '#8E3838', 3)             # stage backdrop
    txt(c, 'GALA DINNER', 960, 340, 96, '#E8C77A', font=F_LABEL, align='center', skew=0)
    for x, y in ((300, 110), (960, 80), (1620, 110)): _chandelier(c, x, y, 1.1)
    rect(c, -10, 720, W + 10, H + 10, '#7A2E2E', 0)                                                     # red carpet
    for x, y, s in ((320, 760, .7), (1600, 760, .7), (560, 930, 1.0), (1360, 930, 1.0)): _gala_table(c, x, y, s)

def gala_night():
    return _night([_pl(960, 320, 520, .7), _pl(300, 170, 260, .7), _pl(1620, 170, 260, .7), _pl(960, 900, 700, .45)], src=(BULB, LIT))
