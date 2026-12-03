"""LIGHT illustration backgrounds (owner, 3 Dec 2026: no dark blue - light colours with strong contrast).
Flat shapes + soft gradients on light grounds (cream, sky, peach, lavender), bold warm accents, dark navy text on top.
Detail stays at the edges; the centre stays clean for text. draw(c, name); NAMES lists them."""
import math, random, skia
from illus_bg import W, H, hx, P, grad, poly, fill, wave, glow

INK = '#1B2340'   # text colour on these backgrounds
def ground(c, cols): c.drawRect(skia.Rect(0, 0, W, H), grad(0, H, cols))
def soft_edge(c, col='#C9A27A', a=60):   # very light warm edge (no dark vignette)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H / 2), W * .62, [hx(col, 0), hx(col, 0), hx(col, a)], [0, .65, 1])))
def blob(c, cx, cy, r, col, seed=1, col2=None):   # organic flat blob
    rnd = random.Random(seed); p = skia.Path(); n = 10
    pts = [(cx + r * (1 + rnd.uniform(-.12, .12)) * math.cos(i * 2 * math.pi / n), cy + r * (1 + rnd.uniform(-.12, .12)) * math.sin(i * 2 * math.pi / n)) for i in range(n)]
    p.moveTo((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]; p.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    p.close(); fill(c, p, col, col2)

def sunny_hills(c):        # bright day: sky, sun, rolling hills at the bottom
    ground(c, ['#BFE3F7', '#E6F4FB'])
    glow(c, 1580, 220, 170, '#FFE08A', 120); c.drawCircle(1580, 220, 80, P('#FFC94D'))
    for y, amp, k, ph, a, b in ((830, 36, 1.2, .3, '#F7D8A8', '#F2C88C'), (890, 30, 1.7, 2.0, '#F2B880', '#EBA56A'), (960, 24, 2.3, 4.1, '#E8925A', '#DB7F48')):
        fill(c, wave(y, amp, k, ph), a, b)
    for x, y, s in ((260, 180, 1.0), (620, 120, .7)):
        for dx, dy, r in ((-60, 0, 50), (0, -24, 66), (70, -4, 52)): c.drawCircle(x + dx * s, y + dy * s, r * s, P('#FFFFFF', 235))

def peach_rays(c):         # warm sunburst: peach + cream rays, bold coral centre glow (headline / reveal)
    ground(c, ['#FFE8D2', '#FFD9B8'])
    for i in range(18):
        a0, a1 = i * math.pi / 9, i * math.pi / 9 + math.pi / 18
        c.drawPath(poly([(960, 540), (960 + 1600 * math.cos(a0), 540 + 1600 * math.sin(a0)), (960 + 1600 * math.cos(a1), 540 + 1600 * math.sin(a1))]), P('#FFF4E8', 255))
    glow(c, 960, 540, 380, '#FFFFFF', 160); soft_edge(c, '#F29A6A', 90)

def paper_cut(c):          # papercut layers in the corners (coral / gold / sky) on cream
    ground(c, ['#FBF4E6', '#F6EAD3'])
    for (cx, cy, rs, cols) in ((0, 0, (520, 420, 320), ('#BFE3F7', '#8CC8EE', '#4FA3DE')), (W, H, (560, 450, 340), ('#FFD08A', '#FFB45C', '#F2784B'))):
        for r, col in zip(rs, cols): fill(c, skia.Path().addCircle(cx, cy, r), col, shadow=10)

def torn_note(c):          # white torn paper strip across a sky-blue ground (quotes)
    ground(c, ['#9ED3F2', '#C6E6F8'])
    rnd = random.Random(8); top, bot = [], []
    for i in range(49): x = W * i / 48; top.append((x, 330 + rnd.uniform(-14, 14))); bot.append((x, 750 + rnd.uniform(-14, 14)))
    fill(c, poly(top + bot[::-1]), '#FFFFFF', '#F4EFE6', shadow=14)
    blob(c, 170, 150, 110, '#FFC94D', 3); blob(c, 1760, 960, 140, '#F2784B', 5)

def coins_cream(c):        # flat gold coins scattered at the edges of a cream ground (money stats)
    ground(c, ['#FFF8EC', '#FBEFD9']); rnd = random.Random(4)
    for _ in range(30):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(30, 70)
        if 360 < x < 1560 and 180 < y < 900: continue
        c.drawCircle(x, y + 6, r, P('#D68408')); c.drawCircle(x, y, r, P('#FFC94D')); c.drawCircle(x, y, r * .7, P('#E8A33D', stroke=r * .1))

def split_bright(c):       # bold two-colour diagonal split (before / after, versus)
    ground(c, ['#E6F4FB', '#CFE9F8'])
    fill(c, poly([(1100, 0), (W, 0), (W, H), (760, H)]), '#FFE2C4', '#FFD2A6')
    c.drawPath(poly([(1060, 0), (1110, 0), (770, H), (720, H)]), P('#F2784B'))

def lavender_clouds(c):    # light lavender sky with soft white clouds round the edges
    ground(c, ['#E4DDFB', '#F6E9F4'])
    for (x, y, s) in ((80, 980, 1.3), (420, 1040, 1.0), (1500, 1020, 1.2), (1860, 960, 1.4), (100, 80, .9), (1820, 60, 1.0)):
        for dx, dy, r in ((-90, 0, 90), (0, -40, 120), (110, -10, 95), (200, 20, 70)):
            c.drawCircle(x + dx * s, y + dy * s, r * s, P('#FFFFFF', 245))
    blob(c, 1650, 300, 60, '#FFC94D', 2)

def chart_paper(c, falling=False):   # graph paper + bold coloured line (data / growth or loss)
    ground(c, ['#FFFFFF', '#F4F7FB'])
    for x in range(0, W, 80): c.drawLine(x, 0, x, H, P('#BFD6EA', 255, stroke=1.5))
    for y in range(0, H, 80): c.drawLine(0, y, W, y, P('#BFD6EA', 255, stroke=1.5))
    pts = [(0, 1010), (300, 990), (560, 1000), (820, 950), (1100, 960), (1380, 900), (1640, 860), (W, 780)]
    if falling: pts = [(x, 1790 - y) for x, y in pts]
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    c.drawPath(p, P('#F2784B' if falling else '#2F80C8', 255, stroke=10))

def desk_top(c):           # light wooden desk from above, a notepad + pencil + coffee at the edges
    ground(c, ['#F1D3A8', '#E8C08C'])
    for y in range(0, H, 90): c.drawLine(0, y + 30, W, y + 10, P('#DDB07A', 160, stroke=3))
    fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(420, 170, 1500, 910), 18, 18)), '#FFFFFF', '#F7F3EA', shadow=16)
    for y in range(290, 880, 62): c.drawLine(480, y, 1440, y, P('#BFD6EA', 255, stroke=2))
    c.drawLine(560, 190, 560, 890, P('#F29A9A', 255, stroke=3))
    c.drawCircle(1700, 230, 95, P('#FFFFFF')); c.drawCircle(1700, 230, 72, P('#8A5A3A'))
    c.save(); c.translate(1660, 760); c.rotate(-30); fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(-14, -170, 14, 150), 6, 6)), '#FFC94D', shadow=6); c.restore()

def city_day(c):           # light daytime skyline, pastel buildings, bright sky
    ground(c, ['#A9D8F5', '#E4F3FC'])
    rnd = random.Random(5); x = -20; cols = ['#FFD9B8', '#FFE8A3', '#CFE0F5', '#F7C6B5', '#E4DDFB']
    while x < W:
        bw = rnd.randint(70, 150); bh = rnd.randint(140, 330) if not (560 < x < 1300) else rnd.randint(90, 170)
        top = H - bh; fill(c, skia.Path().addRect(skia.Rect(x, top, x + bw - 6, H)), rnd.choice(cols), shadow=4)
        for wy in range(int(top) + 22, H - 20, 30):
            for wx in range(int(x) + 14, int(x + bw) - 20, 24): c.drawRect(skia.Rect(wx, wy, wx + 10, wy + 14), P('#FFFFFF', 200))
        x += bw
    glow(c, 1600, 200, 140, '#FFE08A', 130); c.drawCircle(1600, 200, 66, P('#FFC94D'))

NAMES = {'sunny_hills': sunny_hills, 'peach_rays': peach_rays, 'paper_cut': paper_cut, 'torn_note': torn_note, 'coins_cream': coins_cream,
         'split_bright': split_bright, 'lavender_clouds': lavender_clouds, 'chart_up': chart_paper, 'chart_down': lambda c: chart_paper(c, True),
         'desk_top': desk_top, 'city_day': city_day}
def draw(c, name): NAMES[name](c)
