"""EXHIBIT 1: THE PHONE CALL (n007-n031): online friends in Singapore -> Texas -> the mansion call center -> the man in Washington loses everything."""
from ml_kit import *                                             # noqa: F401,F403
from ml_ch0 import club                                          # noqa: F401
from ml_map import CITY
from engine import paper as PP
LAM_T = {k: v for k, v in LAM.items() if k not in ('chain', 'watch')}   # the same locked look before the money: no chain, no watch
BURG = dict(CAST['caller2'], headset=False, suit='#2A2E3A', suit_d='#1A1D26', outfit='hoodie', hood=True, hood_col='#2A2E3A', hood_shadow=.5, mask=True, mask_col='#12131A', pants='#1E2028')
chapter('n007', 1, 'The Phone Call')

def avatar(c, x, y, s, hair, shirt, skin='#EFCDA6'):
    """blocky game figure (our own design)"""
    c.save(); c.translate(x, y); c.scale(s, s); g(c, -14, -34, -1, 0, '#3A4478', '#2A3260'); g(c, 1, -34, 14, 0, '#3A4478', '#2A3260'); g(c, -16, -74, 16, -34, shirt, shirt); g(c, -28, -74, -17, -36, shirt, skin); g(c, 17, -74, 28, -36, shirt, skin); g(c, -18, -110, 18, -75, skin, skin); g(c, -18, -112, 18, -98, hair, hair); [c.drawRect(skia.Rect(a, -92, a + 6, -86), fp('#1B1B22')) for a in (-11, 5)]; c.restore()
def blockworld(c, r_, t, strings=0.0):
    x0, y0, x1, y1 = r_; w, h = x1 - x0, y1 - y0; q = w / 38; g(c, x0, y0, x1, y1, '#7FB4F0', '#CFE6FA'); c.drawRect(skia.Rect(x0 + w * .82, y0 + h * .1, x0 + w * .9, y0 + h * .1 + w * .08), fp('#FFF3CE'))
    for k in range(3): x = x0 + ((k * .37 * w + t * 6) % (w * 1.2)) - w * .1; g(c, x, y0 + h * (.12 + k * .07), x + q * 6, y0 + h * (.12 + k * .07) + q, '#FFFFFF', '#EAF2FF')
    for i in range(38):
        hgt = int(4 + 2.4 * math.sin(i * .42) + 1.6 * math.sin(i * .17 + 1)); X = x0 + i * q
        for j in range(hgt + 1): v = ('#6FAE4E', '#64A046') if j == hgt else (('#8A6244', '#7E583C') if j > hgt - 3 else ('#8A8E9C', '#7C8090')); c.drawRect(skia.Rect(X, y1 - (j + 1) * q, X + q + .6, y1 - j * q + .6), fp(v[(i + j) % 2]))
        if i in (4, 31, 35): b = y1 - (hgt + 1) * q; g(c, X, b - 3 * q, X + q, b, '#7E583C', '#5E3E2A'); [c.drawRect(skia.Rect(X + a * q, b - (3 + d) * q, X + (a + 1) * q + .6, b - (2 + d) * q + .6), fp(('#4E8A3E', '#437A36')[(a + d) % 2])) for a in (-1, 0, 1) for d in (0, 1, 2)]
    base = y1 - 7.2 * q; ps = ((x0 + w * .3, '#17161C', '#F1EEE8'), (x0 + w * .52, '#7A4A2A', '#7A2E3A'), (x0 + w * .7, '#15110F', '#5B6474')); s = w / 520
    for i, (x, hr, sh) in enumerate(ps): avatar(c, x, base + 6 * math.sin(t * 5 + i) * s * .4, s, hr, sh)
    if strings: [c.drawPath(curve((ps[0][0], base - 60 * s), ((ps[0][0] + 20, base - 150 * s), (x - 20, base - 150 * s), (x, base - 60 * s))), st(5 * s, GOLD, int(255 * strings))) for x in (ps[1][0], ps[2][0])]
    for i, (x, sx) in enumerate(((ps[1][0], 1), (ps[0][0], 1), (ps[2][0], 1))):
        k = clamp(math.sin(t * 1.7 + i * 2.1) * 3)
        if k > .1: c.save(); c.translate(x, base - 122 * s); c.scale(k * s, k * s); g(c, -34, -36, 40, 0, '#FFFFFF', '#E6ECF8', r=9); c.drawPath(P((-8, -2), (8, -2), (0, 10)), fp('#E6ECF8')); [c.drawLine(-24, -26 + j * 10, 28 - j * 16, -26 + j * 10, st(4, '#8A92AC')) for j in range(2)]; c.restore()
def sgroom(c, t, cam, strings=0.0, **kw):
    arms = kw.pop('arms', ('hold', 'hold')); place(SGROOM, c, t, cam, lives={'front': lambda k, tt: (k.save(), k.clipRect(skia.Rect(*SG_SCR)), blockworld(k, SG_SCR, tt, strings), k.restore())}, actors=lambda k: sit(k, t, LAM_T, 760, 800, .95, rim='#BFD9FF', face=.55, pupil=.85, arms=arms, **kw))

@ln('n007', 'game world', 'match', 'Minecraft')
def n007(c, t): sgroom(c, t, cam2(t, (240, 20, 3.2), (240, 20, 2.7), K('n007', dt=-.1), L1('n007') + .4), mouth='smile')
@ln('n008', 'singapore bedroom', 'cut', 'Lam', 'Singapore', 'friends', 'steal')
def n008(c, t):
    t0 = K('n008', dt=-.1); tf = K('n008', 'friends', -.2); sgroom(c, t, cam_lerp(t, [(t0, dict(x=240, y=20, zoom=2.7)), (t0 + 1.9, dict(x=-60, y=0, zoom=1.08)), (tf, dict(x=-40, y=0, zoom=1.12)), (L1('n008') + .2, dict(x=170, y=20, zoom=1.75))]), ku(t, tf, .5), mouth='smile' if t < tf else 'open', eyes='dot', brow=.3)
    tag(c, t, K('n008', 'Singapore', -.05), 'SINGAPORE', 330, 860, -4, 64, t1=tf - .1)

@ln('n009', 'flight map', 'through', 'October', 'flies', pt=(1200, 560))
def n009a(c, t):
    t0 = K('n009', dt=-.1); c.save(); zoom_c(c, 1.12 - .06 * ku(t, t0, 3), 900, 520); dark_map(c, t); (ax, ay), (bx, by) = CITY['singapore'], CITY['texas']; p = curve((ax, ay), ((ax - 250, ay - 420), (bx + 330, by - 420), (bx, by))); m = skia.PathMeasure(p, False); u = ku(t, K('n009', '2023', -.2), K('n009', 'US') - K('n009', '2023')); q = skia.Path(); m.getSegment(0, m.getLength() * max(.01, u), q, True); d = st(9, GOLD); d.setPathEffect(skia.DashPathEffect.Make([24, 15], 0)); c.drawPath(q, d); ps, tn = m.getPosTan(m.getLength() * max(.01, u))
    for (x, y), nm, on in (((ax, ay), 'SINGAPORE', 1), ((bx, by), 'TEXAS', u > .95)): c.drawCircle(x, y, 13, fp(GOLD)); glow(c, x, y, 90, '#FFD58A', 120); text(c, nm, x, y + 104, 52, '#FFFFFF', align='center') if on else None
    c.save(); c.translate(ps.x(), ps.y()); c.rotate(math.degrees(math.atan2(tn.y(), tn.x()))); c.scale(1.3, 1.3); shadow(c, -30, 6, 40, 26, 90, 8); c.drawPath(P((46, 0), (34, -7), (8, -8), (-12, -44), (-24, -44), (-12, -8), (-34, -7), (-44, -20), (-52, -20), (-46, 0), (-52, 20), (-44, 20), (-34, 7), (-12, 8), (-24, 44), (-12, 44), (8, 8), (34, 7)), fp('#FFFFFF')); c.restore(); c.restore()
    dtag(c, t, K('n009', 'October', -.05), 'OCT 2023')
@shot('n009b texas house', K('n009', 'Three', -.12), 'objwipe', (K('n009', 'Three', -.12), K('n009', 'share'), K('n009', 'Texas')), pt=(372, 440))
def n009b(c, t):
    t0 = K('n009', 'Three', -.12)
    def fl(k, tt):
        for i, x in enumerate((560, 940, 1320)): u = clamp((t - t0 - i * .22) / .32); gaming_chair(k, x, 1000 - 900 * (1 - u) ** 2, .95) if u > 0 else None
    place(TEXAS, c, t, cam2(t, (-40, 0, 1.0), (40, 20, 1.1), t0, L1('n009') + .2), lives={'floor': fl}); tag(c, t, K('n009', 'house', -.1), 'THREE OF THEM, ONE HOUSE', 370, 400, -4, 50)
@ln('n010', 'not here to play', 'through', 'there', 'games', pt=(940, 560))
def n010(c, t):
    t0 = K('n010', dt=-.1); tc = K('n010', 'play', -.1); blurred(c, 9, lambda c: place(TEXAS, c, t, dict(x=80, zoom=1.35))); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', 120)); z = 1 + .08 * ku(t, t0, 2.4); c.save(); zoom_c(c, z, 1300, 500)
    def scr(k):
        g(k, 90, 190, 1000, 760, '#101A44', '#0B1230'); u = 1 - ku(t, tc, .22)
        v = ku(t, tc + .18, .3)
        if v: k.save(); k.translate(545, 480); k.scale(v, v); k.translate(-545, -480); g(k, 150, 230, 940, 730, '#FFFFFF', '#E6ECF8', r=8); g(k, 150, 230, 940, 292, '#C8102E', '#8A0A1E', r=8); text(k, 'CRYPTO OWNERS', 180, 277, 46, '#FFFFFF'); r = random.Random(3); [(k.drawRect(skia.Rect(190, 322 + j * 44, 190 + r.uniform(180, 280), 348 + j * 44), fp('#14161F')), k.drawRect(skia.Rect(560, 322 + j * 44, 560 + r.uniform(190, 320), 348 + j * 44), fp('#14161F'))) for j in range(9)]; k.restore()
        if u > .02: k.save(); k.translate(545, 480); k.scale(1, u); k.translate(-545, -480); blockworld(k, (90, 190, 1000, 760), t); k.restore()
    big_monitor(c, (90, 190, 1000, 760), scr); on = t > tc + .2; person(c, t, LAM_T, 1440, 1560, 1.95, shade=False, rim='#BFD9FF', face=-.55, pupil=-.9, arms=('hold', 'hold'), **(dict(eyes='half', mouth='smirk', brow=-.1, brow_tilt=.4) if on else dict(eyes='dot', mouth='smile', brow=.3))); c.restore()

# n011-n012 the crew's table from above
@ln('n011', 'stolen lists', 'match', 'stolen', 'Dozens', 'people', 'crypto')
def n011(c, t):
    t0 = K('n011', dt=-.1); td = K('n011', 'Dozens', -.1); c.save(); zoom_c(c, 1.1 - .08 * ku(t, td, .8), 960, 520); crew_table(c, t)
    for i, (x, y, r_) in enumerate(((420, 560, -13), (1500, 560, 11), (640, 480, -7), (1290, 490, 7), (1690, 470, 16), (240, 500, -18))): u = ku(t, td + i * .16, .25); (c.save(), c.translate(0, -900 * (1 - u)), name_list(c, x, y, 500, 700, r_), c.restore()) if u > .01 else None
    k = ku(t, t0, .35); c.save(); c.translate(0, 700 * (1 - k)); name_list(c, 960, 540, 560, 800, -2, circle=clamp((t - K('n011', 'people', -.1)) / .5)); c.restore(); c.restore()
@ln('n012', 'three jobs', 'whip', 'picks', 'calls', 'empties')
def n012(c, t):
    tc, te = K('n012', 'Somebody', -.12, 2), K('n012', 'Somebody', -.12, 3); x = 1920 * (ku(t, tc - .12, .4) + ku(t, te - .12, .4)); c.save(); c.translate(-x, 0); crew_table(c, t, 0, 5760, clutter=False)
    p = clamp((t - K('n012', 'picks', -.1)) / .5); name_list(c, 820, 520, 600, 820, -3, circle=p); a = math.radians(200 + 359 * p); px, py = 800 + 300 * math.cos(a), 452 + 40 * math.sin(a); c.save(); c.translate(px, py); c.rotate(-38); g(c, 0, -8, 170, 8, '#C8102E', '#7A0A1C', r=6); c.drawPath(P((0, -7), (-22, 0), (0, 7)), fp('#12142A')); c.restore(); fist(c, px + 105, py - 70, .95, -34, sleeve=('#7A2E3A', '#4E1A24'), skin='#D9A47A', cuff='#5A2029')
    c.save(); c.translate(1920, 0); lift = ku(t, K('n012', 'calls', -.15), .35); headset(c, 860, 560 - 120 * lift, 2.2 + .25 * lift, -8); fist(c, 1100, 600 - 120 * lift, 1.05, 14, sleeve=('#5B6474', '#424A58'), skin='#F2D3B5', cuff='#424A58'); g(c, 330, 330, 520, 720, '#23273A', '#0E1020', r=26); g(c, 344, 352, 506, 700, '#EAF2FF', '#BFD0F0', r=16); text(c, 'CALLING', 425, 470, 40, INK, align='center'); [c.drawCircle(395 + k * 30, 520, 8, fp('#23406C' if int(t * 5) % 3 == k else '#A9B8DC')) for k in range(3)]; c.drawCircle(425, 620, 34, fp('#5C7FB8')); c.restore()
    c.save(); c.translate(3840, 0); d = ku(t, K('n012', 'empties', -.05), .15); lv = 1 - ku(t, K('n012', 'empties', .05), .7); shadow(c, 420, 130, 1400, 960, 120, 24, 24); g(c, 420, 120, 1400, 560, '#23273A', '#0E1020', r=20); g(c, 446, 144, 1374, 536, '#DCE8FA', '#A9C0E4', r=6); text(c, 'BALANCE', 910, 226, 60, INK, align='center'); g(c, 560, 270, 1260, 390, '#FFFFFF', '#E6ECF8', r=14); g(c, 570, 280, 570 + 680 * lv, 380, GOLD, GOLD_D, r=10) if lv > .03 else text(c, 'EMPTY', 910, 356, 72, ORANGE, F_TITLE, 'center'); g(c, 420, 560, 1400, 940, '#C9CEDC', '#8A92AC', r=20); [g(c, 480 + i * 72, 600 + j * 62, 544 + i * 72, 654 + j * 62, '#3A4058', '#23273A', r=7) for i in range(12) for j in range(3)]
    g(c, 1190, 786 + 6 * d, 1344, 846 + 6 * d, '#C8102E', '#8A0A1E', r=8); text(c, 'ENTER', 1267, 830 + 6 * d, 38, '#FFFFFF', align='center'); fist(c, 1330 + 40 * (1 - d), 850 - 40 * (1 - d), 1.1, 24, sleeve=('#C9A98A', '#A98A6C'), skin='#8D5A3B', cuff='#A98A6C'); c.restore(); c.restore()
    for lid, x_, s_, w in (('n012', 0, 'PICKS', 'picks'), ('n012', 1, 'CALLS', 'calls'), ('n012', 2, 'EMPTIES', 'empties')):
        a = (K(lid, dt=-.1), tc, te, L1(lid) + 1)[x_:x_ + 2]
        if a[0] + .2 <= t < a[1]: tag(c, t, max(a[0] + .2, K(lid, w, -.05)), f'{x_ + 1}. {s_}', 1610, 180, 4, 72)

# ------------------------------------------------------------------ the mansion
def callers(c, t, looks=None, skip=()):
    """the three callers behind their tables, always busy, never speaking words"""
    L = (dict(face=.4 + .1 * math.sin(t), eyes='half', arms=pose(t, (0, ('gesture', 'down')))), dict(face=.3, brow=.5, arms=('down', 'gesture')), dict(face=.4, arms=('chin', 'down')))
    for i, (x, k) in enumerate(zip(DESKS, ('caller', 'caller2', 'caller3'))):
        if i in skip: continue
        kw = dict(L[i]); kw.update((looks or {}).get(i, {})); dx = kw.pop('dx', 0); y = kw.pop('y', 1010); kw.setdefault('mouth', murmur(t, i)); person(c, t, k, x - 60 + dx, y, .86, i, rim='#BFD9FF', light=-1, **kw)
def rail(c, x0, x1):
    for x in range(int(x0) // 34 * 34, int(x1), 34): c.drawPath(curve((x, 292), ((x + 12, 276), (x - 12, 262), (x, 246))), st(4, '#23202E'))
    g(c, x0, 236, x1, 247, '#C9A040', '#8E6A24', r=4)
@ln('n013', 'mansion outside', 'through', '2024', pt=(960, 420))
def n013a(c, t):
    t0 = K('n013', dt=-.1); place(GATE, c, t, cam2(t, (0, -60, 1.25), (0, -40, 2.1), t0, K('n013', 'mansion') + .2), skip=('mid',), subject=(960, 480)); dtag(c, t, K('n013', 'early', -.05), 'EARLY 2024'); tag(c, t, K('n013', 'office', -.05), 'RENTED: LOS ANGELES', 960, 850, -3, 66)
@shot('n013b call center', K('n013', 'mansion', -.05), 'objwipe', (K('n013', 'mansion', -.05), K('n013', 'Six'), K('n013', 'Eleven')), pt=(960, 520))
def n013b(c, t):
    t0 = K('n013', 'mansion', -.05); place(MANSION, c, t, cam2(t, (-120, 30, 1.32), (60, -30, 1.0), t0, L1('n013') + .2), actors=lambda k: callers(k, t)); tag(c, t, K('n013', 'Six', -.05), '6 BEDROOMS', 480, 372, -3, 58); tag(c, t, K('n013', 'Eleven', -.05), '11 BATHROOMS', 1440, 372, 3, 58)
@ln('n014', 'eleven bathrooms', 'cut', 'bathrooms', 'call')
def n014(c, t):
    t0 = K('n014', dt=-.1); td = K('n014', 'For', -.1)
    def back(k, tt):
        for i in range(11):
            u = pk(t, t0 + .1 + i * .1, .2); x = 40 + i * 184
            if u: g(k, x - 36, 112, x + 36, 170, '#FFE9B8', '#FFC060', r=5); text(k, 'BATH', x, 134, 23, '#14213D', align='center'); text(k, str(i + 1), x, 164, 32, '#14213D', align='center'); glow(k, x, 140, 80 * u, '#FFD58A', 120)
        o = ku(t, td, .3); x = 40 + 6 * 184
        if o: k.save(); k.clipRect(skia.Rect(x - 46, 100, x + 70, 293)); g(k, x - 42, 106, x + 42, 296, '#FFE9B8', '#E0A860'); g(k, x - 42, 106, x - 42 + 84 * (1 - .8 * o), 296, '#F6F0E4', '#CFC5BA'); person(k, t, 'caller2', x + 12 + 12 * o, 294, .29, rim=None, shade=False, face=-.7 + 1.4 * ku(t, td + .5, .3), eyes='wide', mouth='flat', arms=('down', 'down'), brow=.6); k.restore(); rail(k, x - 70, x + 100)
    place(MANSION, c, t, cam2(t, (-420, -520, 2.35), (150, -520, 2.35), t0, td + .2), lives={'back': back}, actors=lambda k: callers(k, t), subject=(960, 300))
    typed(c, 'ELEVEN BATHROOMS. FOR A CALL CENTER.', t, t0 + .1, 1.4, y=820, size=66, gold_words=('ELEVEN', 'CALL', 'CENTER.'))
@ln('n015', 'backup plan', 'match', 'work', 'backup', 'plan')
def n015(c, t):
    t0 = K('n015', dt=-.1); tw = K('n015', 'work', -.15); tb = K('n015', 'backup', -.35); c.save(); zoom_c(c, 1.02 + .08 * ku(t, tb, 1.4), 1100, 600); crew_table(c, t); u = ku(t, t0, tw - t0); y = 330 + 200 * u; headset(c, 560, y, 2.1, -10 + 14 * u); aw = ku(t, tw + .1, .4); fist(c, 790 + 700 * aw, y + 20 - 260 * aw, 1.0, -14, sleeve=('#7A2E3A', '#4E1A24'), skin='#D9A47A', cuff='#5A2029') if aw < .98 else None
    if t >= tw: popped(c, t, tw, 560, 868, lambda k: PP.stamp(k, 'NO ANSWER', 0, 0, rot=-6, size=70))
    lift = ku(t, K('n015', 'plan', -.1), .4); brick(c, 1330, 640 - 150 * lift, 3.0 + .5 * lift, -8 - 10 * lift); gk = ku(t, tb, .4); fist(c, 1470 + 560 * (1 - gk), 660 - 150 * lift + 200 * (1 - gk), 1.35, 20, sleeve=('#2A2E3A', '#12131A'), skin='#23273A', cuff='#15182A') if gk else None; c.restore()

# ------------------------------------------------------------------ New Mexico
def adobe(c, t, cam, broken, thrower=None, brick_u=None, inside=False):
    def act(k):
        if thrower is not None: person(k, t, BURG, 640, 948, .5, rim=RIM_NIGHT, face=.6, pupil=.8, eyes='dot', mouth='flat', arms=pose(t, (0, ('down', 'cheer')), (thrower, ('down', 'point')), d=.16))
        if brick_u is not None and 0 <= brick_u < 1: x, y = 700 + 440 * brick_u, 690 - 90 * brick_u - 190 * math.sin(math.pi * brick_u); brick(k, x, y, .5, 500 * brick_u)
        tripod_phone(k, t, 330, 1062, .95)
    return place(ADOBE, c, t, cam, lives={'house': lambda k, tt: (window(k, tt, broken, inside), camera_led(k, tt))}, actors=act)
@ln('n016', 'brick', 'whip', 'July', 'Mexico', 'brick', 'window')
def n016(c, t):
    t0 = K('n016', dt=-.1); th = K('n016', 'brick', -.1); hit = K('n016', 'window', .02); u = (t - th) / (hit - th) if t >= th else (None if t < th - .01 else 0); j = 12 * math.exp(-6 * max(0, t - hit)) * math.sin(t * 70) if t > hit else 0
    c.save(); c.translate(j, j * .5); adobe(c, t, cam_lerp(t, [(t0, dict(x=-120, y=40, zoom=1.0)), (th, dict(x=-60, y=60, zoom=1.12)), (hit + .3, dict(x=60, y=40, zoom=1.35))]), 1.0 if t > hit else 0.0, th, u); c.restore()
    dtag(c, t, K('n016', 'July', -.05), 'JULY 2024'); tag(c, t, K('n016', 'New', -.05), 'NEW MEXICO', 1380, 220, 3, 68, t1=th - .1)
    if hit < t < hit + .5: r = random.Random(4); u2 = (t - hit) / .5; [c.drawPath(P((x := 1100 + r.uniform(-1, 1) * 330 * u2, y := 560 + r.uniform(-1, .8) * 260 * u2 + 160 * u2 * u2), (x + 18, y - 9), (x + 9, y + 15)), fp('#DCE6FF', int(230 * (1 - u2)))) for _ in range(26)]
@ln('n017', 'his own camera', 'cut', 'own', 'gets')
def n017a(c, t): t0 = K('n017', dt=-.1); adobe(c, t, cam2(t, (240, -200, 2.4), (280, -250, 3.3), t0, K('n017', 'camera')), 1.0, None, None, True)
@shot('n017b camera view', K('n017', 'gets', -.15), 'objwipe', (K('n017', 'gets', -.15), K('n017', 'whole')), pt=(1030, 420))
def n017b(c, t):
    t0 = K('n017', 'gets', -.15); tl = K('n017', 'whole', -.1); g(c, 0, 0, W, H, '#6E7C9E', '#3A4468'); [c.drawPath(P((x, 0), (x + 14, 0), (960 + (x - 960) * 1.9 + 20, H), (960 + (x - 960) * 1.9, H)), fp('#2E3858', 90)) for x in range(-200, 2200, 170)]; g(c, 0, 0, W, 250, '#4E3A3A', '#7E5E54'); g(c, 0, 240, W, 262, '#A98A7A', '#7E5E54'); g(c, 520, 0, 900, 246, '#0B0E28', '#1A1E44'); r = random.Random(7); [c.drawPath(P((x := r.uniform(520, 900), 246), (x + 26, 246), (x + 12, 246 - r.uniform(30, 90))), fp('#BFD0F0', 190)) for _ in range(12)]; [c.drawPath(P((x := r.uniform(480, 960), y := r.uniform(280, 380)), (x + 20, y - 8), (x + 10, y + 12)), fp('#DCE6FF', 220)) for _ in range(18)]; brick(c, 620, 340, .9, 14)
    up = ku(t, tl, .18); person(c, t, BURG, 1060, 1120, 1.35, rim='#BFD9FF', face=-.5 * (1 - up), pupil=-.6 * (1 - up), eyes='wide' if up > .5 else 'dot', mouth='flat', brow=.8 * up, arms=pose(t, (0, ('hold', 'push')), (tl, ('gesture', 'gesture')), d=.2), breathe=False)
    c.drawRect(skia.Rect(0, 0, W, H), fp('#23406C', 70)); [c.drawRect(skia.Rect(0, y, W, y + 2), fp('#0B1230', 60)) for y in range(0, H, 6)]; c.drawRect(skia.Rect(0, 0, W, H), sp(radial(960, 520, 1180, [col('#000000', 0), col('#000000', 0), col('#000000', 210)], [0, .62, 1])))
    for a, b, sx, sy in ((90, 80, 1, 1), (1830, 80, -1, 1), (90, 940, 1, -1), (1830, 940, -1, -1)): c.drawLine(a, b, a + 90 * sx, b, st(7, '#FFFFFF')); c.drawLine(a, b, a, b + 90 * sy, st(7, '#FFFFFF'))
    c.drawCircle(150, 150, 17, fp('#FF3040')) if t % .9 < .6 else None; text(c, 'REC', 184, 168, 56, '#FFFFFF'); text(c, 'HOME CAMERA', 1780, 168, 50, '#FFFFFF', align='right')

# n018 $14 million on the crew's screen; n019 25 days later
def mansion_blur(c, t, r=8, cam=None): blurred(c, r, lambda c: place(MANSION, c, t, cam or dict(x=60, y=30, zoom=1.25), actors=lambda k: callers(k, t)))
def call_ui(k, r_, title, ended=False):
    x0, y0, x1, y1 = r_; g(k, x0, y0, x1, y1, '#101A44', '#0B1230'); g(k, x0, y0, x1, y0 + 74, '#2B4A7A', '#1E3157'); text(k, title, (x0 + x1) / 2, y0 + 54, 46, '#FFFFFF', align='center')
@ln('n018', 'fourteen million', 'through', 'fake', '14', pt=(300, 300))
def n018(c, t):
    t0 = K('n018', dt=-.1); tm = K('n018', '14', -.35); R_ = (170, 200, 1130, 740); mansion_blur(c, t); c.save(); zoom_c(c, 1 + .07 * ku(t, t0, 4), 760, 480)
    big_monitor(c, R_, lambda k: (call_ui(k, R_, 'SUPPORT CALL: ENDED' if t > tm else 'SUPPORT CALL: LIVE'), [k.drawLine(230 + i * 26, 430, 230 + i * 26, 430 - 50 * abs(math.sin(t * 8 + i * .7)), st(12, '#5C7FF0', 200)) or k.drawLine(230 + i * 26, 430, 230 + i * 26, 430 + 50 * abs(math.sin(t * 8 + i * .7)), st(12, '#5C7FF0', 200)) for i in range(33)] if t <= tm else led(k, t, tm, 14e6, (230, 350, 1070, 620), .8, size=130)), t)
    sp_ = clamp((t - tm - .3) / .7); fc = math.cos(sp_ * 2 * math.pi) * -.6 if 0 < sp_ < 1 else -.6; person(c, t, 'caller3', 1500, 1190, 1.25, rim='#BFD9FF', shade=False, face=fc, pupil=-.8 if sp_ == 0 else 0, eyes='dot' if t < tm else 'happy', mouth=murmur(t, 2) if t < tm else 'open', brow=.2 if t < tm else .8, arms=pose(t, (0, ('gesture', 'down')), (tm + .2, ('cheer', 'cheer')))); c.restore(); dtag(c, t, K('n018', 'Later', -.05), 'JULY 24')
@ln('n019', 'twenty-five days', 'whip', 'biggest', 'lasts', '25', 'days')
def n019(c, t):
    t0 = K('n019', dt=-.1); a, b = K('n019', 'lasts', -.2), K('n019', 'days', .05); n = int(round(25 * clamp((t - a) / (b - a)))); d = 24 + n; mon, day = ('JULY', d) if d <= 31 else ('AUGUST', d - 31); f_ = (25 * clamp((t - a) / (b - a)) + .5) % 1; blurred(c, 4, lambda c: (g(c, 0, 0, W, H, '#4A4478', '#38346A'), g(c, 0, 880, W, H, '#C9BFB4', '#8E8494'), g(c, 1500, 0, 1640, 900, '#F3ECE0', '#B9AFA8'), glow(c, 860, 300, 900, '#FFD58A', 80)))
    dow = ('WED', 'THU', 'FRI', 'SAT', 'SUN', 'MON', 'TUE')[n % 7]; z = 1.75 + .25 * ku(t, t0, 4); c.save(); c.translate(860, 500); c.scale(z, z); g(c, -190, -232, 190, -198, '#7A4E30', '#4A2C18', r=6); PP.calendar_page(c, 0, 0, 0, mon, str(day), dow)
    if a < t < b and n: pd_ = d - 1; c.save(); c.translate(0, -210); c.scale(1, max(.04, 1 - 1.5 * f_)); c.translate(0, 210); PP.calendar_page(c, 0, 0, 0, 'JULY' if pd_ <= 31 else 'AUGUST', str(pd_ if pd_ <= 31 else pd_ - 31), dow); c.restore()
    if t > b: p = skia.Path(); p.addArc(skia.Rect(-140, -70, 140, 130), 200, 359 * ku(t, b, .4)); c.drawPath(p, st(12, RED))
    c.restore(); tag(c, t, K('n019', '25', -.05), '25 DAYS', 1480, 330, 4, 84)

# ------------------------------------------------------------------ Washington: the call
def kitchen(c, t, cam, rings=0, lap=None, slump=0.0, extra=None, man=True, **kw):
    """the locked kitchen; slump 0..1 lets the man sink; the man never has a face"""
    lap = lap or (lambda k, tt: laptop2(k, tt)); cam = place(KITCHEN, c, t, cam, lives={'table': lambda k, tt: (lap(k, tt), ring(k, tt, rings), extra(k, tt) if extra else None)}, skip=('man',), **kw)
    if man: c.save(); cam_apply(c, cam, 1.15); c.translate(610, 1090); c.rotate(3.2 * slump); c.scale(1, 1 - .055 * slump); c.translate(-610, -1090); IM = _man(); c.drawImageRect(IM, skia.Rect(0, 400, 1200, 1170), SMOOTH); c.restore()
    return cam
_MAN = {}
def _man():
    import ml_places as MP
    if not _MAN: s = skia.Surface(2400, 1540); k = s.getCanvas(); k.clear(skia.ColorTRANSPARENT); k.scale(2, 2); k.translate(0, -400); MP._k_man(k); _MAN['i'] = s.makeImageSnapshot()
    return _MAN['i']
@ln('n020', 'washington', 'through', 'August', 'Washington', 'home', 'rings', pt=(860, 520))
def n020(c, t):
    t0 = K('n020', dt=-.1); tr = K('n020', 'phone', -.1); kitchen(c, t, cam_lerp(t, [(t0, dict(x=0, y=-20, zoom=1.0)), (tr - .3, dict(x=40, y=10, zoom=1.12)), (tr + .5, dict(x=280, y=200, zoom=1.75)), (L1('n020') + .3, dict(x=300, y=210, zoom=1.85))]), 1 if t >= tr else 0); dtag(c, t, K('n020', 'August', -.05), 'AUG 18, 2024', K('n020', 'phone')); tag(c, t, K('n020', 'Washington', -.05), 'WASHINGTON, D.C.', 420, 200, -3, 60, t1=tr - .3)
@ln('n021', 'his bitcoin', 'cut', 'bitcoin', '4100')
def n021(c, t): t0 = K('n021', dt=-.1); kitchen(c, t, cam2(t, (10, 60, 2.0), (24, 84, 3.1), t0, L1('n021') + .2), 0, man=False); tag(c, t, K('n021', '4100', -.1), '4,100 BITCOIN', 1380, 250, 4, 84, hang=(1040, 470))
def ear_phone(c):
    a_ = curve((742, 812), ((800, 780), (812, 716), (744, 662)), ((736, 650), (712, 652), (706, 672)), ((716, 700), (738, 730), (700, 800))); a_.close(); lit(c, 700, 646, 90, 140, '#BFD9FF'); grad(c, a_, 650, 812, '#222A54', '#141935'); c.drawPath(curve((760, 800), ((800, 770), (806, 716), (744, 662))), st(5, '#FFD58A', 150)); c.save(); c.translate(700, 640); c.rotate(8); g(c, -13, -44, 13, 44, '#15182A', '#0B0C16', r=7); c.restore(); c.drawCircle(712, 664, 24, fp('#1A2142'))
def kitchen_half(c, t, dx=0, **kw):
    cam = kitchen(c, t, dict(x=205 - dx, y=60, zoom=1.12), 0, **kw); c.save(); cam_apply(c, cam, 1.15); ear_phone(c); c.restore()
def caller_half(c, t, desk, who, cam, boots=False, **kw):
    i = DESKS.index(desk); names = ('caller', 'caller2', 'caller3')
    def act(k): callers(k, t, skip=(i,)); person(k, t, who, desk - 60, 1010, .9, 4, rim='#BFD9FF', **kw)
    place(MANSION, c, t, cam, lives={'front': (lambda k, tt: leather_boots(k, desk - 190, TABLE_Y + 2, .8)) if boots else (lambda k, tt: None)}, actors=act)
@ln('n022', 'from google', 'match', 'Google', 'break', 'account')
def n022(c, t):
    t0 = K('n022', dt=-.1); u = clamp((t - t0) / .45); tg = K('n022', 'Google', -.1); tb = K('n022', 'break', -.1)
    split(c, t, lambda k: kitchen_half(k, t), lambda k: caller_half(k, t, 1590, 'caller', dict(x=190, y=50, zoom=1.3), True, face=-.35, pupil=-.6, **pick(t, (0, dict(eyes='half', brow=.3)), (tb, dict(eyes='dot', brow=.8, brow_tilt=-.6))), mouth=murmur(t, 1), arms=pose(t, (0, ('down', 'gesture')), (tb, ('gesture', 'gesture')))), u)
    popped(c, t, tg, 1200, 250, lambda k: google(k, 0, 0, 1.05)); popped(c, t, tb, 480, 250, lambda k: (g(k, -250, -62, 250, 62, '#FFFFFF', '#E6ECF8', r=22), k.drawPath(P((-190, -36), (-154, 32), (-226, 32)), fp(RED)), text(k, '!', -190, 24, 46, '#FFFFFF', align='center'), text(k, 'BREAK-IN ATTEMPT', -134, 18, 48, INK)))
@ln('n023', 'week of alerts', 'match', 'true', 'alerts', 'week')
def n023(c, t):
    t0 = K('n023', dt=-.1); a, b = K('n023', "He's", -.1), K('n023', 'all', .25); blurred(c, 9, lambda c: kitchen(c, t, dict(x=280, y=200, zoom=1.8), man=False)); c.save(); zoom_c(c, 1.08 + .08 * ku(t, t0, 4.2), 960, 420); alerts(c, 960, 490, max(1.0 * ku(t, t0, .4), 7 * clamp((t - a) / (b - a)))); c.restore(); tag(c, t, K('n023', 'week', -.05), '7 DAYS OF WARNINGS', 1500, 330, 4, 56)
@ln('n024', 'the crew sent them', 'cut', 'crew', 'too')
def n024(c, t):
    t0 = K('n024', dt=-.1); z = 1.75 - .75 * ku(t, t0, .7); p = ku(t, K('n024', 'sent', -.1), .14); c.save(); zoom_c(c, z, 640, 480); crew_table(c, t); alerts(c, 600, 540, 7); shadow(c, 960, 330, 1660, 860, 120, 22, 20); g(c, 960, 320, 1660, 820, '#2E3248', '#12142A', r=20); g(c, 984, 344, 1636, 796, '#DCE8FA', '#A9C0E4', r=8); text(c, 'FAKE ALERTS', 1310, 430, 66, INK, align='center'); g(c, 1050, 470, 1570, 540, '#FFFFFF', '#E6ECF8', r=10); text(c, 'Someone tried to sign in', 1074, 520, 40, '#5A6480'); g(c, 1140, 600 + 6 * p, 1480, 720 + 6 * p, '#C8102E', '#8A0A1E', r=16); text(c, 'SEND', 1310, 690 + 6 * p, 84, '#FFFFFF', F_TITLE, 'center'); fist(c, 1440 + 50 * (1 - p), 740 - 60 * (1 - p), 1.2, 28, sleeve=('#7A2E3A', '#4E1A24'), skin='#D9A47A', cuff='#5A2029'); c.restore()
    typed(c, 'THE CREW SENT THOSE TOO.', t, t0 + .05, 1.0, y=140, size=74, gold_words=('CREW',))
@ln('n025', 'from gemini', 'whip', 'second', 'Gemini', 'keeps')
def n025(c, t):
    t0 = K('n025', dt=-.1); tg = K('n025', 'Gemini', -.1); u = clamp((t - t0 - .1) / .45); th = K('n025', 'second', -.1)
    split(c, t, lambda k: caller_half(k, t, 330, 'caller2', dict(x=-190, y=40, zoom=1.35 + .06 * ku(t, tg, 2)), False, face=.4, pupil=.6, **pick(t, (0, dict(eyes='dot', brow=.1)), (tg, dict(eyes='happy', brow=.6))), mouth=murmur(t, 3) if t > th + .5 else 'flat', arms=pose(t, (0, ('down', 'down')), (th, ('down', 'wave')), (th + .7, ('down', 'gesture')), (tg + .6, ('present', 'gesture')))), lambda k: (k.translate(800, 0), kitchen_half(k, t, 0)), u, x=1000)
    popped(c, t, tg, 720, 250, lambda k: (g(k, -96, 100, 96, 168, '#0E1420', '#0E1420', r=14), gemini(k, 0, 0, 1.0))); tag(c, t, K('n025', 'keeps', -.05), 'HIS CRYPTO EXCHANGE', 720, 492, -3, 46)
def install_ui(k, t, t0, tc):
    """on the laptop glass: the box asks, the cursor stops above YES, then clicks"""
    k.save(); k.clipRect(skia.Rect(*WHITE_L)); g(k, 840, 548, 1120, 696, '#C9D8F0', '#9AB4DC'); done = t > tc + .15
    if not done: g(k, 868, 562, 1092, 684, '#FFFFFF', '#E6ECF8', r=7); g(k, 868, 562, 1092, 582, '#2B4A7A', '#1E3157', r=7); text(k, 'INSTALL PROGRAM?', 980, 606, 20, INK, align='center'); text(k, 'Let support see your screen', 980, 626, 14, '#5A6480', align='center'); g(k, 888, 642, 966, 670, '#5C7FF0', '#2E4482', r=6); text(k, 'YES', 927, 663, 19, '#FFFFFF', align='center'); g(k, 994, 642, 1072, 670, '#C9CEDC', '#A9B0C6', r=6); text(k, 'NO', 1033, 663, 19, INK, align='center')
    else: u = clamp((t - tc - .15) / .6); g(k, 868, 582, 1092, 664, '#FFFFFF', '#E6ECF8', r=7); text(k, 'INSTALLING' if u < 1 else 'SCREEN SHARED', 980, 612, 20, INK if u < 1 else RED, align='center'); g(k, 890, 626, 1070, 644, '#C9CEDC', '#C9CEDC', r=8); g(k, 890, 626, 890 + 180 * max(.06, u), 644, '#5C7FF0', '#2E4482', r=8)
    a = ku(t, t0 + .5, .7); b = ku(t, tc - .25, .2); cursor(k, 1060 - 110 * a - 22 * b, 676 - 40 * a + 18 * b, .75); k.restore()
@ln('n026', 'install', 'through', 'helpful', 'install', 'see', pt=(1400, 560))
def n026a(c, t): t0 = K('n026', dt=-.1); tc = K('n026', 'install', .1); kitchen(c, t, cam2(t, (0, 40, 1.7), (22, 82, 2.9), t0, tc - .3), 0, lap=lambda k, tt: (laptop2(k, tt), install_ui(k, tt, t0, tc)), man=False)
@shot('n026b they see it', K('n026', 'so', -.1), 'objwipe', (K('n026', 'so', -.1), K('n026', 'see')), pt=(980, 520))
def n026b(c, t):
    t0 = K('n026', 'so', -.1); R_ = (420, 170, 1300, 690); mansion_blur(c, t, 8, dict(x=-120, y=30, zoom=1.3)); c.save(); zoom_c(c, 1 + .08 * ku(t, t0, 2), 860, 430)
    def scr(k): g(k, *R_, '#DCE8FA', '#A9C0E4'); g(k, 420, 170, 1300, 236, '#2B4A7A', '#23406C'); text(k, "HIS SCREEN  -  LIVE", 860, 218, 46, '#FFFFFF', align='center'); k.drawCircle(560, 203, 12, fp('#FF3040')) if t % 1 < .6 else None; safe(k, 860, 470, 3.0, 0)
    big_monitor(c, R_, scr); person(c, t, 'caller2', 1560, 1160, 1.2, shade=False, rim='#BFD9FF', face=-.7, pupil=-.9, eyes='wide', mouth='smile', brow=.7, arms=('chin', 'down')); person(c, t, 'caller', 230, 1160, 1.2, 2, shade=False, rim='#BFD9FF', face=.7, pupil=.9, eyes='half', mouth='smirk', arms=('down', 'hold')); c.restore()
@ln('n027', 'second cursor', 'match', 'looking', 'keys')
def n027(c, t):
    t0 = K('n027', dt=-.1); a = ku(t, t0 + .1, 1.0); b = ku(t, K('n027', 'keys', -.4), .5); kitchen(c, t, cam2(t, (20, 80, 2.9), (34, 92, 3.7), t0, L1('n027') + .1), 0, lap=lambda k, tt: laptop2(k, tt, red=(1150 - 96 * a + 14 * b, 560 + 44 * a + 44 * b), white=(900, 660), tagv='4,100'), man=False); tag(c, t, K('n027', 'keys', -.05), 'THE KEYS', 1560, 330, 4, 74, hang=(1210, 640))
@ln('n028', 'gone', 'cut', 'hangs', 'gone', 'All')
def n028(c, t):
    tg = K('n028', 'gone', -.1); v = '4,100' if t < tg + .25 else f'{int(4100 * (1 - clamp((t - tg - .25) / .6))):,}'; kitchen(c, t, dict(x=28, y=88, zoom=3.3), 0, lap=lambda k, tt: laptop2(k, tt, k=ku(t, tg, .5), red=(1064 + 90 * ku(t, tg + .9, .5), 648 - 70 * ku(t, tg + .9, .5)), white=(900, 660), tagv=v), man=False)
@ln('n029', 'one man one phone', 'match', '245', 'One')
def n029(c, t):
    t0 = K('n029', dt=-.1); cam = kitchen(c, t, cam2(t, (30, 80, 2.7), (-110, 70, 1.62), t0 + .5, L1('n029') + .4), 0, lap=lambda k, tt: (laptop2(k, tt, k=1, tagv='0', white=(-99, 0)), g(k, 840, 548, 1120, 696, '#14213D', '#0B1230'), text(k, 'STOLEN', 980, 582, 26, '#FFFFFF', align='center'), led(k, tt, t0 + .05, 245093239, (846, 596, 1114, 676), .7, size=60)), slump=ku(t, K('n029', 'man', -.2), .9)); typed(c, 'ONE MAN. ONE PHONE.', t, K('n029', 'One', -.05), 1.0, y=170, size=78, gold_words=('ONE',))
@ln('n030', 'celebration', 'through', 'recording', 'yells', 'spaz', pt=(960, 420))
def n030(c, t):
    t0 = K('n030', dt=-.1); ty = K('n030', 'yells', -.1); jump = abs(math.sin((t - t0) * 6.5)); up = ku(t, t0 + .2, .5)
    looks = {0: dict(arms=('cheer', 'cheer'), eyes='happy', mouth='open', brow=.7, bob=16 * abs(math.sin(t * 7))), 1: dict(arms=('cheer', 'wave'), eyes='happy', mouth='open', brow=.8, y=1010 - 196 * up - 34 * jump * up, dx=-40), 2: dict(arms=('wave', 'cheer'), eyes='wide', mouth='open', brow=1.0, bob=14 * abs(math.sin(t * 6 + 1)))}
    def act(k): [person(k, t, n, DESKS[i] - 60, 1010, .86, i, rim='#BFD9FF', **{q: v for q, v in looks[i].items() if q not in ('y', 'dx')}) for i, n in ((0, 'caller'), (2, 'caller3'))]
    cam = place(MANSION, c, t, cam2(t, (0, 40, 1.25), (0, 0, 1.0), t0, ty), actors=act); c.save(); cam_apply(c, cam, 1.0); kit.draw_char(c, 900, TABLE_Y + 6 - 40 * jump, .86, CAST['caller2'], rim='#BFD9FF', arms=('cheer', 'cheer'), eyes='happy', mouth='open', brow=.8); r = random.Random(3); [g(c, x, y, x + 12, y + 18, v, v) for k in range(46) for x, y, v in ((r.uniform(0, W), (r.uniform(-900, 300) + (t - t0) * r.uniform(240, 420)), r.choice(('#FFFFFF', '#5C7FF0', '#FF7AB8', '#C9CEDC'))),)]; c.restore()
    k = pk(t, K('n030', 'spaz', -.5), .3)
    if k: c.save(); c.translate(960, 838); c.scale(k, k); quote_paper(c, 0, 0, ('"I\'m going to spaz out!"',), 'RECORDING, AUG 18, 2024', 'Speaker not identified', w_=1060, h=250, size=70); c.restore()

# n031 the detective's first conclusion
BCAM = dict(x=-430, y=-180, zoom=1.9)
@ln('n031', 'detective: how to spend it', 'match', 'money', 'need', 'spend')
def n031(c, t):
    t0 = K('n031', dt=-.1); tn = K('n031', 'need', -.15); cam = cam_lerp(t, [(t0, dict(BCAM)), (tn, dict(x=-300, y=-110, zoom=1.55)), (L1('n031') + .3, dict(x=-280, y=-100, zoom=1.62))])
    office(c, t, cam, actors=lambda k: det(k, t, 980, 1015, 1.0, ['n031'], 'thinking' if t > tn else 'suspicious', arms=pose(t, (0, ('point', 'down')), (tn, ('down', 'chin'))), face=-.4, pupil=-.7), board=lambda k, tt: (exhibits(k, tt, dict(phone=pk(t, t0 + .1)), (('phone', (560, 330), ku(t, tn, .5)),)), note(k, 560, 380, '?', pk(t, tn + .3), 4)))
