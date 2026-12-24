"""Places batch 1 for Malone Lam (case 003), flat-vector 2.5D (Set25 from hk_lib), night, brand vignette. TEAL is never used here (it belongs to the bear).

KITCHEN - the victim's home, Washington, D.C. (n003, n020-n029, n104). Checklist: brick row-house window with the Capitol dome far off, painted
  cabinets, counter with kettle + knife block, tile backsplash, wall phone-free (the cell phone is the story), pendant lamp over a wood table,
  laptop with its SCREEN TO US, cell phone, mug, reading glasses, a second chair. The man is seen from behind: a silhouette, never a face.
  live: laptop(c, t, state, k) = safe closed / two cursors / empty; ring(c, t) = the phone lights and buzzes.
MANSION - the rented Los Angeles house as a call center (n013-n014, n022-n030). Checklist: marble checker floor, chandelier, curved stair with iron
  rail, a gallery with ELEVEN numbered bathroom doors (the joke), arched windows with palms + city lights; against it: cheap folding tables,
  monitors, tangled cables, cans, pizza box. Callers sit BEHIND the tables (front layer hides their legs).
DOCK - the Miami rental house from the water (n082-n086). Checklist: white flat-roof modern villa with lit glass walls, palms, supercars on the
  drive, wooden dock on pilings with cleats + rope, a moored motorboat, bay water with skyline reflections, moon. live: police(c, t, on).
UNDER - under the dock (n085-n086): surface seen from below, pilings with barnacles, sand + sea grass, light shafts, fish, bubbles. live: sink_phone(), police_ripple().
MEASUREMENTS: KITCHEN table line 5 px/cm (laptop 34 cm = 200 px wide with the frame); MANSION callers s=.86, table top 75 cm = 213 px; DOCK person s=.62, deck 830."""
import sys, pathlib, math, random
from ml_props import *                                           # noqa: F401,F403
X0, X1, Y0, Y1 = -OX, LW - OX, -OY, LH - OY
def P(*pts): return path(pts)
def curve(m, *cs):
    p = skia.Path(); p.moveTo(*m); [p.cubicTo(*a, *b, *d) for a, b, d in cs]; return p
def grad(c, p, y0, y1, a, b, alpha=255): c.drawPath(p, sp(linear(0, y0, 0, y1, [col(a, alpha), col(b, alpha)])))
def st(w, v, a=255): return kit.ink(w, v, a)
def lit(c, x, y, r, a=90, v='#FFD58A'): glow(c, x, y, r, v, a)

def palm(c, x, y, h, seed=0, dark='#141A3A', leaf='#1E2A52'):
    r = random.Random(seed); lean = r.uniform(-.12, .12) * h; tx, ty = x + lean, y - h
    c.drawPath(curve((x, y), ((x, y - h * .4), (tx - lean * .3, y - h * .7), (tx, ty))), st(h * .034, dark))
    for k in range(9):
        a = math.pi * (.98 + k * .13); L = h * r.uniform(.3, .38); ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * .55 + h * .1
        lf = curve((tx, ty), ((tx + math.cos(a) * L * .4, ty + math.sin(a) * L * .7 - h * .05), (ex, ey - h * .1), (ex, ey))); c.drawPath(lf, st(h * .02, leaf))
        m = skia.PathMeasure(lf, False)
        for j in range(3, 12):
            q, tn = m.getPosTan(m.getLength() * j / 12); c.drawLine(q.x(), q.y(), q.x() - tn.x() * 4, q.y() + h * .055 * (1 - j / 18), st(h * .009, leaf))
def tower(c, x, base, w, h, seed, top='#2A3468', bot='#161C40', win='#FFC060', p_on=.4):
    g(c, x, base - h, x + w, base, top, bot); r = random.Random(seed); n = max(2, int(w // 16))
    for iy in range(int(h // 17) - 1):
        for ix in range(n):
            if r.random() < p_on: c.drawRect(skia.Rect(x + 6 + ix * (w - 8) / n, base - h + 10 + iy * 17, x + 13 + ix * (w - 8) / n, base - h + 19 + iy * 17), fp(win, r.randint(90, 230)))

# ================================================================== KITCHEN
def _k_back(c):
    g(c, X0, Y0, X1, 700, '#39406F', '#2A3060'); g(c, X0, 700, X1, Y1, '#4A3426', '#2A1C14')
    # window with the night city
    c.save(); c.clipRect(skia.Rect(720, 120, 1190, 500)); g(c, 700, 100, 1200, 500, '#0B1230', '#3A2E6E')
    r = random.Random(3); [c.drawCircle(r.uniform(720, 1190), r.uniform(125, 330), r.uniform(.8, 1.8), fp('#FFFFFF', 150)) for _ in range(30)]
    lit(c, 1090, 420, 150, 70); g(c, 1052, 432, 1128, 452, '#C9CCDC', '#8F94B4'); g(c, 1066, 400, 1114, 434, '#DDE0EC', '#A2A7C4')      # Capitol: base, drum, dome, statue
    grad(c, curve((1062, 402), ((1062, 352), (1118, 352), (1118, 402))), 356, 402, '#F0F1F8', '#B4B9D2'); c.drawRect(skia.Rect(1086, 346, 1094, 364), fp('#DDE0EC')); c.drawCircle(1090, 342, 4, fp('#DDE0EC'))
    for k in range(6): c.drawRect(skia.Rect(1070 + k * 8, 406, 1073 + k * 8, 430), fp('#6E749C'))
    for k, (x, w, h) in enumerate(((700, 90, 100), (790, 84, 124), (874, 92, 96), (966, 78, 116), (1140, 80, 104))):                      # brick row houses across the street
        g(c, x, 500 - h, x + w - 3, 500, ('#7A4038', '#6A3A48', '#80483A')[k % 3], '#3E2430'); g(c, x - 2, 494 - h, x + w, 504 - h, '#4A3A52', '#3A2E46')
        for j in range(2): g(c, x + 14 + j * 34, 520 - h, x + 32 + j * 34, 552 - h, '#FFD58A' if (k + j) % 3 == 0 else '#2A2A4E', '#C98A40' if (k + j) % 3 == 0 else '#1E1E3E')
    c.restore()
    for (a, b, d, e) in ((706, 106, 1204, 122), (706, 498, 1204, 516), (706, 106, 722, 512), (1188, 106, 1204, 512), (948, 118, 962, 500), (720, 300, 1190, 310)): g(c, a, b, d, e, '#EDE6D8', '#C4BBA8')
    for sx, (a, b) in ((0, (640, 716)), (1, (1194, 1270))):                                                                               # curtains
        g(c, a, 92, b, 560, '#8E5A4E', '#5E3A3A'); [c.drawLine(a + 12 + k * 17, 96, a + 9 + k * 17, 556, st(3, '#4E2E30', 130)) for k in range(4)]
    g(c, 620, 80, 1290, 94, '#B89058', '#7E5E34', r=6)
    # tiles, cabinets, counter
    g(c, X0, 420, 620, 620, '#D8D3C8', '#A9A5A6'); g(c, 1290, 420, X1, 620, '#D8D3C8', '#A9A5A6')
    for y in range(420, 620, 40):
        for x in range(X0, X1, 80):
            if x + 80 < 620 or x > 1290: c.drawRect(skia.Rect(x + (y // 40 % 2) * 40, y, x + (y // 40 % 2) * 40 + 2, y + 40), fp('#8F8C94', 120))
        for a, b in ((X0, 620), (1290, X1)): c.drawLine(a, y, b, y, st(2, '#8F8C94', 130))
    for a, b in ((X0, 600), (1310, X1)):
        x = a
        while x < b - 60:
            w = min(210, b - x); g(c, x, Y0, x + w - 6, 380, '#5B6A9A', '#46537F', r=4); g(c, x + 18, Y0, x + w - 24, 352, '#65749F', '#4E5B88', r=3); c.drawCircle(x + w - 36, 330, 6, fp('#D9B36A')); x += 210
        shadow(c, a, 384, b, 398, 120, 10)
    g(c, X0, 610, X1, 640, '#EFE9DD', '#BDB4A4'); g(c, X0, 640, X1, 860, '#46537F', '#2E375E')
    for x in range(X0, X1, 210): g(c, x + 14, 656, x + 196, 840, '#526090', '#3A4570', r=4); g(c, x + 80, 668, x + 130, 676, '#D9B36A', '#A67F40', r=4)
    shadow(c, X0, 860, X1, 876, 130, 12)
    # stove hood + kettle, knife block, fruit bowl, fridge
    g(c, 1660, -90, X1, 900, '#C7CCD8', '#7F869C', r=8); c.drawLine(1660, 330, X1, 330, st(4, '#6B728A')); g(c, 1686, 200, 1698, 310, '#8A91A8', '#6B728A', r=5); g(c, 1686, 360, 1698, 560, '#8A91A8', '#6B728A', r=5)
    for (x, y, w, h, v) in ((1740, 120, 90, 70, '#F3E8D3'), (1846, 150, 66, 84, '#FFD95E'), (1752, 226, 72, 56, '#E8B4A8')): g(c, x, y, x + w, y + h, v, '#CBBFA8'); c.drawCircle(x + w / 2, y + 5, 6, fp(RED))
    contact(c, 1430, 612, 60); grad(c, curve((1380, 610), ((1372, 520), (1488, 520), (1480, 610))), 530, 612, '#D85A48', '#8E2C28'); c.drawPath(curve((1392, 548), ((1396, 488), (1464, 488), (1468, 548))), st(8, '#26222A')); c.drawLine(1478, 570, 1508, 540, st(12, '#B2443A'))
    contact(c, 480, 612, 46); c.drawPath(P((446, 612), (456, 530), (512, 520), (516, 612)), sp(linear(0, 520, 0, 612, [col('#9A6A42'), col('#5E3C24')]))); [c.drawLine(466 + k * 13, 530 - k * 2, 460 + k * 13, 496 - k * 2, st(9, '#23202A')) for k in range(4)]
    contact(c, 270, 612, 80); grad(c, curve((196, 566), ((206, 622), (334, 622), (344, 566))), 566, 612, '#EDE6D8', '#A69C8A'); [c.drawCircle(228 + k * 28, 558 - (k % 2) * 12, 19, fp(('#D85A48', '#E8B33A', '#D8743A')[k % 3])) for k in range(4)]
    g(c, X0, 876, X1, Y1, '#5E4030', '#33221A'); [c.drawLine(x, 876, x + (x - 960) * .5, Y1, st(2, '#2A1B14', 150)) for x in range(-300, 2300, 110)]
def _k_table(c):
    c.drawLine(960, Y0, 960, 96, st(5, '#17182A')); lit(c, 960, 190, 520, 95); grad(c, P((900, 92), (1020, 92), (1076, 172), (844, 172)), 92, 172, '#E9A93A', '#A8661E'); g(c, 844, 168, 1076, 180, '#FFE9B8', '#FFD58A', r=6); c.drawPath(P((850, 180), (1070, 180), (1500, 780), (420, 780)), sp(linear(0, 180, 0, 780, [col('#FFD58A', 60), col('#FFD58A', 6)])))
    # far chair, table top in perspective, legs
    for x in (1240, 1390): g(c, x, 420, x + 18, 700, '#7E5232', '#553420', r=6)
    for y in (430, 490, 550): g(c, 1250, y, 1400, y + 26, '#8E5F3C', '#66422A', r=6)
    shadow(c, 330, 1000, 1590, 1050, 120, 26)
    grad(c, P((430, 660), (1490, 660), (1700, 960), (220, 960)), 660, 960, '#B47C4E', '#7E5030'); g(c, 220, 960, 1700, 1004, '#6E4428', '#4A2C1A'); [g(c, x, 1004, x + 54, Y1, '#5E3A22', '#38210F') for x in (270, 1600)]
    r = random.Random(4)
    for k in range(20): y = r.uniform(670, 950); w = 210 * (y - 660) / 300; c.drawLine(430 - w + r.uniform(20, 500), y, 1490 + w - r.uniform(20, 500), y, st(1.6, '#5E3A22', 90))
    lit(c, 1000, 790, 460, 60)
    # mug, reading glasses, mail
    shadow(c, 1330, 742, 1440, 762, 100, 8); g(c, 1340, 680, 1400, 752, '#F3E8D3', '#BFB198', r=8); c.drawPath(curve((1400, 696), ((1436, 694), (1436, 736), (1400, 734))), st(9, '#D9CDB4')); c.drawOval(skia.Rect(1340, 674, 1400, 690), fp('#4A2E1E'))
    for k in range(3): c.save(); c.translate(520 + k * 14, 720 + k * 9); c.rotate(-8 + k * 5); g(c, -70, -26, 70, 26, '#F6EFE2', '#D9CFBC'); c.restore()
    for x in (1450, 1500): c.drawOval(skia.Rect(x - 21, 806, x + 21, 832), st(4, '#23202A'))
    c.drawLine(1471, 817, 1479, 817, st(4, '#23202A')); c.drawLine(1429, 814, 1412, 786, st(4, '#23202A')); c.drawLine(1521, 814, 1512, 784, st(4, '#23202A'))
LAPTOP = (830, 520, 1130, 706); PHONE = (1330, 846)
def _k_man(c):
    """the man from behind: one dark shape + a warm rim from the lamp, sitting in a wooden chair (no face, ever)"""
    x = 610; b = curve((x - 210, Y1), ((x - 216, 880), (x - 178, 800), (x - 66, 772)), ((x - 40, 762), (x - 36, 744), (x - 36, 726)), ((x - 90, 690), (x - 92, 560), (x, 556)), ((x + 92, 560), (x + 90, 690), (x + 36, 726)), ((x + 36, 744), (x + 40, 762), (x + 66, 772)), ((x + 178, 800), (x + 216, 880), (x + 210, Y1))); b.close()
    shadow(c, 846, 778, 912, 806, 130, 9); g(c, 852, 742, 902, 800, '#E9ECF4', '#A9B0C4', r=22); c.drawLine(877, 744, 877, 764, st(3, '#6E7690'))         # his mouse
    a_ = curve((x + 120, 800), ((x + 190, 800), (x + 218, 822), (x + 246, 772)), ((x + 252, 758), (x + 284, 752), (x + 294, 770)), ((x + 298, 800), (x + 262, 826), (x + 236, 868)), ((x + 214, 900), (x + 170, 910), (x + 130, 900))); a_.close(); grad(c, a_, 752, 900, '#222A54', '#141935'); c.drawPath(curve((x + 170, 806), ((x + 208, 814), (x + 226, 806), (x + 246, 772)), ((x + 252, 758), (x + 270, 753), (x + 284, 758))), st(5, '#FFD58A', 150))
    grad(c, b, 556, Y1, '#1E2549', '#0D1128'); c.save(); c.clipPath(b, doAntiAlias=True); q = skia.Path(b); q.offset(-9, 7); c.drawPath(skia.Op(b, q, skia.PathOp.kDifference_PathOp), fp('#FFD58A', 150)); c.restore()
    for sx in (-1, 1): g(c, x + sx * 176 - 14, 872, x + sx * 176 + 14, Y1, '#7E5232', '#4A2C1A', r=8)
    for y in (890, 960, 1030): g(c, x - 176, y, x + 176, y + 34, '#8E5F3C', '#5E3A22', r=8)
KITCHEN = Set25('ml_kitchen', [('back', .55, _k_back), ('table', .9, _k_table), ('man', 1.15, _k_man)], subject=(1000, 560))
def cursor(c, x, y, s=1.0, v='#FFFFFF'):
    c.save(); c.translate(x, y); c.scale(s, s); p = P((0, 0), (0, 30), (7, 24), (12, 35), (18, 32), (13, 21), (22, 21)); c.drawPath(p, st(4, '#0B1230')); c.drawPath(p, fp(v)); c.restore()
def safe(c, x, y, s, open_k=0.0):
    """bitcoin safe drawn on the laptop screen; open_k 0..1 swings the door away and shows it empty"""
    c.save(); c.translate(x, y); c.scale(s, s); g(c, -50, -50, 50, 50, '#8A93B4', '#4E5678', r=8); g(c, -40, -40, 40, 40, '#0A0D1E', '#141A34', r=5)
    if open_k < .98:
        w = 80 * (1 - open_k); g(c, -40, -40, -40 + w, 40, '#A8B0CC', '#6B7498', r=5)
        if open_k < .5: c.save(); c.translate(-40 + w / 2, 0); c.scale(1 - open_k, 1); c.drawCircle(0, 0, 21, fp('#D9DEEE')); text(c, 'B', 0, 10, 28, '#3A4268', F_TITLE, 'center'); [c.drawLine(math.cos(a) * 21, math.sin(a) * 21, math.cos(a) * 29, math.sin(a) * 29, st(4, '#D9DEEE')) for a in (0, 1.57, 3.14, 4.71)]; c.restore()
    if open_k > .5: g(c, -62, -46, -46, 46, '#A8B0CC', '#6B7498', r=4)
    c.restore()
def laptop(c, t, state='safe', k=0.0):
    x0, y0, x1, y1 = LAPTOP; shadow(c, x0 - 30, y1 + 6, x1 + 30, y1 + 44, 130, 12); c.drawPath(P((x0, y1), (x1, y1), (x1 + 34, y1 + 46), (x0 - 34, y1 + 46)), sp(linear(0, y1, 0, y1 + 46, [col('#A9B0C4'), col('#6E7690')]))); c.drawPath(P((x0 + 22, y1 + 6), (x1 - 22, y1 + 6), (x1 - 6, y1 + 28), (x0 + 6, y1 + 28)), fp('#3A4058'))
    g(c, x0, y0, x1, y1, '#23273A', '#15182A', r=10); g(c, x0 + 10, y0 + 10, x1 - 10, y1 - 10, '#DCE8FA', '#A9C0E4'); lit(c, 980, 610, 320, 60, '#BFD9FF'); g(c, x0 + 10, y0 + 10, x1 - 10, y0 + 28, '#2B4A7A', '#23406C'); text(c, 'MY WALLET', 980, y0 + 25, 16, '#FFFFFF', align='center')
    if state == 'safe': safe(c, 980, 618, .95, k)
    if state == 'gone': safe(c, 980, 618, .95, 1); 
    cursor(c, 905 + 8 * math.sin(t), 652, .9)
    if state != 'gone' and k >= 0: cursor(c, 1050 - 26 * k, 590 + 5 * math.sin(t * 1.7), 1.15, RED)
def ring(c, t, on=1.0):
    x, y = PHONE; b = math.sin(t * 60) * 2.5 * on
    if on: [c.drawOval(skia.Rect(x - 80 - k * 34, y - 34 - k * 15, x + 80 + k * 34, y + 34 + k * 15), st(4, '#FFFFFF', int(150 - k * 45))) for k in range(3)]; lit(c, x, y, 210, 120, '#BFD9FF')
    shadow(c, x - 60, y - 14, x + 66, y + 32, 130, 8); q = P((x - 44 + b, y - 30), (x + 46 + b, y - 30), (x + 62 + b, y + 26), (x - 58 + b, y + 26)); c.drawPath(q, st(10, '#15182A')); c.drawPath(q, sp(linear(0, y - 30, 0, y + 26, [col('#EAF2FF' if on else '#2A3050'), col('#A9C0E4' if on else '#1A1F3A')])))
    if on: text(c, 'UNKNOWN', x + b, y - 6, 17, '#14213D', align='center'); c.drawCircle(x - 24 + b, y + 11, 8, fp(RED)); c.drawCircle(x + 26 + b, y + 11, 8, fp('#5C7FB8'))

# ================================================================== MANSION call center
def _m_back(c):
    g(c, X0, Y0, X1, 640, '#4A4478', '#38346A'); g(c, X0, 640, X1, 700, '#C9BFB4', '#8E8494')
    for x in (250, 960, 1670):                                                                                                            # arched windows, palms + city
        w = curve((x - 120, 640), ((x - 120, 560), (x - 120, 500), (x - 120, 440)), ((x - 120, 340), (x + 120, 340), (x + 120, 440)), ((x + 120, 500), (x + 120, 560), (x + 120, 640))); w.close()
        c.drawPath(w, st(26, '#E9E0D2')); c.save(); c.clipPath(w, doAntiAlias=True); g(c, x - 130, 340, x + 130, 640, '#0B1230', '#5A3E78'); r = random.Random(x)
        for k in range(46): c.drawCircle(r.uniform(x - 120, x + 120), r.uniform(560, 632), r.uniform(1.2, 2.6), fp(r.choice(('#FFC060', '#FFD58A', '#FFFFFF')), 210))
        palm(c, x - 40, 660, 230, x); palm(c, x + 62, 660, 180, x + 1); c.restore(); c.drawLine(x, 366, x, 640, st(6, '#E9E0D2')); c.drawLine(x - 118, 480, x + 118, 480, st(6, '#E9E0D2'))
    # the gallery with eleven bathroom doors
    g(c, X0, Y0, X1, 296, '#5A5288', '#474074')
    for k in range(11):
        x = 40 + k * 184; g(c, x - 52, 96, x + 52, 296, '#E9E0D2', '#B9AEA6'); g(c, x - 42, 106, x + 42, 296, '#F6F0E4', '#CFC5BA'); g(c, x - 30, 176, x + 30, 220, '#E4DBCE', '#C6BCB0'); g(c, x - 30, 232, x + 30, 284, '#E4DBCE', '#C6BCB0'); c.drawCircle(x + 32, 212, 4.5, fp('#C9A040'))
        g(c, x - 36, 112, x + 36, 170, '#2B4A7A', '#1E3157', r=5); text(c, 'BATH', x, 134, 23, '#FFFFFF', align='center'); text(c, str(k + 1), x, 164, 32, '#FFFFFF', align='center')
    g(c, X0, 292, X1, 330, '#EFE6D8', '#B4A99E'); shadow(c, X0, 330, X1, 346, 130, 12)
    for x in range(X0, X1, 34): c.drawPath(curve((x, 292), ((x + 12, 276), (x - 12, 262), (x, 246))), st(4, '#23202E'))
    g(c, X0, 236, X1, 247, '#C9A040', '#8E6A24', r=4)
    for x in (610, 1310):                                                                                                                # columns
        g(c, x - 36, 330, x + 36, 700, '#F3ECE0', '#B9AFA8'); [c.drawLine(x - 22 + k * 15, 350, x - 22 + k * 15, 680, st(3, '#A79C98', 120)) for k in range(4)]; g(c, x - 52, 328, x + 52, 350, '#FFFAF0', '#CFC5BA', r=4); g(c, x - 50, 684, x + 50, 712, '#FFFAF0', '#A99F9A', r=4)
    # marble floor in perspective
    g(c, X0, 700, X1, Y1, '#D9D2CC', '#8E8794'); vy = 420
    for j in range(8):
        ya, yb = 700 + 470 * (j / 8) ** 1.6, 700 + 470 * ((j + 1) / 8) ** 1.6
        for i in range(-16, 17):
            if (i + j) % 2: continue
            f = lambda xx, y: 960 + xx * (y - vy) / 280
            c.drawPath(P((f(i * 130, ya), ya), (f(i * 130 + 130, ya), ya), (f(i * 130 + 130, yb), yb), (f(i * 130, yb), yb)), fp('#5E5876', 150))
    lit(c, 960, 760, 760, 55)
def _m_chand(c):
    c.drawLine(1052, Y0, 1052, 216, st(6, '#8E6A24')); lit(c, 1052, 330, 520, 110); c.save(); c.translate(1052 - 960, 0)
    for w, y, n in ((190, 392, 9), (126, 338, 6), (62, 290, 3)):
        c.drawOval(skia.Rect(960 - w, y - 16, 960 + w, y + 16), st(8, '#C9A040'))
        for k in range(n):
            x = 960 - w + 2 * w * (k + .5) / n; g(c, x - 5, y - 40, x + 5, y - 10, '#FFFAF0', '#E4D8C0', r=3); c.drawOval(skia.Rect(x - 6, y - 60, x + 6, y - 38), fp('#FFE9B8')); lit(c, x, y - 48, 34, 150)
            for j in range(3): c.drawCircle(x, y + 16 + j * 11, 4.4 - j, fp('#F2F6FF', 230))
    c.drawLine(960, 214, 770, 392, st(3, '#8E6A24')); c.drawLine(960, 214, 1150, 392, st(3, '#8E6A24')); c.restore()
def _m_rear(c):
    """second row: folding tables with laptops and silhouettes"""
    for x in (330, 760, 1190, 1620):
        sil(c, x - 50, 850, 250, x, 235, '#1B2046'); sil(c, x + 88, 850, 244, x + 1, 235, '#1B2046'); contact(c, x, 852, 180, 110); g(c, x - 180, 716, x + 180, 734, '#E4E0DC', '#A9A4AC', r=4); g(c, x - 180, 734, x + 180, 748, '#8E8994', '#6E6A78')
        for sx in (-1, 1): c.drawLine(x + sx * 150, 748, x + sx * 110, 850, st(7, '#5A5668')); c.drawLine(x + sx * 110, 748, x + sx * 150, 850, st(7, '#5A5668'))
        for dx in (-70, 70): g(c, x + dx - 40, 662, x + dx + 40, 716, '#2A2E46', '#1A1D30', r=5); lit(c, x + dx, 670, 80, 90, '#BFD9FF')
DESKS = (330, 960, 1590); TABLE_Y = 806
def _m_front(c):
    for x in DESKS:
        contact(c, x, 1046, 280, 130)
        for sx in (-1, 1): g(c, x + sx * 236 - 8, 1000, x + sx * 236 + 8, 1048, '#7A7688', '#4A4658')
        cl = skia.Path(); cl.moveTo(x - 262, TABLE_Y + 20); cl.lineTo(x + 262, TABLE_Y + 20); cl.lineTo(x + 268, 1022)                      # plastic party tablecloth, scalloped hem
        for k in range(8): cl.quadTo(x + 268 - (k + .5) * 67, 1040, x + 268 - (k + 1) * 67, 1022)
        cl.close(); grad(c, cl, TABLE_Y, 1030, '#6B79B4', '#3A4478'); [c.drawLine(x - 250 + k * 50, TABLE_Y + 46, x - 254 + k * 51, 1020, st(6, '#2E3768', 90)) for k in range(11)]; [c.drawLine(x - 238 + k * 50, TABLE_Y + 46, x - 242 + k * 51, 1016, st(3, '#8E9CD4', 90)) for k in range(11)]
        g(c, x - 268, TABLE_Y, x + 268, TABLE_Y + 22, '#F1EDE8', '#C4BEC4', r=5); g(c, x - 268, TABLE_Y + 22, x + 268, TABLE_Y + 42, '#9A94A2', '#6E6A78')
        r = random.Random(x)                                                                                                             # monitor (its back to us), cables, clutter
        mx = x + 150; g(c, mx - 8, 756, mx + 8, TABLE_Y, '#2A2E40', '#1A1D2C'); g(c, mx - 46, TABLE_Y - 8, mx + 46, TABLE_Y + 2, '#2A2E40', '#1A1D2C', r=4); g(c, mx - 92, 640, mx + 92, 762, '#3A3F56', '#1E2132', r=8); c.drawCircle(mx, 700, 10, fp('#565C78'))
        for k in range(4): xa = x + r.uniform(60, 200); c.drawPath(curve((xa, TABLE_Y + 40), ((xa - 60, 960), (xa + 130, 960), (xa + r.uniform(-160, 120), 1058)), ((xa - 50, 1074), (xa + 80, 1090), (xa + r.uniform(-60, 260), 1130))), st(5.5, '#1C1E2C'))
        for k, v in enumerate(('#C8102E', '#5C7FB8', '#E8E4DC')[:2 + (x > 900)]): cx = x - 246 + k * 32; g(c, cx, 758, cx + 24, TABLE_Y, v, '#4A2030' if k == 0 else '#3A4A70', r=5); c.drawRect(skia.Rect(cx + 3, 756, cx + 21, 761), fp('#D9DCE4'))
    c.save(); c.translate(560, 792); g(c, -64, -8, 40, 14, '#D9B98A', '#A9865A', r=3); c.restore()                                      # pizza box
MANSION = Set25('ml_mansion', [('back', .5, _m_back), ('chand', .65, _m_chand), ('rear', .75, _m_rear), ('front', 1.0, _m_front)], actors_after='rear', subject=(960, 620))

# ================================================================== DOCK
WATER_Y, DECK_Y = 640, 830
def _d_sky(c):
    g(c, X0, Y0, X1, WATER_Y, '#0B1230', '#4A357C'); r = random.Random(5); [c.drawCircle(r.uniform(X0, X1), r.uniform(Y0, 360), r.uniform(.8, 2), fp('#FFFFFF', r.randint(60, 190))) for _ in range(120)]
    lit(c, 1500, 180, 230, 80, '#F2F0E6'); c.drawCircle(1500, 180, 52, fp('#F6F1E2')); [c.drawCircle(1500 + a, 180 + b, d, fp('#DDD5C2', 130)) for a, b, d in ((-16, -10, 11), (14, 12, 14), (6, -24, 7))]
    x = 700; r = random.Random(11); k = 0
    while x < X1:
        w = r.randint(44, 92); d = abs(x - 1420) / 900; tower(c, x, WATER_Y, w, (330 - 210 * min(1, d)) * r.uniform(.6, 1.05), k); x += w + r.randint(-4, 16); k += 1
    g(c, 660, WATER_Y - 12, X1, WATER_Y + 2, '#10163A', '#10163A')
def _d_water(c):
    g(c, X0, WATER_Y, X1, Y1, '#2E3578', '#0B1230'); r = random.Random(6)
    for k in range(230):
        x = r.uniform(680, X1); y = WATER_Y + 8 + r.random() ** 1.7 * 420; w = r.uniform(8, 46) * (1 + (y - WATER_Y) / 300); c.drawRoundRect(skia.Rect(x - w, y, x + w, y + 3 + (y - WATER_Y) / 120), 2, 2, fp('#FFC060', int(110 - (y - WATER_Y) * .2)))
    for k in range(46): y = WATER_Y + 12 + k * 9; w = r.uniform(14, 66); c.drawRoundRect(skia.Rect(1500 - w, y, 1500 + w, y + 4), 2, 2, fp('#F6F1E2', 130 - k * 2))
def _d_house(c):
    # lawn, sea wall, villa, pool light, palms, cars on the drive
    g(c, X0, 610, 720, 742, '#2C3A5E', '#1E2848'); g(c, X0, 742, 736, 772, '#D9D2C6', '#9A94A0'); g(c, X0, 772, 726, 850, '#8E8898', '#4A4668')
    [c.drawLine(x, 774, x, 846, st(2, '#5E5A74', 150)) for x in range(X0, 720, 62)]
    g(c, X0, 330, 420, 640, '#F1EDE6', '#B9B4C0'); g(c, X0, 306, 456, 336, '#FFFFFF', '#CFCAD2'); g(c, -60, 470, 560, 640, '#E4DFDA', '#A9A4B4'); g(c, -90, 448, 596, 474, '#FFFFFF', '#C4BFCA')
    for a, b, y0, y1 in ((-220, 380, 352, 440), (-30, 540, 490, 628)):
        g(c, a, y0, b, y1, '#FFE2A8', '#F2A84E'); lit(c, (a + b) / 2, (y0 + y1) / 2, 330, 70); [g(c, x, y0, x + 6, y1, '#4A4458', '#3A3448') for x in range(a, b, 82)]
        for k, x in enumerate(range(a + 40, b - 60, 164)): g(c, x, y1 - 34, x + 74, y1, '#8E5A3A', '#5E3A28', r=5); c.drawLine(x + 100, y0, x + 100, y0 + 26, st(3, '#5E3A28')); c.drawCircle(x + 100, y0 + 32, 9, fp('#FFFFFF'))
    g(c, -240, 640, 700, 652, '#EDE8E0', '#B4AEB8')
    for k, v in enumerate((('#D8D9E0', '#8E90A0'), ('#C8102E', '#7A0A1C'), ('#F4C430', '#A8801A'))): _car(c, 60 + k * 205, 716, .62, *v)
    for x, h, s_ in ((-150, 420, 3), (468, 380, 4), (640, 440, 9)): palm(c, x, 742, h, s_, '#1A2046', '#2A3868')
def _car(c, x, y, s, a, b):
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 4, 140, 120)
    p = curve((-140, -14), ((-146, -40), (-120, -46), (-84, -50)), ((-50, -84), (30, -88), (62, -54)), ((112, -48), (142, -38), (140, -14))); p.close(); grad(c, p, -86, -10, a, b)
    w = curve((-66, -52), ((-42, -78), (22, -80), (44, -54))); w.close(); grad(c, w, -80, -50, '#2A3358', '#11162E'); c.drawLine(-12, -76, -14, -52, st(4, b))
    for wx in (-86, 88): c.drawCircle(wx, -12, 25, fp('#12131C')); c.drawCircle(wx, -12, 14, fp('#B9BDCC')); c.drawCircle(wx, -12, 5, fp('#3A3F52'))
    c.drawOval(skia.Rect(122, -42, 140, -32), fp('#FFF3CE')); c.restore()
def _d_boat(c):
    c.save(); c.translate(560, 806); c.scale(1.12, 1.12); shadow(c, -260, 34, 280, 60, 120, 16)
    h = curve((-270, -40), ((-262, 10), (-236, 40), (-196, 44)), ((0, 48), (160, 44), (206, 36)), ((262, 14), (300, -22), (330, -62)), ((180, -46), (-60, -40), (-270, -40))); h.close(); grad(c, h, -62, 46, '#FBFAF6', '#AAB0C8'); c.drawPath(curve((-262, -10), ((-60, -6), (150, -10), (298, -32))), st(9, '#23356A'))
    wd = curve((10, -46), ((30, -92), (54, -108), (120, -112)), ((150, -90), (170, -66), (184, -52))); wd.close(); grad(c, wd, -112, -48, '#8FA3D8', '#3A4A82', 210); c.drawPath(wd, st(4, '#E4E6EE')); g(c, -120, -76, -30, -42, '#E9DFCB', '#B4A78E', r=8); g(c, -262, -84, -214, -36, '#23273A', '#12142A', r=8); c.restore()
def _d_deck(c):
    for x in range(-200, 1240, 200):                                                                                                     # pilings stand IN the water
        c.drawOval(skia.Rect(x - 44, 1036, x + 76, 1062), st(3, '#8FA3D8', 90)); g(c, x, DECK_Y - (58 if x > 1000 or x % 400 == 0 else 0), x + 34, 1050, '#8A6242', '#33231C', r=5)
        if x > 1000 or x % 400 == 0: g(c, x - 3, DECK_Y - 64, x + 37, DECK_Y - 48, '#E9E0D2', '#B4A99E', r=4)
    g(c, X0, DECK_Y - 16, 1270, DECK_Y + 26, '#B98A5E', '#8A5F3E'); g(c, X0, DECK_Y + 26, 1270, DECK_Y + 60, '#6A452C', '#3E281C')
    for x in range(X0, 1270, 46): c.drawLine(x, DECK_Y - 16, x - 7, DECK_Y + 26, st(3, '#5E3E28', 190))
    for x in (260, 700): g(c, x - 26, DECK_Y - 34, x + 26, DECK_Y - 26, '#D9DCE4', '#8A90A4', r=4); g(c, x - 6, DECK_Y - 28, x + 6, DECK_Y - 14, '#B4B9C8', '#7A8096')
    c.drawPath(curve((700, DECK_Y - 28), ((720, DECK_Y + 10), (760, DECK_Y + 30), (716, 802))), st(5, '#E9DFCB'))
    g(c, 1186, DECK_Y - 128, 1196, DECK_Y - 16, '#3A3448', '#23202E'); lit(c, 1191, DECK_Y - 140, 150, 130); c.drawCircle(1191, DECK_Y - 140, 13, fp('#FFE9B8'))
DOCK = Set25('ml_dock', [('sky', .3, _d_sky), ('water', .5, _d_water), ('house', .6, _d_house), ('boat', .8, _d_boat), ('deck', .9, _d_deck)], actors_after='deck', subject=(1050, 640))
def police(c, t, on=1.0):
    """house layer: red and blue light sweeping over the villa from the drive"""
    for x, v, ph in ((180, '#FF3040', 0), (520, '#4A7BFF', 3.14)): glow(c, x, 600, 460, v, int(150 * on * (.5 + .5 * math.sin(t * 9 + ph))))
def cell(c, x, y, s=1.0, rot=0, on=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if on: lit(c, 0, 0, 90, 150, '#BFD9FF')
    g(c, -17, -34, 17, 34, '#23273A', '#0E1020', r=7); g(c, -13, -28, 13, 28, '#EAF2FF' if on else '#2A3050', '#8FB4F0' if on else '#1A1F3A', r=3); c.restore()

# ================================================================== UNDER the dock
def _u_back(c):
    g(c, X0, Y0, X1, Y1, '#3E58B4', '#070B22'); lit(c, 1080, 60, 760, 120, '#BFD0FF')
    for k, x in enumerate((620, 860, 1080, 1290, 1540)): c.drawPath(P((x - 26, 60), (x + 40, 60), (x + 210 + k * 30, Y1), (x - 20 + k * 30, Y1)), skia.Paint(AntiAlias=True, Shader=linear(0, 60, 0, 1000, [col('#DCE6FF', 78), col('#DCE6FF', 0)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
def _u_mid(c):
    for x, w in ((120, 92), (520, 78)):
        g(c, x, Y0, x + w, 1010, '#5E4A5A', '#1E1A34'); r = random.Random(x); [c.drawCircle(x + r.uniform(4, w - 4), r.uniform(260, 960), r.uniform(4, 11), fp(r.choice(('#C9C4D0', '#8E88A4')), 150)) for _ in range(34)]
    sand = curve((X0, 960), ((300, 910), (700, 1000), (1100, 950)), ((1500, 900), (1900, 990), (X1, 940)), ((X1, 1100), (X1, 1150), (X1, Y1))); sand.lineTo(X0, Y1); sand.close(); grad(c, sand, 910, Y1, '#8A84A4', '#2A2A52')
    r = random.Random(2)
    for k in range(60): x = r.choice((r.uniform(-200, 460), r.uniform(1340, 2100))); h = r.uniform(50, 150); c.drawPath(curve((x, 985), ((x + 10, 985 - h * .4), (x - 16, 985 - h * .7), (x + r.uniform(-20, 26), 985 - h))), st(7, r.choice(('#2A3A78', '#3A4A8E', '#22306A'))))
    for x, y, s_ in ((760, 985, 30), (1240, 972, 22), (930, 1000, 18)): c.drawOval(skia.Rect(x - s_ * 1.6, y - s_, x + s_ * 1.6, y + s_ * .5), fp('#5A5A84'))
UNDER = Set25('ml_under', [('back', .5, _u_back), ('mid', .9, _u_mid)], subject=(1000, 560))
def surface(c, t, police_k=0.0):
    """back layer: the moving water surface seen from below, with red and blue police light rippling through it"""
    p = skia.Path(); p.moveTo(X0, Y0)
    for x in range(X0, X1 + 8, 8): p.lineTo(x, 70 + 13 * math.sin(x / 90 + t * 1.6) + 8 * math.sin(x / 37 - t * 2.1))
    p.lineTo(X1, Y0); p.close(); c.drawPath(p, sp(linear(0, Y0, 0, 90, [col('#C9D8FF'), col('#7F9BE8')])))
    if police_k:
        for x, v, ph in ((760, '#FF3040', 0), (1380, '#4A7BFF', 3.14)):
            a = police_k * (.45 + .55 * max(0, math.sin(t * 9 + ph))); glow(c, x, 70, 560, v, int(190 * a))
            for k in range(7): y = 80 + k * 24; w = 210 - k * 22; o = 30 * math.sin(t * 2 + k); c.drawPath(curve((x - w + o, y), ((x - w / 3, y - 14), (x + w / 3, y + 14), (x + w + o, y))), st(8 - k * .7, v, int((170 - k * 22) * a)))
def bubbles(c, t, x, y):
    r = random.Random(1)
    for k in range(16): d = (t * 90 + r.uniform(0, 420)) % 420; q = r.uniform(3, 10); xx = x + r.uniform(-26, 26) + 10 * math.sin(t * 3 + k); c.drawCircle(xx, y - 40 - d, q, fp('#DCE6FF', 60)); c.drawCircle(xx, y - 40 - d, q, st(2, '#EAF0FF', 170))
def fish(c, x, y, s=1.0, v='#E8A06A'):
    c.save(); c.translate(x, y); c.scale(s, abs(s)); c.drawOval(skia.Rect(-30, -13, 26, 13), fp(v)); c.drawPath(P((-24, 0), (-48, -15), (-48, 15)), fp(v)); c.drawCircle(14, -3, 3.4, fp('#12142A')); c.restore()
