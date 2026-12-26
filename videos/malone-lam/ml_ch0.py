"""HOOK (n001-n006): the bear is cut open -> the crew mails it -> a phone call -> the ringleader -> 30 cars, a watch, handcuffs -> the detective opens the case."""
from ml_kit import *                                             # noqa: F401,F403

# n001 the bear on the desk: the blade is already in the seam; cash pushes out
T1 = 0.0
@shot('n001 bear cut open', T1, beats=(0.0, .5, K('n001', 'has'), K('n001', '25000', .05), K('n001', 'inside')))
def n001(c, t):
    t_open = K('n001', '25000', -.12); cut = clamp(.3 + .7 * t / max(.3, t_open)); z = 1.62 + .16 * ku(t, 0, 2.6)
    c.save(); zoom_c(c, z, 900, 640); cam = dict(x=40, y=95, zoom=1.42)
    blurred(c, 2.2, lambda c: office(c, t, cam, actors=lambda k: person(k, t, DET, 1230, 1015, 1.0, hat=True, rim=RIM_NIGHT, arms=('hold', 'down'), mouth=talking(t, ['n001']) or 'flat', **emo('suspicious', face=-.6, pupil=-.9))))
    fx = -620 * (1 - ku(t, .35, .35)); g(c, 640 + fx, 752, 1130 + fx, 764, '#E2C285', '#B8924E', r=3); g(c, 660 + fx, 744, 1110 + fx, 754, '#F6EFE2', '#D9CFBC', r=2)                      # the case file lies under the bear
    if t < t_open: tx, ty = bear_cut(c, 880, 752, 300, cut)
    else:
        k = ku(t, t_open, .3); plush(c, 880, 752, 300, state='open', open_k=.5 + .5 * k, cash=.45 + .55 * ku(t, t_open, .5)); tx, ty = 907, 708
        for i, (dx, tt, r_) in enumerate(((128, 'inside', -5), (138, 'inside', 4))): u = ku(t, K('n001', tt, -.05 + i * .12), .3); bill(c, 940 + (dx - 60) * u, 700 + (38 - i * 14) * u * u - 40 * math.sin(math.pi * u), 88, r_ * u, thick=8) if u > .02 else None
    away = ku(t, t_open + .1, .35); bx, by = tx + 420 * away, ty - 40 * away; blade(c, bx, by, .5, 2 + 4 * math.sin(t * 16) * (1 - away)); fist(c, bx + 112, by - 4, .52, 4, skin=DET['skin'])
    c.restore()
    tag(c, t, K('n001', '25000', .1), '$25,000', 560, 400, -5, 74)

# n002 the bundle tips into a shipping box; the box closes; the number on the box
@ln('n002', 'mailed it', 'match', 'mailed')
def n002(c, t): packed(c, t, 1 + .07 * ku(t, K('n002', dt=-.1), 2), 700)
@shot('n002b the number', K('n002', 'just', .12), 'cut', (K('n002', 'just', .12), K('n002', '245')))
def n002b(c, t): packed(c, t, 1.5 + .12 * ku(t, K('n002', 'just'), 2), 690)
def packed(c, t, z, cy):
    t0 = K('n002', dt=-.1); t_shut = K('n002', 'just', -.15); c.save(); zoom_c(c, z, 960, cy)
    blurred(c, 5, lambda c: place(PACK, c, t, dict(x=-260, y=20, zoom=1.35), actors=lambda k: person(k, t, 'cashguy', 700, 985, 1.02, rim='#FFF1CC', face=.5, pupil=.8, mouth='smirk', arms=('down', 'push'))))
    g(c, 0, 850, W, H, '#C98F5C', '#7E5230'); g(c, 0, 850, W, 862, '#E0AC78', '#C98F5C'); shut = ku(t, t_shut, .3)
    if shut < .5:
        fall = clamp((t - t0) / .45); c.save(); c.clipRect(skia.Rect(-400, -600, 2400, 560)); bearimg(c, 830, 700, 330, 0, rot=-5); [bill(c, 1040 + i * 70, 560 + i * 6, 210, -12 + i * 16, thick=16) for i in range(2)]; c.restore()
        box(c, 960, 930, 900, 400, open_=True, label=False)
        if fall < 1: bill(c, 1120, -120 + 640 * fall * fall, 230, 30 - 60 * fall, thick=18)
    else: box(c, 960, 930, 900, 400, open_=False, label=False); g(c, 560, 548, 700, 600, '#FBF7EE', '#DDD5C4', r=3); text(c, 'FRAGILE', 630, 588, 34, '#A0202E', align='center')
    led(c, t, K('n002', '245', -.4), 245e6, (560, 610, 1360, 800), .55, size=120); c.restore()

# n003 with a phone call
@ln('n003', 'phone call', 'objwipe', 'phone', pt=(1000, 640))
def n003(c, t):
    t0 = K('n003', dt=-.1); place(KITCHEN, c, t, cam2(t, (330, 250, 2.1), (350, 262, 2.45), t0, t0 + 1.8), lives={'table': lambda k, tt: (laptop2(k, tt), ring(k, tt))}, subject=(1200, 700))
    typed(c, 'WITH A PHONE CALL.', t, K('n003', 'With'), .7, y=190, size=84, gold_words=('PHONE', 'CALL.'))

# n004 the ringleader
def club(c, t, cam, actors, bottles=True, **kw):
    place(CLUB, c, t, cam, lives={'back': lambda c, t: beams(c, t), 'table': (lambda c, t: (sparkler(c, t, 292, 590), sparkler(c, t, 532, 590))) if bottles else (lambda c, t: None), 'front': crowd}, actors=actors, **kw)
@ln('n004', 'ringleader', 'through', 'guy', 'running', pt=(960, 600))
def n004(c, t):
    t0 = K('n004', dt=-.1); w = ku(t, t0, .8); x = 560 + 210 * w
    def act(k): person(k, t, 'lam', x, PLAT + 8, .78, rim='#FF7AB8', face=.35, legs=walk_legs(t, 2.6) if w < .97 else None, arms=pose(t, (0, ('down', 'down')), (K('n004', 'guy', .15), ('down', 'present')), (K('n004', '20', .1), ('present', 'present'))), **pick(t, (0, dict(eyes='dot', mouth='flat', brow=.2)), (K('n004', 'guy', .1), dict(eyes='half', mouth='smirk', brow=.3, brow_lift=.5))))
    te = K('n004', 'An', -.1); club(c, t, cam2(t, (-120, 10, 1.25), (-60, 40, 1.45), t0, t0 + 2.6) if t < te else cam2(t, (-90, 60, 2.0), (-80, 66, 2.15), te, te + 1.6), act)
    tag(c, t, K('n004', 'running', -.05), '20 YEARS OLD', 1330, 330, 4, 70, t1=te - .25); tag(c, t, K('n004', 'eighth', -.05), 'LEFT SCHOOL IN 8TH GRADE', 1420, 330, -3, 54)
    name_tag(c, t, K('n004', 'guy', -.05), 'Ringleader, pleaded guilty 2026')

@shot('n004b dropout', K('n004', 'An', -.1), 'cut', (K('n004', 'An', -.1), K('n004', 'eighth')))
def n004b(c, t): n004(c, t)

# n005 three quick pictures: cars, a watch, handcuffs on day 31
@ln('n005', 'thirty cars', 'whip', 'buy', '30')
def n005a(c, t):
    t0 = K('n005', dt=-.1); n = 2 + 10 * clamp((t - t0) / 1.5); place(SHOWROOM, c, t, cam2(t, (-190, 60, 1.35), (130, 20, 1.12), t0, t0 + 2.2), lives={'floor': lambda k, tt: lineup(k, tt, n)})
    tag(c, t, K('n005', '30', -.05), '30+ CARS', 960, 250, -3, 84)
@shot('n005b watch', K('n005', 'A', -.12), 'cut', (K('n005', 'A', -.12), K('n005', '2')))
def n005b(c, t):
    t0 = K('n005', 'A', -.12); desk_top(c, t); c.save(); zoom_c(c, 1 + .1 * ku(t, t0, 2)); k = ease_out(clamp((t - t0) / .25)); c.save(); c.translate(860, 520 - 260 * (1 - k)); c.scale(2.05 + .5 * (1 - k), 2.05 + .5 * (1 - k)); c.rotate(-14); shadow(c, -60, -160, 70, 190, 130, 18); PB.watch(c, 0, 0, 1, t); c.restore(); carkeys(c, 1500, 800, 1.7, 14); carkeys(c, 1300, 850, 1.5, -20); c.restore()
    tag(c, t, K('n005', '2', -.05), '$2 MILLION', 1370, 380, 5, 84, hang=(1070, 470))
@shot('n005c handcuffs', K('n005', 'And', -.12), 'cut', (K('n005', 'And', -.12), K('n005', 'handcuffs'), K('n005', '31')))
def n005c(c, t):
    t0 = K('n005', 'And', -.12); tc = K('n005', 'handcuffs', .05); desk_top(c, t, .5); zoom = 1.18 - .1 * ku(t, t0, 2.6); c.save(); zoom_c(c, zoom); carkeys(c, 540, 690, 2.0, -14); c.save(); c.translate(1010, 700); c.rotate(-60); c.scale(1.1, 1.1); shadow(c, -50, -160, 60, 180, 120, 16); PB.watch(c, 0, 0, 1, t); c.restore()
    dr = ease_out(clamp((t - tc + .25) / .28))
    if dr > 0: c.save(); c.translate(780, 640 - 500 * (1 - dr)); shadow(c, -300, -60, 310, 140, int(120 * dr), 22, 90); EP.handcuffs(c, 0, 0, 1.25, ku(t, tc, .2), -8); c.restore()
    for x, v, ph in ((0, '#FF3040', 0), (W, '#4A7BFF', 3.14)): glow(c, x, 300, 900, v, int(120 * ku(t, tc - .3, .4) * (.5 + .5 * math.sin(t * 9 + ph))))
    popped(c, t, K('n005', '31', -.1), 1440, 440, lambda k: day_card(k, 0, 0, 31, 'SEPT 18', 1.55, 5, True)); c.restore()

# n006 the detective opens the case
@ln('n006', 'detective opens the case', 'through', 'So', 'go', 'follow', 'money', pt=(780, 560))
def n006(c, t):
    t0 = K('n006', dt=-.1); up = ku(t, K('n006', '245', -.2), .4); tf = K('n006', 'follow', -.15); cam = cam2(t, (60, 40, 1.5), (0, 10, 1.14), t0, t0 + 2.6)
    act = lambda k: det(k, t, 1060, 1015, 1.0, ['n006'], 'suspicious' if t < tf else 'case closed', arms=pose(t, (0, ('present', 'down')), (tf, ('point', 'hold'))), rim=RIM_WARM, rest='smirk', face=-.35 if t < tf else -.1, pupil=-.7)
    office(c, t, cam, actors=act, desk=lambda k: (plush(k, 880, DESK_Y + 4, 170, rot=-70 * (1 - up) if up < 1 else 0, state='open'), bill(k, 985, DESK_Y - 4, 62, -4, thick=8), bill(k, 990, DESK_Y - 16, 62, 5, thick=8)))
    typed(c, "LET'S FOLLOW THE MONEY.", t, tf, 1.0, y=130, size=78, gold_words=('MONEY.',))
