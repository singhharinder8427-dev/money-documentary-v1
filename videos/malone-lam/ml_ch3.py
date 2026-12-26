"""EXHIBIT 3: THIRTY CARS (n056-n073): he hides the money and puts the spending under a spotlight."""
from ml_kit import *                                             # noqa: F401,F403
from ml_ch0 import club
from ml_ch2 import lens, phone_card                              # noqa: F401
from engine.core import GOLD_HI as GOLD_HI_
chapter('n056', 3, 'Thirty Cars')
def showroom(c, t, cam, n=12, act=None, empty=False, **kw): return place(SHOWROOM, c, t, cam, lives={'floor': lambda k, tt: lineup(k, tt, n, empty)}, actors=act, **kw)

@ln('n056', 'he goes shopping', 'objwipe', 'lie', 'He', 'shopping', pt=(700, 560))
def n056(c, t):
    t0 = K('n056', dt=-.1); a = t0 + 1.4; n = 12 * clamp((t - a) / 2.2); on = ku(t, t0 + .1, .3)
    showroom(c, t, cam2(t, (0, 60, 1.35), (0, 20, 1.1), t0, L1('n056') + .3), n, lambda k: (glow(k, 960, 960, 380, '#FFE9B8', int(90 * on)), person(k, t, 'lam', 960 - 520 * (1 - ku(t, t0 + 2.35, .8)), 1000 + (0 if t > t0 + 2.3 else 3000), .7, rim=RIM_WARM, legs=walk_legs(t, 3) if t < t0 + 3.1 else None, arms=pose(t, (0, ('down', 'down')), (K('n056', 'He', -.1), ('present', 'present'))), **pick(t, (0, dict(eyes='dot', mouth='flat', face=.3)), (K('n056', 'He', -.1), dict(eyes='half', mouth='smirk', brow=.3, brow_lift=.5))))))
    name_tag(c, t, t0 + 3.15, 'Ringleader, pleaded guilty 2026')
@ln('n057', 'more than thirty cars', 'match', 'Lamborghinis', 'Ferraris', 'Rolls', '30')
def n057(c, t):
    t0 = K('n057', dt=-.1); showroom(c, t, cam2(t, (-600, 90, 1.55), (600, 60, 1.4), t0, L1('n057') + .1)); t3 = K('n057', 'More', -.1); y = 300
    for i, (w, who) in enumerate((('Lamborghinis', 'lamborghini'), ('Ferraris', 'ferrari'), ('Rolls', 'rolls'))):
        x = 480 + i * 480; k = pk(t, K('n057', w, -.12)) * (1 - ku(t, t3 - .1, .2))
        if k > .02: c.save(); c.translate(x, y); c.scale(k, k); shadow(c, -180, -150, 190, 220, 120, 16, 22); g(c, -180, -160, 180, 206, '#1B2340', '#0B1230', r=22); car_badge(c, 0, -10, who, 1.15); c.restore()
    tag(c, t, K('n057', '30', -.15), '30+ CARS', 960, 230, -3, 92); tag(c, t, K('n057', 'month', -.1), 'IN ABOUT A MONTH', 960, 370, 2, 54); name_tag(c, t, t0 - 9, 'Ringleader, pleaded guilty 2026', t1=t0 + .8) if t < t0 + 1.1 else None
@ln('n058', 'one car 152 bears', 'cut', 'priciest', '38', '152', 'one')
def n058(c, t):
    t0 = K('n058', dt=-.1); tb = K('n058', "That's", -.1); s_ = ku(t, tb - .1, .5); blurred(c, 7, lambda c: showroom(c, t, dict(x=200, y=60, zoom=1.25), 12)); g(c, 0, 900, W, H, '#2E3460', '#12142E'); c.drawPath(P((420, 0), (800, 0), (1240, 940), (-60, 940)), sp(linear(0, 0, 0, 940, [col('#FFE9B8', 90), col('#FFE9B8', 16)])))
    x = 960 - 360 * s_; car(c, x, 940, 1.2 - .1 * s_, 'hyper', '#C9CEDC', '#6E7690'); WG.tag(c, '$3.8 MILLION', x + 40, 480, clamp((t - K('n058', '38', -.1)) / .4), rot=-4, size=74, hang=(x, 700)) if t > K('n058', '38', -.1) else None
    if t > tb:                                                       # 152 bears stacked in the next bay: 19 columns x 8 rows
        n = int(152 * clamp((t - tb) / 1.3)); 
        for i in range(n): r_, q = i // 13, i % 13; bearimg(c, 1232 + q * 49, 950 - r_ * 46, 56, i)
        led(c, t, tb, 152, (1280, 190, 1790, 340), 1.3, orange=False, unit='', suffix=' BEARS', size=100); [c.drawLine(q, 0, q, 200, st(4, '#C9CEE4')) for q in (1360, 1710)]
@ln('n059', 'a company', 'through', 'name', 'careful', 'company')
def n059(c, t):
    t0 = K('n059', dt=-.1); tc = K('n059', "He's", -.1); ts = K('n059', 'sets', -.1); blurred(c, 6, lambda c: showroom(c, t, dict(x=-150, y=40, zoom=1.3), 12)); c.save(); zoom_c(c, 1 + .07 * ku(t, t0, 5.4), 960, 560); look = math.sin((t - tc) * 4.2) if tc < t < ts else 0
    person(c, t, 'lam', 960, 1150, 1.3, shade=False, rim=RIM_WARM, arms=pose(t, (0, ('push', 'down')), (tc, ('down', 'chin')), (ts, ('hold', 'hold'))), **pick(t, (0, dict(face=.2, eyes='dot', mouth='flat', brow_tilt=.3)), (tc, dict(face=.7 * look, pupil=look, eyes='half', mouth='smirk')), (ts, dict(face=-.1, eyes='happy', mouth='smile', brow=.4))))
    g(c, 260, 780, 1660, 816, '#B98456', '#7A4E30', r=6); g(c, 290, 816, 1630, H, '#6A4126', '#3E2414'); [carkeys(c, 420 + i * 120, 768 - (i % 2) * 10, .8, (-10, 14, -4)[i]) for i in range(3)]
    if t > ts: k = ku(t, ts, .35); c.save(); c.translate(1430, 640 + 420 * (1 - k)); c.rotate(4); shadow(c, -230, -150, 240, 160, 110, 14); g(c, -230, -160, 230, 140, '#FFFDF7', '#F1ECDF', r=4); T(c, 'NEW COMPANY', 0, -92, 48, INK, F_TITLE, 'center'); bars(c, -190, -50, 190, 4); c.restore()
    tag(c, t, K('n059', 'name', -.05), 'NOT IN HIS NAME', 420, 300, -4, 58, t1=ts); c.restore()
@ln('n060', 'crypto administration', 'match', 'Crypto', 'LLC')
def n060(c, t):
    t0 = K('n060', dt=-.1); tl = K('n060', 'LLC', .05); ts = tl + .22; desk_top(c, t); c.save(); zoom_c(c, 1.55 + .15 * ku(t, t0, 2.4), 960, 470); w_, h = 640, 460; card(c, 960, 480, w_, h, -2, '#FFFDF7', '#F1ECDF', r=4); T(c, 'NEW COMPANY FORM', w_ / 2, 66, 42, INK, F_TITLE, 'center'); c.drawLine(40, 90, w_ - 40, 90, PP_(INK, stroke=3)); T(c, 'COMPANY NAME', 44, 138, 26, GREY); c.drawRect(skia.Rect(40, 154, w_ - 40, 244), PP_(INK, stroke=3))
    nm = 'Crypto Administration LLC'; f = skia.Font(F_TYPE, 35); n = int(len(nm) * clamp((t - K('n060', 'Crypto', -.15)) / max(.5, tl - K('n060', 'Crypto', -.15)))); x = w_ / 2 - f.measureText(nm) / 2; c.drawString(nm[:n], x, 212, f, PP_(INK)); (c.drawRect(skia.Rect(x + f.measureText(nm[:n]) + 4, 180, x + f.measureText(nm[:n]) + 18, 216), fp(GOLD)) if n < len(nm) else None); T(c, 'WHAT IT OWNS', 44, 294, 26, GREY); T(c, '30+ cars', 44, 340, 40, INK, F_TYPE); T(c, 'SIGNED', w_ * .56, 294, 26, GREY); squiggle(c, w_ * .56, 350, 200)
    if t > ts: k = 2.2 - 1.2 * ease_out(clamp((t - ts) / .16)); c.save(); c.translate(w_ - 130, 412); c.scale(k, k); stamp(c, 'FILED', 0, 0, rot=-8, size=44); c.restore()
    c.restore(); c.restore()

# ------------------------------------------------------------------ the rental house
@ln('n061', 'another house', 'objwipe', 'another', 'house', pt=(960, 420))
def n061a(c, t):
    t0 = K('n061', dt=-.1); w = clamp((t - t0) / 1.3); place(GATE, c, t, cam2(t, (-100, 30, 1.2), (0, 10, 1.05), t0, t0 + 2.4), lives={'mid': lambda k, tt: gate(k, 0)}, actors=lambda k: person(k, t, 'lam', 250 + 470 * w, 1010, .78, rim='#FFD58A', face=.6, pupil=.8, eyes='dot', mouth='smile', legs=walk_legs(t, 2.6) if w < 1 else None, arms=pose(t, (0, ('down', 'down')), (t0 + 1.35, ('down', 'point')))))
@shot('n061b three million', K('n061', 'It', -.12), 'cut', (K('n061', 'It', -.12), K('n061', '3'), K('n061', 'million')))
def n061b(c, t):
    t0 = K('n061', 'It', -.12); blurred(c, 7, lambda c: place(GATE, c, t, dict(x=0, y=-60, zoom=1.7), skip=('mid',))); u = ku(t, K('n061', '3', -.1), .7); [g(c, x, -20, x + 40, H, '#4A5068', '#1B1D2E', r=8) for x in (50, 230, 1200, 1560, 1800)]; g(c, 0, 90, W, 124, '#3A4058', '#1B1D2E'); x = 560 + 330 * u; fist(c, x - 190, 610, 1.6, 172, sleeve=('#F1EEE8', '#CFCAC2'), skin='#EFCDA6', cuff='#CFCAC2', L=700)
    c.save(); c.translate(x, 560); c.rotate(-4); shadow(c, -250, -130, 260, 170, 120, 18); g(c, -250, -150, 250, 150, '#E8D9B5', '#C9B488', r=6); c.drawPath(P((-250, -150), (0, 30), (250, -150)), st(5, '#A8956A')); text(c, '$3,000,000', 0, 96, 82, INK, F_TYPE, 'center'); c.restore();
    r_ = ku(t, K('n061', 'million', -.1), .5); fist(c, 1560 - 330 * r_, 600, 1.6, 6, sleeve=('#3A3F4A', '#1E2128'), skin='#C99C76', L=700)
@shot('n061c can I see it', K('n061', 'and', -.12), 'cut', (K('n061', 'and', -.12), K('n061', 'asks'), K('n061', 'see')))
def n061c(c, t):
    t0 = K('n061', 'and', -.12); ta = K('n061', 'asks', -.1); tf = K('n061', 'first', -.05); place(GATE, c, t, cam2(t, (-160, 60, 1.75), (-140, 70, 1.95), t0, L1('n061')), lives={'mid': lambda k, tt: gate(k, 0)}, actors=lambda k: person(k, t, 'lam', 700, 1010, .82, rim='#FFD58A', arms=pose(t, (0, ('down', 'point')), (ta, ('gesture', 'point')), (tf, ('shrug', 'shrug'))), **pick(t, (0, dict(face=.6, pupil=.8, eyes='dot', mouth='flat')), (ta, dict(face=.5, pupil=.7, eyes='wide', mouth='open', brow=.7)), (tf, dict(face=.1, eyes='half', mouth='smirk', brow_lift=.5)))))
@ln('n062', 'man aged 55', 'match', 'Bad', 'paper', '55', 'family')
def n062(c, t):
    t0 = K('n062', dt=-.1); t5 = K('n062', '55', -.15); tf = K('n062', 'family', -.1); to = K('n062', 'On', -.1); desk_top(c, t); c.save(); zoom_c(c, 1 + .05 * ku(t, t0, 6), 700, 500); c.translate(0, -30); c.save(); c.translate(600, 510); k_ = ku(t, t0, .35); c.translate(-900 * (1 - k_), 0); c.scale(1.36, 1.36); lease(c, 0, 0, -2)
    for tt, y0 in ((t5, 170), (tf, 282)):
        if t > tt: c.save(); c.rotate(-2); c.drawRect(skia.Rect(-262, y0 - 320 - 2, -262 + 400 * ku(t, tt, .35), y0 - 320 + 46), skia.Paint(Color=col(GOLD_HI_, 120), AntiAlias=True, BlendMode=skia.BlendMode.kMultiply)); c.restore()
    c.restore(); c.restore()
    g(c, 1090, 110, 1810, 900, '#FFFFFF', '#EDEAE2', r=4); c.save(); c.clipRect(skia.Rect(1116, 136, 1784, 800)); g(c, 1116, 136, 1784, 800, '#4A357C', '#1B2250'); glow(c, 1450, 400, 420, '#FFD58A', 80); person(c, t, 'lam', 1450, 1000, 1.25, shade=False, rim=RIM_WARM, arms=pose(t, (0, ('down', 'down')), (t5, ('shrug', 'shrug'))), **pick(t, (0, dict(eyes='dot', mouth='smile')), (K('n062', 'Bad', .1), dict(eyes='dot', mouth='flat', brow=.6)), (t5, dict(eyes='half', mouth='smirk', brow_lift=.5)))); c.restore(); text(c, 'WHO REALLY WANTS IT', 1450, 870, 56, INK, F_TYPE, 'center'); OF.pin(c, 1450, 116)
    popped(c, t, K('n062', 'Bad', -.05), 1000, 250, lambda k: PP.stamp(k, "DON'T VISIT", 0, 0, rot=-9, size=64)) if t < to + .4 else None

# ------------------------------------------------------------------ the clubs
@ln('n063', 'at night the clubs', 'objwipe', 'night', 'clubs', pt=(1450, 460))
def n063(c, t):
    t0 = K('n063', dt=-.1); place(CARIN, c, t, cam2(t, (260, -160, 1.5), (900, -230, 3.4), t0, L1('n063') + .3), skip=('front',), subject=(1300, 420)); r = random.Random(3)
    for i in range(9): x = (r.uniform(0, W) + t * r.uniform(900, 1700) * (1 if i % 2 else -1)) % (W + 700) - 350; y = 820 + i * 22; v = '#FFF3CE' if i % 2 else '#FF5060'; c.drawRoundRect(skia.Rect(x - 170, y, x + 170, y + 7), 4, 4, skia.Paint(AntiAlias=True, Shader=linear(x - 170, 0, x + 170, 0, [col(v, 0), col(v, 220)] if i % 2 else [col(v, 220), col(v, 0)])))
    tag(c, t, K('n063', 'night', -.05), 'LOS ANGELES', 400, 200, -4, 70)
@ln('n064', 'half a million tab', 'flash', 'One', 'night', '569000')
def n064(c, t):
    t0 = K('n064', dt=-.1); blurred(c, 8, lambda c: club(c, t, dict(x=-120, y=60, zoom=1.7), None)); tv = K('n064', '569000', -.6); k = clamp((t - t0) / 1.5); h = 330 + 370 * k; c.save(); zoom_c(c, 1 + .05 * ku(t, t0, 3), 960, 700); g(c, 0, 900, W, H, '#F2EFFF', '#8E88B8'); shadow(c, 640, 150, 1290, 210, 140, 16); v = 569000 * clamp((t - t0) / max(.8, K('n064', '569000', .15) - t0)) ** 1.6
    c.save(); c.clipRect(skia.Rect(0, 196, W, H)); club_receipt(c, 960, 196 + h * .5 - (1 - k) * 40, v, h, 0, 520); c.restore(); g(c, 660, 120, 1260, 214, '#3A4058', '#15182A', r=16); g(c, 690, 184, 1230, 200, '#05060E', '#05060E', r=6); c.drawCircle(1210, 150, 9, fp('#5C9FFF')); c.restore(); sparkler(c, t, 330, 560, 2.2); sparkler(c, t, 1600, 560, 2.2); [g(c, x - 12, 600, x + 12, 920, '#F4C430', '#8A6A1A', r=6) or g(c, x - 44, 700, x + 44, 920, '#F4C430', '#8A6A1A', r=14) for x in (330, 1600)]
@ln('n065', 'twenty-three bears', 'match', '23', 'tab')
def n065(c, t):
    t0 = K('n065', dt=-.1); a = K('n065', '23', -.2); blurred(c, 8, lambda c: club(c, t, dict(x=60, y=0, zoom=1.35), None)); c.save(); zoom_c(c, 1.05 - .05 * ku(t, t0, 2.6))
    for y, n, i0 in ((560, 11, 0), (880, 12, 11)):
        g(c, 60, y, 1860, y + 30, '#F2EFFF', '#8E88B8', r=6); g(c, 60, y + 30, 1860, y + 40, '#FF7AB8', '#B0307A'); lit(c, 960, y + 30, 900, 50, '#FF7AB8')
        for i in range(n): x = 960 + (i - (n - 1) / 2) * 146; k = pk(t, a + (i0 + i) * .045, .2); bearimg(c, x, y + 3, 186 * k, i + i0) if k > .02 else None
        for i in (0, n - 1): sparkler(c, t, 960 + (i - (n - 1) / 2) * 146 + (-60 if i == 0 else 60), y - 210, .9)
    c.restore(); tag(c, t, a + .55, '23 BEARS. ONE TAB.', 960, 230, -3, 84)
@ln('n066', 'he throws designer bags', 'whip', 'throws', 'crowd', 'Tshirts')
def n066a(c, t):
    t0 = K('n066', dt=-.1); th = K('n066', 'throws', .05); t2 = K('n066', 'crowd', .1)
    def act(k):
        person(k, t, 'lam', 690, PLAT + 8, .78, rim='#FF7AB8', arms=pose(t, (0, ('down', 'down')), (t0 + .05, ('hold', 'hat')), (th, ('down', 'cheer')), (t2 - .35, ('hold', 'hat')), (t2, ('down', 'cheer')), d=.2), **pick(t, (0, dict(face=.4, eyes='happy', mouth='smile')), (th, dict(face=.5, eyes='happy', mouth='open', brow=.8, tilt=-6))))
        if t < th: hx, hy = hand_xy(690, PLAT + 8, .78, ('hold', 'hat'), 1); handbag(k, hx + 14, hy - 10, 86, -16)
        for q, v in ((th, 0), (t2, 1)):
            u = (t - q) / 1.7
            if 0 < u < 1: x, y = 790 + 640 * u, 430 - 430 * math.sin(math.pi * min(u * 1.05, 1)) * .55 + 430 * u * u; handbag(k, x, y, 96, 540 * u + 20, ('#F2A0B8', '#B85A7E') if not v else ('#E8C89A', '#9A7040'))
    club(c, t, cam_lerp(t, [(t0, dict(x=-80, y=40, zoom=1.35)), (th + .2, dict(x=0, y=10, zoom=1.2)), (th + 1.8, dict(x=170, y=30, zoom=1.25))]), act)
@shot('n066b partners stop laughing', K('n066', 'ball', .15), 'cut', (K('n066', 'ball', .15), K('n066', 'Some'), K('n066', 'year')))
def n066b(c, t):
    t0 = K('n066', 'ball', .15); u = clamp((t - t0) / .7); blurred(c, 5, lambda c: club(c, t, dict(x=200, y=60, zoom=1.6), None)); c.save(); zoom_c(c, 1 + .06 * ku(t, t0, 3.4)); x, y = 960, 420 + (u - 1) * 600 * (1 - u); lit(c, 960, 420, 520, 90, '#FFE9B8'); handbag(c, x, y, 420, -8 + 40 * (1 - u)); r = random.Random(12)
    for i, (hx, hy, rot, v, sk) in enumerate(((560, 820, 60, '#2E4482', '#D9A47A'), (760, 730, 80, '#7A2E3A', '#8D5A3B'), (1180, 730, 100, '#3A3F56', '#F2D3B5'), (1390, 820, 118, '#5A35A8', '#C99C76'))): w = 14 * math.sin(t * 9 + i); fist(c, hx + (960 - hx) * .12 * u, hy + w - 60 * u, 1.0, rot, sleeve=(v, '#14122C'), skin=sk, cuff=None, L=520)
    c.restore(); tag(c, t, K('n066', 'more', -.1), "MORE THAN A YEAR'S RENT", 1390, 210, 4, 58, hang=(1090, 330))
@ln('n067', 'four million burned', 'through', 'three', 'burn', '4', pt=(1430, 380))
def n067(c, t):
    t0 = K('n067', dt=-.1); tv = K('n067', 'burn', -.1); cam = club(c, t, cam2(t, (300, -60, 1.2), (420, -200, 1.62), t0, tv + 1), None); 
    cam = dict(cam2(t, (300, -60, 1.2), (420, -200, 1.62), t0, tv + 1)); z = 1 + (cam['zoom'] - 1) * .5; x0, y0 = to_screen(1000, 150, cam, .5); x1, y1 = to_screen(1860, 560, cam, .5); g(c, x0, y0, x1, y1, '#0E0C2A', '#1A1246', r=8); c.drawRoundRect(skia.Rect(x0 + 8, y0 + 8, x1 - 8, y1 - 8), 8, 8, st(5, '#D04AA8')); text(c, 'LA CLUBS, SO FAR', (x0 + x1) / 2, y0 + 92, 60, '#FF9AC8', align='center'); led(c, t, tv, 4e6, (x0 + 40, y0 + 130, x1 - 40, y1 - 40), K('n067', 'LA') - tv, size=130, panel=False)
    c.save(); g(c, 0, 880, 760, H, '#F2EFFF', '#8E88B8', r=8); a = K('n067', 'three', -.2); n = 23
    for i in range(n):
        u = clamp((t - a - i * .07) / .16)
        if u > 0: d = 19 + i; mon, day = ('AUGUST', d) if d <= 31 else ('SEPTEMBER', d - 31); r = random.Random(i); c.save(); c.translate(400 + r.uniform(-26, 26), 640 - i * 3 - 700 * (1 - ease_out(u))); c.scale(.92, .92); PP.calendar_page(c, 0, 0, r.uniform(-7, 7), mon if mon != 'SEPTEMBER' else 'SEPT', str(day), '2024'); c.restore()
    c.restore()

# ------------------------------------------------------------------ his own people worry
P1, P2 = dict(CAST['caller'], headset=False, suit='#23273A', suit_d='#12142A'), dict(CAST['caller3'], headset=False)
@ln('n068', 'partners on the balcony', 'cut', 'people', 'see')
def n068(c, t):
    t0 = K('n068', dt=-.1); td = K('n068', 'where', -.1); g(c, 0, 0, W, H, '#241A4E', '#0E0C2A'); c.save(); [glow(c, x, 180 + 60 * math.sin(t + i), 420, v, 90) for i, (x, v) in enumerate(((240, '#FF7AB8'), (960, '#8A7CFF'), (1680, '#5C9FFF')))]; [c.drawPath(P((x - 10, 0), (x + 10, 0), (x + 300 * math.sin(t * .8 + x), H), (x + 300 * math.sin(t * .8 + x) - 240, H)), fp('#D9C6FF', 24, blur=8)) for x in (300, 900, 1500)]; g(c, 0, 90, W, 120, '#4A3A86', '#2A1E5A'); c.restore(); z = 1 + .08 * ku(t, t0, 3); c.save(); zoom_c(c, z, 960, 480)
    dn = t > td; person(c, t, P1, 690, 1130, 1.3, 1, shade=False, rim='#FF7AB8', arms=pose(t, (0, ('down', 'down')), (td + .2, ('down', 'chin'))), **pick(t, (0, dict(face=.6, pupil=.9, eyes='dot', mouth='flat')), (td, dict(face=.15, pupil=.1, eyes='half', mouth='frown', brow_tilt=-.6, tilt=4)))); person(c, t, P2, 1240, 1130, 1.3, 2, shade=False, rim='#5C9FFF', arms=pose(t, (0, ('down', 'down')), (td + .3, ('hold', 'down'))), **pick(t, (0, dict(face=-.6, pupil=-.9, eyes='dot', mouth='flat')), (td + .15, dict(face=-.2, eyes='wide', mouth='wavy', brow=.5, brow_tilt=-.7))))
    g(c, -100, 740, 2020, 768, '#F2D27A', '#A67F40', r=8); [g(c, x, 768, x + 12, 1000, '#C9A040', '#6A4E1C') for x in range(-80, 2020, 70)]; g(c, -100, 990, 2020, H + 60, '#4A3A86', '#241A4E'); c.restore()
@ln('n069', 'a text from the car', 'whip', 'September', 'texts')
def n069(c, t):
    t0 = K('n069', dt=-.1); place(CARIN, c, t, cam2(t, (0, 0, 1.0), (60, 60, 1.18), t0, L1('n069') + .2)); y = 1000 - 280 * ku(t, K('n069', 'guys', -.6), .5); tx = K('n069', 'texts', -.15); c.save(); c.translate(1300, y - 60); c.rotate(-5); shadow(c, -150, -250, 170, 260, 120, 20, 30); g(c, -150, -270, 150, 270, '#23273A', '#0E1020', r=34); g(c, -134, -254, 134, 254, '#EEF2FA', '#D3DCEC', r=26); lit(c, 0, -40, 380, 90, '#BFD9FF'); text(c, 'PARTNER', 0, -206, 40, '#5A6480', align='center'); g(c, -114, -160, 96, -60, '#FFFFFF', '#F4F6FB', r=20); [c.drawCircle(-66 + i * 44, -110 - 8 * max(0, math.sin(t * 7 - i)), 11, fp('#8A92AC')) for i in range(3)]; [g(c, -120 + i * 25, 130 + j * 34, -100 + i * 25, 158 + j * 34, '#FFFFFF', '#C9D0E0', r=5) for i in range(10) for j in range(3)]; c.restore()
    b = [6 * max(0, math.sin(t * 13 + q)) for q in (0, 2)] if t > tx - .3 else (0, 0); fist(c, 1160, y + 110 + b[0], 1.15, 152, sleeve=('#4A4F63', '#2A2E3C'), skin='#E2B48C', cuff='#343848', L=700); fist(c, 1440, y + 100 + b[1], 1.15, 28, sleeve=('#4A4F63', '#2A2E3C'), skin='#E2B48C', cuff='#343848', L=700); dtag(c, t, K('n069', 'September', -.05), 'SEPT 6, 2024')
def thread(c, t, z, cy, u1, u2): g(c, 0, 0, W, H, '#1B2046', '#0B1230'); glow(c, 960, 500, 900, '#5C74D0', 70); [c.drawCircle(((i * 311 + t * 14) % 2100) - 90, 180 + (i * 197) % 760, 46 + (i % 4) * 22, fp(('#FF7AB8', '#8A7CFF', '#FFC060')[i % 3], 24, blur=12)) for i in range(14)]; c.save(); zoom_c(c, z, 960, cy); text_thread(c, 960, 520, u1, u2); c.restore()
@ln('n070', 'a huge chance', 'through', 'Malone', 'huge', 'caught', pt=(1300, 640))
def n070(c, t): t0 = K('n070', dt=-.1); thread(c, t, 1.35 + .3 * ku(t, K('n070', 'a', -.1), 1.6), 330, clamp((t - t0 - .15) / .35), 0)
@ln('n071', 'simmer down', 'cut', 'hopes', 'simmer')
def n071(c, t): t0 = K('n071', dt=-.1); thread(c, t, 1.65 - .1 * ku(t, t0, 2.2), 330 + 360 * ku(t, t0, .4), 1, clamp((t - K('n071', 'hopes', -.1)) / .35))
@ln('n072', 'he does not', 'whip')
def n072a(c, t):
    t0 = K('n072', dt=-.1); place(CARIN, c, t, dict(x=80, y=-60, zoom=1.35), lives={'back': lambda k, tt: (lambda x: (car(k, x, 650, .5, 'super', '#F4C430', '#A8801A', refl=False, riders=(-60,)), [k.drawLine(x - 260 - q * 40, 560 + q * 26, x - 420 - q * 60, 560 + q * 26, st(5, '#FFE9B8', 130)) for q in range(4)]))(200 + 1900 * clamp((t - t0) / 1.0))})
@shot('n072b jet to miami', K('n072', 'simmer', -.1), 'cut', (K('n072', 'simmer', -.1), K('n072', 'down')))
def n072b(c, t):
    t0 = K('n072', 'simmer', -.1); u = clamp((t - t0) / 1.2); place(RUNWAY, c, t, cam2(t, (0, 20, 1.15), (40, 40, 1.3), t0, t0 + 1.4), actors=lambda k: (person(k, t, 'lam', 1030 - 40 * u, 806 + 132 * u, .62, rim='#FFD58A', face=.2, eyes='happy', mouth='open', brow=.7, arms=('cheer', 'cheer'), legs=walk_legs(t, 3)), [folk(k, 620 + i * 90 - 60 * u, 950 + (i % 2) * 16, 330, (2, 6, 8)[i], 255, '#141838') for i in range(3)])); tag(c, t, t0 + .1, 'NEXT STOP: MIAMI', 480, 230, -4, 68)
@ln('n073', 'detective: the spotlight', 'match', 'hid', 'spending', 'spotlight')
def n073(c, t):
    t0 = K('n073', dt=-.1); ts = K('n073', 'spending', -.15); on = ku(t, ts, .2); fl = 1 - .35 * math.exp(-8 * max(0, t - ts)) * abs(math.sin(t * 50)); g(c, 0, 0, W, 760, '#141A3E', '#1E2654'); g(c, 0, 760, W, H, '#262C58', '#0E1230'); c.save(); zoom_c(c, 1 + .06 * ku(t, t0, 4), 1100, 560)
    duffel(c, 300, 960, 330, 0, 0); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', 80))
    if on: c.drawPath(P((1290, -20), (1450, -20), (1900, 990), (860, 990)), sp(linear(0, 0, 0, 990, [col('#FFF3CE', int(200 * on * fl)), col('#FFF3CE', int(60 * on))]))); c.drawOval(skia.Rect(840, 900, 1910, 1050), fp('#FFF3CE', int(110 * on), blur=16))
    g(c, 1280, -30, 1460, 40, '#3A4058', '#15182A', r=14); a = int(70 + 185 * on); fade(c, a / 255); car(c, 1430, 930, .84, 'super', '#C8102E', '#6A0A1C', refl=False, lights=on > .5); handbag(c, 1040, 960, 120, -4); handbag(c, 1150, 975, 110, 6, ('#E8C89A', '#9A7040')); c.restore()
    if on: c.save(); c.translate(1500, 420); c.scale(.62, .62); club_receipt(c, 0, 0, 569000, 860, 4); c.restore(); c.drawLine(1500, 40, 1500, 160, st(3, '#C9CEE4'))
    det(c, t, 660, 1010, .98, ['n073'], 'suspicious', arms=pose(t, (0, ('point', 'down')), (ts, ('down', 'point'))), rim='#FFE9B8' if on else RIM_NIGHT, face=-.5 if t < ts else .5, pupil=-.7 if t < ts else .8); c.restore(); tag(c, t, K('n073', 'hid', -.05), 'THE MONEY: HIDDEN', 270, 770, -4, 44); tag(c, t, K('n073', 'spotlight', -.2), 'THE SPENDING: LIT UP', 1010, 330, 3, 50)
