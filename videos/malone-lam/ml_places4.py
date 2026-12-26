"""Places batch 4 for Malone Lam (case 003): the small sets of the shot plan (flat-vector 2.5D, no ink outlines, brand vignette). Teal = the bears only.

SGROOM   teen bedroom, Singapore, night (n007-n008). Checklist: high-rise public housing blocks with lit corridors through a grille window, wall aircon unit, standing
         fan, desk with a big monitor + PC tower with lights, shelf of figures and school books, single bed. front layer = the desk (hides his legs).
TEXAS    bare rented living room, night (n009-n010). Checklist: beige walls, big window: flat prairie, water tower with a star, ceiling fan, moving boxes, pizza box, TV on the floor.
COURT    US federal courtroom, front (n089). Checklist: wood panels, raised bench, round seal, US flag + court flag on poles, witness stand, clerk's lamp. front layer = the bench.
GALLERY  the same court seen from the bench (n095-n096): double doors, pews with people, rail, defense table with microphone, pitcher, papers (front layer).
JAIL     jail phone wall (n090, n093). Checklist: painted cinder blocks, steel wall phone with armored cord, steel shelf + stool, CALLS ARE RECORDED plate, caged light.
XRAY     airport security (n037). Checklist: X-ray machine with lead strips, belt with rollers, bins, screen on an arm, windows with a tail fin.
LAUNDRY  a family laundry room (n079-n080). Checklist: tiled wall, washer + dryer, shelf with detergent + towels, basket, checker floor, small window.
PORCH    a front door, day (n040, n076, n092). Checklist: clapboards, paneled door with fanlight, lantern, mailbox, doormat, steps, planters. porch(door colours).
GATE     gates of a big house, night (n061). Checklist: stone pillars with lanterns, iron bars with scrolls, hedges, keypad, lit mansion + palms behind. live: gate(k).
HALL     apartment corridor, night (n077). Checklist: doors with numbers + peepholes, wall lamps, carpet runner, EXIT sign, doormat. live: hall_door(k).
INTERVIEW FBI interview room (n081). Checklist: gray walls, one-way mirror, steel table, hanging lamp, two chairs, camera, recorder. front layer = the table.
EVIDENCE evidence room (n078, n100). Checklist: wire cage, steel shelves of numbered boxes, table, evidence tape, clipboard.
CARIN    inside a parked car at night (n069-n072). Checklist: windshield with the club street, dashboard gauges, wheel, mirror. live: street traffic.
RUNWAY   private jet at night (n072). Checklist: fuselage, open door with stairs, cockpit glass, winglet, runway lights, palms + tower.
GATE52   airport gate, Los Angeles (n087). Checklist: rows of seats, gate sign, tall windows, plane nose, jet bridge.
MEASUREMENTS: s=1 -> 3.3 px/cm. SGROOM person s=.95 seated, desk 235 px; COURT judge s=.8; GALLERY Lam s=.95; HALL + PORCH door 670*s; HALL person s=.95."""
from ml_places3 import *                                         # noqa: F401,F403
from engine.core import GOLD_HI, GOLD_D
FLAG_RED, FLAG_BLUE = '#B22234', '#3C3B6E'                       # US flag (real flag colours, rule 3b)
def brass(c, x0, y0, x1, y1, r=0): g(c, x0, y0, x1, y1, '#D9B36A', '#8E6A34', r=r)
def us_flag(c, x, y, w, h):
    """flag hanging from a pole: folds, 13 stripes, canton with stars"""
    brass(c, x - 6, y - 26, x + 4, y + h * 1.75, 3); c.drawCircle(x - 1, y - 32, 11, fp('#D9B36A')); p = curve((x + 4, y), ((x + w * .5, y + 14), (x + w * .8, y - 4), (x + w, y + 20)), ((x + w * .92, y + h * .5), (x + w * .8, y + h * .9), (x + w * .5, y + h * 1.3)), ((x + w * .3, y + h * 1.36), (x + w * .1, y + h * 1.3), (x + 4, y + h * 1.32))); p.close()
    c.save(); c.clipPath(p, doAntiAlias=True)
    for k in range(13): c.drawPath(curve((x + k * w / 13, y - 20), ((x + k * w / 13 + 16, y + h * .5), (x + k * w / 13 - 14, y + h), (x + k * w / 15, y + h * 1.5))), st(w / 13 + 1.5, FLAG_RED if k % 2 == 0 else '#FFFFFF'))
    c.drawRect(skia.Rect(x, y - 20, x + w * .52, y + h * .52), fp(FLAG_BLUE)); [c.drawCircle(x + 12 + i * w * .1, y + 14 + j * h * .1, 2.6, fp('#FFFFFF')) for i in range(5) for j in range(5)]
    for k in (.3, .62, .86): c.drawPath(curve((x + w * k, y - 10), ((x + w * k + 12, y + h * .5), (x + w * k - 10, y + h), (x + w * k * .7, y + h * 1.4))), st(10, '#000000', 46))
    c.restore()
def seal(c, x, y, r):
    """rough court seal: ring, shield, wings"""
    shadow(c, x - r, y - r + 8, x + r, y + r + 12, 110, 12, r); c.drawCircle(x, y, r, sp(linear(0, y - r, 0, y + r, [col('#E3C07A'), col('#8E6A34')]))); c.drawCircle(x, y, r * .82, fp('#23305E')); c.drawCircle(x, y, r * .82, st(4, '#F2DDA6'))
    for sx in (-1, 1): c.drawPath(curve((x + sx * 6, y - r * .1), ((x + sx * r * .3, y - r * .62), (x + sx * r * .62, y - r * .5), (x + sx * r * .66, y - r * .1)), ((x + sx * r * .5, y + r * .1), (x + sx * r * .3, y + r * .22), (x + sx * 6, y + r * .3))), fp('#E3C07A'))
    c.drawCircle(x, y - r * .42, r * .12, fp('#F6EFE2')); c.drawPath(P((x - r * .2, y - r * .2), (x + r * .2, y - r * .2), (x + r * .18, y + r * .16), (x, y + r * .42), (x - r * .18, y + r * .16)), fp('#F6EFE2')); [c.drawLine(x - r * .12 + k * r * .08, y - r * .06, x - r * .12 + k * r * .08, y + r * .22, st(r * .035, FLAG_RED)) for k in range(4)]; c.drawRect(skia.Rect(x - r * .19, y - r * .19, x + r * .19, y - r * .06), fp(FLAG_BLUE))
def panels(c, y0, y1, w=190, a='#8A5A38', b='#5A3620'):
    g(c, X0, y0, X1, y1, a, b)
    for x in range(X0, X1, w): g(c, x + 12, y0 + 24, x + w - 12, y1 - 22, '#9A6844', '#64402A', r=4); g(c, x + 26, y0 + 40, x + w - 26, y1 - 38, '#845434', '#54341E', r=3)

# ================================================================== SGROOM
SG_SCR = (1010, 452, 1390, 672)
def _sg_back(c):
    g(c, X0, Y0, X1, 800, '#3A4280', '#28305F'); g(c, X0, 800, X1, Y1, '#6A5A62', '#322A3C'); [c.drawLine(X0, 830 + k * 44, X1, 830 + k * 44, st(2, '#2A2234', 120)) for k in range(8)]; g(c, X0, 788, X1, 806, '#4A5290', '#363E72')
    x0, y0, x1, y1 = 250, 130, 800, 540; shadow(c, x0 - 20, y0 - 10, x1 + 30, y1 + 36, 120, 16); g(c, x0 - 22, y0 - 22, x1 + 22, y1 + 26, '#E4E6EE', '#A9AEC4', r=4)
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); g(c, x0, y0, x1, y1, '#0B1230', '#4A357C'); r = random.Random(8)                                                 # housing blocks: long slabs, lit corridors, numbers
    for k, (x, w, h, v) in enumerate(((260, 150, 330, '#6E78B0'), (430, 120, 250, '#5A6298'), (570, 200, 370, '#7A84BC'))):
        g(c, x, y1 - h, x + w, y1, v, '#2E3668'); g(c, x + w * .4, y1 - h - 24, x + w * .6, y1 - h, v, v)
        for yy in range(int(y1 - h + 18), int(y1), 24):
            c.drawRect(skia.Rect(x, yy + 12, x + w, yy + 17), fp('#C9D0EE', 120)); [c.drawRect(skia.Rect(x + 8 + i * 18, yy, x + 18 + i * 18, yy + 11), fp(r.choice(('#FFC060', '#FFD58A', '#BFE4FF', '#1E2450', '#1E2450')), 235)) for i in range(int(w // 18))]
        g(c, x + w * .5 - 26, y1 - h + 40, x + w * .5 + 26, y1 - h + 84, '#F6EFE2', '#D9CFBC', r=3); text(c, ('112', '113', '114')[k], x + w * .5, y1 - h + 76, 36, '#A03038', align='center')
    c.restore(); [g(c, x, y0, x + 6, y1, '#D9DCE8', '#A9AEC4') for x in range(x0 + 88, x1, 92)]; g(c, x0, (y0 + y1) / 2 - 4, x1, (y0 + y1) / 2 + 4, '#D9DCE8', '#A9AEC4')
    for sx, a, b in ((0, 170, 250), (1, 800, 880)): g(c, a, 96, b, 640, '#5C7FB8', '#2E4482'); [c.drawLine(a + 12 + k * 18, 100, a + 9 + k * 18, 634, st(3, '#23356A', 130)) for k in range(4)]
    g(c, 160, 84, 890, 98, '#C9CEDC', '#8A92AC', r=6)
    shadow(c, 990, 96, 1400, 216, 110, 12); g(c, 990, 86, 1400, 206, '#F4F6FB', '#C4CADC', r=14); g(c, 1010, 170, 1380, 192, '#9AA2BC', '#6E7690', r=5); c.drawCircle(1370, 120, 5, fp('#5C9FFF'))                              # aircon
    shadow(c, 1480, 330, 1880, 356, 110, 10); g(c, 1480, 316, 1880, 338, '#C9A07A', '#8E6646'); [g(c, 1494 + k * 30, 316 - h, 1520 + k * 30, 316, *v, r=2) for k, (h, v) in enumerate(((96, ('#C8323E', '#7A141E')), (110, ('#F4C430', '#A8801A')), (88, ('#5C7FB8', '#23406C')), (104, ('#E8E4DC', '#A9A4AC')), (92, ('#7A4AC8', '#46287A'))))]
    for x, v in ((1690, '#C8323E'), (1750, '#E8E4DC'), (1812, '#5C7FB8')): g(c, x - 13, 262, x + 13, 316, v, '#2A2E44', r=6); c.drawCircle(x, 250, 14, fp('#EFCDA6'))                                                                    # toy figures
    g(c, 1500, 420, 1700, 620, '#1A1C3E', '#0E1028', r=3); c.drawPath(P((1530, 590), (1600, 460), (1670, 590)), fp('#5C7FF0')); c.drawCircle(1600, 540, 26, fp('#FFD58A'))                                                         # game poster (made up)
    contact(c, 60, 906, 90, 120); g(c, 52, 560, 66, 900, '#C9CEDC', '#7E86A0'); c.drawCircle(60, 520, 84, fp('#9AA2BC', 120)); c.drawCircle(60, 520, 84, st(6, '#D9DCE8')); [c.drawPath(curve((60, 520), ((60 + math.cos(a) * 30 - 20, 520 + math.sin(a) * 30), (60 + math.cos(a) * 70, 520 + math.sin(a) * 60 - 20), (60 + math.cos(a) * 74, 520 + math.sin(a) * 74))), st(24, '#5C7FB8', 190)) for a in (.4, 2.5, 4.6)]
def _sg_chair(c):
    x = 760; contact(c, x, 1010, 130, 130); g(c, x - 110, 440, x + 110, 900, '#2A2E44', '#12142A', r=40); g(c, x - 74, 460, x - 40, 880, '#C8323E', '#7A141E', r=12); g(c, x + 40, 460, x + 74, 880, '#C8323E', '#7A141E', r=12); g(c, x - 10, 900, x + 10, 990, '#6E7690', '#3A4058')
def _sg_desk(c):
    shadow(c, 560, 775, 1600, 800, 120, 14); g(c, 560, 765, 1600, 792, '#D9B48A', '#A07A52', r=4); g(c, 590, 792, 616, 1040, '#C9CEDC', '#7E86A0'); g(c, 1380, 792, 1570, 1040, '#C9A07A', '#7E5A3C', r=4); [g(c, 1396, 812 + k * 76, 1554, 876 + k * 76, '#D9B48A', '#A07A52', r=3) for k in range(3)]
    x0, y0, x1, y1 = SG_SCR; lit(c, 1200, 560, 420, 90, '#BFD9FF'); g(c, 1180, y1 + 10, 1220, 768, '#2A2E44', '#12142A'); g(c, 1110, 756, 1290, 770, '#2A2E44', '#12142A', r=5); g(c, x0 - 14, y0 - 14, x1 + 14, y1 + 18, '#23273A', '#0E1020', r=10)
    g(c, 1450, 560, 1560, 765, '#23273A', '#0E1020', r=8); [c.drawCircle(1505, 606 + k * 62, 24, st(6, v)) for k, v in enumerate(('#FF7AB8', '#8A7CFF', '#5C9FFF'))]; g(c, 700, 748, 960, 766, '#23273A', '#12142A', r=6); [c.drawRect(skia.Rect(712 + k * 22, 752, 728 + k * 22, 758), fp('#6E78B0')) for k in range(11)]
    g(c, 1330, 716, 1366, 766, '#E8E4DC', '#A9A4AC', r=5)
SGROOM = Set25('ml_sgroom', [('back', .55, _sg_back), ('chair', .9, _sg_chair), ('front', .95, _sg_desk)], actors_after='chair', subject=(1000, 560))

# ================================================================== TEXAS
def _tx_back(c):
    g(c, X0, Y0, X1, 760, '#5A5478', '#3E3A60'); g(c, X0, 760, X1, Y1, '#7E6A66', '#3A2E3A'); r = random.Random(3); [c.drawCircle(r.uniform(X0, X1), r.uniform(770, Y1), 2, fp('#A08A80', 80)) for _ in range(500)]; g(c, X0, 744, X1, 764, '#E4DBD0', '#A99F9A')
    x0, y0, x1, y1 = 560, 150, 1360, 560; g(c, x0 - 22, y0 - 22, x1 + 22, y1 + 28, '#EFE6D8', '#B9AEA6', r=4); c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); g(c, x0, y0, x1, y1, '#0B1230', '#6A4A8A'); [c.drawCircle(r.uniform(x0, x1), r.uniform(y0, y1 - 110), r.uniform(.8, 2), fp('#FFFFFF', 190)) for _ in range(90)]
    g(c, x0, y1 - 64, x1, y1, '#2A2450', '#16143A'); lit(c, 1080, y1 - 60, 260, 60)
    [c.drawLine(1100 + dx, 330, 1100 + dx * 1.7, y1 - 56, st(5, '#8E88B8')) for dx in (-40, -14, 14, 40)]; c.drawPath(curve((1030, 316), ((1030, 250), (1170, 250), (1170, 316))), fp('#B4AED8')); g(c, 1030, 314, 1170, 340, '#B4AED8', '#6E689A', r=10)                              # water tower with a star
    s_ = skia.Path(); [(s_.moveTo if k == 0 else s_.lineTo)(1100 + math.cos(-1.57 + k * .628) * (24 if k % 2 == 0 else 10), 302 + math.sin(-1.57 + k * .628) * (24 if k % 2 == 0 else 10)) for k in range(10)]; s_.close(); c.drawPath(s_, fp('#C8323E'))
    for x in (620, 700, 1290): c.drawLine(x, y1 - 60, x, y1 - 150, st(5, '#16143A')); c.drawLine(x - 24, y1 - 138, x + 24, y1 - 138, st(4, '#16143A'))
    c.drawPath(curve((596, y1 - 138), ((640, y1 - 126), (680, y1 - 126), (724, y1 - 138))), st(2, '#16143A')); c.restore(); g(c, 954, y0, 966, y1, '#EFE6D8', '#B9AEA6')
    c.drawLine(300, Y0, 300, 60, st(8, '#8E8494')); g(c, 270, 56, 330, 92, '#C9BFB4', '#8E8494', r=12); [c.drawPath(P((300, 70), (300 + dx * .4, 58 + dy), (300 + dx, 60 + dy), (300 + dx, 78 + dy)), fp('#A98A6C')) for dx, dy in ((230, 6), (-230, -4), (150, 20), (-150, 16))]; lit(c, 300, 100, 420, 90); c.drawCircle(300, 104, 26, fp('#FFE9B8'))
    for x, y, w, h in ((1560, 860, 240, 170), (1600, 690, 180, 130), (1800, 870, 200, 150)): contact(c, x, y, w * .5, 110) if y > 800 else None; g(c, x - w / 2, y - h, x + w / 2, y, *CARD); g(c, x - 16, y - h, x + 16, y - h * .5, '#E6D3AC', '#CDB384')
    contact(c, 200, 880, 170, 110); g(c, 50, 700, 350, 870, '#16181E', '#0B0C10', r=6); g(c, 64, 714, 336, 850, '#23305E', '#141C40', r=3)                                                              # TV on the floor
TEXAS = Set25('ml_texas', [('back', .55, _tx_back), ('floor', .9, lambda c: None)], subject=(960, 560))
def gaming_chair(c, x, y, s=1.0, v=('#C8323E', '#7A141E')):
    """back view 3/4: racing-style seat on a star base; (x, y) = floor"""
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 130, 140); [c.drawLine(0, -50, dx, -8, st(14, '#23273A')) for dx in (-104, -46, 46, 104)]; [c.drawCircle(dx, -4, 11, fp('#12142A')) for dx in (-104, -46, 46, 104)]; g(c, -10, -160, 10, -44, '#8A92AC', '#4A5068'); g(c, -104, -190, 104, -146, '#2A2E44', '#12142A', r=20)
    b = curve((-84, -176), ((-104, -300), (-104, -420), (-70, -500)), ((-40, -524), (40, -524), (70, -500)), ((104, -420), (104, -300), (84, -176))); b.close(); grad(c, b, -520, -170, '#2E3350', '#15182A'); [grad(c, curve((sx * 40, -180), ((sx * 56, -300), (sx * 56, -420), (sx * 34, -500)), ((sx * 60, -496), (sx * 70, -420), (sx * 76, -180))), -500, -180, *v) for sx in (-1, 1)]; g(c, -36, -486, 36, -440, v[0], v[1], r=14)
    [g(c, sx * 122 - 12, -260, sx * 122 + 12, -244, '#3A4058', '#23273A', r=6) or g(c, sx * 122 - 5, -246, sx * 122 + 5, -168, '#3A4058', '#23273A') for sx in (-1, 1)]; c.restore()

# ================================================================== COURT (front) + GALLERY (from the bench)
def _ct_back(c):
    panels(c, Y0, 760); g(c, X0, 760, X1, Y1, '#5E4634', '#2E1E18'); g(c, X0, 60, X1, 78, '#A8744A', '#6A4228'); seal(c, 960, 210, 128); lit(c, 960, 60, 760, 80, '#FFE9B8')
    us_flag(c, 520, 190, 150, 300); brass(c, 1394, 164, 1404, 720, 3); c.drawCircle(1399, 158, 11, fp('#D9B36A')); f_ = curve((1396, 190), ((1340, 204), (1290, 186), (1250, 210)), ((1266, 380), (1300, 500), (1340, 574)), ((1370, 584), (1390, 580), (1396, 576))); f_.close(); grad(c, f_, 190, 580, '#2E4482', '#14213D'); c.drawCircle(1336, 320, 34, fp('#D9B36A')); c.drawCircle(1336, 320, 24, fp('#23305E'))
    for x in (250, 1670): g(c, x - 26, 250, x + 26, 330, '#FFE9B8', '#FFC060', r=10); lit(c, x, 290, 260, 110)
def _ct_front(c):
    shadow(c, 360, 560, 1560, 600, 130, 20); g(c, 340, 548, 1580, 590, '#B07A4E', '#7A4E30', r=6); g(c, 380, 590, 1540, Y1, '#8A5A38', '#4A2C1A'); [g(c, 410 + k * 225, 626, 610 + k * 225, 980, '#9A6844', '#5A3620', r=4) for k in range(5)]
    g(c, X0, 700, 330, 730, '#A8744A', '#7A4E30', r=5); g(c, X0, 730, 310, Y1, '#7A4E30', '#40261A'); g(c, 1610, 700, X1, 730, '#A8744A', '#7A4E30', r=5); g(c, 1630, 730, X1, Y1, '#7A4E30', '#40261A')
    g(c, 1230, 470, 1250, 548, '#C9A462', '#8C6A36'); c.drawPath(P((1170, 480), (1310, 480), (1286, 436), (1194, 436)), sp(linear(0, 436, 0, 480, [col('#2E4482'), col('#16294A')]))); lit(c, 1240, 500, 210, 110); g(c, 600, 528, 770, 548, '#F6EFE2', '#CFC3A8', r=2); g(c, 612, 516, 756, 530, '#FFFFFF', '#DDD5C4', r=2)
    g(c, 1060, 492, 1066, 548, '#23273A', '#12142A'); c.drawCircle(1063, 486, 11, fp('#23273A'))
COURT = Set25('ml_court', [('back', .55, _ct_back), ('front', .95, _ct_front)], actors_after='back', subject=(960, 440))
def _gl_back(c):
    panels(c, Y0, 640); g(c, X0, 640, X1, Y1, '#6A4E3A', '#2E1E18'); lit(c, 960, 40, 900, 80, '#FFE9B8')
    g(c, 780, 170, 1140, 640, '#6E4428', '#3E2414', r=4); [g(c, a, 186, b, 640, '#A8744A', '#6A4228', r=3) or g(c, a + 26, 220, b - 26, 400, '#8A5A38', '#5A3620', r=3) for a, b in ((794, 956), (964, 1126))]; [brass(c, x, 420, x + 12, 500, 5) for x in (930, 978)]; g(c, 900, 104, 1020, 152, '#A01E2E', '#6A0F1C', r=5); text(c, 'EXIT', 960, 142, 36, '#FFFFFF', F_TITLE, 'center')
    for row, (y, s_) in enumerate(((700, 1.0), (790, 1.2))):
        for sx in (-1, 1):
            r = random.Random(row * 7 + sx)
            for k in range(5): x = 960 + sx * (250 + k * 150 * s_); sil(c, x, y + 120 * s_, 250 * s_, row * 10 + k, 255, r.choice(('#1E1A30', '#2A2240', '#181428')))
            a, b = (X0, 780) if sx < 0 else (1140, X1); g(c, a, y, b, y + 90 * s_, '#8A5A38', '#4A2C1A', r=6); g(c, a, y - 6, b, y + 10, '#B07A4E', '#8A5A38', r=5)
    for a, b in ((X0, 800), (1120, X1)): g(c, a, 900, b, 924, '#C08A5C', '#8A5A38', r=5); [g(c, x, 924, x + 14, 1070, '#9A6844', '#5A3620') for x in range(a, b, 46)]
def _gl_front(c):
    shadow(c, 420, 900, 1500, 930, 130, 18); g(c, 420, 880, 1500, 912, '#B98456', '#7A4E30', r=6); g(c, 450, 912, 1470, Y1, '#7A4E30', '#3E2414'); [g(c, 480 + k * 330, 940, 780 + k * 330, 1140, '#8A5A38', '#54341E', r=4) for k in range(3)]
    c.save(); c.translate(620, 872); g(c, -90, -8, 90, 10, '#F6EFE2', '#D9CFBC', r=2); g(c, -80, -18, 96, -4, '#FFFFFF', '#E4DBCE', r=2); c.restore()
    g(c, 1290, 790, 1350, 880, '#BFD0F0', '#7E92C8', r=10); g(c, 1376, 836, 1408, 880, '#DCE6FF', '#A9B8DC', r=5); c.drawPath(curve((1180, 878), ((1180, 830), (1150, 800), (1110, 790))), st(6, '#23273A')); c.drawCircle(1104, 788, 13, fp('#23273A')); g(c, 1150, 870, 1212, 882, '#23273A', '#12142A', r=4)
GALLERY = Set25('ml_gallery', [('back', .6, _gl_back), ('front', .95, _gl_front)], actors_after='back', subject=(960, 520))

# ================================================================== JAIL
PHONE_BOX = (1090, 330)
def _jl_back(c):
    g(c, X0, Y0, X1, 860, '#7E8AA8', '#4E5878'); g(c, X0, 640, X1, 860, '#5C78A8', '#3A5080'); g(c, X0, 860, X1, Y1, '#4A4E66', '#23253A')
    for j, y in enumerate(range(Y0, 860, 62)): c.drawLine(X0, y, X1, y, st(3, '#3A4260', 120)); [c.drawLine(x, y, x, y + 62, st(3, '#3A4260', 120)) for x in range(X0 + (j % 2) * 70, X1, 140)]
    c.drawLine(X0, 640, X1, 640, st(8, '#C9CEDC', 150))
    g(c, 1360, 120, 1810, 260, '#E8E4DC', '#B9B4AC', r=6); [c.drawCircle(a, b, 5, fp('#6E7690')) for a in (1376, 1794) for b in (136, 244)]; text(c, 'ALL CALLS', 1585, 180, 56, '#A03038', align='center'); text(c, 'ARE RECORDED', 1585, 236, 56, '#1B2340', align='center')
    x, y = PHONE_BOX; shadow(c, x - 90, y - 10, x + 100, y + 330, 120, 16); g(c, x - 92, y - 20, x + 92, y + 310, '#C9CEDC', '#7E86A0', r=10); g(c, x + 6, y + 20, x + 74, y + 140, '#3A4058', '#23273A', r=5); [c.drawCircle(x + 22 + (k % 3) * 18, y + 40 + (k // 3) * 24, 7, fp('#C9CEDC')) for k in range(12)]; g(c, x - 74, y + 10, x - 18, y + 220, '#5A6078', '#3A4058', r=12)
    shadow(c, 940, 706, 1330, 730, 110, 10); g(c, 940, 690, 1330, 716, '#D9DEEE', '#8A92AC', r=4); [c.drawPath(P((a, 716), (a + 16, 716), (a + 4, 790)), fp('#7E86A0')) for a in (980, 1270)]
    c.drawCircle(500, 70, 40, fp('#FFF3CE')); [c.drawLine(462 + k * 19, 30, 462 + k * 19, 110, st(4, '#5A6078')) for k in range(5)]; lit(c, 500, 80, 620, 90, '#FFF3CE')
JAIL = Set25('ml_jail', [('back', .7, _jl_back), ('floor', .9, lambda c: None)], subject=(960, 520))
def jail_cord(c, hx, hy):
    """armored cord from the wall unit to the handset at (hx, hy)"""
    x, y = PHONE_BOX; p = curve((x - 40, y + 296), ((x - 60, y + 470), (hx + 120, hy + 330), (hx + 6, hy + 44))); c.drawPath(p, st(13, '#4A5068')); q = st(9, '#C9CEDC'); q.setPathEffect(skia.DashPathEffect.Make([5, 5], 0)); c.drawPath(p, q)
def handset(c, hx, hy, s=1.0, rot=0):
    c.save(); c.translate(hx, hy); c.rotate(rot); c.scale(s, s); g(c, -11, -52, 11, 52, '#2E3248', '#12142A', r=10); g(c, -11, -64, 24, -34, '#2E3248', '#1B1D2E', r=9); g(c, -11, 34, 24, 64, '#23273A', '#12142A', r=9); c.restore()

# ================================================================== XRAY
XR_SCR = (1010, 150, 1650, 540)
def _xr_back(c):
    g(c, X0, Y0, X1, 700, '#3A4488', '#2A3264'); g(c, X0, 700, X1, Y1, '#5A6288', '#2A2E4E')
    x0, y0, x1, y1 = X0, 60, 900, 620; c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); g(c, x0, y0, x1, y1, '#0B1230', '#4A357C'); g(c, x0, 570, x1, y1, '#1E2450', '#141A3C'); [c.drawCircle(x, 584 + (x // 60 % 2) * 12, 4, fp('#FFC060' if x % 120 else '#5C9FFF')) for x in range(x0, x1, 60)]
    c.drawPath(P((180, 560), (250, 250), (360, 250), (420, 560)), sp(linear(0, 250, 0, 560, [col('#5C7FF0'), col('#2E4482')]))); g(c, -100, 480, 700, 590, '#F4F6FB', '#A9B0C6', r=50); [g(c, -60 + k * 44, 510, -40 + k * 44, 534, '#FFD58A', '#E0A860', r=6) for k in range(14)]; c.restore()
    [g(c, x, y0, x + 14, y1, '#5A66A8', '#3A4480') for x in range(X0, 910, 230)]; g(c, X0, 48, 914, 66, '#5A66A8', '#3A4480'); g(c, X0, 616, 914, 640, '#5A66A8', '#3A4480'); text(c, 'SECURITY CHECKPOINT', 1330, 100, 56, '#FFFFFF', align='center')
def _xr_mid(c):
    contact(c, 700, 1000, 900, 110); g(c, X0, 760, X1, 796, '#23273A', '#12142A', r=6); [c.drawCircle(x, 806, 13, fp('#8A92AC')) for x in range(X0, X1, 34)]; g(c, X0, 818, X1, 850, '#C9CEDC', '#7E86A0'); [g(c, x, 850, x + 26, 1010, '#8A92AC', '#4A5068') for x in range(-100, 2100, 320)]
XRAY = Set25('ml_xray', [('back', .5, _xr_back), ('mid', .9, _xr_mid)], subject=(1200, 520))
def xray_box(c, x=640, on=1.0):
    """the machine in front of the belt: the bag goes in under the lead strips"""
    g(c, x - 250, 380, x + 250, 800, '#E4E8F2', '#9AA2BC', r=22); g(c, x - 250, 380, x + 250, 450, '#5C7FB8', '#2E4482', r=22); g(c, x - 250, 424, x + 250, 452, '#2E4482', '#2E4482'); g(c, x - 190, 520, x + 190, 800, '#12142A', '#0A0C1A', r=8); [g(c, x - 188 + k * 31.5, 522, x - 160 + k * 31.5, 794, '#4A5068', '#23273A', r=3) for k in range(12)]; c.drawCircle(x + 206, 490, 12, fp('#FF3040' if on else '#5A2030')); lit(c, x + 206, 490, 60, 150, '#FF3040') if on else None
def xray_screen(c, t, k=1.0, alarm=0.0):
    """what the operator sees: the duffel outline with solid blocks of cash"""
    x0, y0, x1, y1 = XR_SCR; g(c, 1300, y1, 1340, 764, '#3A4058', '#23273A'); g(c, x0 - 20, y0 - 20, x1 + 20, y1 + 24, '#23273A', '#0E1020', r=14); g(c, x0, y0, x1, y1, '#EAF2FF', '#C9D8F0'); c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); ox = -700 * (1 - k)
    b = curve((1090 + ox, 470), ((1080 + ox, 300), (1120 + ox, 270), (1180 + ox, 268)), ((1300 + ox, 262), (1420 + ox, 262), (1480 + ox, 268)), ((1560 + ox, 280), (1580 + ox, 330), (1572 + ox, 470)), ((1560 + ox, 500), (1100 + ox, 500), (1090 + ox, 470))); b.close(); c.drawPath(b, fp('#7FA8E0', 110)); c.drawPath(b, st(6, '#4A6EA8')); c.drawPath(curve((1210 + ox, 270), ((1230 + ox, 190), (1430 + ox, 190), (1450 + ox, 270))), st(9, '#4A6EA8', 170))
    for i in range(3):
        for j in range(5): g(c, 1130 + j * 82 + ox, 306 + i * 58, 1204 + j * 82 + ox, 356 + i * 58, '#F08A3A', '#C8581E', r=4); c.drawRect(skia.Rect(1160 + j * 82 + ox, 306 + i * 58, 1174 + j * 82 + ox, 356 + i * 58), fp('#8E3A12', 150)); text(c, '$', 1190 + j * 82 + ox, 342 + i * 58, 28, '#7A2E0E', F_TITLE, 'center')
    if alarm: c.drawRect(skia.Rect(x0, y0, x1, y1), fp(RED, int(70 * alarm * (.5 + .5 * math.sin(t * 12))))); c.drawRoundRect(skia.Rect(1100, 286, 1560, 500), 14, 14, st(9, RED))
    c.restore()

# ================================================================== LAUNDRY room
def _ld_back(c):
    g(c, X0, Y0, X1, 780, '#6E86B8', '#46588A')
    for j, y in enumerate(range(300, 780, 60)): c.drawLine(X0, y, X1, y, st(2, '#C9D8F0', 80)); [c.drawLine(x, y, x, y + 60, st(2, '#C9D8F0', 80)) for x in range(X0 + (j % 2) * 60, X1, 120)]
    g(c, X0, 780, X1, Y1, '#D9DEE8', '#8A92AC')
    for j in range(5):
        ya, yb = 780 + 400 * (j / 5) ** 1.5, 780 + 400 * ((j + 1) / 5) ** 1.5; ff = lambda xx, y: 960 + xx * (y - 480) / 300
        [c.drawPath(P((ff(i * 120, ya), ya), (ff(i * 120 + 120, ya), ya), (ff(i * 120 + 120, yb), yb), (ff(i * 120, yb), yb)), fp('#4A5C8E', 190)) for i in range(-16, 17) if (i + j) % 2]
    shadow(c, 220, 252, 1000, 276, 120, 10); g(c, 220, 236, 1000, 260, '#F1E8D6', '#B9AE9A'); [g(c, 260 + k * 104, 236 - h, 260 + k * 104 + w, 236, *v, r=8) for k, (h, w, v) in enumerate(((120, 74, ('#F4F6FB', '#C9CEDC')), (98, 64, ('#C8323E', '#8E1420')), (130, 80, ('#5C7FF0', '#2E4482'))))]
    [g(c, 620, 236 - 30 - k * 30, 800 - (k % 2) * 10, 236 - k * 30, *v, r=10) for k, v in enumerate((('#F2A0B8', '#C87892'), ('#F6EFE2', '#D3C8B4'), ('#8FB0D8', '#6E8EB8')))]
    x0, y0, x1, y1 = 1280, 130, 1620, 420; g(c, x0 - 18, y0 - 18, x1 + 18, y1 + 22, '#F4F6FB', '#C4CADC', r=4); c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); g(c, x0, y0, x1, y1, '#0B1230', '#4A357C'); tree(c, 1520, 470, 260, 4, ('#3A4A7A', '#2E3A68', '#23305A')); c.restore(); g(c, 1446, y0, 1454, y1, '#F4F6FB', '#C4CADC')
    lit(c, 820, -20, 900, 90, '#FFF1CC')
LAUNDRY = Set25('ml_laundry', [('back', .6, _ld_back), ('floor', .9, lambda c: None)], subject=(960, 600))
def dryer(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 210, 140); g(c, -190, -460, 190, 0, '#F4F6FB', '#B4BACE', r=16); g(c, -190, -460, 190, -384, '#DCE1EE', '#B9C0D4', r=16); c.drawCircle(-60, -422, 22, fp('#8A92AC')); g(c, 10, -440, 150, -404, '#23273A', '#12142A', r=6); g(c, -120, -340, 120, -110, '#DCE1EE', '#AEB6CC', r=18); g(c, 84, -260, 100, -190, '#8A92AC', '#5A6078', r=6); g(c, -150, -70, 150, -34, '#C9D0E2', '#AEB6CC', r=6); c.restore()
def basket(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 130, 130); [c.drawOval(skia.Rect(-100 + k * 44, -150 - (k % 2) * 22, 0 + k * 44, -70), fp(v)) for k, v in enumerate(('#F6EFE2', '#8FB0D8', '#F2A0B8'))]; grad(c, P((-126, -112), (126, -112), (100, 0), (-100, 0)), -112, 0, '#D9B98A', '#9A7648'); [c.drawLine(-118 + k * 26, -106, -94 + k * 21, -6, st(4, '#8A6A3E', 130)) for k in range(10)]; g(c, -132, -122, 132, -104, '#E6CBA0', '#B8925E', r=8); c.restore()

# ================================================================== PORCH (day)
PORCH_DOOR = (760, 180, 1100, 880)
def _porch(door=('#2E4482', '#16294A'), wall=('#FBFCFE', '#D3DAE6')):
    def back(c):
        g(c, X0, Y0, X1, 900, *wall); [c.drawLine(X0, y, X1, y, st(3, '#A9B4C8', 110)) for y in range(Y0, 900, 40)]; g(c, X0, 880, X1, Y1, '#B4A08A', '#7E6A5A'); [c.drawLine(X0, 906 + k * 36, X1, 906 + k * 36, st(3, '#6A5646', 130)) for k in range(8)]
        x0, y0, x1, y1 = PORCH_DOOR; g(c, x0 - 70, y0 - 90, x1 + 70, y1, '#FFFFFF', '#E4E8F0'); g(c, x0 - 90, y0 - 110, x1 + 90, y0 - 80, '#FFFFFF', '#C9D0DE', r=4); shadow(c, x0 - 80, y0 - 80, x1 + 80, y0 - 66, 80, 8); c.save(); c.clipRect(skia.Rect(x0, y0 - 70, x1, y0 - 6)); g(c, x0, y0 - 70, x1, y0, '#FFE2A8', '#F2B45E'); [c.drawLine(930, y0 + 4, 930 + math.cos(a) * 240, y0 + 4 - math.sin(a) * 240, st(5, '#FFFFFF')) for a in (.5, 1.0, 1.57, 2.1, 2.64)]; c.restore()
        g(c, x0, y0, x1, y1, *door, r=4); [c.drawRoundRect(skia.Rect(a, b, a + 118, d), 5, 5, st(6, '#0B1230', 90)) for a in (x0 + 36, x0 + 186) for b, d in ((y0 + 40, y0 + 290), (y0 + 340, y0 + 640))]; brass(c, x1 - 52, y0 + 330, x1 - 32, y0 + 420, 8); c.drawCircle(x1 - 42, y0 + 440, 13, fp('#D9B36A')); c.drawCircle(930, y0 + 316, 15, fp('#D9B36A'))
        g(c, 1240, 300, 1300, 420, '#23273A', '#12142A', r=8); g(c, 1250, 318, 1290, 404, '#FFF3CE', '#FFC060', r=5); lit(c, 1270, 360, 160, 90); g(c, 470, 430, 640, 520, '#23273A', '#12142A', r=8); g(c, 486, 462, 624, 470, '#5A6078', '#5A6078')
        g(c, x0 - 30, 884, x1 + 30, 940, '#8A5A3A', '#5E3A24', r=6); text(c, 'WELCOME', 930, 928, 44, '#E6CBA0', F_TITLE, 'center')
        for x in (330, 1560): contact(c, x, 930, 100, 100); [c.drawCircle(x + dx, 700 + dy, r_, fp(v)) for dx, dy, r_, v in ((-50, 30, 66, '#3E7A42'), (46, 34, 62, '#3E7A42'), (0, -30, 74, '#4E8A45'), (-20, -46, 44, '#6AA552'), (34, -6, 40, '#6AA552'))]; grad(c, P((x - 86, 760), (x + 86, 760), (x + 62, 930), (x - 62, 930)), 760, 930, '#C2604A', '#7E3628')
        for x in (110, 1790): g(c, x - 44, Y0, x + 44, 900, '#FFFFFF', '#D9DEE8'); g(c, x - 60, 860, x + 60, 906, '#FFFFFF', '#C9D0DE', r=4)
    return back
PORCH = Set25('ml_porch', [('back', .8, _porch(('#A03038', '#6A1A22'))), ('floor', .9, lambda c: None)], subject=(930, 620))
PORCH2 = Set25('ml_porch2', [('back', .8, _porch(('#7E5230', '#4A2C1A'), ('#F2D9B8', '#D9B48A'))), ('floor', .9, lambda c: None)], subject=(930, 620))      # Los Angeles rental: stucco, wood door

# ================================================================== GATE (night)
def _gt_back(c):
    g(c, X0, Y0, X1, 700, '#0B1230', '#4A357C'); r = random.Random(2); [c.drawCircle(r.uniform(X0, X1), r.uniform(Y0, 420), r.uniform(.8, 2), fp('#FFFFFF', 170)) for _ in range(120)]; [palm(c, x, 700, h, k + 20, '#141A3A', '#1E2A52') for k, (x, h) in enumerate(((330, 420), (520, 340), (1420, 400), (1640, 460)))]
    g(c, 560, 330, 1360, 700, '#F1EDE6', '#A9A4B4'); g(c, 530, 306, 1390, 336, '#FFFFFF', '#CFCAD2'); [g(c, 610 + k * 150, 380, 690 + k * 150, 500, '#FFE2A8', '#F2A84E', r=4) for k in range(5)]; [g(c, 610 + k * 150, 540, 690 + k * 150, 670, '#FFE2A8', '#F2A84E', r=4) for k in (0, 1, 3, 4)]; g(c, 900, 520, 1020, 700, '#7E5230', '#4A2C1A', r=6); lit(c, 960, 500, 620, 80); [g(c, x, 336, x + 26, 700, '#FFFFFF', '#C9C4CE') for x in (560, 860, 1034, 1334)]
    g(c, X0, 690, X1, Y1, '#3A3C54', '#1E2038'); c.drawPath(P((860, 700), (1060, 700), (1400, Y1), (520, Y1)), sp(linear(0, 700, 0, Y1, [col('#6E6A84'), col('#4A4866')])))
def _gt_mid(c):
    for a, b in ((X0, 380), (1540, X1)): g(c, a, 560, b, 900, '#2E5A4A', '#1A342E', r=20); r = random.Random(a); [c.drawCircle(r.uniform(a, b), r.uniform(566, 890), r.uniform(12, 26), fp(r.choice(('#34644E', '#28503E', '#3E7258')), 150)) for _ in range(70)]
    for x in (430, 1490): contact(c, x, 962, 110, 130); g(c, x - 76, 330, x + 76, 950, '#C9BFB4', '#7E7684'); [g(c, x - 72 + (j % 2) * 40, 350 + j * 60, x + 6 + (j % 2) * 40, 404 + j * 60, '#D9D0C6', '#9A929C', r=4) for j in range(10)]; g(c, x - 92, 306, x + 92, 336, '#E9E0D2', '#B4A99E', r=4); g(c, x - 26, 226, x + 26, 306, '#FFE9B8', '#FFC060', r=6); g(c, x - 34, 212, x + 34, 230, '#23273A', '#12142A', r=4); lit(c, x, 266, 260, 140)
    g(c, 1452, 560, 1528, 690, '#23273A', '#12142A', r=8); [c.drawCircle(1472 + (k % 3) * 18, 606 + (k // 3) * 22, 6, fp('#BFD9FF')) for k in range(9)]
GATE = Set25('ml_gate', [('back', .45, _gt_back), ('mid', .85, _gt_mid)], subject=(960, 600))
def gate(c, k=0.0):
    """mid layer: the two iron leaves; k 0..1 swings them open"""
    for sx, hx in ((1, 506), (-1, 1414)):
        w = 454 * (1 - .72 * k); c.save(); c.translate(hx, 0); c.scale(sx * w / 454, 1); g(c, 0, 400, 454, 418, '#3A4058', '#1B1D2E'); g(c, 0, 640, 454, 656, '#3A4058', '#1B1D2E'); g(c, 0, 906, 454, 926, '#3A4058', '#1B1D2E')
        for j in range(10): x = 14 + j * 46; g(c, x, 360, x + 13, 926, '#4A5068', '#1B1D2E', r=4); c.drawPath(P((x - 5, 364), (x + 6.5, 330), (x + 18, 364)), fp('#C9A040'))
        [c.drawArc(skia.Rect(40 + j * 130, 440, 140 + j * 130, 540), 40, 280, False, st(9, '#3A4058')) for j in range(3)]; c.restore()

# ================================================================== HALL (night)
HDOOR = (960, 236, 1240, 880)
def _hl_back(c):
    g(c, X0, Y0, X1, 880, '#5A6298', '#3A4274'); g(c, X0, 620, X1, 880, '#8A6A54', '#5A4236'); g(c, X0, 610, X1, 626, '#D9C7A4', '#A08C70'); g(c, X0, 880, X1, Y1, '#7A3A48', '#3E1A2A'); [c.drawPath(P((x, 880), (x + 40, 880), (x + (x - 960) * .5 + 50, Y1), (x + (x - 960) * .5, Y1)), fp('#C9A46A', 60)) for x in range(-300, 2300, 160)]
    for x, n in ((130, '4A'), (1660, '4C')): g(c, x - 160, 216, x + 160, 880, '#E4DBCE', '#A99F9A', r=3); g(c, x - 140, 236, x + 140, 880, '#6A4630', '#3E2618', r=3); [c.drawRoundRect(skia.Rect(x - 108, a, x + 108, b), 5, 5, st(5, '#2E1A10', 150)) for a, b in ((270, 500), (560, 820))]; text(c, n, x, 330, 60, '#D9B36A', F_TITLE, 'center')
    x0, y0, x1, y1 = HDOOR; g(c, x0 - 20, y0 - 20, x1 + 20, y1, '#E4DBCE', '#A99F9A', r=3); g(c, x0, y0, x1, y1, '#1A1C3E', '#0E1028')
    for x in (440, 800): g(c, x - 22, 330, x + 22, 410, '#FFE9B8', '#FFC060', r=10); g(c, x - 6, 410, x + 6, 440, '#C9A040', '#8E6A24'); lit(c, x, 370, 280, 130)
    g(c, 1300, 60, 1460, 130, '#A01E2E', '#6A0F1C', r=6); text(c, 'EXIT', 1380, 116, 50, '#FFFFFF', F_TITLE, 'center'); lit(c, 1380, 95, 130, 90, '#FF6070')
HALL = Set25('ml_hall', [('back', .8, _hl_back), ('floor', .9, lambda c: None)], subject=(960, 560))
def hall_door(c, k=0.0, inside=None):
    """back layer: door 4B; k 0..1 opens it inward, inside(c) is drawn in the doorway (clipped)"""
    x0, y0, x1, y1 = HDOOR; c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    if k > 0: g(c, x0, y0, x1, y1, '#FFD58A', '#B87A3E'); g(c, x0, 760, x1, y1, '#8A5A38', '#5A3620'); inside(c) if inside else None
    w = (x1 - x0) * (1 - .8 * k); g(c, x0, y0, x0 + w, y1, '#7A5036', '#46291A'); c.save(); c.translate(x0, 0); c.scale(1 - .8 * k, 1); [c.drawRoundRect(skia.Rect(32, a, 248, b), 5, 5, st(5, '#2E1A10', 150)) for a, b in ((270, 500), (560, 820))]; text(c, '4B', 140, 336, 60, '#D9B36A', F_TITLE, 'center'); c.drawCircle(140, 372, 7, fp('#D9B36A')); c.drawCircle(256, 566, 14, fp('#D9B36A')); c.restore(); c.restore()

# ================================================================== INTERVIEW room
def _iv_back(c):
    g(c, X0, Y0, X1, 780, '#5A6484', '#3A4262'); g(c, X0, 780, X1, Y1, '#3E4462', '#1E2238'); [c.drawLine(x, Y0, x, 780, st(3, '#2E3452', 130)) for x in range(X0, X1, 240)]
    g(c, 560, 150, 1360, 470, '#23273A', '#12142A', r=6); g(c, 578, 168, 1342, 452, '#3E4A78', '#1E2548'); c.drawPath(P((640, 452), (820, 168), (900, 168), (720, 452)), fp('#FFFFFF', 26))
    g(c, 1500, 60, 1580, 96, '#E4E8F2', '#9AA2BC', r=8); c.drawCircle(1504, 78, 12, fp('#12142A')); c.drawCircle(1560, 78, 4, fp('#FF3040')); g(c, 1700, 230, 1880, 780, '#6E7690', '#3A4058', r=4); c.drawCircle(1722, 520, 10, fp('#C9CEDC'))
def _iv_front(c):
    c.drawLine(960, Y0, 960, 60, st(6, '#12142A')); c.drawPath(P((880, 120), (1040, 120), (1000, 56), (920, 56)), sp(linear(0, 56, 0, 120, [col('#4A5068'), col('#23273A')]))); g(c, 884, 116, 1036, 128, '#FFF3CE', '#FFE9B8', r=5); lit(c, 960, 130, 620, 100, '#FFE9B8'); c.drawPath(P((890, 126), (1030, 126), (1480, 810), (440, 810)), sp(linear(0, 126, 0, 810, [col('#FFE9B8', 50), col('#FFE9B8', 4)])))
    shadow(c, 380, 850, 1540, 880, 130, 18); g(c, 380, 800, 1540, 836, '#C9CEDC', '#7E86A0', r=6); g(c, 380, 836, 1540, 860, '#6E7690', '#4A5068'); [g(c, x, 860, x + 30, Y1, '#5A6078', '#23273A') for x in (430, 1460)]
INTERVIEW = Set25('ml_interview', [('back', .55, _iv_back), ('front', .95, _iv_front)], actors_after='back', subject=(960, 560))
def recorder(c, t, x, y, s=1.0, on=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); shadow(c, -86, -8, 90, 12, 120, 8); g(c, -84, -64, 84, 4, '#3A4058', '#15182A', r=10); g(c, -66, -52, 10, -14, '#8FE0FF' if on else '#3A4A6A', '#4A8AB0' if on else '#23305A', r=4); [c.drawLine(-60 + k * 7, -33, -60 + k * 7, -33 - 14 * abs(math.sin(t * 9 + k * 1.3)) * on, st(3, '#12142A')) for k in range(10)]
    c.drawCircle(46, -34, 14, fp('#FF3040' if on and t % 1.1 < .75 else '#5A1A24')); lit(c, 46, -34, 90, 170, '#FF3040') if on and t % 1.1 < .75 else None; c.restore()

# ================================================================== EVIDENCE room
def ev_box(c, x, y, w, h, n):
    g(c, x, y - h, x + w, y, '#D2B07A', '#A07C46', r=3); g(c, x - 4, y - h, x + w + 4, y - h * .78, '#E0C290', '#BE9A60', r=3); g(c, x + w * .18, y - h * .6, x + w * .82, y - h * .22, '#FBF7EE', '#DDD5C4', r=2); text(c, f'{n:04d}', x + w * .5, y - h * .3, h * .28, '#1B2340', align='center'); c.drawRect(skia.Rect(x + w * .18, y - h * .6, x + w * .82, y - h * .52), fp(RED))
def _ev_back(c):
    g(c, X0, Y0, X1, 800, '#3E4A7C', '#2A3260'); g(c, X0, 800, X1, Y1, '#565C7C', '#262A48'); n = 101
    for x0 in range(X0 + 20, X1, 590):
        g(c, x0 - 14, 40, x0, 820, '#8A92AC', '#4A5068'); g(c, x0 + 540, 40, x0 + 554, 820, '#8A92AC', '#4A5068')
        for y in (240, 430, 620, 806): g(c, x0 - 14, y, x0 + 554, y + 14, '#A9B0C6', '#5A6078'); [ev_box(c, x0 + 14 + k * 178, y, 156, 128 - (k * 37 + y) % 22, n + k + (x0 // 590) * 12 + ((y - 240) // 186) * 3) for k in range(3)]
    [(c.drawCircle(x, 20, 10, fp('#FFFFFF')), lit(c, x, 20, 520, 80, '#DCE6FF')) for x in (420, 1480)]
def _ev_front(c):
    shadow(c, 150, 910, 1770, 940, 130, 18); g(c, 150, 860, 1770, 896, '#D9DEEE', '#8A92AC', r=6); g(c, 150, 896, 1770, 922, '#6E7690', '#4A5068'); [g(c, x, 922, x + 34, Y1, '#5A6078', '#23273A') for x in (210, 1680)]
EVIDENCE = Set25('ml_evidence', [('back', .6, _ev_back), ('front', .95, _ev_front)], actors_after='back', subject=(960, 640))
def ev_bag(c, x, y, w, h, inner=None, label='EVIDENCE'):
    """clear evidence bag lying on the table, (x, y) = bottom centre"""
    contact(c, x, y, w * .5, 120); c.drawRoundRect(skia.Rect(x - w / 2, y - h, x + w / 2, y), 10, 10, fp('#E4EEFF', 120)); inner(c) if inner else None; c.drawRoundRect(skia.Rect(x - w / 2, y - h, x + w / 2, y), 10, 10, fp('#FFFFFF', 34)); c.drawRoundRect(skia.Rect(x - w / 2, y - h, x + w / 2, y), 10, 10, st(4, '#FFFFFF', 190)); g(c, x - w / 2, y - h, x + w / 2, y - h + 46, RED, '#8A0A1E', r=8); text(c, label, x, y - h + 36, 36, '#FFFFFF', align='center'); c.drawPath(P((x - w * .4, y - h * .8), (x - w * .3, y - h * .8), (x - w * .42, y - 20), (x - w * .47, y - 20)), fp('#FFFFFF', 70))

# ================================================================== CARIN
def _cr_back(c):
    g(c, X0, Y0, X1, 720, '#0B1230', '#3A2860'); r = random.Random(5); x = X0; k = 0
    while x < X1: w = r.randint(120, 230); tower(c, x, 640, w, r.uniform(240, 460), k + 90, '#2A3060', '#161A40', p_on=.3); x += w + 6; k += 1
    g(c, 1120, 340, 1640, 640, '#1E1440', '#120C2A'); g(c, 1150, 380, 1610, 470, '#2A1850', '#1A1038', r=10); text(c, 'NIGHTCLUB', 1380, 448, 66, '#FF9AC8', F_TITLE, 'center'); lit(c, 1380, 430, 420, 130, '#FF7AB8'); g(c, 1320, 500, 1440, 640, '#FFC0DC', '#B0307A', r=4)
    g(c, X0, 636, X1, Y1, '#23264E', '#12142E'); [g(c, x, 690, x + 90, 698, '#F2D27A', '#D9B34A') for x in range(X0, X1, 180)]
def _cr_front(c):
    p = skia.Path(); p.addRect(skia.Rect(X0, Y0, X1, Y1)); w = curve((90, 660), ((130, 300), (230, 80), (330, 30)), ((700, -10), (1220, -10), (1590, 30)), ((1690, 80), (1790, 300), (1830, 660)), ((1300, 610), (620, 610), (90, 660))); w.close(); c.drawPath(skia.Op(p, w, skia.PathOp.kDifference_PathOp), sp(linear(0, Y0, 0, Y1, [col('#1B1D2E'), col('#0B0C16')]))); c.drawPath(w, st(12, '#2E3248'))
    c.drawPath(P((500, 610), (640, 600), (420, 40), (330, 36)), fp('#FFFFFF', 14)); g(c, 860, -10, 1090, 66, '#23273A', '#12142A', r=22); g(c, 876, 4, 1074, 54, '#4A5A92', '#23305E', r=16)
    c.drawPath(curve((X0, 760), ((400, 640), (1520, 640), (X1, 760))), st(10, '#3A4058')); g(c, 1010, 730, 1330, 900, '#0E1020', '#0A0B16', r=14); g(c, 1028, 746, 1312, 884, '#23406C', '#14213D', r=8); text(c, '11:52', 1170, 834, 66, '#BFD9FF', align='center')
    for x in (420, 610): c.drawCircle(x, 790, 78, fp('#0E1020')); c.drawCircle(x, 790, 78, st(6, '#4A5068')); [c.drawLine(x + math.cos(a) * 58, 790 + math.sin(a) * 58, x + math.cos(a) * 70, 790 + math.sin(a) * 70, st(4, '#C9CEDC')) for a in [2.4 + k * .48 for k in range(10)]]; c.drawLine(x, 790, x - 30, 750, st(5, '#FF3040'))
    c.drawOval(skia.Rect(250, 700, 780, 1160), st(44, '#1B1D2E')); c.drawOval(skia.Rect(250, 700, 780, 1160), st(8, '#4A5068'))
CARIN = Set25('ml_carin', [('back', .4, _cr_back), ('front', 1.0, _cr_front)], actors_after='back', subject=(1300, 500))

# ================================================================== RUNWAY + GATE52
def _rw_back(c):
    g(c, X0, Y0, X1, 640, '#0B1230', '#5A3E88'); r = random.Random(7); [c.drawCircle(r.uniform(X0, X1), r.uniform(Y0, 420), r.uniform(.8, 2), fp('#FFFFFF', 170)) for _ in range(140)]; [palm(c, x, 640, h, k + 44, '#141A3A', '#1E2A52') for k, (x, h) in enumerate(((120, 260), (240, 210), (1720, 280), (1850, 230)))]; g(c, X0, 610, X1, 646, '#141A3C', '#10163A')
    g(c, 1500, 380, 1530, 620, '#4A5290', '#2E3668'); g(c, 1470, 330, 1560, 386, '#8A92C8', '#4A5290', r=6); g(c, 1478, 344, 1552, 372, '#FFD58A', '#E0A860', r=4); g(c, X0, 640, X1, Y1, '#4A4E70', '#23264A'); [c.drawCircle(x, 660, 6, fp('#5C9FFF')) or lit(c, x, 660, 40, 130, '#5C9FFF') for x in range(X0, X1, 130)]
def _rw_jet(c):
    contact(c, 900, 960, 820, 150); c.drawPath(P((760, 720), (1500, 812), (1620, 812), (1100, 700)), sp(linear(0, 700, 0, 812, [col('#E4E8F2'), col('#9AA2BC')]))); b = curve((-260, 470), ((200, 440), (900, 430), (1240, 450)), ((1440, 470), (1580, 540), (1640, 620)), ((1600, 690), (1440, 740), (1240, 750)), ((900, 770), (200, 760), (-260, 740))); b.close(); grad(c, b, 440, 770, '#FFFFFF', '#A9B0C6'); c.drawPath(curve((-260, 656), ((400, 676), (1100, 676), (1610, 640))), st(12, '#23356A'))
    c.drawPath(curve((1380, 500), ((1450, 510), (1510, 550), (1540, 578)), ((1500, 590), (1430, 590), (1376, 584))), fp('#1B2340')); [g(c, 60 + k * 126, 540, 126 + k * 126, 610, '#FFE2A8', '#F2B45E', r=26) for k in range(7) ]; g(c, 980, 486, 1140, 750, '#FFD58A', '#B87A3E', r=18); lit(c, 1060, 620, 320, 110)
    for x in (300, 1330): g(c, x - 8, 750, x + 8, 910, '#C9CEDC', '#7E86A0'); [c.drawCircle(x + dx, 922, 38, fp('#1B1D28')) or c.drawCircle(x + dx, 922, 17, fp('#B9BECE')) for dx in (-34, 34)]
    for k in range(6): g(c, 960 - k * 22, 752 + k * 34, 1160 - k * 22, 772 + k * 34, '#D9DEEE', '#8A92AC', r=3)
    c.drawLine(950, 640, 830, 940, st(7, '#C9CEDC')); c.drawLine(1170, 640, 1060, 940, st(7, '#C9CEDC'))
RUNWAY = Set25('ml_runway', [('back', .4, _rw_back), ('jet', .85, _rw_jet)], subject=(1040, 600))
def _g5_back(c):
    g(c, X0, Y0, X1, 760, '#3A4488', '#2A3264'); g(c, X0, 760, X1, Y1, '#6A7298', '#2E3458'); x0, y0, x1, y1 = X0, 110, X1, 640; c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); g(c, x0, y0, x1, y1, '#8FB8E8', '#E9D8C8'); g(c, x0, 580, x1, y1, '#8A92AC', '#6E7690')
    p = curve((700, 330), ((1000, 320), (1240, 330), (1330, 420)), ((1360, 470), (1300, 540), (1180, 560)), ((1000, 570), (800, 566), (700, 560))); p.close(); grad(c, p, 330, 566, '#FFFFFF', '#B4BACE'); g(c, X0, 330, 710, 562, '#FFFFFF', '#B4BACE'); c.drawPath(curve((1216, 372), ((1260, 380), (1290, 404), (1304, 426)), ((1270, 432), (1240, 430), (1208, 424))), fp('#1B2340')); [g(c, X0 + k * 60, 404, X0 + 26 + k * 60, 440, '#3A4A7A', '#23305E', r=8) for k in range(20)]; c.drawPath(curve((X0, 480), ((500, 490), (1000, 486), (1330, 462))), st(14, '#C8323E')); c.restore()
    [g(c, x, y0, x + 18, y1, '#5A66A8', '#3A4480') for x in range(X0, X1, 320)]; g(c, X0, 96, X1, 116, '#5A66A8', '#3A4480'); g(c, X0, 632, X1, 660, '#5A66A8', '#3A4480'); g(c, 1080, 0, 1500, 96, '#14213D', '#0B1230', r=8); text(c, 'GATE 52  LOS ANGELES', 1290, 66, 46, '#FFFFFF', align='center')
    for x in range(X0 + 40, X1, 170): g(c, x, 690, x + 140, 800, '#2E4482', '#16294A', r=12); g(c, x, 800, x + 140, 830, '#3A5698', '#23406C', r=8); g(c, x + 60, 830, x + 80, 900, '#8A92AC', '#4A5068')
GATE52 = Set25('ml_gate52', [('back', .6, _g5_back), ('floor', .9, lambda c: None)], subject=(1100, 520))

# ================================================================== graphics places drawn live
def dark_map(c, t, us=False):
    """a dark map table: the locked rough continents (jl_props._LAND) as navy shapes with a dotted grid"""
    from ml_map import LAND
    g(c, 0, 0, W, H, '#101A44', '#0B1230'); [c.drawLine(x, 0, x, H, st(1.5, '#2A3A78', 110)) for x in range(0, W, 120)]; [c.drawLine(0, y, W, y, st(1.5, '#2A3A78', 110)) for y in range(0, H, 120)]
    for pts in LAND:
        p = skia.Path(); p.moveTo(*pts[0]); n = len(pts)
        for i in range(n): a, b = pts[i], pts[(i + 1) % n]; p.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        p.close(); c.drawPath(p, fp('#2B3A7E')); c.save(); c.clipPath(p, doAntiAlias=True); b_ = p.getBounds(); [c.drawCircle(x, y, 2.4, fp('#7F95E0', 130)) for x in range(int(b_.left()), int(b_.right()), 18) for y in range(int(b_.top()), int(b_.bottom()), 18)]; c.restore(); c.drawPath(p, st(3, '#5C74D0', 150))
    glow(c, 960, 480, 900, '#5C74D0', 40)
def tumbler(c, x, y, r, t, drop=0.0):
    """the coin tumbler: a round glass drum on a steel stand; gold coins go in on the left, blank gray coins come out on the right"""
    contact(c, x, y + r + 150, r * 1.2, 150); c.drawPath(P((x - r * .8, y + r + 150), (x - r * .5, y + r * .5), (x + r * .5, y + r * .5), (x + r * .8, y + r + 150)), sp(linear(0, y + r * .5, 0, y + r + 150, [col('#6E7690'), col('#2A2E44')]))); c.drawCircle(x, y, r + 26, sp(linear(0, y - r, 0, y + r, [col('#C9CEDC'), col('#5A6078')]))); c.drawCircle(x, y, r, sp(linear(0, y - r, 0, y + r, [col('#2A2E4E'), col('#0E1020')])))
    c.save(); q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, doAntiAlias=True); rr_ = random.Random(3)
    for k in range(34): a = t * 2.4 + k * .9 + rr_.random(); d = r * (.35 + .6 * rr_.random()); m = .5 + .5 * math.sin(t * 1.3 + k); coin(c, x + math.cos(a) * d, y + math.sin(a) * d, 30, 'gold' if m > .45 else 'blank', t * 90 + k * 30)
    c.restore(); c.drawCircle(x, y, r, st(6, '#FFFFFF', 60)); c.drawArc(skia.Rect(x - r * .84, y - r * .84, x + r * .84, y + r * .84), 200, 60, False, st(16, '#FFFFFF', 60)); [c.drawCircle(x + math.cos(k * .785 + t) * (r + 13), y + math.sin(k * .785 + t) * (r + 13), 7, fp('#3A4058')) for k in range(8)]
def coin(c, x, y, r, kind='gold', rot=0):
    """gold bitcoin-style coin / blank gray coin"""
    a, b = ((GOLD_HI, GOLD_D) if kind == 'gold' else ('#C9CEDC', '#7E86A0')); c.drawCircle(x + 2, y + 4, r, fp('#000000', 80, blur=4)); c.drawCircle(x, y, r, sp(linear(0, y - r, 0, y + r, [col(a), col(b)]))); c.drawCircle(x, y, r * .76, st(max(1.5, r * .08), '#FFFFFF' if kind != 'gold' else '#FFE9B8', 150))
    if kind == 'gold': c.save(); c.translate(x, y); c.rotate(math.sin(rot * .017) * 12); text(c, 'B', 0, r * .38, r * 1.05, '#7A4E08', F_TITLE, 'center'); c.restore()
