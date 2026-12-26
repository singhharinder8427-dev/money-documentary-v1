"""THE VERDICT (n099-n107): where the money went, what is still missing, one phone call, CASE CLOSED on the same bear, empty."""
from ml_kit import *                                             # noqa: F401,F403
from ml_ch0 import club
from ml_ch1 import kitchen, _man                                 # noqa: F401
from ml_ch2 import garage
from ml_ch3 import showroom
from hk_props import case_folder

@ln('n099', 'back to the bears', 'whip', 'stuffed')
def n099(c, t):
    t0 = K('n099', dt=-.1); sw = (t - t0) / 1.6; c.save(); zoom_c(c, 1.12 - .06 * ku(t, t0, 2), 800, 560); chalkboard(c, t, lambda k: (chalk(k, 'THE HEIST', 1150, 260, 84), chalk(k, '9,800 BEARS', 1150, 440, 150, 1, GOLD))); plush(c, 560, 872, 470, state='open'); c.restore(); x = -300 + 2500 * sw; c.drawPath(P((x - 60, 0), (x + 60, 0), (x + 360, H), (x - 360, H)), fp('#FFC060', 60, blur=30)) if sw < 1 else None
def cart(c, x, y, s, n, seed=0):
    """steel evidence cart with bears; (x, y) = floor"""
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 260, 140); [c.drawCircle(dx, -20, 20, fp('#12142A')) or c.drawCircle(dx, -20, 9, fp('#8A92AC')) for dx in (-200, 200)]; g(c, -240, -70, 240, -46, '#D9DEEE', '#7E86A0', r=4); g(c, -250, -230, 250, -206, '#D9DEEE', '#7E86A0', r=4); [g(c, dx, -400, dx + 12, -46, '#A9B0C6', '#5A6078') for dx in (-250, 238)]; g(c, 238, -410, 330, -396, '#A9B0C6', '#5A6078', r=6)
    [bearimg(c, -190 + (i % 5) * 95, (-68, -228)[i // 5 if i < 10 else 1] - (74 if i >= 10 else 0) * 1.0 + 0, 128, i + seed) for i in range(n)]; c.restore()
@ln('n100', 'some was found', 'through', 'found', '37', '20', 'hand', pt=(560, 700))
def n100(c, t):
    t0 = K('n100', dt=-.1); a, b = K('n100', '37', -.35), K('n100', 'About', -.1); ua, ub = ease_out(clamp((t - t0) / 1.2)), ease_out(clamp((t - b) / .9)); place(EVIDENCE, c, t, cam2(t, (-120, 0, 1.12), (60, 0, 1.0), t0, b + .6), skip=('front',), actors=lambda k: (person(k, t, 'agent', 250 - 500 * (1 - ua) - 20, 1000, .9, rim='#DCE6FF', face=.5, pupil=.7, mouth='flat', arms=('down', 'push'), legs=walk_legs(t, 3) if ua < .97 else None), cart(k, 640 - 700 * (1 - ua), 1010, 1.15, 13), cart(k, 1430 + 900 * (1 - ub), 1010, 1.0, 7, 1) if ub > 0 else None)); tag(c, t, a, '$37 MILLION FOUND', 640, 400, -3, 60); tag(c, t, K('n100', '20', -.1), 'ABOUT $20 MILLION', 1450, 470, 3, 58); tag(c, t, K('n100', 'hand', -.05), 'AGREED TO HAND OVER', 1450, 570, -2, 44)
@ln('n101', 'some went to cars', 'cut', 'cars')
def n101a(c, t): t0 = K('n101', dt=-.1); showroom(c, t, cam2(t, (-560, 150, 2.0), (-500, 140, 2.15), t0, t0 + 2.2), 12); tag(c, t, K('n101', 'cars', -.15), 'CARS', 1450, 260, 4, 96)
@shot('n101b clubs', K('n101', 'Some', -.1, 2), 'whip', (K('n101', 'Some', -.1, 2), K('n101', 'clubs')))
def n101b(c, t): t0 = K('n101', 'Some', -.1, 2); blurred(c, 6, lambda c: club(c, t, dict(x=60, y=10, zoom=1.5), None)); z = 1 + .06 * ku(t, t0, 2.2); c.save(); zoom_c(c, z, 700, 500); c.save(); c.translate(700, 520); c.scale(1.02, 1.02); club_receipt(c, 0, 0, 569000, 860, -4); c.restore(); c.restore(); tag(c, t, K('n101', 'clubs', -.15), 'CLUBS', 1420, 330, -4, 96)
@shot('n101c stolen again', K('n101', 'Some', -.1, 3), 'cut', (K('n101', 'Some', -.1, 3), K('n101', 'stolen'), K('n101', 'stole', 0, 2)))
def n101c(c, t): t0 = K('n101', 'Some', -.1, 3); garage(c, t, cam2(t, (-150, 150, 1.6), (20, 110, 1.35), t0, t0 + 3), drive=clamp((t - t0 - .5) / 1.8), bag=True, inside=1.0, lid=t < t0 + .5, face=.6, pupil=.9, eyes='wide', mouth='o', brow=.8, arms=pose(t, (0, ('down', 'push')), (t0 + .7, ('gesture', 'gesture')))); tag(c, t, K('n101', 'stolen', -.1), 'STOLEN AGAIN', 1330, 250, 4, 84)
@ln('n102', 'still missing', 'through', 'month', '100', 'missing', pt=(960, 520))
def n102(c, t):
    t0 = K('n102', dt=-.1); a = K('n102', '100', -.5); place(WAREHOUSE_EMPTY, c, t, cam2(t, (0, 0, 1.75), (0, 0, 1.0), t0, a), lives={'back': dust}); dtag(c, t, K('n102', 'month', -.1), 'OCT 2024'); [c.drawLine(x, 0, x, 150, st(5, '#7E86A8', int(255 * ku(t, a, .1)))) for x in (640, 1280)]; led(c, t, a, 1e8, (500, 130, 1420, 300), .9, size=120); tag(c, t, K('n102', 'prosecutors', -.05), 'AT LEAST, PROSECUTORS SAID', 960, 372, -2, 46)
@ln('n103', 'four thousand bears', 'match', '4000', 'two', 'traced')
def n103(c, t):
    t0 = K('n103', dt=-.1); a = K('n103', '4000', -.3); b = K('n103', 'two', -.15); tc = K('n103', "can't", -.2); cam = place(WAREHOUSE_EMPTY, c, t, cam2(t, (-90, 60, 1.35), (90, 40, 1.2), t0, L1('n103') + .3), lives={'back': lambda k, tt: (_ghosts(k, ku(t, a, 1.0)), dust(k, tt))}); [c.drawLine(x, 0, x, 150, st(5, '#7E86A8', int(255 * ku(t, a, .1)))) for x in (640, 1280)]; led(c, t, a, 4000, (560, 130, 1360, 300), .8, orange=True, unit='', suffix=' BEARS', size=110); dtag(c, t, b, 'SEPT 2026') ; typed(c, 'STILL MISSING.', t, tc, .7, y=860, size=86, gold_words=('MISSING.',))
def _ghosts(c, k):
    """pale see-through bears where the missing ones should sit"""
    if k <= 0: return
    q = skia.Paint(AntiAlias=True, Color=col('#FFFFFF', int(74 * k)), ColorFilter=skia.ColorFilters.Blend(col('#C9D4F0'), skia.BlendMode.kSrcIn)); r = random.Random(8)
    for z in (300, 340, 385, 440, 510, 600, 720, 880, 1100, 1400):
        for sx in (-1, 1):
            for lv in SH[:4]:
                if r.random() < .8: x, y = pr(sx * RX, lv, z); h = 74 * 1000 / z; c.drawImageRect(bear_img(int(z) % 3), skia.Rect(x - h * .45, y - h, x + h * .45, y), SMOOTH, q)
@ln('n104', 'he picked up his phone', 'through', 'belonged', 'picked', pt=(960, 330))
def n104(c, t): t0 = K('n104', dt=-.1); tp = K('n104', 'phone', -.1); kitchen(c, t, cam_lerp(t, [(t0, dict(x=0, y=-10, zoom=1.0)), (K('n104', 'picked'), dict(x=100, y=60, zoom=1.25)), (tp + .6, dict(x=290, y=205, zoom=1.8)), (tp + 2.2, dict(x=300, y=212, zoom=1.9))]), 0, lap=lambda k, tt: None, man=False)
@ln('n105', 'hang up', 'cut', 'calls', 'helpful')
def n105a(c, t):
    t0 = K('n105', dt=-.1); th = K('n105', 'Hang', -.1); kitchen(c, t, cam2(t, (60, 40, 1.12), (-20, 60, 1.28), t0, th), 1, lap=lambda k, tt: None, man=False, extra=None); det(c, t, 470, 1120, 1.12, ['n105'], 'suspicious', arms=('down', 'point') if t > t0 + .5 else ('down', 'down'), rim=RIM_WARM, face=.5, pupil=.8)
@shot('n105b decline', K('n105', 'Hang', -.12), 'match', (K('n105', 'Hang', -.12), K('n105', 'Look'), K('n105', 'number'), K('n105', 'yourself')))
def n105b(c, t):
    t0 = K('n105', 'Hang', -.12); tl = K('n105', 'Look', -.1); blurred(c, 9, lambda c: kitchen(c, t, dict(x=280, y=180, zoom=1.7), 0, lap=lambda k, tt: None, man=False)); d = t > t0 + .32; u = ku(t, tl, .4); c.save(); zoom_c(c, 1 + .05 * ku(t, t0, 4), 960, 480); c.translate(700, 535); c.rotate(-3); c.scale(.86, .86); on = 1 - ku(t, t0 + .32, .15); b = 5 * math.sin(t * 60) * on; c.translate(b, 0); shadow(c, -240, -420, 250, 440, 140, 28, 50); g(c, -236, -430, 236, 430, '#23273A', '#0E1020', r=50); g(c, -218, -410, 218, 410, '#2B4A7A' if not d else '#141830', '#14213D' if not d else '#0B0E1E', r=38)
    if not d: text(c, 'INCOMING CALL', 0, -300, 52, '#FFFFFF', align='center'); text(c, '"SUPPORT"', 0, -226, 64, '#FFFFFF', align='center'); c.drawCircle(0, -60, 96, fp('#5C7FB8')); text(c, '?', 0, -14, 130, '#FFFFFF', F_TITLE, 'center')
    else: text(c, 'CALL ENDED', 0, -240, 58, '#FF8A96', align='center')
    c.drawCircle(-104, 270, 66 - (8 if d else 0), fp(RED if not d else '#5A1A28')); c.drawCircle(104, 270, 66, fp('#5C7FF0' if not d else '#23305E')); [(c.save(), c.translate(x, 270), c.rotate(r_), c.drawArc(skia.Rect(-32, -18, 32, 40), 200, 140, False, st(17, '#FFFFFF')), c.restore()) for x, r_ in ((-104, 0), (104, 140))]; c.restore()
    fy = ku(t, t0, .28); aw = ku(t, t0 + .7, .4); fist(c, 650 + 250 * (1 - fy) + 700 * aw, 800 + 150 * (1 - fy) + 200 * aw, 1.5, 36, sleeve=('#26262E', '#101014'), skin=DET['skin']) if aw < .98 else None
    typed(c, 'HANG UP.', t, t0 + .3, .5, y=80, size=76, gold_words=('HANG', 'UP.'), t1=tl)
    if t > tl:
        k = ku(t, tl, .35); c.save(); c.translate(1380 + 700 * (1 - k), 500); c.rotate(3); card(c, 0, 0, 640, 500, 0, '#FFFDF7', '#F1ECDF', r=6); T(c, 'LOOK IT UP YOURSELF', 320, 84, 58, INK, F_LABEL, 'center'); c.drawLine(40, 110, 600, 110, PP_(INK, stroke=3)); g(c, 60, 160, 580, 240, '#FFFFFF', '#F2F5FB', r=40); c.drawRoundRect(skia.Rect(60, 160, 580, 240), 40, 40, st(5, '#23406C')); s_ = 'official number'; T(c, s_[:int(len(s_) * clamp((t - tl - .3) / .9))], 96, 214, 40, INK, F_TYPE); c.drawCircle(532, 196, 17, st(6, '#23406C')); c.drawLine(544, 208, 558, 224, st(7, '#23406C'))
        if t > K('n105', 'yourself', -.35): stamp(c, 'CALL THIS ONE', 320, 372, rot=-5, size=54)
        c.restore(); c.restore()
@ln('n106', 'they could not hide it', 'objwipe', 'hide', 'toy', "couldn't", 'bought', pt=(700, 480))
def n106(c, t):
    t0 = K('n106', dt=-.1); tb = K('n106', "couldn't", -.3); z = 1 + .06 * ku(t, t0, 6); g(c, 0, 0, W, H, '#2E3770', '#171C44'); c.save(); zoom_c(c, z, 960, 430); c.save(); c.translate(960, 1960); plush(c, 0, 0, 2400, shade=False); c.restore()
    for ex in (-1, 1):                                               # the empty garage reflected in both glass eyes (seen when the line turns to what it bought)
        cx, cy, r_ = 960 + ex * 47 * 2400 / 420, 1960 - 304 * 2400 / 420, 13 * 2400 / 420 + 34; c.drawCircle(cx, cy, r_, fp('#14151D')); k = ku(t, tb, .6); c.save(); p = skia.Path(); p.addCircle(cx, cy, r_ - 9); c.clipPath(p, doAntiAlias=True); fade(c, k); im = _refl(); c.drawImageRect(im, skia.Rect(cx - r_ * 1.5, cy - r_ * .9, cx + r_ * 1.5, cy + r_ * .9), SMOOTH); c.restore(); c.restore(); c.drawCircle(cx - 34, cy - 40, 20, fp('#FFFFFF')); c.drawCircle(cx + 30, cy + 34, 9, fp('#FFFFFF', 130))
    c.restore(); typed(c, 'THEY COULD HIDE THE MONEY IN A TOY.', t, t0 + .1, 1.8, y=760, size=60, gold_words=('MONEY',)); typed(c, "THEY COULDN'T HIDE WHAT IT BOUGHT.", t, K('n106', 'They', -.05, 2), 1.7, y=880, size=60, gold_words=('BOUGHT.',))
_RF = {}
def _refl():
    if not _RF: s = skia.Surface(W, H); k = s.getCanvas(); showroom(k, 1.0, dict(x=0, y=0, zoom=1.0), empty=True); _RF['i'] = s.makeImageSnapshot()
    return _RF['i']
@ln('n107', 'case closed', 'through', '245', 'Case', 'closed', pt=(960, 520))
def n107(c, t):
    t0 = K('n107', dt=-.1); a = K('n107', '245', -.3); tc = K('n107', 'Case', -.1); ts = K('n107', 'closed', .02); j = 10 * math.exp(-7 * max(0, t - ts)) * math.sin(t * 90) if t > ts else 0; fl = ku(t, t0 + .1, .5); sh = .5 + .5 * math.sin((t - a) * 22) if a < t < tc else 0
    c.save(); c.translate(j, j * .6); office(c, t, cam2(t, (40, 95, 1.62), (0, 60, 1.28), t0, tc), actors=lambda k: det(k, t, 1090, 1015, 1.0, ['n107'], 'case closed', arms=pose(t, (0, ('present', 'down')), (tc, ('hold', 'hold'))), rim=RIM_WARM, rest='smirk', face=-.3, pupil=-.5), desk=lambda k: (k.save(), k.translate(880, DESK_Y - 60 - 40 * fl - 8 * sh), k.rotate(180 * fl), k.translate(0, 85), plush(k, 0, 0, 200, state='empty', shade=False), k.restore())); c.restore()
    if t > tc:
        k = ku(t, tc, .35); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', int(110 * k))); c.save(); c.translate(960 + j, 540 + 900 * (1 - k)); case_folder(c, 0, 0, 1040, -2, stamp_t=-1, case='CASE 003')
        if t > ts: q = 2.2 - 1.2 * ease_out(clamp((t - ts) / .18)); fade(c, (t - ts) / .06); c.save(); c.rotate(-9); c.scale(q, q); f = skia.Font(F_TITLE, 150); w = f.measureText('CASE CLOSED'); c.drawRoundRect(skia.Rect(-w / 2 - 50, -40, w / 2 + 50, 170), 18, 18, fp('#FFFDF7', 235)); PP.stamp(c, 'CASE CLOSED', 0, 90, rot=0, size=150); c.restore(); c.restore()
        c.restore()
