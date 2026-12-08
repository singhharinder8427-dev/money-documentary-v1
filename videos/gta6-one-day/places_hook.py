"""GTA 6 video - first places (flat 2.5D, Vice City palette): P1 midnight game store (inside + outside), P2 neon Miami / Ocean Drive.
Checklists written BEFORE coding (CLAUDE.md 3f):
P1 inside  - counter at waist height with register screen, receipt printer + card reader ON it; wall shelves (on brackets) full of game
             boxes; neon MIDNIGHT LAUNCH sign; a countdown TV on a wall bracket; ceiling strip lights; checkered floor; the shop window on
             the left shows the night street + the waiting line OUTSIDE (clipped to the glass); a box pyramid on a low table in front.
P1 outside - ground-floor shop in an art-deco building: glass front + door, neon MIDNIGHT GAMES sign, poster in the window, a line of
             jointless silhouettes on the sidewalk behind a rope, palms in planters on the sidewalk, curb, street, parked car, night sky.
P2 Miami   - sunset (or night) sky with the low sun over the bay; distant downtown towers; bay water + causeway lights; the Ocean Drive
             row of pastel deco hotels with neon trims + vertical signs; boulevard with palms, sidewalk, sports cars; fronds framing the edge.
Every object stands on a floor / sits on a surface / hangs from a bracket; furniture in front of things goes in `fore` (depth order)."""
import random, skia
from flat_gta import *

# ------------------------------------------------------------------ P1 inside: the midnight game store
def st_far(c):
    wd = 2600
    box(c, 0, 0, wd, 760, '#2B1257', '#1A0B3B')                              # back wall
    for x in range(0, wd, 220): c.drawRect(skia.Rect(x, 0, x + 4, 760), P('#000000', a=40))
    for x in range(180, wd, 520):                                           # ceiling strip lights
        c.drawRect(skia.Rect(x, 26, x + 300, 40), P('#F4EEFF')); glow(c, x + 150, 60, 220, '#C9A8FF', 70)
    # shop window on the left: the night street and the line outside, clipped to the glass
    gx0, gy0, gx1, gy1 = 60, 150, 640, 700
    def street(k):
        sky(k, gx0, gy0, gx1, gy1, 'night', sun=(520, 230, 26), seed=4)
        deco_hotel(k, gx0 - 40, gy1 - 120, 340, 380, 'lav', CYAN, 'HOTEL', 'night', 5)
        k.drawRect(skia.Rect(gx0, gy1 - 120, gx1, gy1), P('#3A2458')); k.drawRect(skia.Rect(gx0, gy1 - 120, gx1, gy1 - 108), P('#5A3A7E'))
        palm(k, 520, gy1 - 110, 330, -.1, 'night', 6)
        crowd(k, gx0 + 10, gx1 - 10, gy1 - 30, 120, 9, seed=11, a=225, col='#0A0316')
    window_view(c, (gx0, gy0, gx1, gy1), street)
    c.drawRect(skia.Rect(gx0, gy0, gx1, gy1), P('#FFFFFF', a=18))
    c.drawPath(poly([(gx0 + 60, gy0), (gx0 + 140, gy0), (gx0 + 40, gy1), (gx0 - 40, gy1)]), P('#FFFFFF', a=22))   # glass glare
    for x in (gx0, (gx0 + gx1) / 2, gx1): c.drawRect(skia.Rect(x - 7, gy0 - 7, x + 7, gy1 + 7), P('#120826'))
    for y in (gy0, gy1): c.drawRect(skia.Rect(gx0 - 7, y - 7, gx1 + 7, y + 7), P('#120826'))
    neon_text(c, 'OPEN', 420, 250, 56, PINK, AL)
    # wall shelves (on brackets) full of game boxes
    rnd = random.Random(3)
    for row, sy in enumerate((300, 470, 640)):
        c.drawRect(skia.Rect(760, sy, 2480, sy + 14), P('#4A2A7A'))
        for bx in range(800, 2460, 240): c.drawPath(poly([(bx, sy + 14), (bx + 20, sy + 14), (bx + 8, sy + 44)]), P('#1A0B3B'))
        x = 780
        while x < 2450:
            bw = 64; hh = 92
            if rnd.random() < .55: gta_box(c, x + bw / 2, sy - hh / 2, bw)
            else:
                col = rnd.choice(('#3FC5F0', '#FF7A59', '#9B5CFF', '#2EF2C0', '#F4F1FA'))
                box(c, x, sy - hh, x + bw, sy, col, mix(col, '#000000', .35), 4)
            x += bw + 8
    # neon MIDNIGHT LAUNCH sign hanging on two chains
    for xx in (1300, 1900): c.drawLine(xx, 40, xx, 110, P('#7A6A9A', stroke=3))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1260, 106, 1940, 228), 16, 16), P('#12062A'))
    neon_text(c, 'MIDNIGHT LAUNCH', 1600, 194, 82, PINK, AL); neon_rect(c, 1266, 112, 1934, 222, CYAN, 3, 14)
    box(c, 0, 760, wd, H, '#3A1E66', '#160828')                                # floor: checkered tiles in perspective
    for i in range(-10, 40):
        c.drawLine(i * 120, 760, i * 120 - 600 + i * 30, H, P('#000000', stroke=2, a=50))
    for k, y in enumerate((790, 830, 880, 945, 1020)): c.drawLine(0, y, wd, y, P('#000000', stroke=2, a=50))
def st_tv(c, t, x=2280, y=150):
    """Countdown TV on a wall bracket (live)."""
    c.drawRect(skia.Rect(x - 8, y - 60, x + 8, y), P('#3A2A50'))
    drop(c, x - 170, y, x + 170, y + 200, r=10, a=110); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 170, y, x + 170, y + 200), 10, 10), P('#0B0614'))
    left = max(0, 3 - int(t)) if t < 3.2 else 0
    display(c, x - 156, y + 14, x + 156, y + 186, f'00:00:0{left}' if t < 3.2 else 'PLAY', YEL if t < 3.2 else PINK, None, VIOLET)
REG = (1574, 394, 1846, 526)                                                    # register customer display (world, main layer)
def st_main(c):
    wd = 2600
    # the counter: top + front panel together on this layer; the things on it are drawn after (depth order)
    box(c, 700, 712, 1900, 1080, '#5A2E9A', '#2A1252'); c.drawRect(skia.Rect(700, 712, 1900, 726), P('#000000', a=60))
    neon_path(c, rect(700, 760, 1900, 770), PINK, 3)
    c.drawRect(skia.Rect(690, 690, 1910, 712), P('#B98AFF'))                    # counter top
    # register: base + screen on a stand + keypad
    # (QA 7 Dec: printer and register pulled apart so a receipt close-up never shows half a register screen or a second $79.99)
    c.drawRect(skia.Rect(1600, 600, 1820, 690), P('#2A1E3E')); c.drawRect(skia.Rect(1690, 520, 1730, 600), P('#1A1028'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(REG[0] - 14, REG[1] - 14, REG[2] + 14, REG[3] + 14), 10, 10), P('#0E0820'))
    display(c, *REG, 'WELCOME', CYAN, 'MIDNIGHT GAMES', VIOLET)               # customer display; shots draw sales / prices over it
    for i in range(3):
        for j in range(4): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1620 + j * 46, 618 + i * 22, 1656 + j * 46, 634 + i * 22), 3, 3), P('#4A3A66'))
    # receipt printer (the hero prints from its slot) + card reader
    drop(c, 880, 600, 1120, 690, r=12, a=110); box(c, 880, 600, 1120, 690, '#3A2E50', '#221A33', 12)
    c.drawRect(skia.Rect(910, 604, 1090, 616), P('#0B0614'))                     # the paper slot
    c.drawCircle(1090, 660, 8, P(MINT)); glow(c, 1090, 660, 30, MINT, 120)
    box(c, 1340, 610, 1420, 690, '#1A1028', '#0E0820', 10); c.drawRect(skia.Rect(1352, 622, 1408, 650), P('#3FC5F0'))
PRINT_SLOT = (1000, 610)                                                        # where the receipt comes out (world, main layer)
RX = PRINT_SLOT[0] + 60                                                         # camera x for receipt close-ups (zoom >= 2.0 keeps the register out)
def st_fore(c):
    wd = 2600
    c.drawRect(skia.Rect(2000, 900, 2560, 930), P('#B98AFF')); box(c, 2010, 930, 2550, H, '#3A1E66', '#1A0B3B')   # display table
    bh = 92 * 1.38                                                         # pyramid: each row stands ON the row below
    for r_, xs in enumerate(((2080, 2180, 2280, 2380, 2480), (2130, 2230, 2330, 2430), (2180, 2280, 2380))):
        for bx in xs: gta_box(c, bx, 900 - bh / 2 - r_ * (bh + 2), 92)
STORE = Place('store', {'far': (.8, st_far, 2600), 'main': (1.0, st_main, 2600), 'fore': (1.25, st_fore, 2600)}, subject=(1300, 600))

# ------------------------------------------------------------------ P1 outside: the shop front at night
def sf_far(c):
    wd = 3000
    sky(c, 0, 0, wd, 760, 'night', sun=(2500, 160, 46), seed=7)
    deco_hotel(c, 60, 760, 520, 620, 'sea', PINK, 'VICE', 'night', 3, rows=2, door=230)
    deco_hotel(c, 2300, 760, 600, 640, 'pink', CYAN, 'OCEAN', 'night', 8, rows=2, door=230)
    # the shop building: two-floor deco block, shop on the ground floor
    deco_hotel(c, 700, 760, 1500, 520, 'lav', CYAN, None, 'night', 12, lit=.5, rows=1, door=230)
    c.drawRect(skia.Rect(760, 470, 2140, 760), P('#120826'))                                    # shop glass front (frame)
    def inside(k):
        box(k, 780, 490, 2120, 760, '#4A2A7A', '#2B1257')
        for x in range(820, 2100, 90): gta_box(k, x + 30, 600, 56)
        for x in range(800, 2100, 360): k.drawRect(skia.Rect(x, 496, x + 220, 506), P('#F4EEFF')); glow(k, x + 110, 520, 160, '#C9A8FF', 80)
    window_view(c, (780, 490, 2120, 760), inside)
    c.drawRect(skia.Rect(780, 490, 2120, 760), P('#FFFFFF', a=16))
    for x in (1240, 1660): c.drawRect(skia.Rect(x - 6, 490, x + 6, 760), P('#120826'))
    c.drawRect(skia.Rect(1360, 540, 1540, 760), P('#120826')); c.drawRect(skia.Rect(1372, 552, 1528, 760), P('#FFD58A', a=120))   # door
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(900, 360, 2000, 452), 14, 14), P('#12062A'))
    neon_text(c, 'MIDNIGHT GAMES', 1450, 432, 80, PINK, AL); neon_rect(c, 906, 366, 1994, 446, CYAN, 3, 12)
    box(c, 0, 760, wd, 840, '#5A3A7E', '#3A2458')                                               # sidewalk
    c.drawRect(skia.Rect(0, 840, wd, 856), P('#C9A8FF'))                                         # curb
    box(c, 0, 856, wd, H, '#2A1238', '#12061F')                                                  # street (shiny: neon reflections)
    for x, col in ((1450, PINK), (2600, CYAN), (300, PINK)): glow(c, x, 960, 260, col, 50)
    for x in range(0, wd, 300): c.drawRect(skia.Rect(x, 1000, x + 150, 1010), P('#FFD23F', a=150))
def sf_main(c):
    wd = 3000
    for x in (840, 2060): c.drawRect(skia.Rect(x - 4, 690, x + 4, 790), P('#C9B8E6'))           # rope posts + rope
    rp = skia.Path(); rp.moveTo(840, 712); rp.quadTo(1450, 760, 2060, 712); c.drawPath(rp, P(PINK, stroke=6))
    crowd(c, 860, 2040, 800, 170, 16, seed=21, a=235, col='#0A0316', depth=.12)                  # the line waiting for midnight
    for x in (560, 2340):                                                                        # palms in planters on the sidewalk
        c.drawRect(skia.Rect(x - 50, 740, x + 50, 800), P('#6A4E8E')); palm(c, x, 744, 420, .08 if x < 1000 else -.1, 'night', x)
    car(c, 2600, 960, 520, '#FF2E88', 'night', -1, CYAN)
def sf_fore(c):
    palm(c, -40, 1180, 900, .25, 'night', 31); palm(c, 3060, 1180, 860, -.28, 'night', 32)
STORE_FRONT = Place('store_front', {'far': (.85, sf_far, 3000), 'main': (1.0, sf_main, 3000), 'fore': (1.35, sf_fore, 3000)}, subject=(1450, 620))

# ------------------------------------------------------------------ P2: neon Miami / Ocean Drive (sunset or night)
def miami(kind='sunset'):
    wd = 3800; mode = 'sunset' if kind == 'sunset' else 'night'
    def far(c):
        sky(c, 0, 0, wd, 600, kind, sun=(1900, 330, 110) if kind == 'sunset' else (2900, 150, 50), seed=12)
        rnd = random.Random(8); x = 300
        while x < 3500:                                                                          # distant downtown towers across the bay
            bw = rnd.uniform(60, 140); bh = rnd.uniform(120, 360); col = '#4A1E6E' if kind == 'sunset' else '#1E0B3A'
            c.drawRect(skia.Rect(x, 600 - bh, x + bw, 600), P(col))
            if kind == 'night':
                for wy in range(int(600 - bh + 12), 596, 18):
                    for wx in range(int(x + 8), int(x + bw - 8), 16):
                        if rnd.random() < .35: c.drawRect(skia.Rect(wx, wy, wx + 8, wy + 8), P(rnd.choice(('#FFD58A', '#9EE8FF', '#FF9DC4')), a=200))
            x += bw + rnd.uniform(6, 40)
        stops(c, skia.Rect(0, 600, wd, 760), ((OCEAN[0] if kind == 'sunset' else '#1B4E6E', 0), ('#7B2FBF' if kind == 'sunset' else '#160A30', 1)))   # the bay
        if kind == 'sunset':
            for k in range(14):                                                                  # sun path on the water
                y = 610 + k * 11; wv = 140 - k * 6; c.drawRect(skia.Rect(1900 - wv, y, 1900 + wv, y + 4), P('#FFE08A', a=170 - k * 9))
        c.drawRect(skia.Rect(0, 650, wd, 660), P('#2A1238'))                                     # causeway + lights
        for x in range(0, wd, 70): c.drawCircle(x, 646, 3, P('#FFD58A')); glow(c, x, 646, 14, '#FFD58A', 120)
    def main(c):
        box(c, 0, 700, wd, 842, '#4A2A6E' if kind == 'sunset' else '#1E0B3A', '#2A1448' if kind == 'sunset' else '#12061F')   # ground behind (side streets)
        x = 40; specs = [('peach', CYAN, 'SURF'), ('lav', PINK, None), ('sea', PINK, 'CORAL'), ('pink', CYAN, None), ('cream', VIOLET, 'LUNA'),
                        ('peach', MINT, None), ('lav', CYAN, 'VICE'), ('sea', PINK, None), ('white', PINK, 'PALMS')]
        for i, (body, trim, sign) in enumerate(specs):       # Ocean Drive hotels are low (3 floors); side streets between some
            bw = 400 if i % 2 == 0 else 340; bh = 380 + (i * 37) % 80
            deco_hotel(c, x, 840, bw, bh, body, trim, sign, mode, 40 + i, lit=.5, rows=3, door=92); x += bw + (60 if i % 3 == 2 else 6)
        box(c, 0, 840, wd, 900, '#B58AC9' if kind == 'sunset' else '#4A2E6E', '#7A5A9E' if kind == 'sunset' else '#2A1848')   # sidewalk
        c.drawRect(skia.Rect(0, 900, wd, 914), P('#E6D9FF'))
        box(c, 0, 914, wd, H, '#3A1E5E' if kind == 'sunset' else '#1A0B30', '#1A0B30' if kind == 'sunset' else '#0A0418')       # Ocean Drive
        for x in range(0, wd, 260): c.drawRect(skia.Rect(x, 1000, x + 130, 1008), P(YEL, a=170))
        for x in range(200, wd, 600): glow(c, x, 980, 220, PINK if (x // 600) % 2 else CYAN, 40)
    def near(c):
        for i, x in enumerate(range(120, wd, 460)):
            c.drawRect(skia.Rect(x - 30, 884, x + 30, 912), P('#6A4E8E')); palm(c, x, 888, 470 + (i % 3) * 40, .1 if i % 2 else -.08, mode if mode == 'night' else 'sil', 60 + i)
        car(c, 900, 1010, 250, '#FF2E88', mode, 1, CYAN); car(c, 2400, 1010, 250, '#19E3FF', mode, -1, PINK); car(c, 3300, 1010, 240, '#FFD23F', mode, 1, VIOLET)
        crowd(c, 1400, 2100, 884, 66, 8, seed=71, a=210, col='#120624')
    def fore(c):
        palm(c, -80, 1300, 1100, .3, 'sil', 91); palm(c, wd + 60, 1300, 1060, -.32, 'sil', 92)
    return Place('miami_' + kind, {'far': (.6, far, wd), 'main': (.85, main, wd), 'near': (1.0, near, wd), 'fore': (1.4, fore, wd)}, subject=(1900, 600))
MIAMI_SUNSET, MIAMI_NIGHT = miami('sunset'), miami('night')

def draw_place(c, pl, z, fx, fy, t=0.0, lives=None):
    """Draw every layer of a place through the camera (z, fx, fy); lives = {layer: fn(c)} for live items on a layer."""
    for nm in pl.layers: pl.layer(c, nm, z, fx, fy, (lives or {}).get(nm))
