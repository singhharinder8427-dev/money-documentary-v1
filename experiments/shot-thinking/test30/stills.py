"""Still frames for experiments/shot-thinking/test30 ("Every Minute"). Experiment rules: locked cast (kit.draw_char),
natural colours per place, no asset library; teal is the only clue colour (the band on a bundle)."""
import sys, math, random, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / '.claude/skills/documentary-animator'))
import skia
from engine import kit, cast
from engine.core import F_LABEL, F_TITLE

OUT = sys.argv[1]   # output folder: python stills.py <folder>
W, H = 1920, 1080
TEAL = '#12B5A5'
def col(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def P(h, a=255, blur=0):
    p = skia.Paint(Color=col(h, a), AntiAlias=True)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def S(h, w, a=255): return skia.Paint(Color=col(h, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap)
def R(c, x0, y0, x1, y1, h, r=0, a=255, blur=0): c.drawRoundRect(skia.Rect(x0, y0, x1, y1), r, r, P(h, a, blur))
def G(c, x0, y0, x1, y1, top, bot, r=0):
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [col(top), col(bot)]))
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), r, r, p)
def poly(c, pts, h, a=255, blur=0):
    path = skia.Path(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    path.close(); c.drawPath(path, P(h, a, blur))
def glow(c, x, y, r, h, a):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [col(h, a), col(h, 0)])))
def shadow(c, x, y, w, a=110): c.drawOval(skia.Rect(x - w, y - w * .14, x + w, y + w * .14), P('#000000', a, 8))

def bundle(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for k in (2, 1, 0):
        R(c, -50, -24 + k * 6, 50, 24 + k * 6, '#8E9B7E' if k else '#C9D3B4', 4)
    R(c, -43, -17, 43, 17, '#B4C09E', 3); c.drawCircle(0, 0, 12, P('#8E9B7E'))
    R(c, -16, -25, 16, 25, TEAL, 2)
    c.restore()

def man(c, x, y, s, who, **kw): shadow(c, x, y + 8 * s, 110 * s); kit.draw_char(c, x, y, s, cast.CAST[who], **kw)

# ---------- places (all drawn new) ----------
def sky(c, y1=H): G(c, 0, 0, W, y1, '#1B2B40', '#56708A')
def city(c, base, seed=4, lit=(), scale=1.0):
    rnd = random.Random(seed); x = -30; spots = []
    while x < W:
        w = rnd.randint(130, 230) * scale; h = rnd.randint(220, 520) * scale
        G(c, x, base - h, x + w - 12, base, rnd.choice(['#3B414C', '#4A4440', '#3E4A4A']), '#262A31')
        R(c, x - 4, base - h - 12, x + w - 8, base - h, '#585E69')
        for iy in range(int(h // (62 * scale))):
            for ix in range(int((w - 30) // (48 * scale))):
                wx, wy = x + 20 * scale + ix * 48 * scale, base - h + 26 * scale + iy * 62 * scale
                on = rnd.random() < .12
                R(c, wx, wy, wx + 26 * scale, wy + 34 * scale, '#E9C98F' if on else '#1D222B', 2); spots.append((wx + 13 * scale, wy + 17 * scale))
        x += w
    return spots

def dock(c, floor=860):
    sky(c, 320)
    G(c, 0, 250, W, floor, '#8A5446', '#6E4038')                      # brick wall
    for iy, y in enumerate(range(262, floor, 34)):
        c.drawLine(0, y, W, y, S('#B98A78', 3, 120))
        for x in range((iy % 2) * 45, W, 90): c.drawLine(x, y, x, y + 34, S('#B98A78', 3, 110))
    R(c, 0, 232, W, 256, '#9A9388')
    G(c, 0, floor, W, H, '#77767A', '#4C4C52')                         # concrete
    for x in range(-100, W, 420): c.drawLine(x + 100, floor, x, H, S('#5E5E64', 4))
    R(c, 180, 420, 470, floor, '#4E565C', 6)                          # roller door
    for y in range(440, floor, 32): c.drawLine(186, y, 464, y, S('#3A4146', 5))
    glow(c, 325, 370, 260, '#FFE2B0', 90); R(c, 290, 356, 360, 384, '#2E3236', 8); c.drawCircle(325, 388, 14, P('#FFF0CC'))

def bin_(c, x0, x1, top, floor, fill, seed=2, count=None):
    """open steel bin; `fill` = height of the pile above the rim"""
    shadow(c, (x0 + x1) / 2, floor + 6, (x1 - x0) * .62, 140)
    R(c, x0 + 18, top - 26, x1 - 18, top + 30, '#2B3034')
    rnd = random.Random(seed); mid = (x0 + x1) / 2
    if count:
        cols = 6
        for i in range(count):
            row, k = divmod(i, cols)
            bundle(c, x0 + 80 + k * (x1 - x0 - 160) / (cols - 1) + rnd.uniform(-8, 8), top - 8 - row * 30, .95, rnd.uniform(-8, 8))
    else:
        row = 0
        while row * 30 <= fill:
            half = (x1 - x0) / 2 - 70 - row * 30 * .9
            if half < 20: break
            x = mid - half
            while x <= mid + half:
                bundle(c, x + rnd.uniform(-14, 14), top - 4 - row * 30, .9, rnd.uniform(-22, 22)); x += 78
            row += 1
    poly(c, [(x0, top), (x1, top), (x1 - 40, floor), (x0 + 40, floor)], '#8D979E')
    poly(c, [(x0, top), (x0 + 90, top), (x0 + 118, floor), (x0 + 40, floor)], '#A9B2B8')
    R(c, x0 - 14, top - 8, x1 + 14, top + 22, '#B9C1C6', 8)
    for x in (x0 + 90, x1 - 120): R(c, x, top + 60, x + 30, floor - 30, '#6F7980', 6)

def chalk(c, x0, x1, y, text, dashed=False):
    p = S('#F2EEE4', 8, 235)
    if dashed: p.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
    c.drawLine(x0, y, x1, y, p)
    c.drawString(text, x1 + 18, y + 16, skia.Font(F_LABEL, 52), P('#F2EEE4'))

def street(c, floor=900):
    G(c, 0, 0, W, floor, '#22303F', '#4A5A66')
    for x, w, h, cl in ((-40, 420, 620, '#6B5348'), (1500, 460, 700, '#55606A')):
        R(c, x, floor - h, x + w, floor, cl)
        for ix in range(3):
            for iy in range(3): R(c, x + 50 + ix * 125, floor - h + 60 + iy * 150, x + 120 + ix * 125, floor - h + 150 + iy * 150, '#26303A' if (ix + iy) % 3 else '#D9BD86', 4)
    G(c, 0, floor, W, H, '#8B8780', '#605D59')
    R(c, 0, floor, W, floor + 12, '#A5A199')

def arrows_line(c, a, b, lift=160, h='#E8E2D4'):
    path = skia.Path(); path.moveTo(*a); path.quadTo((a[0] + b[0]) / 2, min(a[1], b[1]) - lift, *b)
    c.drawPath(path, S(h, 4, 170)); return path

# ---------- shots ----------
def s1(c):
    sky(c); spots = city(c, 1010, 7)
    R(c, 0, 1010, W, H, '#2A2D33')
    picks = [(430, 700), (980, 610), (1440, 760)]
    for i, (tx, ty) in enumerate(picks):
        x, y = min(spots, key=lambda q: (q[0] - tx) ** 2 + (q[1] - ty) ** 2)
        R(c, x - 14, y - 18, x + 14, y + 18, '#FFE9B8', 2); glow(c, x, y, 90, '#FFE9B8', 130)
        bx, by = x + 190 + i * 40, y - 280 + i * 70
        arrows_line(c, (x, y), (bx, by), 70); bundle(c, bx, by, 1.15 - i * .12, -14 + i * 9)
    glow(c, 1760, 150, 120, '#E8EEF5', 60); c.drawCircle(1760, 150, 46, P('#E8EEF5'))

def s2(c):
    dock(c)
    for i, (sx, sy) in enumerate(((180, 40), (900, -20), (1750, 60))):
        arrows_line(c, (sx, sy), (1060 + i * 90, 560), 0)
    bin_(c, 700, 1540, 660, 940, 130)
    for x, y, r in ((960, 300, 25), (1120, 430, -18), (1260, 210, 40)): bundle(c, x, y, 1.0, r)

def s3(c):
    dock(c, 900)
    bin_(c, 620, 1500, 800, 990, 340, 5)
    chalk(c, 520, 1560, 590, '2024'); chalk(c, 620, 1460, 420, '2025', True)

def stand(c, x, floor, open_=True, spring=True):
    shadow(c, x, floor + 6, 330)
    for px in (x - 300, x + 282): R(c, px, floor - 640, px + 18, floor, '#6B4B32')
    for i in range(8):                                                  # striped awning
        cl = '#7A2E3A' if i % 2 == 0 else '#EADFC6'
        poly(c, [(x - 320 + i * 80, floor - 680), (x - 240 + i * 80, floor - 680), (x - 240 + i * 84 - 12, floor - 590), (x - 324 + i * 84 - 12, floor - 590)], cl)
    R(c, x - 300, floor - 250, x + 300, floor, '#8A6244', 8)
    for k in range(1, 6): c.drawLine(x - 300 + k * 100, floor - 250, x - 300 + k * 100, floor, S('#6B4B32', 4))
    R(c, x - 320, floor - 274, x + 320, floor - 246, '#B58A62', 6)
    bx, by = x - 20, floor - 274                                        # the box on the counter
    R(c, bx - 110, by - 110, bx + 110, by, '#3F5C6E', 8); R(c, bx - 80, by - 112, bx + 80, by - 92, '#1B2830', 4)
    if open_:
        poly(c, [(bx - 116, by - 110), (bx - 190, by - 200), (bx - 160, by - 214), (bx - 90, by - 118)], '#54788C')
    c.drawCircle(bx - 104, by - 112, 13, P('#C39B4A')); c.drawLine(bx - 104, by - 112, bx - 118, by - 92, S('#C39B4A', 7))   # bent brass hinge
    if spring:
        path = skia.Path(); path.moveTo(bx, by - 100)
        for k in range(9): path.lineTo(bx + (20 if k % 2 else -20), by - 118 - k * 16)
        path.lineTo(bx, by - 270); c.drawPath(path, S('#C9CDD0', 8)); bundle(c, bx, by - 325, 1.8, -5)

def rail(c, floor):
    for dy in (0, 26): c.drawLine(80, floor - 40 + dy, 720, floor - 175 + dy, S('#9AA2A8', 9))
    for k in range(9):
        x = 80 + k * 80; y = floor - 40 - k * 16.9; R(c, x - 6, y + 8, x + 6, floor + 6, '#6B7278')

def s4(c):
    street(c); floor = 900
    rail(c, floor); bundle(c, 390, floor - 128, 1.0, -12)
    man(c, 1475, 905, .92, 'scammer', face=-.6, mouth='smile', arms=('down', 'present'), light=-1)
    stand(c, 1040, floor)
    man(c, 1790, 990, 1.0, 'saver', face=-.7, mouth='o', eyes='wide', brow=4)
    R(c, 20, floor - 70, 180, floor + 20, '#8D979E', 6); bundle(c, 70, floor - 80, .8, 12); bundle(c, 130, floor - 78, .8, -9)

def s5(c):
    street(c, 1000)
    glow(c, 960, 300, 700, '#FFE2B0', 50)
    stand(c, 900, 1090)
    man(c, 1550, 1060, 1.45, 'saver', face=-.75, eyes='wide', mouth='mid', brow=7, arms=('push', 'down'))
    hx, hy = kit.hand_pos(1550, 1060, 1.45, ('push', 'down'), -1)
    bundle(c, hx - 55, hy, 1.35, -8)
    for k in range(3): c.drawLine(hx + 30 + k * 8, hy - 70 + k * 20, hx + 100 + k * 12, hy - 72 + k * 22, S('#FFFFFF', 6, 120))
    man(c, 330, 1070, 1.35, 'scammer', face=.6, mouth='smirk', eyes='half', arms=('down', 'hold'))

def booth(c, x, floor, door=True):
    shadow(c, x, floor + 6, 290)
    R(c, x - 250, floor - 820, x + 250, floor, '#B98F62', 14)
    R(c, x - 270, floor - 860, x + 270, floor - 800, '#8A6842', 16)
    R(c, x - 210, floor - 770, x + 210, floor - 30, '#D8BD94', 8)
    glow(c, x, floor - 700, 320, '#FFE9B8', 170); c.drawCircle(x, floor - 745, 18, P('#FFF3CE'))
    R(c, x + 120, floor - 470, x + 195, floor - 330, '#2F3438', 10); c.drawCircle(x + 157, floor - 420, 22, S('#8D979E', 6))

def cord(c, a, b, sag=120, splice=.5):
    path = skia.Path(); path.moveTo(*a); path.cubicTo(a[0], a[1] + sag, b[0], b[1] + sag, *b)
    c.drawPath(path, S('#15171A', 9))
    meas = skia.PathMeasure(path, False); pos, tan = meas.getPosTan(meas.getLength() * splice)
    c.save(); c.translate(pos.x(), pos.y()); c.rotate(math.degrees(math.atan2(tan.y(), tan.x()))); R(c, -20, -10, 20, 10, '#F5F3EC', 3); c.restore()

def hat(c, x, y, s, kind, rot=0):
    """drawn new; (x, y) = feet of the wearer -> the hat sits on the head"""
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, kit.HEAD_CY - 94); c.rotate(rot)
    ln = S('#16151B', 7)
    def shp(path, h): c.drawPath(path, P(h)); c.drawPath(path, ln)
    p = skia.Path()
    if kind == 'clerk':                       # green-free eyeshade + band
        p.moveTo(-108, 8); p.quadTo(0, 62, 108, 8); p.quadTo(0, -6, -108, 8); shp(p, '#5B7E9E')
        q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-100, -20, 100, 8), 12, 12)); shp(q, '#2F3438')
    elif kind == 'officer':                   # plain peaked cap, no insignia
        p.moveTo(-112, -10); p.quadTo(-128, -84, 0, -92); p.quadTo(128, -84, 112, -10); p.close(); shp(p, '#3B4352')
        q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-108, -16, 108, 14), 8, 8)); shp(q, '#20252E')
        v = skia.Path(); v.moveTo(-96, 14); v.quadTo(0, 58, 96, 14); v.close(); shp(v, '#111319')
    else:                                     # tax official: brown felt hat
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect(-78, -96, 78, 0), 30, 30)); shp(p, '#7A5A40')
        q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-142, -12, 142, 14), 13, 13)); shp(q, '#6B4B34')
        R(c, -78, -34, 78, -12, '#2E241C')
    c.restore()

def s6(c):
    street(c, 940); booth(c, 960, 950)
    man(c, 940, 930, 1.12, 'scammer', face=.25, mouth='smirk', eyes='half', arms=('phone', 'present'))
    hx, hy = kit.hand_pos(940, 930, 1.12, ('phone', 'present'), 1)
    hat(c, hx + 45, hy - 1.12 * (kit.HEAD_CY - 94) - 14, 1.12, 'clerk', 10)
    cord(c, (855, 440), (1080, 560), 220, .55)
    poly(c, [(700, 180), (610, 150), (610, 960), (700, 940)], '#9C774F'); R(c, 628, 240, 684, 560, '#D8BD94', 6, 150)

def s7(c):
    for i, (kind, label) in enumerate((('clerk', '"YOUR BANK"'), ('officer', '"THE POLICE"'), ('tax', '"THE TAX OFFICE"'))):
        x0 = i * 640; cx = x0 + 320
        c.save(); c.clipRect(skia.Rect(x0, 0, x0 + 640, H))
        G(c, x0, 0, x0 + 640, H, '#8C7356', '#5F4C38'); booth(c, cx, 1030)
        man(c, cx - 20, 1000, 1.25, 'scammer', face=0, mouth=['smile', 'flat', 'smirk'][i], brow=[2, -5, 0][i], arms=('phone', 'down'))
        hat(c, cx - 20, 1000, 1.25, kind)
        cord(c, (cx - 140, 440), (cx + 130, 620), 280, .55)
        f = skia.Font(F_LABEL, 62); R(c, cx - f.measureText(label) / 2 - 24, 60, cx + f.measureText(label) / 2 + 24, 146, '#F2EEE4', 8)
        c.drawString(label, cx - f.measureText(label) / 2, 126, f, P('#23201E'))
        c.restore()
    for x in (640, 1280): R(c, x - 6, 0, x + 6, H, '#15171A')

def s8(c):
    sky(c); city(c, 1180, 21, scale=1.35)
    for x, y in ((0, 760), (640, 830), (1300, 720)):
        R(c, x, y, x + 600, H, '#6E4038' if x else '#55463F'); R(c, x - 10, y - 20, x + 610, y, '#9A9388')
    pts = [(-20, 560), (330, 735), (960, 810), (1500, 695), (1760, 900)]
    for a, b in zip(pts, pts[1:]): cord(c, a, b, 60, .5) if a[0] == 330 else c.drawPath(skia.Path().moveTo(*a).quadTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 70, *b), S('#101215', 9))
    glow(c, 1780, 930, 260, '#FFE2B0', 120)
    bin_(c, 1640, 1900, 915, 1040, 40, 8)

def s9(c):
    sky(c, 520); spots = city(c, 540, 7, scale=.7)
    G(c, 0, 520, W, 900, '#8A5446', '#6E4038'); R(c, 0, 505, W, 528, '#9A9388')
    for y in range(550, 900, 34): c.drawLine(0, y, W, y, S('#B98A78', 3, 100))
    G(c, 0, 900, W, H, '#77767A', '#4C4C52')
    for tx, ty in ((300, 340), (1000, 300), (1650, 360)):
        x, y = min(spots, key=lambda q: (q[0] - tx) ** 2 + (q[1] - ty) ** 2)
        R(c, x - 10, y - 13, x + 10, y + 13, '#FFE9B8'); glow(c, x, y, 70, '#FFE9B8', 150)
        arrows_line(c, (x, y), (960, 600), 110)
    bin_(c, 520, 1400, 820, 1000, 0, 3, count=30)

SHOTS = [(s1, 'S1  0.0-3.0s', 'Every minute of 2025...'), (s2, 'S2  3.0-6.2s', '...about $30,000 lost to scams.'),
         (s3, 'S3  6.2-10.8s', '$15.9 billion in a year. A record.'), (s4, 'S4  10.8-15.4s', 'Nearly half went to investment scams.'),
         (s5, 'S5  15.4-17.8s', 'The pitch sounds like easy money.'), (s6, 'S6  17.8-20.8s', '$3.5 billion more went to imposters...'),
         (s7, 'S7  20.8-23.6s', '...people pretending to be someone you trust.'), (s8, 'S8  23.6-26.0s', 'On average...'),
         (s9, 'S9  26.0-29.5s', '...$15,000 gone since this video started.')]
sheet = skia.Surface(1920, 3 * 440 + 20); sc = sheet.getCanvas(); sc.clear(col('#F4F2ED'))
for i, (fn, tag, text) in enumerate(SHOTS):
    s = skia.Surface(W, H); c = s.getCanvas(); fn(c); img = s.makeImageSnapshot()
    img.save(f'{OUT}/S{i + 1}.png', skia.kPNG)
    x, y = 10 + (i % 3) * 637, 10 + (i // 3) * 440
    sc.drawImageRect(img, skia.Rect(x, y, x + 627, y + 353), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    sc.drawString(tag, x + 4, y + 388, skia.Font(F_LABEL, 32), P('#12847A'))
    sc.drawString(text, x + 4, y + 422, skia.Font(F_LABEL, 34), P('#1C1B22'))
sheet.makeImageSnapshot().save(f'{OUT}/every_minute_sheet.png', skia.kPNG)
print('ok')
