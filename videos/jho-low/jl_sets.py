"""Jho Low video - new places in the flat-vector look (CLAUDE.md 3d). LOCKED by the owner 3 Dec 2026.
Pattern = videos/national-debt/flat_sets.py: each scene draws the empty place (no characters / story props) -> Set.base;
pieces that stand in front of actors -> Set.fg; moving life -> ambience 'flatlife'. Names 'flat/jl_*' get the brand vignette.
Preview: python videos/jho-low/jl_sets.py  -> videos/jho-low/previews/sets_*.jpg"""
import sys, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import flatlib as FL            # registers the locked flat sets + puts national-debt / style-looks on the path
from engine import sets as ES, ambience
from engine.sets import Set
from detailed import R, P, poly, rr, rect, text, font
import bglife as B
from assets_preview1 import grad, shadow
from assets_preview3 import window, floor, table, seal
from engine.core import BRASS, BULB, FLAG_MY_YELLOW, GOLD, LAMP_WARM, OBJ_AMBER_A8781E, OBJ_AMBER_B8864A, OBJ_AMBER_B8902E, OBJ_AMBER_C99A2E, OBJ_AMBER_C99A58, OBJ_AMBER_C9A040, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)
W, H = 1920, 1080
CACHE = REPO / '.cache' / 'flat_sets'; CACHE.mkdir(parents=True, exist_ok=True)
BOLD = lambda s: font('BarlowCondensed-Bold.ttf', s); SLAB = lambda s: font('AlfaSlabOne-Regular.ttf', s)

# ------------------------------------------------------------------ shared helpers
def night_sky(c, rnd, y1=760, cols=('#0B1230', '#1E2452', '#3A2E6E'), stars=90, moon=None):
    grad(c, skia.Rect(0, 0, W, y1), list(cols))
    for _ in range(stars): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, y1 * .55), rnd.uniform(.8, 2.2), P('#FFFFFF', a=rnd.randint(70, 210)))
    if moon: x, y = moon; R(c, 'vector').glow(x, y, 130, '#FFE9B8', 70); c.drawCircle(x, y, 46, P('#FFF3D6')); c.drawCircle(x + 14, y - 8, 9, P('#E9DDBE'))
def day_sky(c, y1=760, cols=('#7EC3F0', '#B9E0F7', '#FFF1DA')): grad(c, skia.Rect(0, 0, W, y1), list(cols))
def lit_windows(c, rnd, x0, y0, x1, y1, step=(30, 34), p=.45, col=WINDOW_LIT, a=(90, 200), size=(16, 18)):
    for wy in range(int(y0), int(y1) - size[1], step[1]):
        for wx in range(int(x0), int(x1) - size[0], step[0]):
            if rnd.random() < p: c.drawRect(skia.Rect(wx, wy, wx + size[0], wy + size[1]), P(col, a=rnd.randint(*a)))
def skyline(r, rnd, base, h=(260, 560), cols=('#26285A', '#1A1C40'), lit=.35, x0=-40, x1=W + 40, gap=(6, 18), wmin=110, wmax=220):
    x = x0
    while x < x1:
        bw, bh = rnd.uniform(wmin, wmax), rnd.uniform(*h)
        r.fill(rect(x, base - bh, x + bw, base), cols[0], cols[1], 0); lit_windows(r.c, rnd, x + 12, base - bh + 18, x + bw - 8, base - 10, p=lit)
        if rnd.random() < .3: r.c.drawLine(x + bw / 2, base - bh, x + bw / 2, base - bh - 40, P('#3A3C66', stroke=4)); r.glow(x + bw / 2, base - bh - 40, 10, '#FF6B5A', 160)
        x += bw + rnd.uniform(*gap)
def street(c, y, cols=('#2A2C4A', '#16172C'), lines=True):
    grad(c, skia.Rect(0, y, W, H), list(cols))
    if lines:
        for x in range(40, W, 220): c.drawRect(skia.Rect(x, y + 120, x + 110, y + 132), P('#F3EEE2', a=110))
def sidewalk(c, y0, y1, col=('#4A4E6E', '#363A56')):
    grad(c, skia.Rect(0, y0, W, y1), list(col))
    for x in range(0, W, 120): c.drawLine(x, y0, x - 30, y1, P('#2A2E48', stroke=2, a=120))
def palm(r, x, y, s):
    c = r.c; tr = skia.Path(); tr.moveTo(x - 10 * s, y); tr.quadTo(x + 30 * s, y - 220 * s, x + 10 * s, y - 420 * s); tr.lineTo(x + 26 * s, y - 420 * s); tr.quadTo(x + 46 * s, y - 220 * s, x + 12 * s, y); tr.close()
    r.fill(tr, '#8A6A48', '#5E4428', .5)
    for k in range(8):
        a = -math.pi + k * math.pi / 7; lf = skia.Path(); bx, by = x + 18 * s, y - 420 * s
        lf.moveTo(bx, by); lf.quadTo(bx + 90 * s * math.cos(a), by - 60 * s, bx + 170 * s * math.cos(a), by + 40 * s * (1 - abs(math.sin(a))) + 30 * s)
        lf.quadTo(bx + 80 * s * math.cos(a), by - 10 * s, bx, by); r.fill(lf, '#3E8A52', '#245A36', .4)
def chandelier(r, x, y, s=1.0):
    c = r.c; c.drawLine(x, 0, x, y - 40 * s, P(OBJ_AMBER_B8902E, stroke=3))
    r.fill(poly([(x - 90 * s, y), (x + 90 * s, y), (x + 50 * s, y + 50 * s), (x - 50 * s, y + 50 * s)]), '#F4D27A', OBJ_AMBER_C99A2E, .3)
    for k in range(-4, 5): c.drawCircle(x + k * 20 * s, y + 62 * s + abs(k) * -4 * s, 5 * s, P('#FFF3D0'))
    r.glow(x, y + 30 * s, 170 * s, '#FFD58A', 90)
def my_flag(c, x, y, w=150):
    h = w * .5
    for k in range(14): c.drawRect(skia.Rect(x, y + k * h / 14, x + w, y + (k + 1) * h / 14), P('#CC0001' if k % 2 == 0 else '#FFFFFF'))
    c.drawRect(skia.Rect(x, y, x + w * .5, y + h * 8 / 14), P('#010066')); cy = y + h * 4 / 14; r_ = h * .2
    c.drawCircle(x + w * .17, cy, r_, P(FLAG_MY_YELLOW)); c.drawCircle(x + w * .17 + r_ * .35, cy, r_ * .82, P('#010066'))
    st = skia.Path(); cx = x + w * .33
    for k in range(28): a = -math.pi / 2 + k * math.pi / 14; rr_ = r_ * (.9 if k % 2 == 0 else .45); (st.moveTo if k == 0 else st.lineTo)(cx + rr_ * math.cos(a), cy + rr_ * math.sin(a))
    st.close(); c.drawPath(st, P(FLAG_MY_YELLOW))
def flag_pole(c, x, y, h, kind, t=0.0, w=150):
    c.drawLine(x, y, x, y - h, P('#C9CCD6', stroke=6))
    if kind == 'malaysia': my_flag(c, x + 3, y - h, w) if x < W / 2 else my_flag(c, x - w - 3, y - h, w)
    else: FL.props.flag(c, kind, x + w / 2 + 2, y - h + w * .33, w, t)
def rope_posts(r, x0, x1, y, n=5, rope='#8E1B2A'):
    c = r.c; xs = [x0 + (x1 - x0) * k / (n - 1) for k in range(n)]
    for a, b in zip(xs, xs[1:]):
        p = skia.Path(); p.moveTo(a, y - 70); p.quadTo((a + b) / 2, y - 30, b, y - 70); c.drawPath(p, P(rope, stroke=9))
    for x in xs: r.fill(rr(x - 6, y - 90, x + 6, y, 4), BRASS, OBJ_AMBER_A8781E, .3); c.drawCircle(x, y - 92, 10, P('#F4D27A')); r.fill(rr(x - 22, y - 8, x + 22, y + 4, 4), OBJ_AMBER_C99A2E, depth=.2)

# ------------------------------------------------------------------ 1 Movie premiere, New York, night (OPENING)
def s_premiere(c):
    r = R(c, 'vector'); rnd = random.Random(11); night_sky(c, rnd, 520)
    skyline(r, rnd, 860, (560, 800), lit=.3)
    r.fill(rect(260, 120, 1660, 860), '#6E2A2E', '#4A1A1E', 1)                       # theater facade (brick red)
    for x in range(290, 1640, 52): c.drawLine(x, 140, x, 520, P('#5A2024', stroke=3, a=160))
    for y in range(160, 520, 40): c.drawLine(270, y, 1650, y, P('#5A2024', stroke=2, a=120))
    r.fill(rr(440, 200, 1480, 430, 18), '#14142A', depth=1.2)                          # marquee box with bulbs
    c.drawRect(skia.Rect(470, 230, 1450, 400), P('#F4EFE2'))
    for k in range(0, 1040, 26):
        for yy in (212, 418): c.drawCircle(452 + k, yy, 6, P('#FFE9A8')); r.glow(452 + k, yy, 14, '#FFD58A', 120)
    text(c, 'WORLD PREMIERE', 960, 300, SLAB(54), '#14213D', 'center'); text(c, 'TONIGHT', 960, 370, BOLD(56), '#8E1B2A', 'center')
    r.fill(rect(440, 430, 1480, 470), '#2A1416', depth=.8)
    for x0 in (520, 1220):                                                              # lit glass doors
        r.fill(rect(x0, 560, x0 + 180, 860), '#FFE6A8', '#F4C770', .6); c.drawLine(x0 + 90, 560, x0 + 90, 860, P(OBJ_AMBER_B8902E, stroke=6)); r.glow(x0 + 90, 700, 220, '#FFD58A', 90)
    r.fill(rect(800, 520, 1120, 860), '#1E1A2E', depth=.6)                             # step-and-repeat wall (blank pattern)
    for yy in range(540, 850, 60):
        for xx in range(820, 1110, 90): c.drawRect(skia.Rect(xx, yy, xx + 60, yy + 22), P(BRASS, a=90))
    sidewalk(c, 860, H, ('#3A3E5A', '#24273E'))
    carpet = poly([(780, 860), (1140, 860), (1460, H), (460, H)]); r.fill(carpet, '#B3202E', '#7E1420', .2)
    c.drawPath(carpet, P('#5E0E18', stroke=4))
    rope_posts(r, 380, 720, 1040, 4); rope_posts(r, 1200, 1540, 1040, 4)
    for x in (120, 1800): B.lamp_post(r, x, 1010, 1.1, 0, True, 'classic')
PRESS = [(150, 1.0), (245, .93), (335, 1.05), (1585, .97), (1680, 1.04), (1772, .95)]   # photographers in the press pen behind the ropes
def L_premiere(c, t):
    """Press pen (owner note 1, 4 Dec 2026 - was: white flashes jumping to a random corner spot every 5 frames, with nobody there).
    Six photographers stand behind the rope posts; each fires from their own camera on their own rhythm, and each flash blooms and fades over
    ~0.45 s (13 frames), so every light on screen has a source and nothing flickers or spins."""
    r = R(c, 'vector')
    for j, (x, s) in enumerate(PRESS):
        base = 1030; cam_x, cam_y = x + (26 if x < 960 else -26) * s, base - 128 * s
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 34 * s, base - 118 * s, x + 34 * s, base), 16 * s, 16 * s), P('#121528'))      # body
        c.drawCircle(x, base - 140 * s, 22 * s, P('#121528'))                                                                       # head
        c.drawRect(skia.Rect(cam_x - 16 * s, cam_y - 11 * s, cam_x + 16 * s, cam_y + 11 * s), P('#1C2036'))                        # camera
        c.drawCircle(cam_x + (10 if x < 960 else -10) * s, cam_y, 6 * s, P('#3A4266'))                                             # lens
        period = 2.3 + .37 * j; ph = (t + j * .71) % period                                                                         # own rhythm
        if ph < .45:
            k = math.exp(-ph / .13); r.glow(cam_x, cam_y - 8 * s, 90 * k + 20, '#FFFFFF', int(210 * k)); c.drawCircle(cam_x, cam_y - 8 * s, 7 * s, P('#FFFFFF', a=int(255 * k)))

# ------------------------------------------------------------------ 2 Kuala Lumpur skyline, night (twin towers)
def twin_tower(r, x, base, s=1.0):
    c = r.c; tiers = [(0, 520, 70), (520, 640, 58), (640, 730, 44), (730, 790, 30), (790, 830, 16)]
    for (a, b, hw) in tiers: r.fill(rect(x - hw * s, base - b * s, x + hw * s, base - a * s), '#C9D2E6', '#7C88A8', .4)
    for yy in range(int(base - 510 * s), int(base - 10), int(16 * s)): c.drawLine(x - 64 * s, yy, x + 64 * s, yy, P('#5A6688', stroke=1.5, a=140))
    for xx in (-40, -14, 14, 40): c.drawLine(x + xx * s, base - 515 * s, x + xx * s, base, P('#EAF0FF', stroke=2, a=110))
    c.drawLine(x, base - 830 * s, x, base - 990 * s, P('#D8DEEE', stroke=5 * s)); r.glow(x, base - 990 * s, 14, '#FF6B5A', 180)
    r.glow(x, base - 300 * s, 140 * s, '#DDE6FF', 50)
def s_kl(c):
    r = R(c, 'vector'); rnd = random.Random(22); night_sky(c, rnd, 900, moon=(1640, 150))
    skyline(r, rnd, 900, (160, 360), ('#22244E', '#16183A'), .32)
    c.drawLine(560, 900 - 140, 560, 900 - 470, P('#C9D2E6', stroke=18)); r.fill(skia.Path().addOval(skia.Rect(505, 900 - 520, 615, 900 - 460)), '#C9D2E6', '#8A96B6', .4)   # KL tower
    c.drawLine(560, 900 - 520, 560, 900 - 640, P('#D8DEEE', stroke=4)); r.glow(560, 900 - 640, 12, '#FF6B5A', 170)
    twin_tower(r, 900, 900, 1.0); twin_tower(r, 1160, 900, 1.0)
    r.fill(rect(900, 900 - 440, 1160, 900 - 412), '#B8C2DA', depth=.3); r.fill(poly([(930, 900 - 412), (1130, 900 - 412), (1030, 900 - 360)]), '#9AA6C2', depth=0)   # skybridge
    grad(c, skia.Rect(0, 900, W, H), ['#141634', '#0B0C20'])
    for _ in range(120): x = rnd.uniform(0, W); col = rnd.choice([WINDOW_LIT, '#DDE6FF', '#FFD58A']); c.drawRect(skia.Rect(x, rnd.uniform(910, H), x + rnd.uniform(3, 8), rnd.uniform(910, H) + rnd.uniform(20, 60)), P(col, a=70, blur=3))
def L_kl(c, t):
    r = R(c, 'vector')
    if int(t * 1.5) % 2 == 0: r.glow(900, 900 - 990, 22, '#FF6B5A', 220); r.glow(1160, 900 - 990, 22, '#FF6B5A', 220)
    x = (200 + 70 * t) % 2300 - 200; c.drawCircle(x, 210, 4, P('#FFFFFF')); r.glow(x, 210, 12, '#FF6B5A', 140 if int(t * 2) % 2 else 40)

# ------------------------------------------------------------------ 3 The fund's office (1MDB), night: vault door in the back wall
def vault(r, x, y, s=1.0):
    c = r.c; r.fill(skia.Path().addCircle(x, y, 250 * s), '#6E7488', '#3E4458', 1.6); r.fill(skia.Path().addCircle(x, y, 196 * s), '#9AA0B4', '#5E6478', .6)
    for k in range(12): a = k * math.pi / 6; c.drawCircle(x + 222 * s * math.cos(a), y + 222 * s * math.sin(a), 9 * s, P('#C9CFE0'))
    for k in range(6): a = k * math.pi / 3; c.drawLine(x + 40 * s * math.cos(a), y + 40 * s * math.sin(a), x + 120 * s * math.cos(a), y + 120 * s * math.sin(a), P('#E1E5F0', stroke=14 * s))
    r.fill(skia.Path().addCircle(x, y, 44 * s), '#C9CFE0', '#8A90A4', .4); r.glow(x, y, 330 * s, GOLD, 40)
def s_fund(c):
    r = R(c, 'vector'); rnd = random.Random(33)
    grad(c, skia.Rect(0, 0, W, 760), ['#2E3770', '#262E60'])
    window(r, 80, 120, 560, 640, sky=('#0B1230', '#2A2A5E'), frame='#3A4270', mull=2, beam=False)
    c.save(); c.clipRect(skia.Rect(90, 130, 550, 630)); twin_tower(r, 250, 640, .5); twin_tower(r, 380, 640, .5); lit_windows(c, rnd, 90, 500, 550, 630, p=.4); c.restore()
    r.fill(rect(700, 80, 1560, 700), '#3A4478', '#2A3260', .6)                        # vault wall panel
    vault(r, 1130, 420, 1.0)
    r.fill(rr(1620, 180, 1860, 520, 8), '#F4EFE2', depth=.8)                          # framed blueprint (story adds drawings)
    c.drawRect(skia.Rect(1636, 196, 1844, 504), P('#2F5D8C'))
    for k in range(9): c.drawLine(1640, 210 + k * 34, 1840, 210 + k * 34, P('#9FC4FF', stroke=1, a=90))
    for k in range(7): c.drawLine(1650 + k * 30, 200, 1650 + k * 30, 500, P('#9FC4FF', stroke=1, a=90))
    floor(c, 760, '#5A4A7A', '#3A2E5A', '#4A3E6A')
    B.plant(r, 640, 760, 1.2, 0)
    for x in (900, 1360): r.glow(x, 60, 160, '#FFE6B0', 70); r.fill(rr(x - 60, 40, x + 60, 60, 6), '#F4EFE2', depth=.2)
def L_fund(c, t): B.wall_clock(R(c, 'vector'), 1740, 640, .8, t)

# ------------------------------------------------------------------ 4 Penang shophouse street, day
def s_penang(c):
    r = R(c, 'vector'); rnd = random.Random(44); day_sky(c, 520)
    for (x, y, s_) in ((320, 120, 1.3), (1300, 90, 1.6)): FL.sets.A2.cloud(r, x, y, s_)
    cols = ['#F2C4A0', '#BFE0D0', '#F6E3A0', '#C9D6F0', '#F0B8B8', '#E8D8C0', '#B8D8E8']
    for i in range(7):
        x0 = -20 + i * 280; col = cols[i]
        r.fill(rect(x0, 260, x0 + 276, 880), col, FL.sets.A2.hx(col) if False else col, .6)
        r.fill(poly([(x0 - 10, 260), (x0 + 138, 200), (x0 + 286, 260)]), '#B4583A', '#8A3E26', .3)        # clay roof
        for wx in (x0 + 30, x0 + 160):                                                                  # upper shutters
            r.fill(rr(wx, 320, wx + 86, 470, 40), '#2E7A6A', '#1F5A4E', .4)
            for k in range(6): c.drawLine(wx + 8, 340 + k * 22, wx + 78, 340 + k * 22, P('#1A4A40', stroke=2))
        r.fill(rect(x0, 540, x0 + 276, 560), '#8A6A4A', depth=.3)                                     # five-foot way arches
        for k in range(2):
            ax = x0 + 20 + k * 130; a = skia.Path(); a.moveTo(ax, 880); a.lineTo(ax, 640); a.quadTo(ax + 55, 580, ax + 110, 640); a.lineTo(ax + 110, 880); a.close()
            r.fill(a, '#4A3A2E', '#2E241C', .3)
        c.drawLine(x0 + 138, 540, x0 + 138, 590, P('#8A6A4A', stroke=2)); c.drawCircle(x0 + 138, 606, 16, P('#D8342A')); c.drawRect(skia.Rect(x0 + 130, 620, x0 + 146, 628), P(BRASS))   # lantern
        r.fill(rr(x0 + 40, 500, x0 + 236, 534, 4), '#F4EFE2', depth=.3)                               # shop sign (blank board)
    sidewalk(c, 880, 930, ('#C9BCA8', '#A8987E')); street(c, 930, ('#7A7A84', '#5A5A64'))
def L_penang(c, t):
    r = R(c, 'vector'); B.vehicle(r, (100 + 160 * t) % 2300 - 200, 1040, .8, 'scooter', '#E0392B', 1, t); B.vehicle(r, 2100 - (300 + 120 * t) % 2400, 1000, .9, 'car', '#F4EFE2', -1, t)
    B.walker(c, 'saver', 300, 925, .32, t, 40, 1); B.walker(c, 'grad', 1500, 925, .32, t, 45, -1, phase=1)

# ------------------------------------------------------------------ 5 Party lounge (the Wharton years), night
def s_lounge(c):
    r = R(c, 'vector'); rnd = random.Random(55)
    grad(c, skia.Rect(0, 0, W, 760), ['#1A1236', '#2A1A4A'])
    r.fill(rect(1180, 180, 1860, 700), '#3A2214', '#24140C', .6)                       # back bar shelves with bottles
    for sy in (300, 420, 540):
        r.fill(rect(1200, sy, 1840, sy + 10), '#8A5E3A', depth=.2)
        for bx in range(1215, 1830, 34):
            col = rnd.choice(['#3EA06A', OBJ_AMBER_C9A040, '#9A3A2A', '#DDE6FF', '#6A3A8A']); h = rnd.uniform(60, 90)
            r.fill(rr(bx, sy - h, bx + 20, sy, 6), col, depth=.1); c.drawRect(skia.Rect(bx + 3, sy - h + 10, bx + 7, sy - 12), P('#FFFFFF', a=110))
    r.glow(1520, 420, 380, LAMP_WARM, 60)
    for x0 in (80, 560):                                                               # booths
        r.fill(rr(x0, 520, x0 + 420, 760, 30), '#7E1C2E', '#4E0E1A', .8)
        for k in range(5): c.drawLine(x0 + 30 + k * 84, 540, x0 + 30 + k * 84, 740, P('#5E1422', stroke=4))
    c.drawRect(skia.Rect(0, 60, W, 80), P('#14102A'))
    for k, col in enumerate(('#FF5A8A', '#4FD6FF', '#C07CFF', BULB)): r.glow(200 + k * 480, 70, 60, col, 160); c.drawCircle(200 + k * 480, 70, 12, P(col))
    floor(c, 760, '#2A1E3E', '#16102A', '#3A2E52')
    r.fill(rect(1160, 690, 1880, 760), '#5A3620', '#3A2010', .8)                      # bar counter
def L_lounge(c, t):   # moving disco beams
    for k, col in enumerate(('#FF5A8A', '#4FD6FF', '#C07CFF', BULB)):
        x = 200 + k * 480; a = math.sin(t * 1.3 + k) * .5; ex = x + math.sin(a) * 900; p = poly([(x - 6, 80), (x + 6, 80), (ex + 90, 1000), (ex - 90, 1000)])
        c.drawPath(p, P(col, a=34, blur=10))

# ------------------------------------------------------------------ 6 Las Vegas Strip, night
def s_strip(c):
    r = R(c, 'vector'); rnd = random.Random(66); night_sky(c, rnd, 820, ('#0B0E2A', '#24184A', '#4A2A5E'))
    specs = [(40, 300, '#3A2E6E', '#FF5A8A'), (380, 160, '#2E3A6E', BULB), (760, 230, '#4A2E5E', '#4FD6FF'), (1160, 120, '#2E3A5E', '#C07CFF'), (1520, 260, '#3A2E58', BULB)]
    for (x0, top, col, neon) in specs:
        r.fill(rect(x0, top, x0 + 340, 820), col, '#1A1438', .4); lit_windows(c, rnd, x0 + 16, top + 30, x0 + 330, 800, (26, 30), .5, '#FFD58A', (70, 170), (12, 14))
        r.fill(rr(x0 + 40, top - 70, x0 + 300, top - 10, 10), '#14102A', depth=.4)
        for blur, a in ((14, 170), (0, 255)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 46, top - 64, x0 + 294, top - 16), 8, 8), P(neon, stroke=5, blur=blur, a=a))
        text(c, rnd.choice(['CASINO', 'HOTEL', 'RESORT', 'SHOWS']), x0 + 170, top - 26, SLAB(34), neon, 'center'); r.glow(x0 + 170, top - 40, 160, neon, 50)
    sidewalk(c, 820, 880, ('#4A4466', '#363250')); street(c, 880, ('#2A2848', '#16152C'))
    for x in (300, 960, 1620): palm(r, x, 880, .9)
def L_strip(c, t):
    r = R(c, 'vector')
    for k in range(4):
        x = (k * 600 + 180 * t) % 2400 - 200; B.vehicle(r, x, 1050 if k % 2 else 990, .9, 'car' if k % 3 else 'taxi', '#C9CCD6', 1, t)
    if int(t * 3) % 2: r.glow(1330, 80, 200, '#C07CFF', 40)

# ------------------------------------------------------------------ 7 Casino floor + baccarat table (table in FRONT)
def s_casino(c):
    r = R(c, 'vector'); rnd = random.Random(77)
    grad(c, skia.Rect(0, 0, W, 760), ['#3A1428', '#24101E'])
    for x in range(0, W, 120): c.drawLine(x, 0, x, 760, P('#4A1A30', stroke=2, a=120))
    for x0 in range(40, W, 150):                                                       # slot machines row
        r.fill(rr(x0, 430, x0 + 120, 760, 12), '#2A2A44', '#16162A', .6); r.fill(rr(x0 + 14, 460, x0 + 106, 560, 6), '#0E1030', depth=0)
        for k in range(3): c.drawRect(skia.Rect(x0 + 20 + k * 28, 478, x0 + 42 + k * 28, 540), P('#F4EFE2'))
        col = rnd.choice(['#FF5A8A', '#4FD6FF', BULB, '#C07CFF']); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 6, 436, x0 + 114, 456), 6, 6), P(col)); r.glow(x0 + 60, 446, 60, col, 80)
    for x in (480, 1440): chandelier(r, x, 140, 1.1)
    grad(c, skia.Rect(0, 760, W, H), ['#5A1424', '#36080F'])
    for _ in range(160): x, y = rnd.uniform(0, W), rnd.uniform(770, H); c.drawCircle(x, y, rnd.uniform(3, 7), P(rnd.choice([BRASS, '#2E4A8A']), a=110))
def fg_casino(r):   # baccarat table (real felt green = real object colour)
    c = r.c; tb = skia.Path(); tb.addOval(skia.Rect(260, 760, 1660, 1180)); r.fill(tb, '#1E6A4A', '#0E4A30', 1.2)
    c.drawPath(tb, P('#6A3A1E', stroke=34)); c.drawOval(skia.Rect(420, 820, 1500, 1120), P('#F4EFE2', stroke=3, a=150))
    for k, lab in enumerate(('PLAYER', 'BANKER', 'TIE')): text(c, lab, 700 + k * 260, 960, BOLD(34), '#F4EFE2', 'center', 170)
def L_casino(c, t):
    r = R(c, 'vector')
    for k, x0 in enumerate(range(40, W, 150)):
        if int(t * 3 + k) % 4 == 0: r.glow(x0 + 60, 510, 70, BULB, 90)

# ------------------------------------------------------------------ 8 Hotel ballroom stage (birthday party)
def s_ballroom(c):
    r = R(c, 'vector'); rnd = random.Random(88)
    grad(c, skia.Rect(0, 0, W, 780), ['#1C1236', '#2A1A48'])
    r.fill(rect(360, 120, 1560, 640), '#14102A', depth=.6)                             # stage opening
    for x0, x1, sg in ((300, 520, 1), (1400, 1620, -1)):                              # red curtains
        r.fill(rect(x0, 80, x1, 700), '#B3202E', '#6E1018', .6)
        for k in range(7): c.drawLine(x0 + 15 + k * 30, 90, x0 + 15 + k * 30, 690, P('#7E1420', stroke=6, a=150))
    r.fill(rect(300, 60, 1620, 140), '#B3202E', '#8E1824', .6)
    for k in range(0, 1320, 66): c.drawPath(poly([(300 + k, 140), (366 + k, 140), (333 + k, 176)]), P('#8E1824'))
    r.fill(rr(560, 160, 1360, 250, 10), '#F4EFE2', depth=.6)                            # banner board (story writes on it)
    r.fill(poly([(320, 640), (1600, 640), (1680, 780), (240, 780)]), '#3A2A4A', '#24182E', 1)                 # stage floor
    for x in (220, 960, 1700): chandelier(r, x, 60, .9)
    grad(c, skia.Rect(0, 780, W, H), ['#2A1E3A', '#140E1E'])
    for (x, y) in ((140, 900), (520, 960), (1400, 960), (1780, 900)):                 # round tables + candles
        r.fill(skia.Path().addOval(skia.Rect(x - 150, y - 40, x + 150, y + 40)), '#F4EFE2', '#D8D2C2', .8); r.fill(rect(x - 150, y, x + 150, y + 60), '#E8E2D2', depth=.4)
        c.drawRect(skia.Rect(x - 4, y - 50, x + 4, y - 20), P('#F4EFE2')); r.glow(x, y - 56, 30, '#FFD58A', 200); c.drawCircle(x, y - 56, 5, P('#FFE9A8'))
def L_ballroom(c, t):
    for k, x in enumerate((420, 1500)):
        a = math.sin(t * .9 + k * 2) * .35; ex = 960 + math.sin(a) * 500
        c.drawPath(poly([(x - 10, 0), (x + 10, 0), (ex + 160, 700), (ex - 160, 700)]), P('#FFF3D0', a=40, blur=12))
    rnd = random.Random(int(t * 5))
    for _ in range(4): R(c, 'vector').glow(rnd.uniform(0, W), rnd.uniform(820, 1040), 40, '#FFFFFF', 120 if rnd.random() < .3 else 0)

# ------------------------------------------------------------------ 9 Wall Street bank tower (Goldman Sachs, 200 West St), night
def s_goldman(c):
    r = R(c, 'vector'); rnd = random.Random(99); night_sky(c, rnd, 860)
    skyline(r, rnd, 860, (240, 480), lit=.28)
    tw = skia.Path(); tw.moveTo(720, 860); tw.lineTo(720, 120); tw.quadTo(960, 60, 1200, 120); tw.lineTo(1200, 860); tw.close()
    r.fill(tw, '#5A6E9A', '#2A3A62', 1)                                                # glass tower, slightly curved top
    c.save(); c.clipPath(tw, doAntiAlias=True)
    for yy in range(130, 860, 26): c.drawLine(700, yy, 1220, yy, P('#3A4C78', stroke=3))
    lit_windows(c, rnd, 730, 140, 1190, 840, (22, 26), .38, '#FFE6B0', (90, 200), (16, 18))
    c.drawRect(skia.Rect(720, 120, 800, 860), P('#FFFFFF', a=30)); c.restore()
    r.fill(rect(780, 700, 1140, 860), '#FFE6A8', '#F4C770', .4); r.glow(960, 780, 300, '#FFD58A', 80)                 # lit lobby
    for x in range(800, 1140, 60): c.drawLine(x, 700, x, 860, P(OBJ_AMBER_B8902E, stroke=4))
    sidewalk(c, 860, 920); street(c, 920)
    for x in (300, 1620): B.lamp_post(r, x, 920, 1.1, 0, True)
def L_goldman(c, t):
    B.walker(c, 'banker', 200, 880, .27, t, 50, 1); B.walker(c, 'analyst', 1600, 880, .27, t, 45, -1, phase=1)   # far edge of the sidewalk, behind foreground props
    B.vehicle(R(c, 'vector'), (150 * t) % 2400 - 200, 1040, .9, 'taxi', face=1, t=t)

# ------------------------------------------------------------------ 10 Superyacht at sea, night (yacht drawn in the set)
def superyacht(r, x, y, s=1.0, name='EQUANIMITY', lit=True):
    c = r.c; hull = skia.Path(); hull.moveTo(x - 520 * s, y - 60 * s); hull.lineTo(x + 560 * s, y - 60 * s); hull.lineTo(x + 470 * s, y + 40 * s); hull.lineTo(x - 470 * s, y + 40 * s); hull.close()
    r.fill(hull, '#F4F4F8', '#C9CCD6', 1); c.drawLine(x - 480 * s, y + 20 * s, x + 480 * s, y + 20 * s, P('#2A3A5E', stroke=6 * s))
    for (a, b, w0, w1) in ((-60, -130, -420, 440), (-130, -195, -330, 330), (-195, -250, -220, 200)):
        r.fill(poly([(x + w0 * s, y + a * s), (x + w1 * s, y + a * s), (x + (w1 - 60) * s, y + b * s), (x + (w0 + 30) * s, y + b * s)]), '#FFFFFF', '#DDE0EA', .6)
        c.drawRect(skia.Rect(x + (w0 + 40) * s, y + (a - 40) * s, x + (w1 - 80) * s, y + (a - 22) * s), P('#1E2A4A'))
        if lit:
            for k in range(int(w0 + 50), int(w1 - 90), 46): c.drawRect(skia.Rect(x + k * s, y + (a - 38) * s, x + (k + 30) * s, y + (a - 24) * s), P('#FFE6A8', a=220))
    c.drawLine(x + 40 * s, y - 250 * s, x + 40 * s, y - 330 * s, P('#C9CCD6', stroke=5 * s)); c.drawCircle(x + 40 * s, y - 336 * s, 7 * s, P('#FFFFFF'))
    text(c, name, x - 380 * s, y - 2 * s, font('BarlowCondensed-Bold.ttf', 30 * s), '#2A3A5E')
    if lit: r.glow(x, y - 120 * s, 520 * s, '#FFE6A8', 40)
def s_sea(c):
    r = R(c, 'vector'); rnd = random.Random(101); night_sky(c, rnd, 640, moon=(1560, 150))
    grad(c, skia.Rect(0, 640, W, H), ['#16204A', '#0B1030'])
    for k in range(40): y = 650 + k * 11; c.drawLine(1460 - k * 3, y, 1660 + k * 3, y, P('#FFF3D6', stroke=2, a=max(10, 120 - k * 3)))
    for _ in range(200): x, y = rnd.uniform(0, W), rnd.uniform(650, H); c.drawLine(x, y, x + rnd.uniform(20, 60), y, P('#3A4A7A', stroke=2, a=120))
    superyacht(r, 900, 760, .95)
    for k in range(30): c.drawLine(420 + k * 34, 806, 440 + k * 34, 806 + (k % 4) * 10 + 20, P('#FFE6A8', stroke=3, a=60))   # light streaks on water
def L_sea(c, t):
    for k in range(6): y = 700 + k * 60; c.drawLine((t * 40 + k * 300) % 2200 - 200, y, (t * 40 + k * 300) % 2200 - 120, y, P('#9FB8F0', stroke=2, a=90))

# ------------------------------------------------------------------ 11 Bali harbor, day: yacht docked, police boats
def police_boat(r, x, y, s=1.0):
    c = r.c; h = skia.Path(); h.moveTo(x - 120 * s, y - 20 * s); h.lineTo(x + 140 * s, y - 20 * s); h.lineTo(x + 110 * s, y + 20 * s); h.lineTo(x - 110 * s, y + 20 * s); h.close()
    r.fill(h, '#F4F4F8', '#C9CCD6', .6); c.drawRect(skia.Rect(x - 110 * s, y - 4 * s, x + 120 * s, y + 6 * s), P('#2A3A8A'))
    r.fill(rr(x - 50 * s, y - 70 * s, x + 50 * s, y - 20 * s, 6 * s), '#FFFFFF', '#DDE0EA', .4); c.drawRect(skia.Rect(x - 40 * s, y - 62 * s, x + 40 * s, y - 44 * s), P('#1E2A4A'))
    r.fill(rr(x - 22 * s, y - 84 * s, x + 22 * s, y - 72 * s, 4 * s), '#2A5ADA', depth=0)
def s_bali(c):
    r = R(c, 'vector'); rnd = random.Random(111); day_sky(c, 560)
    for (x, y, s_) in ((300, 110, 1.4), (1200, 80, 1.7)): FL.sets.A2.cloud(r, x, y, s_)
    r.fill(poly([(0, 560), (300, 380), (520, 470), (760, 300), (1040, 470), (1300, 400), (1600, 520), (W, 440), (W, 560)]), '#5A8A6A', '#3E6A4E', 0)   # green hills
    r.fill(poly([(700, 560), (860, 300), (1020, 560)]), '#6A7A8A', '#4A5A6A', 0)                                                                     # volcano
    grad(c, skia.Rect(0, 560, W, H), ['#3EA6C8', '#1E6A9A'])
    for _ in range(180): x, y = rnd.uniform(0, W), rnd.uniform(570, H); c.drawLine(x, y, x + rnd.uniform(20, 50), y, P('#FFFFFF', stroke=2, a=90))
    r.fill(rect(0, 820, 620, 880), '#9A8A70', '#7A6A54', .8)                          # pier
    for x in range(30, 620, 80): r.fill(rect(x, 880, x + 16, 1000), '#6A5A44', depth=.2)
    superyacht(r, 1180, 760, .85, lit=False)
    police_boat(r, 420, 940, .9); police_boat(r, 1640, 960, .8)
    for x in (80, 260): palm(r, x, 820, .7)
def L_bali(c, t):
    r = R(c, 'vector')
    if int(t * 4) % 2: r.glow(420, 940 - 78 * .9, 30, '#4F7BFF', 200); r.glow(1640, 960 - 78 * .8, 26, '#4F7BFF', 200)
    else: r.glow(420, 940 - 78 * .9, 30, '#FF5A5A', 200); r.glow(1640, 960 - 78 * .8, 26, '#FF5A5A', 200)
    FL.sets.L_birds(c, t, 220, 500)

# ------------------------------------------------------------------ 12 FBI evidence room, night: cork board + desk (desk in FRONT)
def s_fbi(c):
    r = R(c, 'vector'); rnd = random.Random(121)
    grad(c, skia.Rect(0, 0, W, 760), ['#2E3770', '#232A58'])
    r.fill(rr(420, 120, 1500, 600, 10), '#B8865A', '#9A6E46', .8); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(420, 120, 1500, 600), 10, 10), P('#6A4A2E', stroke=18))   # cork board (empty: story pins)
    for _ in range(400): c.drawCircle(rnd.uniform(440, 1480), rnd.uniform(140, 580), 1.6, P('#8A5E36', a=120))
    window(r, 1580, 140, 1860, 520, sky=('#0B1230', '#24285A'), frame='#3A4270', mull=1, beam=False)
    for yy in range(150, 510, 22): c.drawLine(1590, yy, 1850, yy, P('#C9CCD6', stroke=6, a=170))                       # blinds
    for x0 in (60, 220):                                                               # filing cabinets
        r.fill(rr(x0, 360, x0 + 140, 760, 6), '#8A93A8', '#5E6678', .8)
        for k in range(4): r.fill(rr(x0 + 10, 374 + k * 96, x0 + 130, 456 + k * 96, 4), '#9AA3B8', depth=.2); c.drawRect(skia.Rect(x0 + 50, 410 + k * 96, x0 + 90, 418 + k * 96), P('#3A3E4A'))
    floor(c, 760, '#4A4E6A', '#2E3248', '#3E4260')
    r.glow(960, 20, 420, '#FFE6B0', 60); r.fill(rr(860, 0, 1060, 24, 8), '#F4EFE2', depth=.2)
def fg_fbi(r):
    table(r, 200, 1720, 880, 90, ('#6E4A2E', '#4A2E1C'))
    c = r.c; c.drawRect(skia.Rect(1460, 820, 1470, 880), P('#2A2A33')); r.fill(poly([(1420, 820), (1510, 820), (1490, 790), (1440, 790)]), '#2A3A2A', depth=.2); r.glow(1465, 850, 120, '#FFD58A', 110)   # desk lamp
def L_fbi(c, t): B.wall_clock(R(c, 'vector'), 1300, 680, .6, t)

# ------------------------------------------------------------------ 13 Justice Department building, night
def s_doj(c):
    r = R(c, 'vector'); rnd = random.Random(131); night_sky(c, rnd, 840)
    r.fill(rect(160, 200, 1760, 840), '#D8CDB4', '#A89C82', 1)                        # limestone block
    for x in range(200, 1740, 100):
        r.fill(rect(x, 300, x + 40, 760), '#E6DCC4', '#B8AC92', .4)
        for yy in range(330, 740, 70): c.drawRect(skia.Rect(x + 52, yy, x + 88, yy + 46), P('#FFE6A8', a=rnd.choice([0, 140, 200])))
    r.fill(rect(140, 180, 1780, 220), '#C9BEA4', depth=.6); r.fill(rect(140, 760, 1780, 800), '#C9BEA4', depth=.4)
    r.fill(rr(820, 600, 1100, 840, 4), '#3A2A1E', depth=.4); r.fill(rect(840, 620, 1080, 840), '#FFE6A8', '#F4C770', .2); r.glow(960, 720, 260, '#FFD58A', 90)   # lit entrance
    seal(c, 960, 260, 60, BRASS, '#1E2A6E')
    for x in (700, 1220): flag_pole(c, x, 840, 360, 'us', 0.0, 150)
    sidewalk(c, 840, 900); street(c, 900)
    for x in (300, 1620): B.lamp_post(r, x, 900, 1.1, 0, True, 'classic')
def L_doj(c, t): B.walker(c, 'agent', 300, 895, .3, t, 40, 1)

# ------------------------------------------------------------------ 14 Malaysian polling station (school), day
def s_polling(c):
    r = R(c, 'vector'); rnd = random.Random(141); day_sky(c, 560); grad(c, skia.Rect(0, 560, W, 900), ['#8CC07A', '#5E9A52'])
    FL.sets.A2.cloud(r, 1400, 110, 1.5)
    r.fill(rect(160, 260, 1760, 820), '#F4EFE2', '#D8D2C2', 1)                         # school block: cream walls, blue trim
    r.fill(poly([(130, 260), (960, 180), (1790, 260)]), '#B4583A', '#8A3E26', .4)
    for row in (300, 560):
        for x in range(200, 1720, 160):
            r.fill(rect(x, row, x + 110, row + 180), '#BFDDF0', '#8AB8DA', .3); c.drawLine(x + 55, row, x + 55, row + 180, P('#2E5A9A', stroke=4)); c.drawRect(skia.Rect(x, row, x + 110, row + 180), P('#2E5A9A', stroke=6))
    c.drawRect(skia.Rect(160, 500, 1760, 520), P('#2E5A9A'))
    r.fill(rr(640, 220, 1280, 270, 6), '#FFFFFF', depth=.4)                              # banner (story writes on it)
    for x in (90, 1830): flag_pole(c, x, 820, 420, 'malaysia', 0.0, 150)
    sidewalk(c, 820, 900, ('#C9BCA8', '#A8987E')); grad(c, skia.Rect(0, 900, W, H), ['#6EA85E', '#4E8A46'])
    for x in (60, 1860): FL.sets.FM.tree(r, x, 900, 1.0)
def L_polling(c, t): FL.sets.L_birds(c, t, 180, 300)

# ------------------------------------------------------------------ 15 Luxury apartment (raid), night: handbag shelves
def s_raid(c):
    r = R(c, 'vector'); rnd = random.Random(151)
    grad(c, skia.Rect(0, 0, W, 780), ['#3A3260', '#2A2450'])
    window(r, 1500, 120, 1860, 640, sky=('#0B1230', '#2A2A5E'), frame='#4A4478', mull=1, beam=False)
    c.save(); c.clipRect(skia.Rect(1510, 130, 1850, 630)); twin_tower(r, 1680, 640, .45); c.restore()
    r.fill(rect(80, 100, 1420, 760), '#5A4A3A', '#3A2E22', .8)                        # walk-in closet shelving (empty: story fills bags)
    for sy in (240, 400, 560, 720):
        r.fill(rect(100, sy, 1400, sy + 14), '#C9A97A', depth=.3)
        for sx in range(100, 1420, 220): c.drawLine(sx, sy - 140, sx, sy, P('#3A2E22', stroke=6))
    for x in range(200, 1400, 260): r.glow(x, 110, 90, '#FFE6B0', 90)
    floor(c, 780, '#C9B89A', '#9A8A6E', '#B8A88A')
def L_raid(c, t):   # police light from outside the window
    col = '#4F7BFF' if int(t * 3) % 2 else '#FF5A5A'; R(c, 'vector').glow(1680, 600, 260, col, 50)

# ------------------------------------------------------------------ 16 Kuala Lumpur court complex, day (domes + arches)
def s_klcourt(c):
    r = R(c, 'vector'); rnd = random.Random(161); day_sky(c, 560); grad(c, skia.Rect(0, 560, W, 860), ['#8CC07A', '#5E9A52'])
    FL.sets.A2.cloud(r, 350, 120, 1.4)
    r.fill(rect(220, 330, 1700, 840), '#F2EAD8', '#D2C6AE', 1)                          # cream stone block
    for x in range(260, 1680, 120):                                                     # arched windows
        a = skia.Path(); a.moveTo(x, 760); a.lineTo(x, 470); a.quadTo(x + 40, 420, x + 80, 470); a.lineTo(x + 80, 760); a.close(); r.fill(a, '#3A5A8A', '#24406A', .3)
    for (x, s_) in ((960, 1.0), (520, .6), (1400, .6)):                               # domes
        d = skia.Path(); d.moveTo(x - 150 * s_, 330); d.cubicTo(x - 150 * s_, 120 * s_ + 120, x + 150 * s_, 120 * s_ + 120, x + 150 * s_, 330); d.close()
        r.fill(d, '#2E5AA8', '#1E3A7A', .6); c.drawLine(x, 330 - 200 * s_, x, 330 - 250 * s_, P(BRASS, stroke=5)); c.drawCircle(x, 330 - 256 * s_, 8, P(BRASS))
    r.fill(rect(820, 640, 1100, 840), '#5A3A24', depth=.5); r.fill(rr(860, 680, 1060, 840, 60), '#3A2414', depth=.2)
    sidewalk(c, 840, 920, ('#C9BCA8', '#A8987E')); street(c, 920, ('#7A7A84', '#5A5A64'))
    for x in (120, 1800): palm(r, x, 900, .8)
def L_klcourt(c, t): B.walker(c, 'reporter2', 400, 915, .3, t, 40, 1); B.walker(c, 'mypolice', 1500, 915, .3, t, 35, -1, phase=1)

# ------------------------------------------------------------------ 17 Hollywood studio gate, day
def s_studio(c):
    r = R(c, 'vector'); rnd = random.Random(171); day_sky(c, 600)
    r.fill(poly([(0, 600), (300, 420), (640, 520), (980, 380), (1340, 500), (1700, 420), (W, 520), (W, 600)]), '#C9A87A', '#A8865A', 0)   # dry hills
    for k in range(9): c.drawRect(skia.Rect(1240 + k * 48, 470, 1284 + k * 48, 510), P('#FFFFFF', a=200))                              # hillside letters (blank blocks)
    for x0 in (0, 1300): r.fill(rect(x0, 520, x0 + 620, 860), '#F2E6D0', '#D2C2A4', .8); [c.drawRect(skia.Rect(x0 + 40 + k * 140, 580, x0 + 120 + k * 140, 700), P('#9FC4E8')) for k in range(4)]   # sound stages
    r.fill(rect(620, 360, 700, 860), '#E6D6B8', '#BCA884', .8); r.fill(rect(1220, 360, 1300, 860), '#E6D6B8', '#BCA884', .8)        # gate pillars
    a = skia.Path(); a.moveTo(600, 400); a.quadTo(960, 250, 1320, 400); a.lineTo(1320, 450); a.quadTo(960, 310, 600, 450); a.close(); r.fill(a, '#E6D6B8', '#BCA884', .8)
    r.fill(rr(760, 300, 1160, 370, 8), '#14213D', depth=.4)                             # name board (story writes the studio name)
    for x in range(700, 1220, 40): c.drawLine(x, 560, x, 860, P('#2A2A33', stroke=5))
    c.drawLine(700, 600, 1220, 600, P('#2A2A33', stroke=5)); c.drawLine(700, 820, 1220, 820, P('#2A2A33', stroke=5))
    sidewalk(c, 860, 920, ('#D8CDB4', '#B8AC92')); street(c, 920, ('#7A7A84', '#5A5A64'))
    for x in (520, 1400, 1800, 120): palm(r, x, 880, .9)


# ------------------------------------------------------------------ 18 Desert oil field, day (PetroSaudi deal, n034)
def s_desert(c):
    r = R(c, 'vector'); rnd = random.Random(181); day_sky(c, 640, ('#8EC8EE', '#CDE6F4', '#FFF0D2')); r.glow(1600, 160, 160, '#FFF3C8', 120); c.drawCircle(1600, 160, 56, P('#FFF6DC'))
    grad(c, skia.Rect(0, 600, W, H), ['#E8C890', OBJ_AMBER_C99A58])
    for (y, a, b, amp, step) in ((640, '#EED4A0', '#D8B070', 30, 380), (720, '#E2BA7A', OBJ_AMBER_C99A58, 55, 520), (850, '#D8A964', OBJ_AMBER_B8864A, 70, 640)):
        pth = skia.Path(); pth.moveTo(0, H); pth.lineTo(0, y)
        for x in range(0, W + step, step): pth.quadTo(x + step / 2, y - amp * rnd.uniform(.4, 1.2), x + step, y + rnd.uniform(-12, 12))
        pth.lineTo(W, H); pth.close(); r.fill(pth, a, b, 0)
    for x in (260, 1500): r.fill(rect(x - 70, 600, x + 70, 660), '#C9CCD6', '#9AA0B4', .4); r.fill(skia.Path().addOval(skia.Rect(x - 70, 584, x + 70, 616)), '#DDE0EA', depth=0)   # storage tanks
    c.drawLine(0, 690, W, 690, P('#8A93A8', stroke=6, a=160))                                                                                # pipeline
def L_desert(c, t):
    r = R(c, 'vector'); x = (t * 30) % 2200 - 100
    for k in range(3): c.drawCircle(x - k * 30, 600 - k * 6, 18 + k * 6, P('#EEDCB8', a=90 - k * 25))   # dust drifting

# ------------------------------------------------------------------ 19 Courtroom (KL High Court interior), day light: bench + dock (dock in FRONT)
def s_court(c):
    r = R(c, 'vector'); rnd = random.Random(191)
    grad(c, skia.Rect(0, 0, W, 780), ['#6E4A30', '#4A2E1C'])
    for x in range(0, W, 160): r.fill(rect(x + 10, 60, x + 150, 760), '#7E5638', '#5A3A24', .3)                       # wood panels
    for x in (120, 1680): window(r, x, 120, x + 160, 520, sky=('#BFE2F8', '#FFF4DA'), frame='#E9E4D6', mull=1, beam=True)
    r.fill(rect(560, 300, 1360, 620), '#5A3620', '#3A2010', 1); r.fill(rect(540, 280, 1380, 310), '#8A5E3A', depth=.4)  # judge's bench
    r.fill(rr(860, 120, 1060, 300, 12), '#3A2010', depth=.3)                                                        # high-back chair
    seal(c, 960, 190, 50, BRASS, '#5A3A24')
    floor(c, 760, '#8A5E3A', '#5A3A24', '#6E4A2E')
def fg_court(r):   # the dock (wooden box with rails) on the right
    c = r.c; r.fill(rect(1240, 820, 1760, 1080), '#6E4428', '#4A2E1C', 1.2); r.fill(rect(1220, 800, 1780, 830), '#8A5E3A', depth=.4)
    for x in range(1270, 1760, 60): c.drawRect(skia.Rect(x, 830, x + 14, 1080), P('#4A2E1C', a=160))

# ------------------------------------------------------------------ 20 Prison corridor + wall calendar (n097, n101), cool night light
def s_cell(c):
    r = R(c, 'vector'); rnd = random.Random(201)
    grad(c, skia.Rect(0, 0, W, 780), ['#4A5270', '#363C56'])
    for x0 in (160, 760, 1360):
        r.fill(rect(x0, 160, x0 + 400, 780), '#2A2E44', '#1E2134', .8)
        for k in range(9): r.fill(rect(x0 + 20 + k * 44, 170, x0 + 34 + k * 44, 780), '#8A93A8', '#5E6678', .2)       # bars
        c.drawRect(skia.Rect(x0, 160, x0 + 400, 186), P('#8A93A8'))
    for x in (560, 1160): r.glow(x, 120, 160, '#DDE6FF', 80); r.fill(rr(x - 50, 100, x + 50, 116, 6), '#F4EFE2', depth=.2)
    floor(c, 780, '#5A6070', '#3A3E4E', '#4A4E5E')
SPECS2 = {'flat/jl_desert': (s_desert, None, L_desert, (.25, .5)), 'flat/jl_court': (s_court, fg_court, None, (.35, .5)), 'flat/jl_cell': (s_cell, None, None, (.45, .5))}

SPECS = {   # name: (scene, fg, life, vignette)
 'flat/jl_premiere': (s_premiere, None, L_premiere, (.45, .5)),
 'flat/jl_kl':       (s_kl, None, L_kl, (.45, .5)),
 'flat/jl_fund':     (s_fund, None, L_fund, (.4, .5)),
 'flat/jl_penang':   (s_penang, None, L_penang, (.25, .5)),
 'flat/jl_lounge':   (s_lounge, None, L_lounge, (.45, .5)),
 'flat/jl_strip':    (s_strip, None, L_strip, (.45, .5)),
 'flat/jl_casino':   (s_casino, fg_casino, L_casino, (.45, .5)),
 'flat/jl_ballroom': (s_ballroom, None, L_ballroom, (.45, .5)),
 'flat/jl_goldman':  (s_goldman, None, L_goldman, (.45, .5)),
 'flat/jl_sea':      (s_sea, None, L_sea, (.45, .5)),
 'flat/jl_bali':     (s_bali, None, L_bali, (.25, .5)),
 'flat/jl_fbi':      (s_fbi, fg_fbi, L_fbi, (.4, .5)),
 'flat/jl_doj':      (s_doj, None, L_doj, (.45, .5)),
 'flat/jl_polling':  (s_polling, None, L_polling, (.25, .5)),
 'flat/jl_raid':     (s_raid, None, L_raid, (.4, .5)),
 'flat/jl_klcourt':  (s_klcourt, None, L_klcourt, (.25, .5)),
 'flat/jl_studio':   (s_studio, None, None, (.25, .5)),
}
SPECS.update(SPECS2)
# street close-up (owner, 4 Dec: cars must never look like toys next to the people). When big foreground characters stand on the
# crossing, the traffic is stopped off-screen; only the far-sidewalk walkers move. Same locked street picture.
def L_street_close(c, t):
    for k, (who, x0, d) in enumerate((('saver', 200, 1), ('analyst', 900, -1), ('reporter2', 1400, 1), ('banker', 1700, -1))):
        B.walker(c, who, x0, 905, .3, t, 55, d, phase=k)
def _draw(fn, clear=None):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(clear if clear is not None else skia.ColorBLACK); fn(c); return s.makeImageSnapshot()
def _load(p): return skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(str(p)))
def make(name, fresh=False):
    fn, fg, life, vig = SPECS[name]; key = name.replace('/', '_'); bp, fp_ = CACHE / f'{key}_base.png', CACHE / f'{key}_fg.png'
    if fresh or not bp.exists():
        bp.unlink(missing_ok=True); fp_.unlink(missing_ok=True)   # skia's save() won't overwrite an existing file
        _draw(fn).save(str(bp), skia.kPNG)
        if fg: _draw(lambda c: fg(R(c, 'vector')), skia.ColorTRANSPARENT).save(str(fp_), skia.kPNG)
    st = Set(name, _load(bp), _load(fp_) if fg else None, {}, 'day', vignette=vig); ES._MEM[name] = st
    ES.SETS.setdefault(name, dict(spots={}))
    if life: ambience.AMBIENCE[name] = [('flatlife', dict(fn=life))]
    return st
for _n in SPECS: make(_n)
def _quiet_road():
    """The locked street picture with its two painted-in cars taken out (road + crossing + lane dashes filled back in), for close shots
    where big characters stand on the crossing (owner, 4 Dec: cars must never look like toys next to the people)."""
    import numpy as np
    from PIL import Image
    out = CACHE / 'flat_jl_street_close_base.png'
    if not out.exists():
        a = np.asarray(Image.open(CACHE / 'flat_street_day_base.png').convert('RGB')).astype(float); o = a.copy()
        def fill(l, t, r, b, refl, refr):                                              # per-row blend between two clean columns
            for y in range(t, b):
                L, Rr = o[y, refl], o[y, refr]
                for x in range(l, r + 1): a[y, x] = L + (Rr - L) * (x - refl) / (refr - refl)
        fill(118, 932, 482, 1080, 116, 484)                                            # blue car + shadow
        a[1030:1040, 118:484] = a[1027, 118:484]                                      # (dash rows: plain asphalt, dashes come back below)
        fill(1318, 866, 1692, 913, 1316, 1694)                                         # taxi roof over the sidewalk
        fill(1318, 913, 1692, 1066, 640, 1694)                                         # taxi body + shadow: asphalt from left of the crossing
        for (x0, x1) in ((118, 150), (250, 370)):                                      # lane dashes hidden by the car
            for x in range(x0, x1): a[1030:1040, x] = o[1030:1040, 100] + (o[1030:1040, 480] - o[1030:1040, 100]) * (x - 100) / 380
        im = Image.fromarray(a.astype('uint8'))
        from PIL import ImageDraw
        d = ImageDraw.Draw(im)
        for i in range(9):                                                             # zebra crossing, redrawn as it was (fan of 9 stripes)
            d.polygon([(820 + 60 * i, 925), (860 + 60 * i, 925), (879 + 70 * i, 1080), (830 + 70 * i, 1080)], fill=(243, 238, 226))
        im.save(out)
    return _load(out)
ES._MEM['flat/jl_street_close'] = Set('flat/jl_street_close', _quiet_road(), None, {}, 'day', vignette=(.25, .5))   # same locked street, quiet road
ES.SETS.setdefault('flat/jl_street_close', dict(spots={})); ambience.AMBIENCE['flat/jl_street_close'] = [('flatlife', dict(fn=L_street_close))]

if __name__ == '__main__':   # owner preview: every set at t = 2 s with base + life + fg, two sheets of 9
    from PIL import Image
    for _n in SPECS: make(_n, fresh=True)
    names = list(SPECS); out = HERE / 'previews'; out.mkdir(exist_ok=True)
    for part in range(0, len(names), 9):
        grp = names[part:part + 9]; sheet = Image.new('RGB', (3 * 640, 3 * 360))
        for i, n in enumerate(grp):
            st = ES._MEM[n]; s = skia.Surface(W, H); c = s.getCanvas(); c.drawImage(st.base, 0, 0); ambience.draw(c, 2.0, n)
            if st.fg is not None: c.drawImage(st.fg, 0, 0)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(24, 24, 24 + BOLD(64).measureText(n) + 40, 110), 10, 10), P('#000000', a=150)); text(c, n, 44, 92, BOLD(64), '#FFFFFF')
            p = CACHE / '_tmp.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); sheet.paste(Image.open(p).convert('RGB').resize((640, 360)), ((i % 3) * 640, (i // 3) * 360))
        f = out / f'sets_{part // 9 + 1}.jpg'; sheet.save(str(f), quality=88); print(f)
