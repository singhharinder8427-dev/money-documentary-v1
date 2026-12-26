"""EXHIBIT 2: CASH IN THE MAIL (n032-n046) and THE MIDPOINT TWIST (n047-n055): bitcoin is easy to follow, so it becomes blank coins, then cash, then bears in the
mail; then the thieves get robbed, and one of their families is taken."""
from ml_kit import *                                             # noqa: F401,F403
from ml_ch0 import club
from ml_ch1 import BCAM
chapter('n032', 2, 'Cash in the Mail')

# ------------------------------------------------------------------ n032-n034 the coins on the dark map
TRAIL = curve((250, 700), ((420, 420), (560, 380), (700, 560)), ((820, 720), (960, 760), (1100, 560)), ((1240, 360), (1420, 380), (1640, 300)))
def trail(c, t, u, stop=None):
    m = skia.PathMeasure(TRAIL, False); L = m.getLength(); n = int(L * u / 46)
    for i in range(n): q, tn = m.getPosTan(i * 46); s_ = 1 if i % 2 else -1; x, y = q.x() - tn.y() * 13 * s_, q.y() + tn.x() * 13 * s_; glow(c, x, y, 34, '#FFC060', 100); c.save(); c.translate(x, y); c.rotate(math.degrees(math.atan2(tn.y(), tn.x()))); c.drawOval(skia.Rect(-15, -8, 13, 8), fp(GOLD)); c.drawCircle(18, 0, 5, fp(GOLD)); c.restore()
    q, _ = m.getPosTan(L * u); coin(c, q.x(), q.y(), 40, 'gold', t * 200); return q.x(), q.y()
def lens(c, x, y, r):
    """the detective's magnifier over the picture: gold rim, wood handle"""
    a = .8; c.drawLine(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 190), y + math.sin(a) * (r + 190), st(40, '#3E2414')); c.drawLine(x + math.cos(a) * (r + 6), y + math.sin(a) * (r + 6), x + math.cos(a) * (r + 180), y + math.sin(a) * (r + 180), st(28, '#7A4E30')); c.drawCircle(x, y, r, fp('#BFE4FF', 36)); c.drawCircle(x + 4, y + 8, r, st(26, '#000000', 70)); c.drawCircle(x, y, r, st(24, GOLD_D)); c.drawCircle(x, y, r, st(15, GOLD)); c.drawArc(skia.Rect(x - r * .74, y - r * .74, x + r * .74, y + r * .74), 195, 60, False, st(12, '#FFFFFF', 150))
@ln('n032', 'everybody can watch', 'through', 'Everybody', 'watch', pt=(560, 370))
def n032(c, t):
    t0 = K('n032', dt=-.1); u = .25 + .7 * ku(t, K('n032', 'stolen'), L1('n032') - K('n032', 'stolen')); c.save(); zoom_c(c, 1.0 + .08 * ku(t, t0, 4), 1000, 500); dark_map(c, t); x, y = trail(c, t, u); lens(c, x, y, 165); c.restore()
@ln('n033', 'split it up', 'match', 'split', 'Account', 'Exchange')
def n033(c, t):
    t0 = K('n033', dt=-.1); lv = [K('n033', 'split', -.1), K('n033', 'Account', -.1), K('n033', 'Exchange', -.1)]; c.save(); zoom_c(c, 1.35 - .35 * ku(t, t0, 3.4), 520, 520); dark_map(c, t); xs = (240, 640, 1080, 1560); prev = [(xs[0], 500)]
    for j, n in enumerate((3, 6, 12)):
        u = ku(t, lv[j], .55); cur = [(xs[j + 1], 130 + (i + .5) * 740 / n) for i in range(n)]
        if u <= 0: break
        for i, (x, y) in enumerate(cur):
            px, py = prev[i * len(prev) // n]; p = curve((px, py), ((px + 170, py), (x - 170, y), (x, y))); m = skia.PathMeasure(p, False); q = skia.Path(); m.getSegment(0, m.getLength() * u, q, True); c.drawPath(q, st((9, 6, 4)[j], GOLD, 190)); [coin(c, *(lambda e: (e.x(), e.y()))(m.getPosTan(m.getLength() * ((t * .8 + z + i * .21) % 1) * u)[0]), (20, 15, 10)[j], 'gold') for z in (0, .5)]
            if u > .8:
                r_ = (44, 34, 24)[j]
                if j == 2: g(c, x - r_ * 1.5, y - r_ * .8, x + r_ * 1.5, y + r_ * .9, '#C9CEDC', '#7E86A0', r=3); c.drawPath(P((x - r_ * 1.8, y - r_ * .8), (x, y - r_ * 1.5), (x + r_ * 1.8, y - r_ * .8)), fp('#E9ECF4')); [c.drawRect(skia.Rect(x + d * r_ - 3, y - r_ * .6, x + d * r_ + 3, y + r_ * .7), fp('#4A5068')) for d in (-.9, 0, .9)]
                else: g(c, x - r_, y - r_ * .74, x + r_, y + r_ * .74, '#5C7FB8', '#2E4482', r=10); g(c, x + r_ * .3, y - 10, x + r_ + 6, y + 12, '#8FB0D8', '#5C7FB8', r=5)
        prev = cur
    coin(c, xs[0], 500, 64, 'gold', t * 60); c.restore(); tag(c, t, lv[1], 'ACCOUNTS', 560, 912, -3, 46); tag(c, t, lv[2], 'EXCHANGES', 1500, 912, 3, 46)
@ln('n034', 'the trail goes blank', 'through', 'swap', 'hide', 'paying', pt=(1560, 500))
def n034(c, t):
    t0 = K('n034', dt=-.1); g(c, 0, 0, W, H, '#1E2858', '#0B1230'); glow(c, 960, 420, 900, '#5C74D0', 60); g(c, 0, 850, W, H, '#2A3468', '#12183A'); z = 1 + .07 * ku(t, t0, 5); c.save(); zoom_c(c, z, 960, 480)
    for i in range(9): x = (t - t0) * 330 + i * 100 - 700; x = min(x, 640); (glow(c, x, 806, 40, '#FFC060', 80), c.drawOval(skia.Rect(x - 16, 800 + (i % 2) * 24, x + 12, 814 + (i % 2) * 24), fp(GOLD))) if -60 < x < 640 else None
    for i in range(5): u = ((t - t0) * .55 + i * .2) % 1; x, y = 200 + 500 * u, 300 - 170 * math.sin(math.pi * u) + 60 * u; coin(c, x, y, 38, 'gold', u * 400)
    grad(c, P((560, 250), (760, 170), (790, 260), (640, 340)), 170, 340, '#C9CEDC', '#6E7690'); tumbler(c, 960, 430, 290, t)
    out = K('n034', 'hide', -.2); grad(c, P((1190, 620), (1340, 700), (1310, 760), (1150, 690)), 620, 760, '#C9CEDC', '#6E7690')
    for i in range(7): u = clamp((t - out - i * .33) / .8); (coin(c, 1300 + 90 * u + i * 54 * u, 700 + 128 * u * u, 40, 'blank')) if u > 0 else None
    c.restore(); tag(c, t, out + .25, 'NO NAMES. NO TRAIL.', 1530, 360, 4, 58)

# n035 the club takes cash
@ln('n035', 'cash or card', 'whip', 'nightclub', 'blank', 'cash')
def n035(c, t):
    t0 = K('n035', dt=-.1); tb = K('n035', 'want', -.2); blurred(c, 9, lambda c: club(c, t, dict(x=200, y=-40, zoom=1.3), None)); c.save(); zoom_c(c, 1 + .06 * ku(t, t0, 4), 960, 640)
    c.drawLine(1290, 0, 1290, 170, st(5, '#8A84B8')); c.drawLine(1690, 0, 1690, 170, st(5, '#8A84B8')); g(c, 1230, 170, 1750, 380, '#14122C', '#0B0A1E', r=14); c.drawRoundRect(skia.Rect(1246, 186, 1734, 364), 10, 10, st(6, '#FF7AB8')); text(c, 'CASH OR CARD', 1490, 300, 82, '#FFC0DC', align='center'); lit(c, 1490, 270, 330, 90, '#FF7AB8')
    person(c, t, dict(CAST['cashguy'], suit='#17161C', suit_d='#0B0B10', beard=False, hair='slick', shirt='#FFFFFF', outfit='open'), 1130, 1040, 1.15, shade=False, rim='#FF7AB8', face=-.45, pupil=-.7, eyes='half', mouth='flat', brow_lift=.5 if t > tb else 0, arms=pose(t, (0, ('hold', 'down')), (tb, ('push', 'down'))))
    g(c, 0, 760, W, 800, '#5A3A8A', '#3A2468'); g(c, 0, 800, W, H, '#2A1850', '#120A28'); g(c, 0, 756, W, 768, '#FF7AB8', '#B0307A'); u = ease_out(clamp((t - t0) / .9)); b = ku(t, tb + .12, .6); x = 100 + 620 * u - 380 * b; coin(c, x, 726, 62, 'blank'); fist(c, x + 150 if t > tb else 1400, 715, .9, -6, sleeve=('#17161C', '#0B0B10'), skin='#E2B48C') if t > tb and b < .99 else None
    if t > K('n035', 'cash', -.1): [bill(c, 520 + i * 26, 735 - i * 17, 190, -3 + i * 3, thick=12) for i in range(3)]
    c.restore()
# n036 the cash guys
@ln('n036', 'cash guys', 'through', 'cash', pt=(1500, 270))
def n036a(c, t):
    t0 = K('n036', dt=-.1); place(PARKING, c, t, cam2(t, (-60, 0, 1.0), (0, 20, 1.14), t0, K('n036', 'For')), actors=lambda k: (person(k, t, dict(CAST['caller'], headset=False), 620, 1000, .84, 1, rim='#DCE6FF', face=.5, pupil=.8, mouth=murmur(t, 1), arms=('down', 'gesture')), person(k, t, 'cashguy', 1250, 1000, .84, 2, rim='#DCE6FF', face=-.5, pupil=-.8, eyes='half', mouth='flat', arms=('down', 'down')), duffel(k, 1030, 1004, 250)))
@shot('n036b ten percent', K('n036', 'For', -.1), 'cut', (K('n036', 'For', -.1), K('n036', '10'), K('n036', 'percent')))
def n036b(c, t):
    t0 = K('n036', 'For', -.1); g(c, 0, 0, W, H, '#6A6C8A', '#34365A'); r = random.Random(2); [c.drawCircle(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), fp('#2A2C48', 90)) for _ in range(500)]; glow(c, 900, 420, 900, '#DCE6FF', 60); u = ku(t, K('n036', '10', -.1), .4)
    for i in range(10): d = clamp((t - t0 - i * .03) / .15); x, y = 330 + (i % 5) * 290, 340 + (i // 5) * 230; (x, y) = (x + 290 * u, y + 190 * u) if i == 9 else (x, y); bill(c, x, y - 60 * (1 - d), 250, (-3, 2, -2, 4, 1)[i % 5] + (14 * u if i == 9 else 0), thick=16) if d > 0 else None
    fist(c, 1760, 800 + 30 * (1 - u), 1.0, 30, sleeve=('#4A4F63', '#343848'), skin='#E2B48C', cuff='#343848'); tag(c, t, K('n036', 'percent', -.05), 'THE FEE: 10%', 1290, 860, -4, 66)
@shot('n036c crypto in, cash out', K('n036', 'crypto', -.15), 'whip', (K('n036', 'crypto', -.15), K('n036', 'goes'), K('n036', 'bags')))
def n036c(c, t):
    t0 = K('n036', 'crypto', -.15); tb = K('n036', 'bags', -.2); s_ = ku(t, tb, .5); blurred(c, 5, lambda c: place(PARKING, c, t, dict(x=60, y=40, zoom=1.4))); arms = pose(t, (0, ('down', 'present')), (tb + .1, ('down', 'hold'))); arms2 = pose(t, (0, ('present', 'down')), (tb - .1, ('push', 'down')))
    person(c, t, dict(CAST['caller'], headset=False), 560, 1130, 1.2, 1, rim='#DCE6FF', face=.5, pupil=.8, eyes='dot' if t < tb else 'happy', mouth='flat' if t < tb else 'open', arms=arms); person(c, t, 'cashguy', 1400, 1130, 1.2, 2, rim='#DCE6FF', face=-.5, pupil=-.8, eyes='half', mouth='smirk', arms=arms2)
    if t < tb: k = ku(t, t0, .3); [phone_card(c, x, 690, 1.5, r_, on) for x, r_, on in ((840 - 40 * (1 - k), 14, 1), (1110 + 40 * (1 - k), -14, 1))]; [coin(c, 860 + 230 * ((t * 1.4 + q) % 1), 650 - 60 * math.sin(math.pi * ((t * 1.4 + q) % 1)), 20, 'gold') for q in (0, .33, .66)]
    duffel(c, 1180 - 400 * s_, 1010, 420, 0, open_k=1 if t > tb else 0)
def phone_card(c, x, y, s=1.0, rot=0, on=1):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lit(c, 0, 0, 110, 110, '#BFD9FF'); g(c, -34, -66, 34, 66, '#23273A', '#0E1020', r=12); g(c, -28, -58, 28, 58, '#EAF2FF', '#9FB8F0', r=8); coin(c, 0, -10, 17); c.drawRoundRect(skia.Rect(-18, 22, 18, 34), 6, 6, fp('#5C7FB8')); c.restore()
@ln('n037', 'you do not fly with it', 'through', 'bag', 'cash', 'country', 'fly', pt=(780, 900))
def n037(c, t):
    t0 = K('n037', dt=-.1); td = K('n037', 'You', -.1, 2); u = clamp((t - t0) / 1.7); s_ = ku(t, K('n037', 'cash', -.1), .7); al = ku(t, td, .25)
    def mid(k, tt): x = -60 + 700 * u; (duffel(k, x, 766, 300) if u < .98 else None); xray_box(k, 640, al or int(t * 2) % 2); (k.save(), k.clipRect(skia.Rect(-400, 0, 452, 1200)), duffel(k, x, 766, 300) if u < .98 else None, k.restore())
    back = ku(t, td + .15, .8); place(XRAY, c, t, cam_lerp(t, [(t0, dict(x=-180, y=20, zoom=1.05)), (td - .3, dict(x=80, y=-10, zoom=1.12)), (L1('n037') + .2, dict(x=60, y=0, zoom=1.0))]), lives={'back': lambda k, tt: xray_screen(k, tt, s_, al), 'mid': mid}, actors=lambda k: person(k, t, dict(CAST['cashguy'], suit='#7A5A3C', suit_d='#5A4028'), 1180 + 420 * back, 1010, .86, rim='#DCE6FF', legs=walk_legs(t, 3) if 0 < back < 1 else None, **pick(t, (0, dict(face=-.4, pupil=-.6, eyes='dot', mouth='flat', arms=('down', 'down'))), (td, dict(face=-.5, pupil=-.8, eyes='wide', mouth='o', brow=.9, sweat=.7, arms=('gesture', 'gesture'))))))
@ln('n038', 'you mail a stuffed animal', 'match', 'mail', 'stuffed')
def n038(c, t):
    t0 = K('n038', dt=-.1); office(c, t, cam2(t, (30, 60, 1.42), (30, 64, 1.52), t0, t0 + 2), actors=lambda k: det(k, t, 1110, 1015, 1.0, ['n038'], 'suspicious', arms=('present', 'down'), rim=RIM_NIGHT, face=-.35, pupil=-.6), desk=lambda k: plush(k, 900, DESK_Y + 4, 250 * pk(t, t0, .3) + 1, rot=-14 * (1 - ku(t, t0, .4)))); typed(c, 'YOU MAIL A STUFFED ANIMAL.', t, t0 + .1, .9, y=92, size=70, gold_words=('STUFFED', 'ANIMAL.'))
@ln('n039', 'each one hides cash', 'through', 'Prosecutors', '25000', pt=(900, 640))
def n039(c, t):
    t0 = K('n039', dt=-.1); place(PACK, c, t, cam2(t, (-300, 60, 1.75), (0, 0, 1.0), t0, K('n039', 'about') + .3), actors=lambda k: person(k, t, 'cashguy', 806, 985, 1.02, rim='#FFF1CC', face=-.35 + .3 * math.sin(t * 1.6), pupil=-.7, mouth='smirk', arms=(('push', 'hold', .5 + .5 * math.sin(t * 5)), 'down'))); tag(c, t, K('n039', 'Prosecutors', .1), 'PROSECUTORS SAY', 330, 130, -3, 48); tag(c, t, K('n039', '25000', -.1), 'ABOUT $25,000 EACH', 400, 430, -4, 56, hang=(540, 590))
@ln('n040', 'fifty grand in plush', 'whip', 'August', 'delivery', 'Fifty', 'plush')
def n040(c, t):
    t0 = K('n040', dt=-.1); td = K('n040', 'gets', -.2); to = K('n040', 'Fifty', -.15); k_ = clamp((t - td) / .35); y = 960 - 700 * (1 - k_) ** 2 * (1 if t < td + .35 else 0)
    def fl(k, tt):
        if t < td: return
        y_ = 965 - 640 * (1 - k_) ** 2; box(k, 930, y_, 310, 190, open_=t > to, peek=2 if t > to else 0, label=False)
        if t > to: led(k, t, to, 50000, (806, y_ - 128, 1054, y_ - 34), .6, orange=False, size=60)
    place(PORCH, c, t, cam_lerp(t, [(t0, dict(x=-40, y=-40, zoom=1.0)), (td + .1, dict(x=-20, y=60, zoom=1.15)), (to + .1, dict(x=-30, y=330, zoom=2.35)), (L1('n040') + .2, dict(x=-30, y=340, zoom=2.6))]), lives={'floor': fl}); dtag(c, t, K('n040', 'August', -.05), 'AUG 26, 2024')
@ln('n041', 'the measuring stick', 'cut', 'measuring', 'One', '25000')
def n041(c, t):
    t0 = K('n041', dt=-.1); h = clamp((t - t0) / .5); to = K('n041', 'One', -.1); y = 868 - 260 * math.sin(math.pi * h) * (1 if h < 1 else 0); c.save(); zoom_c(c, 1.0 + .05 * ku(t, t0, 5), 960, 520)
    def w(k): chalk(k, 'THE MEASURING STICK', 960, 210, 84, clamp((t - K('n041', 'measuring', -.2)) / .7)); k.drawLine(500, 240, 500 + 920 * ku(t, K('n041', 'stick', -.1), .4), 240, st(6, '#F4F6F0', 200)) if t > K('n041', 'stick', -.1) else None; chalk(k, '1 BEAR', 620, 440, 130, clamp((t - to) / .5)); chalk(k, '=', 960, 440, 130, clamp((t - to - .45) / .2)); chalk(k, '$25,000', 1330, 440, 150, clamp((t - K('n041', '25000', -.15)) / .6), GOLD)
    chalkboard(c, t, w); plush(c, 300 + 330 * h, y + 6, 340, rot=8 * math.sin(math.pi * h), shade=h >= 1)
    if t > K('n041', '25000', -.1): k = ku(t, K('n041', '25000', -.1), .3); [bill(c, 1130 + i * 40, 850 - i * 22 - 200 * (1 - k), 230, -4 + i * 5, thick=14) for i in range(3)]
    c.restore()
@ln('n042', 'nine thousand eight hundred', 'through', 'whole', '9800', pt=(630, 700))
def n042(c, t):
    t0 = K('n042', dt=-.1); cam = place(WAREHOUSE, c, t, cam2(t, (-330, 60, 2.6), (0, 0, 1.0), t0, K('n042', '9800') + .1), lives={'back': lambda k, tt: forklift(k, 1010 + 30 * math.sin(t * .6), 836, .62)}); led(c, t, K('n042', '9800', -.35), 9800, (560, 130, 1360, 300), .7, orange=False, unit='', suffix=' BEARS', size=110)
    for x in (640, 1280): c.drawLine(x, 0, x, 146, st(5, '#C9CEE4', int(255 * ku(t, K('n042', '9800', -.35), .1))))

# ------------------------------------------------------------------ n043-n046 robbed of stolen money
def garage(c, t, cam, drive=0.0, bag=1.0, inside=0.0, tagv=None, lid=True, **kw):
    dx = 1500 * drive * drive; arms = kw.pop('arms', ('down', 'push'))
    def act(k):
        k.save(); k.translate(dx, 0); car(k, 1290, 1010, 1.12, 'sedan', '#2E3248', '#0E1020', refl=False, riders=(20,)); trunk_lid(k, 868, 792) if lid else None; k.restore(); person(k, t, 'cashguy', 556, 1000, .82, rim='#DCE6FF', arms=arms, **kw)
        if bag: x, y = (676, 868) if inside <= 0 else (676 + 90 * inside, 868 - 90 * math.sin(math.pi * inside) - 40 * inside); duffel(k, x + dx, y, 190, 5, open_k=1); WG.tag(k, tagv[0], x + 300, y - 300, tagv[1], rot=-5, size=44, hang=(x + 30, y - 100)) if tagv and tagv[1] > 0 else None
    place(PARKING, c, t, cam, actors=act)
@ln('n043', 'four hundred thousand', 'match', 'dangerous', 'September', '400000', 'swap')
def n043(c, t):
    t0 = K('n043', dt=-.1); ts = K('n043', 'swap', -.3); garage(c, t, cam_lerp(t, [(t0, dict(x=120, y=-10, zoom=1.0)), (K('n043', 'In'), dict(x=0, y=10, zoom=1.05)), (ts, dict(x=-170, y=150, zoom=1.5))]), inside=ku(t, ts, .4), tagv=('$400,000', clamp((t - K('n043', '400000', -.1)) / .4)), face=.5, pupil=.8, eyes='half', mouth='flat', brow_tilt=-.3); dtag(c, t, K('n043', 'September', -.1), 'SEPT 2024')
@ln('n044', 'they just keep it', 'cut', 'keeps', 'Sixteen', 'Gone')
def n044(c, t):
    t0 = K('n044', dt=-.1); d = clamp((t - t0 - .15) / 1.3); ts = K('n044', 'Sixteen', -.1); tg = K('n044', 'Gone', -.05); garage(c, t, cam2(t, (-40, 90, 1.3), (-150, 30, 1.12), t0, t0 + 2), drive=d, bag=d < .99, inside=1.0, lid=False if d > .05 else True, arms=pose(t, (0, ('down', 'push')), (t0 + .5, ('gesture', 'gesture')), (ts, ('down', 'down'))), **pick(t, (0, dict(face=.5, pupil=.8, eyes='half', mouth='flat')), (t0 + .4, dict(face=.7, pupil=1, eyes='wide', mouth='o', brow=.9)), (ts, dict(face=.2, eyes='half', mouth='frown', brow_tilt=-.6))))
    for i in range(16): k = pk(t, ts + i * .035, .2); a = 1 - ku(t, tg + i * .03, .3); (contact(c, 860 + (i % 8) * 122, 750 + (i // 8) * 170, 50, int(110 * a)), bearimg(c, 860 + (i % 8) * 122, 752 + (i // 8) * 170, 140 * k, i, int(255 * a))) if k > .02 and a > .02 else None
    tag(c, t, ts + .3, '16 BEARS', 1290, 500, -3, 60, t1=tg + .1); tag(c, t, tg + .35, 'GONE', 1290, 500, 4, 96)
@ln('n045', 'who do you call', 'through', 'call', 'robs', 'stolen', pt=(560, 640))
def n045(c, t):
    t0 = K('n045', dt=-.1); tk = [K('n045', 'call', .15 + i * .3) for i in range(3)]; off = K('n045', 'stolen', .1); blurred(c, 10, lambda c: garage(c, t, dict(x=-200, y=60, zoom=1.7), bag=0, drive=1, face=0, eyes='half', mouth='frown')); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', 90)); on = t < off; n = sum(t > q for q in tk); c.save(); zoom_c(c, 1 + .06 * ku(t, t0, 4), 960, 480); c.translate(960, 480); c.rotate(-3)
    shadow(c, -240, -420, 250, 440, 140, 28, 50); g(c, -236, -430, 236, 430, '#23273A', '#0E1020', r=50); g(c, -218, -410, 218, 410, '#EAF2FF' if on else '#141830', '#BFD0F0' if on else '#0B0E1E', r=38); lit(c, 0, 0, 560, 70, '#BFD9FF') if on else None
    if on:
        text(c, ' '.join('911'[:n]), 0, -270, 130, INK, align='center'); [(c.drawCircle((i % 3 - 1) * 122, -140 + (i // 3) * 118, 48, fp('#FFFFFF')), text(c, '123456789*0#'[i], (i % 3 - 1) * 122, -122 + (i // 3) * 118, 54, INK, align='center')) for i in range(12)]; c.drawCircle(0, 336, 50, fp('#5C7FB8'))
    else: c.drawPath(P((-120, -400), (-20, -400), (-140, 400), (-210, 400), (-210, -100)), fp('#FFFFFF', 14))
    c.restore(); hov = 12 * math.sin(t * 5); tx, ty = ((1080, 590) if n < 1 else (850, 350) if n < 3 else (985 + hov, 760 + hov)) if on else (1160, 860); fist(c, tx + 60, ty + 60, 1.5, 38, sleeve=('#4A4F63', '#343848'), skin='#E2B48C', cuff='#343848')
@ln('n046', 'detective: worse is coming', 'match', 'Nobody', 'worst')
def n046(c, t):
    t0 = K('n046', dt=-.1); tw = K('n046', 'not', -.1); office(c, t, cam_lerp(t, [(t0, dict(x=-130, y=-70, zoom=1.35)), (tw + .2, dict(x=-290, y=-110, zoom=1.55)), (L1('n046') + .3, dict(x=-290, y=-112, zoom=1.62))]), actors=lambda k: det(k, t, 990, 1015, 1.0, ['n046'], 'thinking', arms=pose(t, (0, ('down', 'down')), (tw, ('point', 'down'))), face=-.4 if t > tw else 0, pupil=-.7 if t > tw else 0, brow_tilt=.5), board=lambda k, tt: exhibits(k, tt, dict(phone=1, bear=1, street=pk(t, tw + .15)), (('phone', 'bear', 1), ('bear', 'street', ku(t, tw + .35, .5)))))

# ================================================================== MIDPOINT TWIST: Danbury (day)
def lane(c, t, cam, act=None, houses=None): return place(LANE, c, t, cam, actors=act, lives={'houses': houses} if houses else None)
def lambo(k, x, y=900, s=.62, bow_=True, t=0): k.save(); k.translate(0, 1.6 * math.sin(t * 17)); car(k, x, y, s, 'suv', '#F2F0EA', '#A9A4AC', refl=False, lights=False, riders=(-10, -280)); bow(k, x + 170 * s / .62, y - 143 * s / .62, .56 * s / .62) if bow_ else None; k.restore()
@ln('n047', 'one week later', 'through', 'August', 'week', 'Danbury', pt=(740, 420))
def n047(c, t):
    t0 = K('n047', dt=-.1); lane(c, t, cam2(t, (-60, -60, 1.0), (40, 0, 1.08), t0, L1('n047'))); popped(c, t, K('n047', 'One', -.1), 1000, 380, lambda k: day_card(k, 0, 0, 7, 'AUG 25', 1.25, -4)); dtag(c, t, K('n047', 'August', -.05), 'AUG 25, 2024'); tag(c, t, K('n047', 'Danbury', -.05), 'DANBURY, CONNECTICUT', 480, 860, -3, 58)
@ln('n048', 'house hunting', 'cut', 'houses', 'Lamborghini')
def n048(c, t):
    t0 = K('n048', dt=-.1); u = (t - t0) / 3.6; lane(c, t, dict(x=-200 + 330 * u, y=60, zoom=1.22), lambda k: lambo(k, 330 + 620 * u, bow_=False, t=t)); popped(c, t, K('n048', 'Lamborghini', -.1), 1560, 330, lambda k: (g(k, -170, -140, 170, 200, '#1B2340', '#0B1230', r=22), car_badge(k, 0, 0, 'lamborghini', 1.1)))
@ln('n049', 'a gift from their son', 'flash', 'gift', '18', 'heist')
def n049a(c, t):
    t0 = K('n049', dt=-.1); lane(c, t, cam2(t, (-300, -10, 1.55), (-250, 20, 1.7), t0, t0 + 2), lambda k: (car(k, 660, 880, .8, 'suv', '#F2F0EA', '#A9A4AC', refl=False, lights=False), bow(k, 900, 690, 1.0))); tag(c, t, K('n049', 'gift', -.05), 'A GIFT FROM THEIR SON', 1400, 250, 3, 54)
@shot('n049b the keys', K('n049', "He's", -.12), 'cut', (K('n049', "He's", -.12), K('n049', '18'), K('n049', 'heist')))
def n049b(c, t):
    t0 = K('n049', "He's", -.12); blurred(c, 12, lambda c: lane(c, t, dict(x=-250, y=40, zoom=1.7), lambda k: car(k, 660, 880, .8, 'suv', '#F2F0EA', '#A9A4AC', refl=False, lights=False))); u = clamp((t - t0 - .5) / .4); y = 380 + 270 * u * u; c.save(); zoom_c(c, 1 + .06 * ku(t, t0, 3.5), 960, 600)
    c.save(); c.translate(960, 740); c.drawPath(P((-900, 60), (-330, 0), (-330, 130), (-900, 230)), sp(linear(0, 0, 0, 230, [col('#6E8EC0'), col('#3E5684')]))); p = curve((-340, 0), ((-200, -40), (-60, -10), (60, -8)), ((200, -30), (250, -10), (236, 14)), ((200, 60), (80, 110), (-60, 128)), ((-200, 140), (-300, 134), (-340, 130))); p.close(); grad(c, p, -40, 140, '#D9AE88', '#B0835E'); [c.drawLine(80 + i * 6, 26 + i * 22, 210 - i * 24, 6 + i * 24, st(4, '#8A6040', 130)) for i in range(3)]; c.restore()
    keys(c, 900, y + 30 if u < 1 else 700, 2.3, -6 + 10 * u); lift = ku(t, t0 + .9, .6); fist(c, 1030 + 220 * lift, 330 - 160 * lift, 2.0, -28, sleeve=('#C8323E', '#7A141E'), skin='#D9AE88', cuff='#7A141E', L=700); c.restore(); tag(c, t, K('n049', '18', -.05), 'AGE 18', 1560, 640, 4, 64); tag(c, t, K('n049', 'heist', -.1), 'IN ON THE HEIST', 1500, 780, -3, 60)
@ln('n050', 'rammed', 'match', 'rams', 'white', 'cuts')
def n050(c, t):
    t0 = K('n050', dt=-.1); th = K('n050', 'rams', .02); tv = K('n050', 'white', -.15); a = ease(clamp((t - t0) / (th - t0))); jolt = ku(t, th, .12) * 90 - 20 * ku(t, th + .15, .4); sh = 18 * math.exp(-5 * max(0, t - th)) * math.sin(t * 80) if t > th else 0; v = ease_out(clamp((t - tv) / .7))
    c.save(); c.translate(sh, sh * .6); cam = cam_lerp(t, [(t0, dict(x=-190, y=90, zoom=1.35)), (th + .3, dict(x=-170, y=100, zoom=1.4)), (tv + .7, dict(x=60, y=60, zoom=1.08))])
    def act(k): car(k, -560 + 640 * a + jolt * .4, 930, .66, 'sedan', '#2E3248', '#0E1020', refl=False, riders=(-10,)); lambo(k, 760 + jolt, 920, .66, t=t if t < th else 0); van(k, 2300 - 830 * v, 990, .78)
    lane(c, t, cam, act)
    if th < t < th + .5: r = random.Random(2); u = (t - th) / .5; [c.drawPath(P((x := 700 + r.uniform(-1, 1) * 260 * u, y := 800 - r.uniform(-.3, 1) * 240 * u + 200 * u * u), (x + 20, y - 8), (x + 8, y + 14)), fp('#FFD58A' if i % 2 else '#FFFFFF', int(255 * (1 - u)))) for i in range(26)]; c.drawCircle(700, 780, 190 * u + 20, st(20 * (1 - u) + 1, '#FFFFFF', int(200 * (1 - u))))
    c.restore()
@ln('n051', 'taken', 'cut', 'masked', 'drag', 'bat', 'tie')
def n051(c, t):
    """only shadows on the van: nobody is ever shown being hit"""
    t0 = K('n051', dt=-.1); td = K('n051', 'drag', -.1); tb = K('n051', 'beat', -.1); tt_ = K('n051', 'tie', -.15); g(c, 0, 0, W, H, '#8FB4DC', '#C9DCEC'); g(c, 0, 700, W, H, '#6E7284', '#3E4154'); c.save(); zoom_c(c, 1.0 + .1 * ku(t, t0, 6), 900, 520); shut = ku(t, tt_ + .5, .3); van(c, 700, 960, 1.75, door=1 - shut)
    c.save(); c.clipRect(skia.Rect(-245, 230, 1640, 822)); xs = (1140, 1290, 1420, 1560, 260, 120); [folk(c, x + 26 * math.sin(t * 2.3 + i) + (300 * (1 - ku(t, t0 + i * .07, .5)) * (1 if i < 4 else -1)), 960, 560 + 24 * (i % 3), (2, 6, 8, 17, 23, 40)[i], 120, '#0B1230') for i, x in enumerate(xs)]
    if t > td: folk(c, 760 - 60 * ku(t, td, 1.2), 960, 470, 41, 90, '#0B1230'); folk(c, 900 - 60 * ku(t, td + .2, 1.2), 960, 440, 42, 90, '#0B1230')
    c.restore()
    if t > tb: u = clamp((t - tb) / .35); c.save(); c.translate(1180, 940 - 330 * (1 - u) ** 2 - 40 * abs(math.sin(u * 6)) * (1 - u)); c.rotate(120 * (1 - u)); shadow(c, -60, 4, 90, 24, 110, 8); c.drawPath(curve((-60, 6), ((-64, -34), (-34, -44), (-14, -38)), ((10, -24), (60, -20), (84, 2)), ((84, 16), (-60, 18), (-60, 6))), fp('#8A5A38')); g(c, -60, 8, 84, 20, '#2A1A10', '#2A1A10', r=5); c.restore()
    c.restore(); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', int(90 * ku(t, td, 1.5)))); c.drawRect(skia.Rect(0, 0, W, H), sp(radial(960, 520, 1200, [col('#0B1230', 0), col('#0B1230', 0), col('#0B1230', 220)], [0, .45, 1]))); tag(c, t, K('n051', 'Six', .05), 'SIX MASKED MEN', 1540, 180, 4, 58, t1=tb)
@ln('n052', 'the sons bitcoin', 'cut', 'want', 'bitcoin')
def n052(c, t): t0 = K('n052', dt=-.1); c.drawRect(skia.Rect(0, 0, W, H), fp('#05060E')); glow(c, 960, 500, 700, '#14213D', 255); WG.text_card(c, "THEY WANT THE SON'S BITCOIN.", t - t0, ('BITCOIN.', "SON'S"), bg=None, size=104, dur=1.6, box=(120, 330, 1800, 660), tf=TYPE_FONT)
@ln('n053', 'neighbors call 911', 'cut', 'see', '911')
def n053a(c, t):
    t0 = K('n053', dt=-.1); tc = K('n053', 'call', -.1); lane(c, t, cam2(t, (180, -30, 1.35), (240, 0, 1.6), t0, t0 + 2.6), houses=lambda k, tt: [folk(k, x, 700 + (i % 2) * 14, 150, 60 + i, 255, v) for i, (x, v) in enumerate(((1210, '#2A3260'), (1300, '#7A2E3A'), (1480, '#3A4A3E'), (1560, '#4A3A6E')))]); [popped(c, t, tc + i * .16, x, y, lambda k: (g(k, -92, -56, 92, 40, '#FFFFFF', '#E6ECF8', r=20), k.drawPath(P((-16, 38), (16, 38), (0, 66)), fp('#E6ECF8')), text(k, '911', 0, 18, 72, RED, align='center'))) for i, (x, y) in enumerate(((620, 330), (1010, 250), (1400, 330)))]
@shot('n053b police chase', K('n053', 'Police', -.12), 'whip', (K('n053', 'Police', -.12), K('n053', 'chase'), K('n053', 'van')))
def n053b(c, t):
    t0 = K('n053', 'Police', -.12); g(c, 0, 0, W, H, '#8FB4DC', '#C9DCEC'); [g(c, (x - t * 1700) % 2700 - 400, 260, (x - t * 1700) % 2700 - 60, 620, '#5E9A4A', '#4A7E40', r=120) for x in range(0, 2700, 390)]; g(c, 0, 600, W, H, '#6E7284', '#3E4154'); [g(c, (x - t * 2300) % 2600 - 300, 830, (x - t * 2300) % 2600, 846, '#F2D27A', '#D9B34A') for x in range(0, 2600, 520)]; b = 5 * math.sin(t * 30); c.save(); c.translate(0, b); van(c, 460 + 60 * ku(t, t0, 2), 930, .95); c.restore()
    x = 1880 - 420 * ku(t, t0, 1.6); c.save(); c.translate(x, -b); c.scale(-1, 1); car(c, 0, 940, .86, 'sedan', '#F4F6FB', '#A9B0C6', refl=False, lights=True, riders=(20,)); g(c, -170, 756, 120, 868, '#1E3157', '#14213D'); c.scale(-1, 1); text(c, 'POLICE', 26, 838, 68, '#FFFFFF', align='center'); on = math.sin(t * 16) > 0; g(c, -40, 646, 34, 676, '#FF3040' if on else '#7A1420', '#8A0A1E', r=8); g(c, 40, 646, 114, 676, '#4A7BFF' if not on else '#1E2E6E', '#23406C', r=8); glow(c, 0 if on else 80, 650, 420, '#FF3040' if on else '#4A7BFF', 170); c.restore()
@shot('n053c out alive', K('n053', 'couple', -.2), 'match', (K('n053', 'couple', -.2), K('n053', 'alive')))
def n053c(c, t):
    t0 = K('n053', 'couple', -.2); o = ku(t, t0 + .1, .6); g(c, 0, 0, W, H, '#12142A', '#05060F'); [g(c, x, 0, x + 26, H, '#1E2140', '#0E1022') for x in range(60, W, 210)]; w = 620 * o; c.save(); c.clipRect(skia.Rect(960 - w, 110, 960 + w, 960)); c.save(); zoom_c(c, 1.08, 960, 540); lane(c, t, dict(x=60, y=40, zoom=1.15)); c.restore(); c.drawRect(skia.Rect(0, 0, W, H), fp('#FFFFFF', int(110 * (1 - ku(t, t0 + .3, .8))))); c.restore(); glow(c, 960, 520, 900, '#FFF6E0', int(120 * o))
    [g(c, a, 90, b, 980, '#C9CEDC', '#6E7690', r=8) for a, b in ((960 - w - 330, 960 - w), (960 + w, 960 + w + 330))]; k = ku(t, t0 + .4, 1.0); folk(c, 860 + 20 * k, 1000 - 90 * k, 600 - 90 * k, 41, 255, '#0B1230'); folk(c, 1040 + 10 * k, 1000 - 90 * k, 560 - 90 * k, 42, 255, '#0B1230'); tag(c, t, K('n053', 'alive', -.15), 'BOTH ALIVE', 1420, 230, 4, 64)
@ln('n054', 'fifteen years', 'through', 'man', 'hacker', '15')
def n054(c, t):
    t0 = K('n054', dt=-.1); ts = K('n054', '15', -.02); g(c, 0, 0, W, H, '#5A3A26', '#2E1A0E'); [c.drawLine(0, k * 40, W, k * 40 + 12, st(2, '#3A2212', 90)) for k in range(28)]; glow(c, 900, 380, 900, '#FFD58A', 50); j = 8 * math.exp(-7 * max(0, t - ts)) * math.sin(t * 90) if t > ts else 0; c.save(); c.translate(j, j); zoom_c(c, 1.5 + .14 * ku(t, t0, 5), 960, 470)
    x, y = 960, 470; card(c, x, y, 640, 500, -3, '#FFFDF7', '#F1ECDF', r=4); T(c, 'US DISTRICT COURT', 320, 74, 48, INK, F_TITLE, 'center'); c.drawLine(40, 100, 600, 100, PP_(INK, stroke=3)); T(c, 'Danbury carjacking case', 320, 160, 38, INK, F_TYPE, 'center'); bars(c, 60, 196, 580, 3); k = clamp((t - ts) / .16)
    if t > ts: c.save(); c.translate(320, 390); s_ = 2.2 - 1.2 * ease_out(k); c.scale(s_, s_); stamp(c, '15 YEARS', 0, 0, rot=-6, size=84); c.restore()
    c.restore(); c.restore(); tag(c, t, K('n054', 'set', -.05), 'FOR HELPING SET IT UP', 260, 640, -4, 46)
@ln('n055', 'detective: the target', 'cut', 'week', 'thieves', 'target')
def n055(c, t):
    t0 = K('n055', dt=-.1); tp = K('n055', "That's", -.1); up = ku(t, tp, .45); arms = pose(t, (0, ('down', 'down')), (tp, ('count', 'down')), d=.45); hx, hy = hand_xy(1180, 1010, .95, arms, -1)
    def act(k): det(k, t, 1180, 1010, .95, ['n055'], 'thinking', arms=arms, rim='#FFFFFF', face=-.35, pupil=-.7, brow_tilt=.5); keys(k, 700 + (hx - 700) * up, 985 + (hy - 4 - 985) * up, 1.5 - .65 * up, -12 + 70 * up)
    lane(c, t, cam_lerp(t, [(t0, dict(x=-60, y=150, zoom=1.5)), (tp + .4, dict(x=60, y=60, zoom=1.2)), (L1('n055') + .3, dict(x=80, y=50, zoom=1.27))]), act); typed(c, 'ONE WEEK.', t, K('n055', 'One'), .5, y=140, size=88, gold_words=('ONE', 'WEEK.'), t1=tp + 1.2)
