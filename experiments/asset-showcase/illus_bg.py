"""Calm text backgrounds drawn in code in the flat-vector + soft-shading illustration look (owner, 3 Dec 2026:
the recoloured photo backgrounds were too busy, text did not read). Rules: clean flat shapes, soft vertical gradients,
glowing light sources, no outlines, no photo texture; all detail stays at the edges, the centre (text area) stays calm.
draw(c, name) paints a full 1920x1080 background. NAMES lists them."""
import math, random, skia

W, H = 1920, 1080
def hx(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def P(col, a=255, blur=0, stroke=0):
    p = skia.Paint(AntiAlias=True, Color=hx(col, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def grad(y0, y1, cols, x0=0, x1=0):   # vertical (or any direction) linear gradient paint
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [hx(c) for c in cols]))
def sky(c, cols): c.drawRect(skia.Rect(0, 0, W, H), grad(0, H, cols))
def glow(c, x, y, r, col, a=120, sy=1.0): c.drawOval(skia.Rect(x - r, y - r * sy, x + r, y + r * sy), P(col, a, blur=r * .45))
def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def fill(c, path, col, col2=None, shadow=0):
    if shadow: c.save(); c.translate(0, shadow); c.drawPath(path, P('#05081A', 90, blur=shadow * 1.5)); c.restore()
    if col2: b = path.getBounds(); c.drawPath(path, grad(b.top(), b.bottom(), [col, col2]))
    else: c.drawPath(path, P(col))
def wave(y, amp, k, ph, bottom=H):   # a smooth hill / wave band from y down to the bottom
    p = skia.Path(); p.moveTo(0, bottom); p.lineTo(0, y + amp * math.sin(ph))
    for i in range(1, 41):
        x = W * i / 40; p.lineTo(x, y + amp * math.sin(ph + k * x / W * 2 * math.pi))
    p.lineTo(W, bottom); p.close(); return p
def vignette(c, a=150):
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H / 2), W * .62, [hx('#05081A', 0), hx('#05081A', 0), hx('#05081A', a)], [0, .62, 1])))
def stars(c, n=40, seed=2, ymax=500, avoid=True):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, ymax)
        if avoid and 420 < x < 1500 and 220 < y < 860: continue   # keep the text area clean
        r = rnd.choice((1.6, 2.2, 3)); c.drawCircle(x, y, r, P('#FFF3D6', rnd.randint(120, 230)))

# ------------------------------------------------------------------ backgrounds
def night_hills(c):        # moonlit rolling hills: calm sky, all detail at the bottom
    sky(c, ['#0B1230', '#26205A', '#3A2E6E']); stars(c, 60)
    glow(c, 1560, 210, 160, '#FFD58A', 70); c.drawCircle(1560, 210, 62, P('#FFE9B8'))
    for y, amp, k, ph, a, b in ((820, 40, 1.2, .3, '#2E3770', '#222A5C'), (880, 34, 1.7, 2.0, '#222A5C', '#171E46'), (950, 26, 2.3, 4.1, '#151B40', '#0E1330')):
        fill(c, wave(y, amp, k, ph), a, b)
    vignette(c, 110)

def dusk_city(c):          # flat skyline silhouette at dusk, lit windows, warm horizon
    sky(c, ['#141A44', '#3A2E6E', '#8A4A6E', '#E08A4A']); stars(c, 30, ymax=320)
    glow(c, 960, 900, 520, '#FFB060', 90, sy=.4)
    rnd = random.Random(5); x = -20
    while x < W:
        bw = rnd.randint(70, 150); bh = rnd.randint(140, 330) if not (560 < x < 1300) else rnd.randint(90, 170)
        top = H - bh; fill(c, skia.Path().addRect(skia.Rect(x, top, x + bw - 6, H)), '#2A2550', '#1A1838')
        for wy in range(int(top) + 22, H - 20, 30):
            for wx in range(int(x) + 14, int(x + bw) - 20, 24):
                if rnd.random() < .22: c.drawRect(skia.Rect(wx, wy, wx + 10, wy + 14), P('#FFD58A', 220))
        x += bw
    vignette(c, 110)

def gold_rays(c):          # soft sunburst: wide low-contrast rays + warm centre glow (headline / reveal)
    sky(c, ['#1A1F52', '#2E2A66', '#1A1F52'])
    for i in range(18):
        a0, a1 = i * math.pi / 9, i * math.pi / 9 + math.pi / 18
        c.drawPath(poly([(960, 540), (960 + 1600 * math.cos(a0), 540 + 1600 * math.sin(a0)), (960 + 1600 * math.cos(a1), 540 + 1600 * math.sin(a1))]), P('#3A3478', 120))
    glow(c, 960, 540, 420, '#FCA311', 70); glow(c, 960, 540, 200, '#FFD58A', 60)
    vignette(c, 170)

def paper_layers(c):       # papercut-style curved layers in the corners, empty centre
    sky(c, ['#1B2150', '#2B2964'])
    for (cx, cy, rs, cols) in ((0, 0, (520, 420, 320), ('#3A2E6E', '#4A3A82', '#5B4796')), (W, H, (560, 450, 340), ('#2E3770', '#3B4688', '#FCA311'))):
        for r, col in zip(rs, cols):
            fill(c, skia.Path().addCircle(cx, cy, r), col, shadow=10)
    vignette(c, 120)

def spotlight(c):          # dark stage, one soft spotlight cone from the top onto an empty floor
    sky(c, ['#0B1030', '#141A44']); fill(c, skia.Path().addRect(skia.Rect(0, 820, W, H)), '#1E2552', '#12173A')
    c.drawPath(poly([(880, -20), (1040, -20), (1380, 900), (540, 900)]), P('#FFE2A8', 40, blur=30))
    c.drawOval(skia.Rect(560, 840, 1360, 960), P('#FFD58A', 70, blur=30))
    fill(c, skia.Path().addRect(skia.Rect(900, -10, 1020, 40)), '#2E3770')
    vignette(c, 160)

def paper_strip(c):        # warm paper strip with torn edges across the middle - dark text sits on paper
    sky(c, ['#1A1F52', '#2E2A66'])
    rnd = random.Random(8); top, bot = [], []
    for i in range(49): x = W * i / 48; top.append((x, 330 + rnd.uniform(-14, 14))); bot.append((x, 750 + rnd.uniform(-14, 14)))
    fill(c, poly(top + bot[::-1]), '#F6EFE2', '#E8DCC4', shadow=14)
    glow(c, 200, 160, 140, '#FCA311', 60); glow(c, 1720, 940, 160, '#FCA311', 50)
    vignette(c, 120)

def money_soft(c):         # faint coin / dollar shapes floating at the edges (money stats)
    sky(c, ['#121A45', '#2A2F6A'])
    rnd = random.Random(4)
    for _ in range(26):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(30, 80)
        if 380 < x < 1540 and 200 < y < 880: continue
        c.drawCircle(x, y, r, P('#FCA311', 50)); c.drawCircle(x, y, r * .72, P('#FCA311', 40, stroke=r * .08))
    glow(c, 960, 540, 520, '#3A3478', 120)
    vignette(c, 140)

def diag_split(c):         # clean two-tone diagonal split with a gold band (versus / before-after)
    sky(c, ['#1A1F52', '#232860'])
    fill(c, poly([(1100, 0), (W, 0), (W, H), (760, H)]), '#2E2A66', '#3A2E6E')
    c.drawPath(poly([(1060, 0), (1100, 0), (760, H), (720, H)]), P('#FCA311', 230))
    vignette(c, 130)

def cloud_frame(c):        # soft sunset clouds round the edges, warm calm centre
    sky(c, ['#2A2560', '#7A4A7E', '#E0906A'])
    glow(c, 960, 620, 360, '#FFD58A', 80)
    for (x, y, s) in ((80, 980, 1.3), (420, 1040, 1.0), (1500, 1020, 1.2), (1860, 960, 1.4), (100, 80, .9), (1820, 60, 1.0)):
        for dx, dy, r in ((-90, 0, 90), (0, -40, 120), (110, -10, 95), (200, 20, 70)):
            fill(c, skia.Path().addCircle(x + dx * s, y + dy * s, r * s), '#F3D9C9', '#D9AFA6')
    vignette(c, 90)

def chart_grid(c, falling=False):         # faint grid + one glowing rising line along the bottom (growth / data)
    sky(c, ['#0E1438', '#1C2256'])
    for x in range(0, W, 96): c.drawLine(x, 0, x, H, P('#3A4688', 50, stroke=1.5))
    for y in range(0, H, 96): c.drawLine(0, y, W, y, P('#3A4688', 50, stroke=1.5))
    pts = [(0, 1010), (300, 990), (560, 1000), (820, 950), (1100, 960), (1380, 900), (1640, 860), (W, 780)]
    if falling: pts = [(x, 1790 - y) for x, y in pts]   # same line, going down (losses)
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    c.drawPath(p, P('#FCA311', 140, blur=10, stroke=14)); c.drawPath(p, P('#FFD58A', 255, stroke=5))
    vignette(c, 150)

NAMES = {'night_hills': night_hills, 'dusk_city': dusk_city, 'gold_rays': gold_rays, 'paper_layers': paper_layers, 'spotlight': spotlight,
         'paper_strip': paper_strip, 'money_soft': money_soft, 'diag_split': diag_split, 'cloud_frame': cloud_frame, 'chart_grid': chart_grid, 'chart_fall': lambda c: chart_grid(c, True)}
def draw(c, name): NAMES[name](c)
