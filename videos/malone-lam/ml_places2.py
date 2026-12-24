"""Places batch 2 for Malone Lam (case 003): CLUB, SHOWROOM, WAREHOUSE (flat-vector 2.5D). Teal = the bears only.

CLUB - Los Angeles nightclub (n004, n063-n068). Checklist: LED wall, DJ booth on a riser, moving light beams, mirror ball, VIP booth with a tufted velvet
  sofa on a platform, low table with ice buckets + bottles + sparklers, velvet rope, balcony with rail (two partners look down), crowd with hands and phones up.
  live: beams(), sparkler(), crowd() (front), phone_flash(). Prop: handbag() (generic, no brand).
SHOWROOM - the car lineup (n056-n058, n084, n097-n098). Checklist: dark polished floor with reflections, a ceiling light over every car, bay numbers, glass wall + city.
  live: lineup(c, t, n) = the first n of 12 cars, each under its own light; n=0 -> EMPTY garage with oil stains + tire marks. Prop: car(kind) super / suv / sedan / boxy / hyper.
WAREHOUSE - 9,800 bears (n042, n102-n103). Checklist: steel racks both sides in one-point perspective, beams + uprights, pallets, hanging lamps, concrete floor
  with lane lines, forklift. WAREHOUSE (full) and WAREHOUSE_EMPTY (most shelves bare, one lamp on).
MEASUREMENTS: CLUB person s=.62 on the platform; SHOWROOM front rank 2 px/cm (person s=.62, car 4.6 m = 920 px); WAREHOUSE true perspective in cm (f=1000, eye 170 cm):
  a person 377 cm away = s .8; a bear is 30 cm."""
from ml_places import *                                          # noqa: F401,F403
MAG, VIO = '#B0307A', '#5A35A8'

# ================================================================== CLUB
def _c_back(c):
    g(c, X0, Y0, X1, 720, '#1A1440', '#2E1C56'); g(c, X0, 720, X1, Y1, '#1E1740', '#0B0A22')
    g(c, 1000, 150, 1860, 560, '#0E0C2A', '#0E0C2A', r=8); r = random.Random(9)                                                      # LED wall, equalizer picture
    for i in range(34):
        h = 60 + 260 * abs(math.sin(i * .55) * math.cos(i * .21 + .6)); x = 1018 + i * 24.6
        for j in range(int(h // 15)): c.drawRoundRect(skia.Rect(x, 540 - j * 15, x + 17, 551 - j * 15), 3, 3, fp(('#5C7FF0', '#8A5CF0', '#D04AA8', '#FF7AB8')[min(3, j // 6)], 215))
    lit(c, 1430, 380, 620, 90, '#A04AD8')
    for x in (930, 1880): [(g(c, x, 330 + k * 112, x + 74, 436 + k * 112, '#2A2648', '#14122C', r=5), c.drawCircle(x + 37, 386 + k * 112, 29, fp('#0B0A1E')), c.drawCircle(x + 37, 386 + k * 112, 15, fp('#3E3866'))) for k in range(3)]
    # DJ riser
    sil(c, 1430, 690, 290, 3, 255, '#0B0A1E', 1)                                                                                    # DJ stands BEHIND the booth
    g(c, 1210, 560, 1650, 700, '#3A2A6E', '#1E1640', r=6); [c.drawLine(1236 + k * 48, 572, 1236 + k * 48, 690, st(5, '#D04AA8', 150)) for k in range(9)]
    g(c, 1300, 520, 1560, 566, '#23203E', '#12102A', r=5); [c.drawCircle(x, 520, 26, fp('#4A4478')) for x in (1350, 1510)]
    # balcony, upper left
    g(c, X0, 120, 640, 300, '#241A4E', '#1A1440'); sil(c, 330, 304, 200, 5, 255, '#0B0A1E'); sil(c, 446, 304, 190, 8, 255, '#0B0A1E')          # the two partners, behind the rail
    g(c, X0, 296, 640, 330, '#4A3A86', '#241A4E'); g(c, X0, 330, 640, 344, '#C9A040', '#8E6A24'); g(c, X0, 196, 640, 206, '#C9A040', '#8E6A24', r=4); [c.drawLine(x, 204, x, 296, st(4, '#8E6A24')) for x in range(X0, 640, 36)]
    for x in range(X0, 640, 120): lit(c, x, 350, 70, 90, '#FF7AB8')
    c.drawLine(800, Y0, 800, 120, st(3, '#8A84B8')); c.drawCircle(800, 170, 52, sp(radial(784, 152, 74, [col('#F2F0FF'), col('#6E68A8')])))                    # mirror ball
    for a in range(-3, 4): c.drawOval(skia.Rect(800 - abs(math.cos(a * .42)) * 52, 170 + a * 14 - 2, 800 + abs(math.cos(a * .42)) * 52, 170 + a * 14 + 2), st(1.6, '#4A4478', 180)); c.drawLine(800 + a * 15, 124 + abs(a) * 5, 800 + a * 15, 216 - abs(a) * 5, st(1.6, '#4A4478', 180))
PLAT = 842
def _c_vip(c):
    g(c, X0, PLAT, 1010, PLAT + 42, '#4A2A78', '#2A1850'); g(c, X0, PLAT + 40, 1010, PLAT + 48, '#FF7AB8', '#B0307A'); g(c, X0, PLAT + 48, 1010, Y1, '#1E1440', '#100A26'); lit(c, 400, PLAT + 50, 700, 60, '#D04AA8')
    g(c, 30, 540, 850, 800, '#8E2A5E', '#4A1238', r=46)                                                                              # tufted velvet sofa
    for i in range(12):
        for j in range(3): x, y = 72 + i * 64 + (j % 2) * 32, 580 + j * 56; c.drawCircle(x, y, 5, fp('#3A0E2C')); c.drawLine(x, y, x + 32, y + 56, st(2, '#5E1A42', 150)) if j < 2 else None
    g(c, 10, 716, 870, 800, '#B0387A', '#6A1E50', r=26); [c.drawLine(x, 724, x, 796, st(3, '#6A1E50')) for x in (296, 584)]
    for x in (0, 818): g(c, x, 640, x + 62, 830, '#A0326E', '#4A1238', r=22)
    [g(c, x, 798, x + 20, PLAT, '#C9A040', '#7E5E24') for x in (60, 430, 800)]
def _c_table(c):
    contact(c, 430, PLAT + 14, 250, 120); g(c, 210, 752, 650, 770, '#F2EFFF', '#A9A4C8', r=5); g(c, 210, 770, 650, 778, '#6E68A0', '#4A4478'); [g(c, x, 778, x + 12, PLAT + 12, '#C9A040', '#7E5E24') for x in (240, 608)]
    for x, n in ((300, 3), (540, 3)):                                                                                                # ice buckets + bottles
        for k in range(n): bx = x - 34 + k * 26; g(c, bx, 640 - (k % 2) * 10, bx + 22, 730, '#F4C430' if k == 1 else '#23406C', '#8A6A1A' if k == 1 else '#101E3E', r=6); g(c, bx + 7, 606 - (k % 2) * 10, bx + 15, 646, '#F4C430' if k == 1 else '#23406C', '#8A6A1A' if k == 1 else '#101E3E'); g(c, bx + 2, 674, bx + 20, 700, '#F6F1E2', '#CFC6B0')
        c.drawPath(P((x - 52, 694), (x + 60, 694), (x + 46, 752), (x - 38, 752)), sp(linear(0, 694, 0, 752, [col('#F0F2FA'), col('#7E86A8')]))); c.drawOval(skia.Rect(x - 54, 686, x + 62, 702), fp('#D9DEEE'))
    [(c.drawPath(P((x - 11, 712), (x + 11, 712), (x + 3, 734), (x - 3, 734)), fp('#E9ECFA', 190)), c.drawLine(x, 734, x, 750, st(3, '#E9ECFA'))) for x in (400, 432, 462)]
    for x in (900, 1120):                                                                                                            # velvet rope
        contact(c, x, 1004, 30, 120); g(c, x - 6, 850, x + 6, 1000, '#F2D27A', '#8E6A24'); c.drawCircle(x, 844, 13, fp('#F2D27A')); g(c, x - 28, 994, x + 28, 1006, '#C9A040', '#7E5E24', r=5)
    c.drawPath(curve((906, 862), ((950, 950), (1070, 950), (1114, 862))), st(15, '#A01E3E')); c.drawPath(curve((906, 858), ((950, 944), (1070, 944), (1114, 858))), st(4, '#E0607E', 150))
def crowd(c, t):
    """front layer: dark crowd along the bottom, hands and phones bobbing"""
    r = random.Random(12)
    for k in range(17):
        x = -190 + k * 142 + r.uniform(-24, 24); b = 12 * math.sin(t * 7 + k * 1.3); y = 1010 + r.uniform(-24, 30) - b; v = '#0A0820' if k % 2 else '#120E30'
        c.drawCircle(x, y, 46, fp(v)); c.drawRoundRect(skia.Rect(x - 82, y + 40, x + 82, y + 260), 50, 50, fp(v))
        if k % 3 != 1:
            for sx in ((-1, 1) if k % 2 else (1,)):
                hx, hy = x + sx * 88, y - 118 - r.uniform(0, 40) - b; c.drawPath(curve((x + sx * 62, y + 84), ((x + sx * 98, y + 30), (hx, hy + 70), (hx, hy))), st(26, v)); c.drawCircle(hx, hy, 17, fp(v))
                if k % 5 == 0: g(c, hx - 15, hy - 54, hx + 15, hy + 4, '#23273A', '#0E1020', r=5); g(c, hx - 11, hy - 49, hx + 11, hy - 3, '#EAF2FF', '#9FB8F0', r=2); lit(c, hx, hy - 26, 80, 120, '#BFD9FF')
def beams(c, t):
    for k, (x, v) in enumerate(((300, '#FF7AB8'), (760, '#8A7CFF'), (1220, '#5C9FFF'), (1640, '#FF7AB8'), (1900, '#8A7CFF'))):
        a = .42 * math.sin(t * .9 + k * 1.7); ex = x + math.sin(a) * 1300; p = P((x - 7, Y0), (x + 7, Y0), (ex + 135, 1040), (ex - 135, 1040))
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=linear(0, Y0, 0, 1000, [col(v, 120), col(v, 0)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
def sparkler(c, t, x, y, s=1.0):
    r = random.Random(int(t * 18) + int(x)); lit(c, x, y, 130 * s, 170, '#FFE9B8')
    for k in range(34): a = r.uniform(-math.pi, 0) if k % 3 else r.uniform(0, 6.28); d = r.uniform(14, 78) * s; c.drawLine(x + math.cos(a) * d * .4, y + math.sin(a) * d * .4, x + math.cos(a) * d, y + math.sin(a) * d, st(2.6, '#FFF3CE', 230))
    c.drawCircle(x, y, 8 * s, fp('#FFFFFF'))
def handbag(c, x, y, w=110, rot=0, v=('#F2A0B8', '#B85A7E')):
    """generic designer handbag (no brand): structured body, flap, buckle, two handles; w = width (30 cm)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(w / 110, w / 110)
    for dx in (-3, 5): c.drawPath(curve((-26 + dx, -34), ((-26 + dx, -84), (24 + dx, -84), (24 + dx, -34))), st(6, v[1]))
    grad(c, P((-44, -36), (44, -36), (55, 40), (-55, 40)), -36, 40, *v); grad(c, P((-45, -38), (45, -38), (49, -4), (0, 6), (-49, -4)), -38, 6, v[0], v[0]); c.drawPath(P((-49, -4), (0, 6), (49, -4), (0, 1)), fp('#000000', 50))
    g(c, -11, -8, 11, 14, '#F2D27A', '#A67F40', r=3); c.drawRect(skia.Rect(-4, -2, 4, 8), fp(v[1])); g(c, -55, 34, 55, 41, v[1], v[1], r=3); c.restore()
CLUB = Set25('ml_club', [('back', .5, _c_back), ('vip', .85, _c_vip), ('table', .95, _c_table), ('front', 1.2, lambda c: None)], actors_after='vip', subject=(560, 520))

# ================================================================== CARS
def car(c, x, y, s=1.0, kind='super', a='#C8102E', b='#6A0A1C', refl=True, lights=True, riders=()):
    """side view facing right, (x, y) = floor under the middle; s=1 -> 920 px long (4.6 m at 2 px/cm). kinds: super hyper sedan suv boxy"""
    K = dict(super=(-460, 460, 232), hyper=(-470, 470, 218), sedan=(-540, 540, 312), suv=(-500, 500, 326), boxy=(-450, 450, 380))[kind]; h = K[2]
    def body(c):
        if kind in ('super', 'hyper'):
            t_ = h; p = curve((-452, -70), ((-462, -128), (-430, -158), (-330, -166)), ((-230, -t_ + 4), (-60, -t_ - 6), (40, -t_ + 24)), ((130, -168), (240, -146), (340, -126)), ((420, -110), (456, -92), (456, -58))); p.lineTo(440, -36); p.lineTo(-436, -36); p.close(); win = curve((-226, -166), ((-150, -t_ + 20), (-30, -t_ + 12), (30, -t_ + 40)), ((90, -t_ + 62), (130, -160), (150, -152))); win.close(); wx, wr = (-296, 298), 70
        elif kind == 'sedan':
            p = curve((-530, -92), ((-534, -170), (-500, -190), (-380, -196)), ((-300, -290), (-240, -h), (-120, -h)), ((40, -h), (110, -290), (170, -210)), ((330, -206), (500, -196), (530, -178))); p.lineTo(536, -60); p.lineTo(-522, -60); p.close(); win = curve((-338, -200), ((-270, -276), (-230, -h + 20), (-120, -h + 20)), ((20, -h + 20), (80, -276), (130, -206))); win.close(); wx, wr = (-340, 342), 78
        elif kind == 'suv':
            p = curve((-490, -92), ((-498, -190), (-480, -220), (-450, -226)), ((-400, -310), (-360, -h), (-240, -h)), ((-40, -h - 4), (60, -310), (160, -222)), ((320, -210), (470, -190), (492, -140))); p.lineTo(488, -64); p.lineTo(-482, -64); p.close(); win = curve((-420, -224), ((-380, -296), (-340, -h + 22), (-240, -h + 22)), ((-50, -h + 18), (40, -296), (110, -222))); win.close(); wx, wr = (-306, 312), 84
        else:
            p = P((-440, -70), (-440, -h + 8), (-424, -h), (110, -h), (150, -238), (430, -228), (446, -210), (446, -70)); win = P((-410, -h + 26), (92, -h + 26), (126, -238), (-410, -238)); wx, wr = (-290, 296), 84
        contact(c, 0, 0, (K[1] - K[0]) * .5, 170); grad(c, p, -h, -40, a, b); c.save(); c.clipPath(p, doAntiAlias=True)
        c.drawPath(curve((-470, -h * .55), ((-200, -h * .66), (200, -h * .5), (480, -h * .46))), st(10, '#FFFFFF', 74)); c.drawRect(skia.Rect(-600, -72, 600, 0), fp('#000000', 70)); c.restore()
        grad(c, win, -h, -h * .62, '#4A5A92', '#12162E'); c.save(); c.clipPath(win, doAntiAlias=True)
        for q in riders: c.drawCircle(q, -h + 78, 33, fp('#070916')); c.drawRoundRect(skia.Rect(q - 50, -h + 108, q + 50, 0), 26, 26, fp('#070916'))   # silhouettes inside
        c.drawPath(P((-170, -h), (-110, -h), (-190, -120), (-250, -120)), fp('#FFFFFF', 46)); c.restore()
        px = dict(super=-70, hyper=-60, sedan=-110, suv=-150, boxy=-150)[kind]; c.drawLine(px, -h + 18, px - 4, -h * .62, st(9, b)); c.drawPath(curve((px - 6, -h * .6), ((px - 14, -120), (px - 10, -90), (px + 8, -76))), st(3, '#000000', 90)); c.drawLine(px + 26, -h * .53, px + 62, -h * .53, st(6, '#E9ECF4', 200))
        if kind in ('super', 'hyper'): c.drawPath(P((-250, -134), (-150, -122), (-166, -84), (-236, -84)), fp('#0B0D1C')); 
        if kind == 'hyper': g(c, -470, -206, -392, -194, b, b, r=3); c.drawLine(-420, -196, -408, -160, st(8, b))
        if kind == 'boxy': c.drawCircle(-452, -210, 46, fp('#15182A')); g(c, -120, -h - 12, 60, -h, '#23273A', '#15182A', r=3)
        if kind == 'sedan': c.drawRect(skia.Rect(500, -186, 534, -84), fp('#D9DEEE')); [c.drawLine(506 + k * 7, -184, 506 + k * 7, -86, st(2, '#6E7690')) for k in range(4)]
        for q in wx:
            c.drawCircle(q, -wr + 2, wr + 9, fp('#0B0D1C')); c.drawCircle(q, -wr + 2, wr, fp('#1B1D28')); c.drawCircle(q, -wr + 2, wr * .7, fp('#C9CEDC')); c.drawCircle(q, -wr + 2, wr * .6, fp('#4A5068'))
            for j in range(10): an = j * .628; c.drawLine(q, -wr + 2, q + math.cos(an) * wr * .64, -wr + 2 + math.sin(an) * wr * .64, st(7, '#D9DEEE'))
            c.drawCircle(q, -wr + 2, 11, fp('#8A92AC'))
        ex = K[1]; ly = dict(super=-104, hyper=-100, sedan=-150, suv=-150, boxy=-176)[kind]; g(c, ex - 66, ly, ex - 14, ly + 16, '#FFFFFF', '#FFF3CE', r=7); g(c, K[0] + 14, ly - 20, K[0] + 38, ly + 6, '#C81E2E', '#7A0A1C', r=4)
        if lights: lit(c, ex - 30, ly + 8, 120, 130, '#FFF3CE')
    c.save(); c.translate(x, y); c.scale(s, s)
    if refl: c.save(); c.scale(1, -.42); c.saveLayerAlpha(skia.Rect(-620, -460, 620, 10), 46); body(c); c.restore(); c.restore()
    body(c); c.restore()
# ================================================================== SHOWROOM
def _s_back(c):
    g(c, X0, Y0, X1, 600, '#1E2450', '#2A2C5E'); g(c, X0, 170, X1, 560, '#0B1230', '#4A357C'); r = random.Random(21); x = X0; k = 0
    while x < X1: w = r.randint(50, 110); tower(c, x, 560, w, r.uniform(90, 300), k + 40, '#232C5C', '#141A3C'); x += w + 3; k += 1
    g(c, X0, 560, X1, 612, '#3A3F70', '#23285A')
    for x in range(X0, X1, 250): g(c, x, 165, x + 14, 562, '#4A5080', '#2E3466')
    g(c, X0, 156, X1, 176, '#4A5080', '#2E3466'); g(c, X0, Y0, X1, 156, '#1B2046', '#262C5A')
    g(c, X0, 612, X1, Y1, '#3A3F6C', '#10132C')
def _s_floor(c):
    for y, a in ((690, 60), (800, 70), (960, 80)): c.drawLine(X0, y, X1, y, st(2, '#6E76A8', a))
BAYS = [(x, 684, .24, k) for x, k in ((120, 'suv'), (450, 'super'), (780, 'boxy'), (1110, 'sedan'), (1440, 'super'), (1770, 'suv'))] + [(x, 796, .4, k) for x, k in ((250, 'super'), (730, 'suv'), (1210, 'sedan'), (1690, 'boxy'))] + [(376, 984, .7, 'super'), (1546, 984, .7, 'hyper')]
PAINT = [('#E9ECF4', '#8A92AC'), ('#F4C430', '#A8801A'), ('#23273A', '#0B0D1C'), ('#7A2E8E', '#3E1450'), ('#C8102E', '#6A0A1C'), ('#5C7FB8', '#23406C'), ('#F2F0EA', '#A9A4AC'), ('#C8102E', '#6A0A1C'), ('#23273A', '#0B0D1C'), ('#E9ECF4', '#8A92AC'), ('#F4C430', '#A8801A'), ('#C9CEDC', '#6E7690')]
ORDER = [10, 6, 9, 7, 8, 0, 5, 2, 3, 1, 4, 11]                                                                                        # order the cars arrive: the $3.8M hyper car last
def lineup(c, t, n=12, empty=False):
    """floor layer. n cars, each with its own ceiling lamp; fractional n fades the newest light in. empty=True: lamps on, bays bare"""
    for i in sorted(range(12), key=lambda q: BAYS[q][1]):
        x, y, s, k = BAYS[i]; on = 1.0 if empty else clamp(n - ORDER.index(i)); ly = 176 - s * 210; w = 480 * s
        g(c, x - 70 * s - 8, ly - 12, x + 70 * s + 8, ly, '#8A92B4', '#4A5080', r=4)
        if on:
            c.drawPath(P((x - 60 * s, ly), (x + 60 * s, ly), (x + w * 1.12, y), (x - w * 1.12, y)), skia.Paint(AntiAlias=True, Shader=linear(0, ly, 0, y, [col('#FFE9B8', int(105 * on)), col('#FFE9B8', int(12 * on))]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
            c.drawOval(skia.Rect(x - w * 1.15, y - 46 * s, x + w * 1.15, y + 58 * s), skia.Paint(AntiAlias=True, Color=col('#FFE9B8', int(62 * on)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))); g(c, x - 60 * s, ly - 3, x + 60 * s, ly + 5, '#FFFFFF', '#FFE9B8', r=3)
        if empty:
            for q in (-296, 298): c.drawOval(skia.Rect(x + q * s - 46 * s, y - 7 * s, x + q * s + 46 * s, y + 9 * s), fp('#0B0D1C', 90))
            if i in (10, 7, 2): c.drawOval(skia.Rect(x - 90 * s, y - 14 * s, x + 74 * s, y + 20 * s), fp('#0B0D1C', 190)); c.drawOval(skia.Rect(x + 40 * s, y + 10 * s, x + 120 * s, y + 28 * s), fp('#0B0D1C', 170))
        elif on: car(c, x, y, s, k, *PAINT[i], lights=on > .9)
SHOWROOM = Set25('ml_showroom', [('back', .45, _s_back), ('floor', .85, _s_floor)], subject=(960, 640))

# ================================================================== WAREHOUSE (true one-point perspective, cm)
F, EYE, HZ = 1000.0, 170.0, 452
def pr(X, Y, z): return 960 + X * F / z, HZ + (EYE - Y) * F / z                                                                       # Y = height above the floor
_BEAR = {}
def bear_img(kind=0):
    if kind not in _BEAR:
        s = skia.Surface(360, 380); k = s.getCanvas(); k.clear(skia.ColorTRANSPARENT); plush(k, 180, 360, 345, rot=(-3, 2, 4)[kind], shade=False); _BEAR[kind] = s.makeImageSnapshot()
    return _BEAR[kind]
RX, SH, ZN, ZF = 235, (14, 110, 206, 302, 398), 215, 2600
def _w(c, fill, lamps):
    SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    g(c, X0, Y0, X1, HZ + 60, '#161B40', '#2A2F62'); g(c, X0, HZ + 60, X1, Y1, '#5A5E86', '#34365C')
    for z in (2600, 1700, 1150, 800, 580, 430): (x0, y0), (x1, _) = pr(-900, 640, z), pr(900, 640, z); c.drawLine(x0, y0, x1, y0, st(14 * 430 / z + 1, '#3E4680'))   # roof trusses
    for z in [ZF / (1 + k * .55) for k in range(18)]: c.drawLine(*pr(-RX, 0, z), *pr(RX, 0, z), st(1.5, '#2A2C52', 90))
    for sx in (-1, 1): c.drawPath(P(pr(sx * 205, 0, ZF), pr(sx * 217, 0, ZF), pr(sx * 217, 0, 180), pr(sx * 205, 0, 180)), fp('#E8B33A', 190))                  # yellow lane lines
    r = random.Random(5); rows = []
    def rack_end():
        for lv in SH:                                                                                                                    # end wall rack, facing us
            xa, ya = pr(-RX - 120, lv, ZF); xb, _ = pr(RX + 120, lv, ZF); g(c, xa, ya, xb, ya + 5, '#C9CEE4', '#8A92B4')
            for k in range(14):
                if r.random() < fill: x, y = pr(-220 + k * 34, lv, ZF); h = 32 * F / ZF * 2.4; c.drawImageRect(bear_img(k % 3), skia.Rect(x - h / 2, y - h, x + h / 2, y), SO)
    rack_end()
    zs = []; z = ZF
    while z > ZN: zs.append(z); z -= 40
    for sx in (-1, 1): c.drawPath(P(pr(sx * RX, 0, ZF), pr(sx * RX, 500, ZF), pr(sx * RX, 500, 170), pr(sx * RX, 0, 170)), sp(linear(960 + sx * 90, 0, 960 + sx * 1100, 0, [col('#141838'), col('#232858')])))
    for z in zs:
        f = F / z; sh_ = clamp((z - 300) / 2600)
        for sx in (-1, 1):
            w = max(.42, min(1, (RX * F * (1 / z - 1 / (z + 36))) / (32 * f)))
            for lv in SH:
                if r.random() < fill * (1 if fill > .9 else (1.6 if z > 1500 else .7)):
                    x, y = pr(sx * RX, lv, z); h = 74 * f; ww = h * .95 * w; d = skia.Rect(x - ww / 2, y - h, x + ww / 2, y); c.drawImageRect(bear_img(int(z / 40) % 3), d, SO, skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#141838', int(150 * sh_ + (90 if lamps < 3 else 0))), skia.BlendMode.kSrcATop)))
    for sx in (-1, 1):
        for lv in SH: c.drawPath(P(pr(sx * (RX - 4), lv, ZF), pr(sx * (RX - 4), lv, 165), pr(sx * (RX - 4), lv - 11, 165), pr(sx * (RX - 4), lv - 11, ZF)), fp('#C9CEE4' if lamps > 2 else '#7E86A8'))
        for z in range(240, ZF, 236): (x, y0), (_, y1) = pr(sx * (RX - 6), 0, z), pr(sx * (RX - 6), 500, z); w = 9 * F / z; g(c, x - w / 2, y1, x + w / 2, y0, '#5C78C0', '#2E4482')
    for k, z in enumerate((2300, 1500, 1000, 680, 480)):                                                                                   # lamps down the aisle
        x, y = pr(0, 470, z); f = F / z; c.drawLine(x, y - 170 * f, x, y, st(max(1.5, 3 * f), '#23285A')); c.drawPath(P((x - 14 * f, y), (x + 14 * f, y), (x + 40 * f, y + 26 * f), (x - 40 * f, y + 26 * f)), fp('#4A5290'))
        if lamps > 2 or k == 1: g(c, x - 38 * f, y + 24 * f, x + 38 * f, y + 30 * f, '#FFFFFF', '#FFE9B8'); lit(c, x, y + 28 * f, 330 * f, 120, '#FFE9B8'); fx, fy = pr(0, 0, z); c.drawOval(skia.Rect(fx - 190 * f, fy - 26 * f, fx + 190 * f, fy + 26 * f), skia.Paint(AntiAlias=True, Color=col('#FFE9B8', 60), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
def forklift(c, x, y, s=1.0):
    """front view, a pallet of bears on the forks; s=1 -> 3.3 px/cm"""
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 4, 200, 150)
    g(c, -150, -400, -130, -90, '#23273A', '#12142A'); g(c, 130, -400, 150, -90, '#23273A', '#12142A'); g(c, -162, -414, 162, -392, '#2E3350', '#1A1D34', r=6); g(c, -172, -260, 172, -40, '#F4C430', '#B0801A', r=18)
    [g(c, sx * 150 - 32, -86, sx * 150 + 32, 0, '#1B1D28', '#0B0D1C', r=12) for sx in (-1, 1)]; [g(c, sx * 58 - 12, -430, sx * 58 + 12, -20, '#4A5068', '#23273A') for sx in (-1, 1)]; [c.drawCircle(sx * 128, -232, 17, fp('#FFF3CE')) for sx in (-1, 1)]
    g(c, -180, -40, 180, -22, '#C08C4C', '#7E5730'); [g(c, k * 120 - 24, -22, k * 120 + 24, -4, '#A27748', '#5E3F22') for k in (-1, 0, 1)]
    for lv, n in ((0, 4), (1, 3), (2, 2)):
        for k in range(n): h = 118; bx = (k - (n - 1) / 2) * 92; c.drawImageRect(bear_img(k % 3), skia.Rect(bx - h * .475, -40 - lv * 82 - h, bx + h * .475, -40 - lv * 82), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    c.restore()
WAREHOUSE = Set25('ml_warehouse', [('back', .9, lambda c: _w(c, 1.0, 5))], subject=(960, 520))
WAREHOUSE_EMPTY = Set25('ml_warehouse_empty', [('back', .9, lambda c: _w(c, .16, 1))], subject=(960, 480))
def dust(c, t):
    r = random.Random(4); [c.drawCircle((r.uniform(300, 1620) + t * 9 * r.uniform(.4, 1.4)) % 1920, (r.uniform(120, 1000) + 14 * math.sin(t * .7 + k)), r.uniform(1.5, 4), fp('#FFE9B8', r.randint(50, 140))) for k in range(46)]
