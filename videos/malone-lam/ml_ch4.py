"""EXHIBIT 4: OFF THE DOCK (n074-n098): one careless sign-up, the son talks, day 31 on the dock, the jail call, the plea, the tow trucks."""
from ml_kit import *                                             # noqa: F401,F403
from ml_ch0 import club
from ml_ch2 import lens
from ml_ch3 import showroom
chapter('n074', 4, 'Off the Dock')
SON = dict(CAST['caller2'], headset=False, hair='tousled', hair_col='#3A2A1E', suit='#6E7690', suit_d='#4E5670')              # generic crew role: never named, never tagged, no real person's face
AG1, AG2 = CAST['agent'], dict(CAST['inspector'], outfit='suit', suit='#2A3350', suit_d='#1B2238', tie='#7A2E3A', lanyard=None)
JUDGE = dict(CAST['judge'], hair='bob', hair_col='#4A3A34')      # generic judge in the locked robe look
JAILED = dict({k: v for k, v in LAM.items() if k not in ('chain', 'watch')}, suit='#8A92AC', suit_d='#69708A', outfit='sweater', shirt='#D9DCE4', pants='#69708A')

# ------------------------------------------------------------------ n074-n076 the tiny mistake
def logtable(c, t, r_, hot=0.0):
    x0, y0, x1, y1 = r_; g(c, x0, y0, x1, y1, '#101A44', '#0B1230'); g(c, x0, y0, x1, y0 + 60, '#2B4A7A', '#1E3157'); text(c, 'SIGN-UP LOG', x0 + 30, y0 + 44, 38, '#FFFFFF'); r = random.Random(4)
    for j in range(15):
        y = y0 + 84 + j * 44; [c.drawRoundRect(skia.Rect(x0 + 30 + q * 300, y, x0 + 30 + q * 300 + r.uniform(120, 250), y + 20), 6, 6, fp('#FF6070' if j == 9 and hot else '#5C74D0', 255 if j == 9 and hot else 150)) for q in range(int((x1 - x0) // 300))]
@ln('n074', 'their other weak spot', 'objwipe', 'other', 'tiny', pt=(1370, 480))
def n074(c, t):
    t0 = K('n074', dt=-.1); a = t0 + .7; b = K('n074', 'tiny', -.1); R_ = (260, 110, 1660, 850); u = ku(t, a, b - a); c.save(); zoom_c(c, 1 + .25 * ku(t, b - .1, .7), 1080, 610); g(c, 0, 0, W, H, '#23305E', '#0B1230'); big_monitor(c, R_, lambda k: logtable(k, t, R_, t > b), t); x, y = 420 + 660 * u, 230 + 380 * u + 40 * math.sin(u * 6); c.save(); p = skia.Path(); p.addCircle(x, y, 150); c.clipPath(p, doAntiAlias=True); zoom_c(c, 1.7, x, y); logtable(c, t, R_, t > b - .15); c.restore(); lens(c, x, y, 150); c.restore()
@ln('n075', 'thirty million account', 'through', 'opens', '30', pt=(1080, 610))
def n075a(c, t):
    t0 = K('n075', dt=-.1); R_ = (190, 150, 1210, 760); g(c, 0, 0, W, H, '#2E3770', '#171C44'); glow(c, 700, 450, 900, '#BFD9FF', 50); c.save(); zoom_c(c, 1 + .06 * ku(t, t0, 4), 700, 460); k2 = clamp((t - K('n075', 'opens', -.1)) / .9)
    big_monitor(c, R_, lambda k: (g(k, *R_, '#EAF2FF', '#C9D8F0'), g(k, 190, 150, 1210, 226, '#2B4A7A', '#1E3157'), text(k, 'OPEN A NEW ACCOUNT', 700, 206, 50, '#FFFFFF', align='center'), [g(k, 270, 270 + j * 96, 1130, 338 + j * 96, '#FFFFFF', '#F2F5FB', r=10) or (k.drawRect(skia.Rect(294, 292 + j * 96, 294 + 420 * clamp(k2 * 3 - j), 316 + j * 96), fp('#14161F'))) for j in range(2)], led(k, t, K('n075', '30', -.35), 30e6, (300, 480, 1100, 660), .7, size=110) if t > K('n075', '30', -.35) else None), t)
    person(c, t, dict(CAST['caller3'], headset=False), 1560, 1170, 1.25, 3, shade=False, rim='#BFD9FF', face=-.55, pupil=-.8, eyes='happy' if t > K('n075', '30') else 'dot', mouth='smile', brow=.4, arms=(('hold', 'push', .5 + .5 * math.sin(t * 6)), 'down')); c.restore()
@shot('n075b forgets to hide', K('n075', 'Prosecutors', -.12), 'cut', (K('n075', 'Prosecutors', -.12), K('n075', 'forgets'), K('n075', 'internet')))
def n075b(c, t):
    t0 = K('n075', 'Prosecutors', -.12); tf = K('n075', 'forgets', -.1); ti = K('n075', 'internet', -.1); g(c, 0, 0, W, H, '#DCE8FA', '#A9C0E4'); g(c, 0, 0, W, 120, '#2B4A7A', '#1E3157'); text(c, 'NEW ACCOUNT', 960, 84, 62, '#FFFFFF', align='center'); c.save(); zoom_c(c, 1 + .1 * ku(t, t0, 4), 960, 560); g(c, 330, 230, 1590, 420, '#FFFFFF', '#F2F5FB', r=20); text(c, 'HIDE MY ADDRESS', 400, 350, 80, INK); on = .04; g(c, 1290, 280, 1510, 372, '#C9CEDC', '#A9B0C6', r=46); c.drawCircle(1338, 326, 38, fp('#FFFFFF')); text(c, 'OFF', 1424, 346, 52, '#5A6480', align='center')
    if t > tf: p = skia.Path(); p.addArc(skia.Rect(1250, 236, 1550, 416), 200, 359 * ku(t, tf, .4)); c.drawPath(p, st(12, RED))
    k = pk(t, ti, .3)
    if k > .02: c.save(); c.translate(960, 660); c.scale(k, k); glow(c, 0, 0, 330, '#FF6070', int(130 + 60 * math.sin(t * 7))); c.drawPath(P((-130, -10), (0, -130), (130, -10)), fp(RED)); g(c, -96, -20, 96, 120, '#FFFFFF', '#E6ECF8', r=6); g(c, -24, 40, 24, 120, RED, '#8A0A1E', r=4); [g(c, x, 4, x + 40, 40, '#FFC060', '#E08A2A', r=3) for x in (-74, 34)]; c.restore()
    c.restore(); tag(c, t, t0 + .1, 'PROSECUTORS SAY', 330, 180, -3, 46)
@ln('n076', 'to his front door', 'through', 'follow', 'rental', '47500', pt=(960, 660))
def n076a(c, t):
    t0 = K('n076', dt=-.1); g(c, 0, 0, W, H, '#1A2656', '#0B1230'); c.save(); zoom_c(c, 1 + 1.3 * ku(t, t0 + .3, 1.6), 1330, 400); r = random.Random(9)
    for i in range(14):
        for j in range(9): x, y = -120 + i * 160 + (j % 2) * 30, -60 + j * 136; v = '#2B3A7E' if (i * 7 + j * 3) % 5 else '#2E5A4A'; g(c, x, y, x + 136, y + 112, v, v, r=8); [c.drawRect(skia.Rect(x + 12 + q * 32, y + 14 + z * 46, x + 34 + q * 32, y + 46 + z * 46), fp('#4A5CA8')) for q in range(4) for z in range(2)] if v == '#2B3A7E' else None
    pts = [(200, 900), (200, 740), (518, 740), (518, 604), (990, 604), (990, 468), (1330, 468), (1330, 410)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; m = skia.PathMeasure(p, False); q = skia.Path(); m.getSegment(0, m.getLength() * ku(t, t0, 1.5), q, True); c.drawPath(q, st(26, '#FF6070', 60)); c.drawPath(q, st(11, '#FF6070')); c.drawCircle(1330, 392, 30, fp(RED)); c.drawPath(P((1300, 392), (1330, 362), (1360, 392)), fp('#FFFFFF')); g(c, 1310, 390, 1350, 412, '#FFFFFF', '#FFFFFF'); c.restore()
@shot('n076b rental house', K('n076', 'rental', -.15), 'objwipe', (K('n076', 'rental', -.15), K('n076', '47500')), pt=(1330, 400))
def n076b(c, t): t0 = K('n076', 'rental', -.15); place(PORCH2, c, t, cam2(t, (0, -40, 1.0), (-10, -20, 1.18), t0, L1('n076') + .2)); tag(c, t, K('n076', '47500', -.1), '$47,500 A MONTH', 1370, 560, 4, 70, hang=(1010, 520))

# ------------------------------------------------------------------ n077-n081 the son
@ln('n077', 'the FBI knocks', 'whip', 'September', 'FBI', 'knocks', 'son')
def n077(c, t):
    t0 = K('n077', dt=-.1); tk = K('n077', 'knocks', -.1); to = K('n077', "It's", -.25); o = ku(t, to, .5); kn = 10 * abs(math.sin((t - tk) * 11)) if tk < t < tk + .9 else 0; tw = K('n077', 'son', -.1)
    def inside(k): k.drawRect(skia.Rect(1046, 420, 1200, 432), fp('#7E5230')); k.drawLine(1180, 432, 1180, 470, st(5, '#C9CEDC')); keys(k, 1190, 500, .62, 80); person(k, t, SON, 1110, 880, .84, rim=None, shade=False, eyes='wide', mouth='flat' if t < tw else 'wavy', brow=.7, brow_tilt=-.5, arms=('down', 'down'))
    place(HALL, c, t, cam_lerp(t, [(t0, dict(x=-120, y=-20, zoom=1.0)), (tk, dict(x=0, y=20, zoom=1.15)), (to, dict(x=20, y=20, zoom=1.2)), (L1('n077') + .2, dict(x=120, y=0, zoom=1.42))]), lives={'back': lambda k, tt: hall_door(k, o, inside)}, actors=lambda k: (person(k, t, AG2, 440, 1000, .92, 2, rim='#FFD58A', face=.5, pupil=.8, mouth='flat', arms=('down', 'down')), person(k, t, AG1, 760, 1010, .95, 1, rim='#FFD58A', face=.5, pupil=.8, mouth='flat' if t < tk else murmur(t, 1), eyes='dot', arms=pose(t, (0, ('down', 'down')), (tk - .2, ('down', 'point')), (to, ('down', 'present')))), badge(k, *hand_xy(760, 1010, .95, ('down', 'present'), 1)) if t > to + .2 else None))
    dtag(c, t, K('n077', 'September', -.05), 'SEPT 9, 2024'); tag(c, t, K('n077', 'FBI', -.05), 'FBI', 800, 210, -4, 74, t1=to); tag(c, t, K('n077', 'New', -.1), 'NEW JERSEY', 330, 210, 3, 54, t1=to)
def badge(k, x, y): g(k, x - 30, y - 44, x + 30, y + 8, '#23273A', '#0E1020', r=6); k.drawPath(P((x, y - 38), (x + 18, y - 30), (x + 14, y - 10), (x, y + 2), (x - 14, y - 10), (x - 18, y - 30)), fp('#D9B36A'))
@ln('n078', 'thirty-seven million found', 'match', '37', 'stolen')
def n078(c, t):
    t0 = K('n078', dt=-.1); tm = K('n078', '37', -.35); place(EVIDENCE, c, t, cam2(t, (0, 60, 1.2), (0, 80, 1.42), t0, L1('n078') + .2), lives={'front': lambda k, tt: ev_bag(k, 960, 868, 720, 470, lambda q: (g(q, 690, 470, 1230, 790, '#23273A', '#0E1020', r=14), g(q, 708, 488, 1212, 772, '#14213D', '#0B1230', r=5), text(q, 'STOLEN CRYPTO', 960, 552, 48, '#FFFFFF', align='center'), led(q, t, tm, 37e6, (724, 580, 1196, 740), .7, orange=False, size=90) if t > tm else None, g(q, 650, 790, 1270, 826, '#C9CEDC', '#7E86A0', r=8)))})
def laundry_room(c, t, cam, open_k, act, cash=True): place(LAUNDRY, c, t, cam, lives={'floor': lambda k, tt: (laundry(k, 860, 960, 1.3, open_k, cash and open_k > .1), dryer(k, 1390, 960, 1.3), basket(k, 1770, 985, 1.1))}, actors=act)
@ln('n079', 'cash in the laundry', 'cut', 'parents', 'stashed', '500000', 'laundry')
def n079(c, t):
    t0 = K('n079', dt=-.1); to = K('n079', '500000', -.5); tl = K('n079', 'In', -.1); o = ku(t, to, .5); laundry_room(c, t, cam_lerp(t, [(t0, dict(x=-60, y=0, zoom=1.0)), (to, dict(x=-60, y=60, zoom=1.2)), (tl + .2, dict(x=-150, y=110, zoom=1.42))]), o, lambda k: person(k, t, AG1, 330, 1015, .95, 1, rim='#FFF1CC', arms=pose(t, (0, ('down', 'down')), (to - .3, ('down', 'push')), (tl, ('down', 'present'))), **pick(t, (0, dict(face=.5, pupil=.8, eyes='dot', mouth='flat')), (to + .3, dict(face=.6, pupil=.9, eyes='wide', mouth='o', brow=.8))))); tag(c, t, K('n079', 'parents', -.05), "HIS PARENTS' HOUSE", 480, 150, -3, 52, t1=to); tag(c, t, K('n079', '500000', -.05), '$500,000', 1420, 260, 4, 80)
@ln('n080', 'actual money laundering', 'cut', 'Actual')
def n080(c, t):
    t0 = K('n080', dt=-.1); a = t0 + .55; look = lambda s: dict(face=s * .5, pupil=s * .8, eyes='half', mouth='flat', brow_lift=.5) ; laundry_room(c, t, dict(x=-30, y=30, zoom=1.08 + .03 * ku(t, t0, 2)), 1, lambda k: (person(k, t, AG1, 330, 1015, .95, 1, rim='#FFF1CC', arms=('down', 'down'), **look(1)), person(k, t, AG2, 1230, 1015, .95, 2, rim='#FFF1CC', arms=pose(t, (0, ('down', 'down')), (a, ('down', 'shrug'))), **look(-1)))); typed(c, 'ACTUAL MONEY LAUNDERING.', t, t0 + .1, .8, y=140, size=76, gold_words=('ACTUAL', 'LAUNDERING.'))
@ln('n081', 'he talks', 'objwipe', 'cooperate', 'FBI', 'inside', pt=(840, 640))
def n081(c, t):
    t0 = K('n081', dt=-.1); tc = K('n081', 'cooperate', -.1); place(INTERVIEW, c, t, cam2(t, (-40, 0, 1.05), (20, 50, 1.4), t0, L1('n081') + .2), lives={'front': lambda k, tt: (recorder(k, tt, 960, 802, 1.15, 1 if t > tc else 0), g(k, 1130, 786, 1290, 802, '#F6EFE2', '#CFC3A8', r=2))}, actors=lambda k: (sit(k, t, SON, 640, 830, 1.0, 1, rim='#FFE9B8', arms=('hold', 'hold'), **pick(t, (0, dict(face=.3, pupil=.3, eyes='half', mouth='frown', brow_tilt=-.6)), (tc, dict(face=.5, pupil=.7, eyes='dot', mouth=murmur(t, 4), brow_tilt=-.4)))), sit(k, t, AG1, 1290, 830, 1.0, 2, rim='#FFE9B8', arms=pose(t, (0, ('hold', 'down')), (tc + .3, ('chin', 'down'))), face=-.5, pupil=-.8, eyes='dot', mouth='flat', brow=.3))); tag(c, t, K('n081', 'inside', -.2), 'A MAN ON THE INSIDE', 640, 180, -3, 60)

# ------------------------------------------------------------------ n082-n088 day 31
def dock(c, t, cam, pol=0.0, act=None, boatless=False): return place(DOCK, c, t, cam, lives={'house': lambda k, tt: police(k, tt, pol) if pol else None}, actors=act)
@ln('n082', 'day thirty-one', 'through', 'Miami', 'Day', pt=(985, 760))
def n082(c, t): t0 = K('n082', dt=-.1); dock(c, t, cam2(t, (60, -40, 1.0), (-20, -20, 1.06), t0, t0 + 2.6)); dtag(c, t, t0 + .05, 'SEPT 18, 2024'); tag(c, t, K('n082', 'Miami', -.1), 'MIAMI', 400, 220, -4, 84); popped(c, t, K('n082', 'Day', -.15), 1130, 390, lambda k: day_card(k, 0, 0, 31, 'SEPT 18', 1.35, 4, True))
@ln('n083', 'the leak', 'whip', 'Prosecutors', 'cop', 'arrest')
def n083(c, t):
    t0 = K('n083', dt=-.1); tc = K('n083', 'cop', -.1); ta = K('n083', "They're", -.1); blurred(c, 7, lambda c: dock(c, t, dict(x=-150, y=30, zoom=1.35))); c.save(); zoom_c(c, 1 + .08 * ku(t, t0, 6), 700, 500); arms = pose(t, (0, ('down', 'present')), (ta, ('gesture', 'present'))); person(c, t, 'lam', 620, 1330, 1.55, shade=False, rim='#BFD9FF' if t > tc else '#FFD58A', arms=arms, **pick(t, (0, dict(face=.3, eyes='happy', mouth='smile')), (tc, dict(face=.5, pupil=.8, eyes='dot', mouth='flat', brow=.4)), (ta, dict(face=.5, pupil=.8, eyes='wide', mouth='o', brow=.9, sweat=.6)))); hx, hy = hand_xy(620, 1330, 1.55, ('down', 'present'), 1); cell(c, hx + 6, hy - 60, 2.0, 8); c.restore()
    k = pk(t, tc, .3)
    if k > .02: c.save(); c.translate(1420, 400); c.scale(k, k); shadow(c, -350, -210, 360, 240, 120, 20, 40); g(c, -350, -220, 350, 220, '#FFFFFF', '#E6ECF8', r=44); c.drawPath(P((-340, 100), (-340, 190), (-440, 220)), fp('#E9EEF8')); c.drawCircle(-230, -110, 74, fp('#23406C')); c.drawCircle(-230, -120, 30, fp('#8FB0D8')); g(c, -276, -84, -184, -50, '#8FB0D8', '#8FB0D8', r=16); g(c, -268, -168, -192, -146, '#14213D', '#0B1230', r=7); c.drawCircle(-230, -160, 8, fp('#D9B36A')); text(c, 'OFF-DUTY COP', -130, -88, 64, INK)
    if k > .02:
        if t > ta: text(c, 'They are on the way', -290, 60, 56, INK, F_TYPE); text(c, 'to arrest you.', -290, 134, 56, RED, F_TYPE)
        else: [c.drawCircle(-250 + i * 60, 70 - 10 * max(0, math.sin(t * 7 - i)), 16, fp('#8A92AC')) for i in range(3)]
        c.restore()
    tag(c, t, K('n083', 'Prosecutors', -.05), 'PROSECUTORS SAY', 340, 130, -3, 50)
@ln('n084', 'down to the dock', 'match', 'walks', 'behind', 'dock')
def n084(c, t):
    t0 = K('n084', dt=-.1); u = clamp((t - t0) / 5.0); tl = K('n084', 'mansion', -.05); lk = tl < t < tl + .8; x = 330 + 740 * u - (40 * clamp((t - tl) / .8) if t > tl else 0); dock(c, t, cam2(t, (-210, 60, 1.28), (160, 60, 1.28), t0, t0 + 5), .25 * ku(t, tl, .8), lambda k: person(k, t, 'lam', x, 826, .62, rim='#FFD58A', legs=None if lk else walk_legs(t, 2.4), arms=('down', 'present' if not lk else 'down'), **(dict(face=-.7, pupil=-.9, eyes='wide', mouth='flat', brow=.6) if lk else dict(face=.6, pupil=.7, eyes='half', mouth='flat', brow_tilt=-.4))) or cell(k, *(lambda h: (h[0] + 3, h[1] - 14))(hand_xy(x, 826, .62, ('down', 'present' if not lk else 'down'), 1)), .62, 8))
@ln('n085', 'drops his phone', 'cut', 'drops', 'bay')
def n085(c, t):
    t0 = K('n085', dt=-.1); td = K('n085', 'drops', -.05); f = max(0, t - td - .12); y = 470 + 60 * f + 900 * f * f; sp_y = 860; hit = td + .12 + .63; c.save(); zoom_c(c, 1.0 + .05 * ku(t, t0, 3), 960, 600); blurred(c, 5, lambda c: dock(c, t, dict(x=230, y=90, zoom=1.75), .7)); g(c, 0, 800, W, H, '#2E3578', '#0B1230'); r = random.Random(4); [c.drawRoundRect(skia.Rect(x := r.uniform(0, W) + 16 * math.sin(t * 2 + i), yy := r.uniform(812, H), x + r.uniform(50, 160), yy + 5), 3, 3, fp(('#FFC060', '#FF5060', '#5C8BFF')[i % 3], 90)) for i in range(60)]
    if y < sp_y: cell(c, 960, y, 3.0, 14 + 150 * f)
    elif t < hit + 1.2:
        u = (t - hit) / 1.2; [c.drawOval(skia.Rect(960 - q * u, 868 - q * .17 * u, 960 + q * u, 868 + q * .17 * u), st(7 * (1 - u) + 1, '#DCE6FF', int(220 * (1 - u)))) for q in (420, 260, 130)]; [c.drawCircle(960 + dx * u, 862 - (300 * u - 420 * u * u) * h, 9 * (1 - u) + 2, fp('#DCE6FF', 230)) for dx, h in ((-170, 1.0), (-90, 1.4), (0, 1.7), (90, 1.4), (180, .9), (-40, 1.1), (50, 1.2))]; glow(c, 960, 930, 170, '#BFD9FF', int(150 * (1 - u)))
    o = ku(t, td, .2); c.save(); c.translate(0, -26 * o); fist(c, 1010 + 30 * o, 380 - 20 * o, 2.3, -24 - 14 * o, sleeve=('#F1EEE8', '#CFCAC2'), skin='#EFCDA6', cuff='#CFCAC2', L=700); c.restore(); c.restore()
@ln('n086', 'it does not help', 'match', 'help')
def n086(c, t): t0 = K('n086', dt=-.1); u = t - t0; place(UNDER, c, t, cam2(t, (0, -60, 1.12), (0, 0, 1.0), t0, t0 + 1.4), lives={'back': lambda k, tt: surface(k, tt, ku(t, t0 + .1, .4)), 'mid': lambda k, tt: (bubbles(k, tt, 1010, 470 + 110 * u), fish(k, 1430 + 20 * u, 430, .9), fish(k, 1510 + 20 * u, 490, .7))}, actors=lambda k: cell(k, 1010, 430 + 130 * u, 2.6, 28 + 14 * u))
@ln('n087', 'arrested', 'cut', 'FBI', 'arrests')
def n087a(c, t):
    t0 = K('n087', dt=-.1); ta = K('n087', 'arrests', -.1); w = ku(t, t0, .7); dock(c, t, cam2(t, (-30, 40, 1.2), (60, 60, 1.42), t0, t0 + 2.2), 1.0, lambda k: (person(k, t, 'lam', 1010, 826, .62, rim='#FF5060' if math.sin(t * 9) > 0 else '#5C8BFF', arms=pose(t, (0, ('gesture', 'gesture')), (ta, ('hold', 'hold'))), face=-.4, pupil=-.6, eyes='wide' if t < ta else 'half', mouth='o' if t < ta else 'frown', brow=.6, brow_tilt=-.6), person(k, t, AG1, 1010 - 190 - 260 * (1 - w), 826, .64, 1, rim='#5C8BFF', face=.6, pupil=.8, mouth='flat', arms=('down', 'point' if t < ta else 'push'), legs=walk_legs(t, 3) if w < .96 else None), cuffs_small(k, 1010, 826 - 214 * .62, .15, t > ta + .15)))
def cuffs_small(k, x, y, s, on): EP.handcuffs(k, x, y + 14, s, 1) if on else None
@shot('n087b partner at the airport', K('n087', 'Same', -.12), 'match', (K('n087', 'Same', -.12), K('n087', 'partner'), K('n087', 'airport')))
def n087b(c, t):
    t0 = K('n087', 'Same', -.12); tp = K('n087', 'airport', -.2); fl = '#FF5060' if math.sin(t * 9) > 0 else '#5C8BFF'
    left = lambda k: dock(k, t, dict(x=236, y=50, zoom=1.32), 1.0, lambda q: (person(q, t, 'lam', 860, 826, .72, rim=fl, arms=('hold', 'hold'), face=-.2, eyes='half', mouth='frown', brow_tilt=-.7), cuffs_small(q, 860, 826 - 214 * .72, .17, True)))
    right = lambda k: place(GATE52, k, t, dict(x=-60, y=0, zoom=1.12), actors=lambda q: (person(q, t, dict(CAST['caller3'], headset=False), 1310, 1010, .92, 2, rim='#FFFFFF', arms=pose(t, (0, ('down', 'down')), (tp, ('hold', 'hold'))), face=-.3, eyes='wide', mouth='flat' if t < tp else 'wavy', brow=.7), person(q, t, AG2, 1590, 1010, .94, 3, rim='#FFFFFF', face=-.5, pupil=-.8, mouth='flat', arms=('push', 'down')), cuffs_small(q, 1310, 1010 - 214 * .92, .2, t > tp + .15)))
    split(c, t, left, right, clamp((t - t0) / .45), x=940); tag(c, t, t0 + .4, 'MIAMI', 330, 180, -4, 60); tag(c, t, K('n087', 'Los', -.1), 'SAME DAY', 1640, 250, 4, 60)
@ln('n088', 'a watch worth twenty bears', 'match', '500000', 'Twenty', 'wrist')
def n088(c, t):
    t0 = K('n088', dt=-.1); tb = K('n088', 'Twenty', -.1); g(c, 0, 0, W, H, '#2E3770', '#171C44'); glow(c, 760, 380, 900, '#FFFFFF', 40); up = ku(t, tb - .1, .4); c.save(); c.translate(0, -90 * up); zoom_c(c, 1.12 - .12 * up, 900, 420)
    c.drawPath(P((-60, 300), (560, 330), (560, 560), (-60, 610)), sp(linear(0, 300, 0, 610, [col('#C9A98A'), col('#8E7054')]))); g(c, 520, 322, 600, 570, '#A98A6C', '#7E644C', r=16); grad(c, P((590, 350), (1180, 366), (1180, 530), (590, 546)), 350, 546, '#9A6444', '#6F4429'); c.save(); c.translate(1180, 448); c.scale(-2.6, 2.6); c.drawPath(_flip_hand(), fp('#8D5A3B')); [c.drawLine(-34 + k * 3, -20 + k * 17, 4, -22 + k * 17, st(3, '#000000', 60)) for k in range(4)]; c.restore()
    c.save(); c.translate(770, 448); c.rotate(0); c.scale(1.05, 1.05); g(c, -46, -100, 46, 100, '#2A2E36', '#15181E', r=8); shadow(c, -90, -80, 100, 110, 90, 12, 90); PB.watch(c, 0, 0, .92, t); c.restore(); c.save(); c.translate(1010, 448); p = skia.Path(); p.addOval(skia.Rect(-62, -118, 62, 118)); c.drawPath(p, st(48, '#14141A')); c.drawPath(p, st(34, '#C9CFDB')); c.drawPath(p, st(7, '#FFFFFF', 130)); g(c, -46, 96, 46, 166, '#C9CFDB', '#8A92AC', r=10); c.restore()
    [c.drawOval(skia.Rect(994 + i * 52, 596 - (i % 2) * 6, 1062 + i * 52, 630 - (i % 2) * 6), st(11, '#8A92AC')) for i in range(9)]; c.restore(); tag(c, t, K('n088', '500000', -.05), '$500,000', 600, 160, -4, 74, hang=(740, 300))
    if t > tb: g(c, 60, 900, 1860, 926, '#5C6AB0', '#2E3770', r=6); [bearimg(c, 105 + i * 90, 904, 112 * pk(t, tb + i * .035, .2), i) for i in range(20) if t > tb + i * .035 + .02]; tag(c, t, tb + .5, '20 BEARS', 1600, 720, 3, 64)
def _flip_hand():
    from ml_kit import _hand
    return _hand()

# ------------------------------------------------------------------ n089-n096 court and jail
@ln('n089', 'the judge listens', 'through', 'judge', 'cars', 'clubs', pt=(770, 380))
def n089a(c, t):
    t0 = K('n089', dt=-.1); ts = K('n089', 'She', -.1); a, b = K('n089', 'cars', -.1), K('n089', 'clubs', -.1); place(COURT, c, t, cam2(t, (0, 20, 1.0), (0, -60, 1.5), t0, ts), actors=lambda k: person(k, t, JUDGE, 960, 850, .84, shade=False, rim=RIM_WARM, arms=pose(t, (0, ('down', 'down')), (b, ('down', 'chin'))), **pick(t, (0, dict(eyes='dot', mouth='flat')), (a, dict(eyes='dot', mouth='flat', brow_lift=.6, face=-.2)), (b, dict(eyes='half', mouth='flat', brow_lift=.7, tilt=4, face=.2))))); popped(c, t, a, 470, 400, lambda k: (g(k, -210, -120, 210, 110, '#FFFFFF', '#EDEAE2', r=5), g(k, -194, -104, 194, 66, '#2E3770', '#171C44'), car(k, 0, 52, .36, 'super', '#F4C430', '#A8801A', refl=False), text(k, 'THE CARS', 0, 100, 34, INK, F_TYPE, 'center'))); popped(c, t, b, 1450, 400, lambda k: (g(k, -210, -120, 210, 110, '#FFFFFF', '#EDEAE2', r=5), k.save(), k.clipRect(skia.Rect(-194, -104, 194, 66)), g(k, -194, -104, 194, 66, '#3A1E5C', '#171C44'), [g(k, x - 13, -40, x + 13, 66, '#F4C430', '#8A6A1A', r=6) or g(k, x - 5, -70, x + 5, -30, '#F4C430', '#8A6A1A') for x in (-90, 0, 90)], sparkler(k, t, 0, -76, .8), k.restore(), text(k, 'THE CLUBS', 0, 100, 34, INK, F_TYPE, 'center')))
@shot('n089b ferris bueller', K('n089', 'She', -.12), 'cut', (K('n089', 'She', -.12), K('n089', 'Ferris')))
def n089b(c, t):
    t0 = K('n089', 'She', -.12); blurred(c, 6, lambda c: place(COURT, c, t, dict(x=0, y=-40, zoom=1.7))); person(c, t, JUDGE, 460, 1240, 1.45, shade=False, rim=RIM_WARM, eyes='half', mouth='flat', brow_lift=.7, face=.4, pupil=.5, tilt=3, arms=('down', 'hold')); k = ku(t, K('n089', 'sounds', -.3), .35); c.save(); c.translate(900 * (1 - k), 0); zoom_c(c, 1.05 + .05 * ku(t, t0, 4), 1290, 470); c.save(); c.translate(1290, 470); c.scale(1.2, 1.2); judge_quote(c, 0, 0); c.restore(); c.restore()
def jail(c, t, cam, face_kw, rec=True, arms=('down', 'wave')):
    def act(k): person(k, t, JAILED, 800, 1010, 1.0, rim='#FFF3CE', arms=arms, **face_kw); hx, hy = hand_xy(800, 1010, 1.0, arms, 1); handset(k, hx - 26, hy - 6, 1.25, -8); jail_cord(k, hx - 26, hy - 6); kit.circ(k, hx, hy, 13, JAILED['skin'], 5)
    place(JAIL, c, t, cam, actors=act)
    if rec and t % 1.1 < .75: c.drawCircle(110, 100, 17, fp('#FF3040')); glow(c, 110, 100, 80, '#FF3040', 140)
    if rec: text(c, 'REC', 142, 120, 58, '#FFFFFF')
@ln('n090', 'the recorded line', 'match', 'jail', 'recorded', 'friends')
def n090(c, t): t0 = K('n090', dt=-.1); jail(c, t, cam2(t, (-40, 0, 1.0), (30, -10, 1.2), t0, L1('n090') + .2), dict(face=.4, pupil=.5, eyes='half', mouth=murmur(t, 2), brow_tilt=-.3), t > K('n090', 'recorded', -.2)); tag(c, t, K('n090', 'jail', -.05), 'IN JAIL', 330, 260, -4, 64)
QL = ('"We always talked about what it', 'would be like if I were to go down,', 'but never thought it would', 'be this crazy."')
@ln('n091', 'his own words', 'through', 'talked', 'go', pt=(1090, 480))
def n091a(c, t):
    t0 = K('n091', dt=-.1); g(c, 0, 0, W, H, '#7E8AA8', '#2E3452'); [c.drawLine(0, y, W, y, st(3, '#3A4260', 90)) for y in range(0, H, 90)]; glow(c, 900, 380, 900, '#FFF3CE', 60); t2 = K('n091', 'but'); c.save(); zoom_c(c, 1.3 + .12 * ku(t, t0, 6), 960, 440); card(c, 960, 470, 1080, 470, -1.5, '#FFFDF7', '#F1ECDF', r=4); T(c, 'RECORDED JAIL CALL', 52, 62, 34, RED); c.drawLine(48, 82, 1032, 82, PP_(INK, stroke=3)); T(c, 'Malone Lam, from the indictment', 1028, 436, 30, GREY, align='right'); f = skia.Font(F_TYPE, 52); n = 0; ws = WORDS[_ix('n091'):]
    for i, q in enumerate(QL):
        wl = q.split(); x = 56
        for w in wl: on = t >= ws[n][1] - .06; cur = ws[n][1] <= t < ws[n][2] + .06; (c.drawRect(skia.Rect(x - 4, 116 + i * 70.7, x + f.measureText(w) + 4, 172 + i * 70.7), fp('#FFE2A0', 200)) if cur else None); (T(c, w, x, 156 + i * 70.7, 52, INK, F_TYPE) if on else None); x += f.measureText(w + ' '); n += 1
    c.restore(); c.restore()
def _ix(lid):
    import ml_core as MC
    return MC._START[lid]
@shot('n091b never this crazy', K('n091', 'but', -.1), 'cut', (K('n091', 'but', -.1), K('n091', 'thought'), K('n091', 'crazy')))
def n091b(c, t): t0 = K('n091', 'but', -.1); tz = K('n091', 'crazy', -.15); jail(c, t, cam2(t, (-110, 70, 1.75), (-90, 90, 2.1), t0, L1('n091') + .2), pick(t, (0, dict(face=.35, eyes='half', mouth=murmur(t, 2), brow_tilt=-.5)), (tz, dict(face=.1, eyes='half', mouth='smirk', brow_lift=.5))), True); typed(c, '"...NEVER THOUGHT IT WOULD BE THIS CRAZY."', t, t0 + .1, 2.6, y=880, size=58, gold_words=('CRAZY',), t1=1e9)
def giftbox(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 130, 130); g(c, -120, -150, 120, 0, '#F2A0B8', '#B85A7E', r=4); g(c, -132, -182, 132, -140, '#F8B8CA', '#D07A9A', r=5); g(c, -16, -182, 16, 0, '#FFFFFF', '#D9DCE6'); bow(c, 0, -190, .9, ('#FFFFFF', '#B9BECE')); c.restore()
@ln('n092', 'still shopping', 'whip', 'shopping', 'stop')
def n092(c, t): t0 = K('n092', dt=-.1); place(PORCH2, c, t, cam2(t, (-20, 200, 1.5), (-20, 260, 1.85), t0, L1('n092') + .2), lives={'floor': lambda k, tt: [giftbox(k, x, 965 + dy - 500 * (1 - clamp((t - q) / .3)) ** 2, s_) for x, q, s_, dy in ((830, t0 + .1, 1.0, -14), (1060, K('n092', 'still', -.05), .85, -10), (950, K('n092', 'stop', -.25), .75, 26)) if t > q]})
@ln('n093', 'bags for his girlfriend', 'match', 'jail', 'stolen', 'girlfriend', 'Hermes')
def n093(c, t):
    t0 = K('n093', dt=-.1); a = K('n093', 'his', -.1); tr = ku(t, K('n093', 'jail', -.3), .5); u = ku(t, K('n093', 'buy', -.1), .9)
    def left(k): g(k, 0, 0, W, H, '#6A7698', '#3A4262'); [k.drawLine(0, y, W, y, st(3, '#2E3654', 110)) for y in range(0, H, 80)]; [k.drawLine(x + (y // 80 % 2) * 70, y, x + (y // 80 % 2) * 70, y + 80, st(3, '#2E3654', 110)) for y in range(0, H, 80) for x in range(0, W, 140)]; [g(k, x, -20, x + 34, H + 20, '#8A92AC', '#3A4058', r=8) for x in (90, 300, 510, 720)]; g(k, 0, 560, 1000, 610, '#4A5068', '#23273A'); x = 470 - 520 * (1 - tr); shadow(k, x - 260, 600, x + 270, 650, 120, 14); g(k, x - 270, 520, x + 270, 640, '#C9CEDC', '#8A92AC', r=16); g(k, x - 240, 490, x - 60, 600, '#E8D9B5', '#B8A070', r=12); g(k, x - 30, 500, x + 90, 600, '#C98A4A', '#8E5A2A', r=20); g(k, x + 130, 470, x + 220, 600, '#F4F6FB', '#B4BACE', r=10)
    def right(k): place(HALL, k, t, dict(x=-140, y=-20, zoom=1.25), lives={'back': lambda q, tt: hall_door(q, 1, None)}); x = 1500; fist(k, 1130 + 200 * u, 330, 1.5, 196, sleeve=('#7A2E3A', '#4E1A24'), skin='#D9A47A', cuff='#5A2029', L=600) if u < .75 else None; handbag(k, 1190 + 260 * u, 520, 340, -4 + 6 * u); fist(k, 1560 - 0 * u + 200 * (1 - u), 330, 1.35, -10, sleeve=('#F2D3E0', '#C98AA8'), skin='#EFCDA6', cuff=None, L=600) if u > .1 else None
    split(c, t, left, right, clamp((t - a) / .4), x=960); tag(c, t, K('n093', 'jail', -.05), 'HIM', 200, 180, -4, 60); tag(c, t, K('n093', 'girlfriend', -.05), 'HIS GIRLFRIEND', 1330, 850, 3, 56)
@ln('n094', 'eighteen charged', 'through', '18', 'law', 'mob', pt=(1450, 520))
def n094(c, t):
    t0 = K('n094', dt=-.1); a = K('n094', 'Prosecutors'); tl = K('n094', 'law', -.2); c.save(); zoom_c(c, 1.35 - .35 * ku(t, t0, 4.5), 960, 470); g(c, -300, -200, 2300, 1300, '#5A3820', '#3E2414'); g(c, -260, -160, 2260, 1240, '#C4955F', '#9C6E40'); r = random.Random(4); [c.drawCircle(r.uniform(-260, 2260), r.uniform(-160, 1240), r.uniform(1, 3), fp('#7A5230', 80)) for _ in range(900)]; glow(c, 960, 300, 1200, '#FFD58A', 60)
    pos = [(960, 170)] + [(960 + (i - 2) * 360, 430) for i in range(5)] + [(960 + (i - 5.5) * 158, 720) for i in range(12)]; par = [0] + [0] * 5 + [1 + i * 5 // 12 for i in range(12)]
    for i, (x, y) in enumerate(pos): q = a + i * .15; (string(c, (pos[par[i]][0], pos[par[i]][1] - 60), (x, y - 60), ku(t, q + .1, .3), 24, 5) if i else None)
    for i, (x, y) in enumerate(pos):
        k = pk(t, a + i * .15, .22); s_ = 1.25 if i == 0 else (1.0 if i < 6 else .78)
        if k > .02: c.save(); c.translate(x, y); c.scale(k * s_, k * s_); c.rotate((-3, 2, -2, 3)[i % 4]); c.drawRect(skia.Rect(-76, -70, 86, 96), fp('#000000', 90, blur=7)); g(c, -80, -76, 80, 88, '#FFFFFF', '#EDEAE2'); g(c, -68, -64, 68, 50, '#4A5A86', '#23305E'); c.drawCircle(0, -20, 24, fp('#8FA3D8')); c.drawPath(P((-44, 50), (-34, 14), (34, 14), (44, 50)), fp('#8FA3D8')); text(c, str(i + 1), 0, 80, 26, INK, F_TYPE, 'center'); c.restore(); OF.pin(c, x, y - 72 * k * s_)
    c.restore(); tag(c, t, K('n094', '18', -.05), '18 PEOPLE CHARGED', 400, 130, -4, 64); tag(c, t, tl, 'THE ANTI-MAFIA LAW', 1500, 130, 3, 64)
@ln('n095', 'guilty plea', 'cut', 'pleads', '22')
def n095(c, t):
    t0 = K('n095', dt=-.1); tp = K('n095', 'guilty', -.05); place(GALLERY, c, t, cam2(t, (0, 0, 1.0), (0, -20, 1.22), t0, L1('n095') + .2), actors=lambda k: person(k, t, 'lam_court', 960, 1080, .95, shade=False, rim=RIM_WARM, eyes='dot', mouth='flat' if t < tp else 'frown', brow=.2, brow_tilt=-.5, arms=('down', 'down'))); dtag(c, t, t0 + .05, 'SEPT 8, 2026'); name_tag(c, t, K('n095', 'Malone', -.05), 'Pleaded guilty, age 22')
    if t > tp: k = 2.2 - 1.2 * ease_out(clamp((t - tp) / .16)); c.save(); c.translate(1500, 420); c.scale(k, k); g(c, -290, -100, 290, 90, '#FFFDF7', '#F1ECDF', r=5); PP.stamp(c, 'GUILTY PLEA', 0, 10, rot=-5, size=74); c.restore()
@ln('n096', 'which cars', 'match', 'asks', 'which', 'himself')
def n096(c, t):
    t0 = K('n096', dt=-.1); tw = K('n096', 'which', -.25); place(GALLERY, c, t, cam2(t, (0, 150, 1.55), (0, 170, 1.7), t0, L1('n096') + .2), actors=lambda k: person(k, t, 'lam_court', 960, 1080, .95, shade=False, rim=RIM_WARM, arms=pose(t, (0, ('down', 'down')), (tw, ('count', 'chin'))), **pick(t, (0, dict(eyes='dot', mouth='flat', face=0)), (tw, dict(eyes='dot', mouth='wavy', brow_lift=.6, face=.3 * math.sin(t * 2), pupil=math.sin(t * 2.4), tilt=5)))))
    for i in range(9):
        a = 3.36 + i * .325 + .05 * math.sin(t * 1.6 + i); k = pk(t, tw + i * .07, .25)
        if k > .02: x, y = 960 + 740 * math.cos(a), 560 + 400 * math.sin(a); A, B_ = (('#F4C430', '#A8801A'), ('#C8102E', '#6A0A1C'), ('#E9ECF4', '#8A92AC'), ('#5C7FB8', '#23406C'), ('#7A2E8E', '#3E1450'))[i % 5]; car(c, x, y, .24 * k, ('super', 'suv', 'sedan', 'boxy', 'hyper')[i % 5], A, B_, refl=False, lights=False); text(c, '?', x, y - 88, 54, '#FFFFFF', F_TITLE, 'center')
@ln('n097', 'towed away', 'whip', 'giving', 'lot', 'victims')
def n097(c, t):
    t0 = K('n097', dt=-.1); n = 12 * (1 - clamp((t - t0 - .4) / 4.2)); order = [i for i in range(12)]
    def fl(k, tt): lineup(k, tt, n)
    def act(k):
        for i, (a, v, kd) in enumerate(((0, ('#F4C430', '#A8801A'), 'super'), (1.9, ('#C8102E', '#6A0A1C'), 'super'), (3.7, ('#F2F0EA', '#A9A4AC'), 'suv'))): x = -760 + 900 * (t - t0 - a + .55); tow_truck(k, x, 1010, .8, t, load=lambda q, v=v, kd=kd: car(q, -40, 0, .78, kd, *v, refl=False, lights=False)) if -800 < x < 2700 else None
    showroom(c, t, cam2(t, (-80, 30, 1.1), (80, 20, 1.0), t0, L1('n097') + .2), n, act); tag(c, t, K('n097', 'giving', -.05), 'HE GIVES THEM UP', 960, 230, -3, 68)
@ln('n098', 'detective: where is the rest', 'cut', '20', 'garage', 'rest')
def n098(c, t):
    t0 = K('n098', dt=-.1); tg = K('n098', 'But', -.1); tw = K('n098', "Where's", -.1); arms = pose(t, (0, ('hold', 'down')), (tg, ('hold', 'present')), (tw, ('hold', 'chin'))); showroom(c, t, cam_lerp(t, [(t0, dict(x=0, y=60, zoom=1.7)), (tg + .8, dict(x=0, y=0, zoom=1.0)), (tw, dict(x=0, y=10, zoom=1.05)), (L1('n098') + .3, dict(x=0, y=50, zoom=1.35))]), empty=True, act=lambda k: det(k, t, 960, 1000, .74, ['n098'], 'thinking', arms=arms, rim=RIM_NIGHT, prop='book', side=-1)); tag(c, t, K('n098', '20', -.15), 'UP TO 20 YEARS', 1400, 330, 4, 66, t1=tg + .1); tag(c, t, K('n098', '245', -.2), 'NOT $245 MILLION', 1400, 330, -3, 60)
