"""Places batch 3 for Malone Lam (case 003): PACK, PARKING, LANE, ADOBE (flat-vector 2.5D). Teal = the bears only.

PACK - the packing kitchen (n036-n040). Checklist: small rented apartment kitchen, cream cabinets, microwave, window with blinds, wall clock; the table as a packing
  line, left to right: bears waiting, open bear + cash, stuffing bag, tape gun, open box with two bears looking out, stack of taped boxes. Cash guy BEHIND the table.
PARKING - parking garage at night (n043-n045). Checklist: concrete pillars with level paint + number, low ceiling with pipes + strip lights, bay lines, EXIT sign,
  wheel stops, oil stains; a dark sedan with its window down. Props: duffel(), van(), car() from ml_places2.
LANE - a quiet Connecticut street, DAY (n047-n055). Checklist: white + gray clapboard colonials with shutters and porches, big leafy trees, lawns, low dry-stone wall,
  mailbox, FOR SALE sign, two-lane road. Props: bow(), keys(), van(). Nobody is ever shown hit.
ADOBE - the New Mexico house at night (n016-n017). Checklist: rounded adobe walls, flat roof with parapet, wood beam ends (vigas), wooden door + lantern, coyote fence,
  chile string, yucca + cholla (no saguaro: that is Arizona), mesas, a sky full of stars. live: window(break_k), camera_led(); prop: tripod_phone(), brick().
MEASUREMENTS: PACK table top y=780, person s=.95 (feet 1050, hidden), bear 30 cm = 100 px; PARKING person s=.8, sedan s=.8 of 2 px/cm scale -> 1.32; LANE houses 1 px/cm,
  SUV s=.62 on the road (person would be s=.38); ADOBE person s=.5, door 335 px = 203 cm."""
from ml_places2 import *                                         # noqa: F401,F403
CARD = ('#C99A66', '#96683C')
def box(c, x, y, w=260, h=170, open_=False, peek=0, label=True):
    """cardboard shipping box, (x, y) = bottom centre; peek = bears looking out"""
    contact(c, x, y, w * .56, 130)
    if open_: grad(c, P((x - w / 2, y - h), (x - w / 2 - 52, y - h - 40), (x - w / 2 + 6, y - h - 48), (x - w / 2 + 22, y - h)), y - h - 48, y - h, '#B98A58', '#8E6238'); g(c, x - w / 2 + 8, y - h - 16, x + w / 2 - 8, y - h + 4, '#5E3F24', '#4A3018')
    for k in range(peek): bx = x + (k - (peek - 1) / 2) * 98; c.save(); c.clipRect(skia.Rect(-4000, -4000, 4000, y - h + 6)); plush(c, bx, y - h + 74, 150, rot=(-5, 6)[k % 2], shade=False); c.restore()
    g(c, x - w / 2, y - h, x + w / 2, y, *CARD); c.drawRect(skia.Rect(x + w * .3, y - h, x + w / 2, y), fp('#000000', 26))
    if open_: grad(c, P((x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + 26, y - h + 38), (x - w / 2 - 26, y - h + 38)), y - h, y - h + 38, '#DDB07C', '#B5824E')
    else: g(c, x - 17, y - h, x + 17, y - h * .52, '#E6D3AC', '#CDB384')
    if label: g(c, x - w * .4, y - h * .5, x - w * .02, y - h * .12, '#FBF7EE', '#DDD5C4'); text(c, 'FRAGILE', x - w * .21, y - h * .32, w * .105, '#A0202E', align='center'); [c.drawLine(x - w * .36, y - h * (.26 - k * .06), x - w * (.08 + k * .1), y - h * (.26 - k * .06), st(3, '#8A8478')) for k in range(2)]
def duffel(c, x, y, w=300, rot=0, open_k=0.0):
    """black duffel, (x, y) = bottom centre; open_k shows the cash"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(w / 300, w / 300); contact(c, 0, 0, 160, 140)
    for dx in (-2, 6): c.drawPath(curve((-74 + dx, -96), ((-60 + dx, -178), (60 + dx, -178), (74 + dx, -96))), st(10, '#3E425A' if dx > 0 else '#15182A'))
    if open_k: [bill(c, -70 + k * 34, -118 - (k % 2) * 12, 92, -14 + k * 8, thick=8) for k in range(5)]
    b = curve((-150, -30), ((-152, -104), (-130, -122), (-96, -122)), ((-30, -128), (30, -128), (96, -122)), ((130, -122), (152, -104), (150, -30)), ((148, 0), (-148, 0), (-150, -30))); b.close(); grad(c, b, -126, 0, '#3A3F56', '#12142A')
    for sx in (-1, 1): g(c, sx * 74 - 9, -122, sx * 74 + 9, -4, '#565C78', '#2A2E44')
    c.drawLine(-104, -112, 104, -112, st(5, '#8A92AC')); c.drawCircle(98, -112, 6, fp('#C9CEDC')); c.drawPath(curve((-138, -84), ((-136, -100), (-122, -112), (-104, -114))), st(6, '#FFFFFF', 60)); c.restore()

# ================================================================== PACK
def _p_back(c):
    g(c, X0, Y0, X1, 800, '#C9B48E', '#8E7A66'); g(c, X0, 800, X1, Y1, '#4A3A40', '#2A2028')
    for y in range(430, 640, 42): [c.drawRect(skia.Rect(x + (y // 42 % 2) * 42, y, x + (y // 42 % 2) * 42 + 80, y + 38), fp('#E9DCC0', 90)) for x in range(X0, X1, 84)]
    for x in range(X0, 640, 200): g(c, x, Y0, x + 192, 380, '#E6D6B6', '#BFA988', r=4); g(c, x + 20, Y0, x + 172, 350, '#EFE2C6', '#CDB898', r=3); c.drawCircle(x + 160, 326, 7, fp('#7E6A50'))
    for x in range(1330, X1, 200): g(c, x, Y0, x + 192, 380, '#E6D6B6', '#BFA988', r=4); g(c, x + 20, Y0, x + 172, 350, '#EFE2C6', '#CDB898', r=3); c.drawCircle(x + 32, 326, 7, fp('#7E6A50'))
    shadow(c, X0, 384, 632, 400, 100, 12); shadow(c, 1330, 384, X1, 400, 100, 12)
    g(c, 710, 110, 1250, 470, '#F6EEDD', '#CDBFA4'); g(c, 734, 134, 1226, 446, '#0B1230', '#3A2E6E'); [tower(c, 740 + k * 82, 446, 74, 90 + (k * 53) % 110, k + 70) for k in range(6)]
    for y in range(140, 336, 21): g(c, 730, y, 1230, y + 14, '#F6EEDD', '#D2C3A6'); 
    for x in (850, 1110): c.drawLine(x, 134, x, 336, st(2.5, '#A89878'))
    g(c, 700, 462, 1260, 482, '#F6EEDD', '#BFB092')
    g(c, X0, 640, X1, 668, '#F1E8D6', '#BFB19A'); g(c, X0, 668, X1, 880, '#D9C7A4', '#A08C70'); [g(c, x + 10, 684, x + 186, 860, '#E6D6B6', '#B7A382', r=4) for x in range(X0, X1, 200)]
    contact(c, 300, 642, 150, 90); g(c, 160, 478, 448, 640, '#3A3F56', '#1B1D2E', r=8); g(c, 176, 494, 358, 624, '#12142A', '#23273A', r=5); text(c, '2:14', 404, 528, 32, '#8FE0FF', align='center'); [c.drawCircle(386 + (k % 3) * 18, 556 + (k // 3) * 20, 6, fp('#8A92AC')) for k in range(9)]
    c.drawCircle(1290, 250, 0, fp('#000000'))
    contact(c, 1560, 642, 90, 90); g(c, 1490, 520, 1632, 640, '#C9CEDC', '#7E86A0', r=10); [g(c, 1512 + k * 52, 508, 1552 + k * 52, 524, '#C98A4A', '#8E5A2A', r=6) for k in range(2)]                    # toaster
    g(c, 560, 560, 584, 640, '#8E3A3A', '#5E2226', r=5); g(c, 594, 540, 618, 640, '#E8C86A', '#A8862E', r=5); lit(c, 960, -40, 900, 70, '#FFF1CC'); g(c, 560, -20, 1360, 14, '#FFFFFF', '#FFF1CC', r=8)      # tube light
PT = 780
def _p_table(c):
    shadow(c, X0, PT + 10, X1, PT + 40, 110, 18); g(c, X0, PT, X1, PT + 34, '#C98F5C', '#96643A'); g(c, X0, PT + 34, X1, PT + 74, '#7E5230', '#5A3820'); g(c, X0, PT + 74, X1, Y1, '#2E2230', '#1A1420')
    y = PT + 16
    for k, (x, h) in enumerate(((90, 200), (228, 208), (30, 170), (300, 172))): plush(c, x, y + (6 if k > 1 else -4), h, rot=(-4, 3, -8, 7)[k])
    plush(c, 540, y, 226, state='open'); bill(c, 716, y - 14, 100, -4); bill(c, 722, y - 32, 100, 5)
    c.save(); c.translate(120, 0); contact(c, 930, y, 110, 100); b = curve((830, y), ((806, y - 90), (822, y - 170), (872, y - 176)), ((910, y - 190), (950, y - 190), (988, y - 176)), ((1040, y - 170), (1056, y - 90), (1032, y))); b.close(); grad(c, b, y - 188, y, '#F2F4FA', '#B4BACC', 235)     # bag of stuffing
    r = random.Random(3); [c.drawCircle(930 + r.uniform(-58, 58), y - 178 + r.uniform(-24, 12), r.uniform(15, 27), fp('#FFFFFF' if k % 2 else '#E4E8F2')) for k in range(13)]; text(c, 'TOY STUFFING', 931, y - 74, 28, '#4A5A86', align='center'); c.restore()
    c.save(); c.translate(1216, y - 34); c.drawCircle(-22, 0, 35, fp('#D9B98A')); c.drawCircle(-22, 0, 17, fp('#8A6A44')); grad(c, P((-6, -28), (46, -36), (60, -8), (22, 6), (30, 36), (2, 36)), -36, 36, '#C8323E', '#7A141E'); c.restore()                # tape gun
    box(c, 1420, y, 280, 170, open_=True, peek=2)
    box(c, 1740, y, 250, 132); box(c, 1756, y - 132, 220, 116)
PACK = Set25('ml_pack', [('back', .55, _p_back), ('table', 1.0, _p_table)], actors_after='back', subject=(900, 560))

# ================================================================== PARKING
def _g_back(c):
    g(c, X0, Y0, X1, 640, '#4A4E70', '#34375A'); g(c, X0, 640, X1, Y1, '#6A6C8A', '#24253E')
    g(c, X0, Y0, X1, 150, '#23254A', '#2E3158')
    for y, w in ((60, 26), (112, 16)): g(c, X0, y, X1, y + w, '#7A7E9E', '#4A4E70')
    g(c, X0, 90, X1, 98, '#A03A3A', '#6A1E24')
    for x in (150, 700, 1250, 1800): g(c, x - 140, 150, x + 140, 166, '#E9EEF8', '#C9D4EC', r=4); lit(c, x, 162, 330, 95, '#DCE6FF'); c.drawPath(P((x - 130, 166), (x + 130, 166), (x + 330, 640), (x - 330, 640)), sp(linear(0, 166, 0, 640, [col('#DCE6FF', 46), col('#DCE6FF', 0)])))
    g(c, X0, 430, X1, 640, '#5E628A', '#40446A'); g(c, X0, 424, X1, 436, '#E8B33A', '#B0801A')                                                             # low wall with a yellow band
    for x in range(-150, 2150, 190): c.drawPath(P((x, 640), (x + 9, 640), (x + (x - 960) * .5 + 14, 800), (x + (x - 960) * .5, 800)), fp('#E9ECF4', 170))
    for i, (x, k, pc) in enumerate(((330, 'suv', 5), (880, 'sedan', 2), (1680, 'super', 0))): car(c, x, 664, .42, k, *(('#6E7690', '#3A4058'), ('#7A5A5A', '#40282E'), ('#8A92AC', '#4A5068'))[i], lights=False)
    g(c, 1090, 210, 1270, 282, '#A01E2E', '#6A0F1C', r=6); text(c, 'EXIT', 1180, 264, 52, '#FFFFFF', F_TITLE, 'center'); c.drawLine(1120, 150, 1120, 212, st(4, '#23254A')); c.drawLine(1240, 150, 1240, 212, st(4, '#23254A')); lit(c, 1180, 250, 150, 70, '#FF6070')
def _g_mid(c):
    for x, n in ((250, 'B2'), (1560, 'B3')):
        contact(c, x, 806, 110, 120); g(c, x - 78, Y0, x + 78, 800, '#8A8EB0', '#565A80'); c.drawRect(skia.Rect(x + 40, Y0, x + 78, 800), fp('#000000', 50)); g(c, x - 78, 520, x + 78, 660, '#E8B33A', '#B0801A'); text(c, n, x, 620, 92, '#23254A', F_TITLE, 'center')
        for k in range(5): c.drawPath(P((x - 78 + k * 40, 800), (x - 58 + k * 40, 800), (x - 78 + k * 40 + 34, 752), (x - 98 + k * 40 + 34, 752)), fp('#23254A', 160)) if k < 4 else None
    c.drawOval(skia.Rect(520, 920, 760, 960), fp('#12142A', 120)); c.drawOval(skia.Rect(700, 946, 800, 968), fp('#12142A', 100))
PARKING = Set25('ml_parking', [('back', .5, _g_back), ('mid', .85, _g_mid)], subject=(900, 600))

def trunk_lid(c, x, y, s=1.0, v=('#3A4066', '#0E1020')):
    """raised trunk lid + dark opening; (x, y) = the hinge (trunk top, cabin side), car facing right"""
    c.save(); c.translate(x, y); c.scale(s, s); grad(c, P((-172, 2), (4, -8), (4, 26), (-168, 34)), -8, 34, '#05060F', '#12142A'); grad(c, curve((0, -4), ((-22, -60), (-52, -140), (-92, -196)), ((-104, -206), (-122, -198), (-116, -184)), ((-84, -120), (-60, -50), (-34, 2))), -200, 2, *v); lit(c, -70, 6, 90, 110, '#FFF3CE'); c.restore()
def van(c, x, y, s=1.0, door=0.0):
    """white cargo van, side view facing LEFT; s=1 -> 5.5 m = 1100 px; door 0..1 slides the side door open"""
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 540, 160)
    p = curve((-540, -70), ((-546, -170), (-520, -200), (-470, -214)), ((-420, -330), (-380, -420), (-300, -424)), ((0, -430), (300, -430), (520, -420)), ((540, -400), (544, -200), (540, -70))); p.close(); grad(c, p, -430, -60, '#FAFAFC', '#A9AEC2')
    w = curve((-440, -216), ((-400, -310), (-372, -380), (-300, -384)), ((-280, -384), (-250, -384), (-226, -384))); w.lineTo(-226, -216); w.close(); grad(c, w, -384, -216, '#4A5A92', '#12162E')
    if door: g(c, -196, -388, -196 + 250 * door, -88, '#23253A', '#0B0D1C')
    g(c, -196 + 250 * door, -392, 54 + 250 * door, -84, '#F0F1F6', '#9CA2B8', r=8); g(c, -176 + 250 * door, -250, -140 + 250 * door, -240, '#4A5068', '#3A4058', r=3); c.drawLine(-210, -400, -210, -78, st(4, '#7E859E'))
    c.drawRect(skia.Rect(-536, -112, 538, -96), fp('#5A6078', 120)); g(c, -536, -176, -486, -140, '#FFFFFF', '#FFE9B8', r=8)
    for q in (-340, 340): c.drawCircle(q, -72, 88, fp('#6E748C')); c.drawCircle(q, -72, 78, fp('#1B1D28')); c.drawCircle(q, -72, 48, fp('#B9BECE')); c.drawCircle(q, -72, 14, fp('#5A6078'))
    c.restore()
def bow(c, x, y, s=1.0, v=(GOLD, '#D68408')):
    """big gift bow; brand gold = the money the gift came from"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        tl = P((0, 4), (sx * 22, 0), (sx * 58, 72), (sx * 38, 66), (sx * 28, 84)); grad(c, tl, 0, 84, v[0], v[1]); lp = curve((0, 0), ((sx * 26, -62), (sx * 96, -56), (sx * 90, -8)), ((sx * 86, 28), (sx * 30, 26), (0, 0))); lp.close(); grad(c, lp, -56, 26, v[0], v[1]); c.drawPath(curve((sx * 14, -4), ((sx * 34, -34), (sx * 66, -34), (sx * 70, -10))), st(6, v[1], 170))
    g(c, -15, -16, 15, 16, v[0], v[1], r=8); c.restore()
def keys(c, x, y, s=1.0, rot=0):
    """car key + ring with the small gift bow still tied on"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shadow(c, -90, 6, 110, 34, 120, 9); c.drawCircle(-46, 0, 30, st(8, '#C9CEDC')); g(c, -22, -26, 74, 26, '#2E3248', '#12142A', r=20); [c.drawCircle(4 + k * 24, 0, 8, fp('#8A92AC')) for k in range(3)]; g(c, 70, -9, 132, 9, '#D9DEEE', '#8A92AC', r=3); bow(c, -76, -12, .62); c.restore()

# ================================================================== LANE (day)
def tree(c, x, y, h, seed, tones=('#7FB25A', '#4E8A45', '#356B3C')):
    r = random.Random(seed); g(c, x - h * .035, y - h * .5, x + h * .035, y, '#7E5A3E', '#4E3626'); [c.drawLine(x, y - h * .42, x + sx * h * .15, y - h * .62, st(h * .026, '#6A4A32')) for sx in (-1, 1)]
    for v, n, dy in ((tones[2], 13, .03), (tones[1], 12, 0), (tones[0], 9, -.05)):
        for k in range(n): a = r.uniform(0, 6.28); d = r.uniform(0, .24) * h; c.drawCircle(x + math.cos(a) * d - (h * .03 if v == tones[0] else 0), y - h * .7 + dy * h + math.sin(a) * d * .75, r.uniform(.075, .125) * h, fp(v))
def colonial(c, x, base, w, h, wall, shut, lit_=False):
    g(c, x, base - h, x + w, base, *wall); [c.drawLine(x, base - h + k * 13, x + w, base - h + k * 13, st(1.5, '#8A93A8', 80)) for k in range(int(h // 13))]
    c.drawPath(P((x - 22, base - h + 6), (x + w * .18, base - h - h * .42), (x + w * .82, base - h - h * .42), (x + w + 22, base - h + 6)), sp(linear(0, base - h * 1.42, 0, base - h, [col('#6E7690'), col('#444A62')]))); g(c, x + w * .7, base - h * 1.55, x + w * .8, base - h * 1.12, '#A05A48', '#74382E')
    g(c, x - 22, base - h, x + w + 22, base - h + 10, '#FFFFFF', '#D9DEE8')
    for row in range(2):
        for k in range(5):
            if row == 1 and k == 2: continue
            wx = x + w * (.1 + k * .2); wy = base - h * (.84 - row * .48); ww, wh = w * .078, h * .27; g(c, wx - ww / 2 - 4, wy - 4, wx + ww / 2 + 4, wy + wh + 4, '#FFFFFF', '#E4E8F0'); g(c, wx - ww / 2, wy, wx + ww / 2, wy + wh, '#8FB0D8', '#4E6E9E'); c.drawLine(wx, wy, wx, wy + wh, st(2.5, '#FFFFFF')); c.drawLine(wx - ww / 2, wy + wh / 2, wx + ww / 2, wy + wh / 2, st(2.5, '#FFFFFF')); [g(c, wx + sx * (ww / 2 + 13) - 8, wy - 2, wx + sx * (ww / 2 + 13) + 8, wy + wh + 2, *shut) for sx in (-1, 1)]
    dx = x + w * .5; g(c, dx - w * .085, base - h * .5, dx + w * .085, base, '#FFFFFF', '#D9DEE8'); c.drawPath(P((dx - w * .11, base - h * .5), (dx, base - h * .62), (dx + w * .11, base - h * .5)), fp('#FFFFFF')); g(c, dx - w * .045, base - h * .43, dx + w * .045, base, '#A03038', '#6A1A22'); c.drawCircle(dx + w * .03, base - h * .2, 4, fp('#E8C86A')); g(c, dx - w * .12, base - 10, dx + w * .12, base + 6, '#D2D6E0', '#A0A6B8')
def _l_back(c):
    g(c, X0, Y0, X1, 620, '#6FA8E0', '#DCEBF6'); r = random.Random(4)
    for x, y, q in ((260, 110, 1.1), (980, 70, .8), (1560, 150, 1.2)): [c.drawCircle(x + dx * q, y + dy * q, rr * q, fp('#FFFFFF', 215)) for dx, dy, rr in ((-70, 10, 34), (-26, -12, 46), (30, -6, 42), (74, 12, 30))]
    for k in range(26): tree(c, X0 + k * 96 + r.uniform(-20, 20), 600, r.uniform(200, 290), k, ('#7EA88A', '#5E8E78', '#4C7A6A'))
def _l_houses(c):
    g(c, X0, 588, X1, Y1, '#8CC063', '#4E8A45')
    colonial(c, 150, 620, 480, 236, ('#FBFCFE', '#D9E0EA'), ('#23406C', '#16294A')); colonial(c, 1130, 616, 520, 250, ('#C9D2DE', '#A0ACC0'), ('#2E3248', '#1B1D2E')); colonial(c, 1900, 620, 420, 230, ('#F4E6C8', '#D9C49A'), ('#7A2E3A', '#4E1A24'))
    for x0, x1, v in ((352, 428, 1), (1352, 1428, 1)): c.drawPath(P((x0, 626), (x1, 626), (x1 + 46, 760), (x0 - 46, 760)), fp('#D9D2C6'))
    for x in (170, 250, 540, 610, 1150, 1240, 1560, 1640): [c.drawCircle(x + dx, 624 - dy, 19, fp(v)) for dx, dy, v in ((-16, 0, '#3E7A42'), (14, 2, '#4E8A45'), (0, 11, '#6AA552'))]
    for x, h, k in ((-60, 560, 31), (800, 600, 32), (1790, 580, 33)): c.drawOval(skia.Rect(x - 190, 700, x + 210, 746), fp('#2E6A34', 110)); tree(c, x, 722, h, k)
    g(c, 990, 610, 1000, 742, '#FFFFFF', '#C9CEDC'); g(c, 990, 614, 1090, 622, '#FFFFFF', '#C9CEDC'); g(c, 1006, 630, 1096, 700, '#C8323E', '#8E1420', r=4); text(c, 'FOR', 1051, 660, 30, '#FFFFFF', F_TITLE, 'center'); text(c, 'SALE', 1051, 690, 30, '#FFFFFF', F_TITLE, 'center')
def _l_road(c):
    r = random.Random(8)
    for row in range(2):                                                                                                             # dry-stone wall
        x = X0
        while x < X1:
            w = r.uniform(40, 82)
            if not (640 < x < 720): g(c, x, 734 + row * 24, x + w - 4, 757 + row * 24, r.choice(('#B4B4BC', '#A0A2B0', '#C4BFB8')), '#7A7C8E', r=8)
            x += w
    g(c, X0, 782, X1, 806, '#7CB458', '#5E9A4A'); g(c, X0, 804, X1, 818, '#D9D6D2', '#A9A7AC'); g(c, X0, 818, X1, Y1, '#6E7284', '#4A4D60'); [g(c, x, 930, x + 120, 940, '#F2D27A', '#D9B34A') for x in range(X0, X1, 220)]
    r = random.Random(2); [c.drawCircle(r.uniform(X0, X1), r.uniform(830, Y1), r.uniform(1, 2.6), fp('#8E92A6', 130)) for _ in range(240)]
    contact(c, 700, 812, 24, 90); g(c, 694, 700, 706, 812, '#8E6A48', '#5E4228'); g(c, 662, 664, 738, 706, '#2E3248', '#1B1D2E', r=16); g(c, 734, 668, 742, 690, '#C8323E', '#8E1420')
LANE = Set25('ml_lane', [('back', .3, _l_back), ('houses', .6, _l_houses), ('road', .9, _l_road)], subject=(960, 620))

# ================================================================== ADOBE (night)
def _a_back(c):
    g(c, X0, Y0, X1, 640, '#0B1230', '#4E3472'); r = random.Random(12); [c.drawCircle(r.uniform(X0, X1), r.uniform(Y0, 520), r.uniform(.8, 2.4), fp('#FFFFFF', r.randint(60, 230))) for _ in range(300)]
    for k in range(260): u = r.random(); x = 200 + u * 1500; y = 380 - u * 330 + r.gauss(0, 46); c.drawCircle(x, y, r.uniform(.7, 1.7), fp('#D9D0FF', 130))                                # Milky Way
    for pts, a, b in ((((X0, 560), (60, 548), (120, 470), (520, 462), (590, 560), (900, 575), (1000, 500), (1500, 494), (1580, 580), (X1, 590)), '#3E3068', '#2A2450'), (((X0, 610), (500, 596), (760, 560), (980, 562), (1100, 612), (1700, 604), (X1, 620)), '#2E2656', '#1E1A40')): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.lineTo(X1, 700); p.lineTo(X0, 700); p.close(); grad(c, p, 460, 660, a, b)
    g(c, X0, 630, X1, Y1, '#4E3E62', '#1E1834')
WIN = (1050, 500, 1230, 650)
def _a_house(c):
    x = 300
    while x < 480: h = 170 + 14 * math.sin(x * .9); g(c, x, 800 - h, x + 13, 800, '#8A6A54', '#4E3A38', r=4); x += 15                                                             # coyote fence
    x = 1500
    while x < 1800: h = 170 + 14 * math.sin(x * .7); g(c, x, 800 - h, x + 13, 800, '#8A6A54', '#4E3A38', r=4); x += 15
    b = curve((470, 806), ((466, 600), (462, 480), (484, 420)), ((500, 384), (560, 378), (620, 380)), ((760, 376), (800, 384), (812, 350)), ((826, 316), (900, 306), (1000, 308)), ((1200, 304), (1420, 306), (1470, 326)), ((1520, 350), (1514, 600), (1516, 806))); b.close(); grad(c, b, 300, 806, '#D09A72', '#8A5650')
    c.save(); c.clipPath(b, doAntiAlias=True); r = random.Random(6); [c.drawOval(skia.Rect(q := r.uniform(460, 1500), w := r.uniform(330, 780), q + r.uniform(30, 120), w + r.uniform(4, 12)), fp('#FFFFFF' if k % 2 else '#5E3440', 14)) for k in range(70)]; g(c, 1400, 300, 1530, 810, '#5E3448', '#3A2038') if False else None; c.restore()
    for x in range(860, 1480, 88): shadow(c, x - 12, 396, x + 18, 448, 90, 6); g(c, x - 13, 372, x + 13, 400, '#9A6E4A', '#5E3E2C', r=12); c.drawCircle(x, 386, 8, fp('#B98A60'))                                    # vigas
    for x in range(530, 800, 88): g(c, x - 12, 440, x + 12, 465, '#9A6E4A', '#5E3E2C', r=11)
    g(c, 1290, 460, 1456, 802, '#6E4630', '#4A2C22', r=10); g(c, 1304, 474, 1442, 802, '#A8703E', '#6E4426', r=8); [c.drawLine(1304 + k * 34, 478, 1304 + k * 34, 800, st(3, '#5E3820')) for k in range(1, 4)]; [g(c, 1304, y, 1442, y + 11, '#3A3040', '#23202E') for y in (530, 724)]; c.drawCircle(1424, 646, 8, fp('#D9B36A'))
    g(c, 1262, 800, 1484, 818, '#B08A78', '#7E5E5E', r=4); lit(c, 1484, 500, 190, 120, '#FFC060'); g(c, 1474, 478, 1496, 518, '#FFE9B8', '#FFC060', r=4); g(c, 1470, 470, 1500, 480, '#23202E', '#23202E', r=3); g(c, 1470, 516, 1500, 523, '#23202E', '#23202E', r=3)
    g(c, 560, 540, 700, 664, '#6E4630', '#4A2C22', r=8); g(c, 574, 554, 686, 650, '#2A2E56', '#141834'); c.drawLine(630, 554, 630, 650, st(6, '#6E4630')); c.drawLine(574, 600, 686, 600, st(6, '#6E4630'))
    [c.drawOval(skia.Rect(1000 + 7 * math.sin(k * 2.3) - 8, 440 + k * 13, 1000 + 7 * math.sin(k * 2.3) + 8, 462 + k * 13), fp('#B02A30' if k % 2 else '#8A1A22')) for k in range(12)]                                          # chile ristra
    g(c, 1176, 330, 1232, 338, '#C9CEDC', '#8A92AC', r=3); g(c, 1160, 336, 1224, 366, '#E9ECF4', '#A0A6BC', r=9); c.drawCircle(1164, 351, 11, fp('#12142A')); c.drawCircle(1164, 351, 5, fp('#4A5A92'))                               # security camera under the parapet
    contact(c, 990, 806, 520, 110)
def _a_yard(c):
    c.drawPath(P((1296, 812), (1450, 812), (1330, 1000), (1060, 1000)), fp('#8A6E7E', 150)); g(c, X0, 990, X1, Y1, '#3A3C54', '#23253A'); g(c, X0, 984, X1, 996, '#8A86A0', '#5E5A78')
    def yucca(x, y, h): [c.drawPath(P((x - 5, y), (x + 5, y), (x + math.cos(a) * h, y - math.sin(a) * h)), fp('#5E7A5E' if k % 2 else '#46624E')) for k, a in enumerate([.35 + j * .19 for j in range(14)])]; g(c, x - 3, y - h * 1.7, x + 3, y - h * .6, '#A89A78', '#7A6E54'); [c.drawCircle(x + (-1) ** k * 9, y - h * (1.2 + k * .06), 8, fp('#E9E0CC')) for k in range(8)]
    for x, y, h in ((180, 900, 96), (420, 940, 74), (1690, 920, 104)): contact(c, x, y, h * .7, 90); yucca(x, y, h)
    x, y = 1830, 880; [c.drawLine(x, y, x + dx, y - dy, st(20, '#5A6A5A')) for dx, dy in ((0, 130),)]; [c.drawLine(x, y - q, x + dx, y - q - 52, st(16, '#5A6A5A')) for dx, q in ((-52, 50), (48, 84), (-30, 118), (36, 126))]                          # cholla
    for x, y, q in ((620, 930, 34), (700, 950, 22), (1560, 950, 28)): contact(c, x, y, q * 1.6, 80); c.drawOval(skia.Rect(x - q * 1.5, y - q, x + q * 1.5, y + q * .4), fp('#7A6880'))
ADOBE = Set25('ml_adobe', [('back', .3, _a_back), ('house', .7, _a_house), ('yard', .9, _a_yard)], subject=(1000, 580))
def window(c, t, k=1.0, inside=True):
    """house layer: the big window; k 0 = whole, 1 = smashed; inside = the burglar's silhouette with a flashlight"""
    x0, y0, x1, y1 = WIN; g(c, x0 - 16, y0 - 16, x1 + 16, y1 + 16, '#6E4630', '#4A2C22', r=8); g(c, x0, y0, x1, y1, '#1A1E44', '#0B0E28')
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    if inside: fx = 1168 + 22 * math.sin(t * 1.3); c.drawPath(P((1118, 590), (fx + 80, 520), (fx + 80, 640)), sp(linear(1118, 0, 1240, 0, [col('#FFF3CE', 210), col('#FFF3CE', 40)]))); sil(c, 1096, 792, 270, 2, 255, '#050718'); c.drawCircle(1118, 590, 9, fp('#FFFFFF'))
    if k < .5: g(c, x0, y0, x1, y1, '#4A5A92', '#2A2E56'); c.drawPath(P((x0 + 30, y0), (x0 + 70, y0), (x0 + 20, y1), (x0 - 20, y1)), fp('#FFFFFF', 50))
    else:
        r = random.Random(7); n = 16
        for j in range(n):                                                                                                             # shards left in the frame
            u, v = j / n, (j + 1) / n
            def edge(q): q = (q % 1) * 4; return (x0 + (x1 - x0) * q, y0) if q < 1 else (x1, y0 + (y1 - y0) * (q - 1)) if q < 2 else (x1 - (x1 - x0) * (q - 2), y1) if q < 3 else (x0, y1 - (y1 - y0) * (q - 3))
            a, b_ = edge(u), edge(v); m = r.uniform(.24, .5); q = ((a[0] + b_[0]) / 2 * (1 - m) + 1140 * m, (a[1] + b_[1]) / 2 * (1 - m) + 575 * m); c.drawPath(P(a, b_, q), sp(linear(0, y0, 0, y1, [col('#BFD0F0', 170), col('#7E92C8', 130)]))); c.drawLine(*a, *q, st(1.6, '#FFFFFF', 170))
    c.restore()
    if k >= .5: r = random.Random(3); [c.drawPath(P((x := r.uniform(1030, 1260), y := r.uniform(806, 826)), (x + r.uniform(6, 18), y - r.uniform(2, 9)), (x + r.uniform(4, 12), y + 5)), fp('#C9D8F6', 220)) for _ in range(20)]; brick(c, 1108, 818, .5, -8)
def brick(c, x, y, s=1.0, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shadow(c, -48, 4, 52, 28, 120, 6); g(c, -50, -24, 50, 24, '#C2604A', '#7E3628', r=4); [c.drawCircle(q, 0, 7, fp('#5E261E')) for q in (-24, 0, 24)]; c.restore()
def camera_led(c, t):
    if t % 1.0 < .6: c.drawCircle(1212, 346, 4.5, fp('#FF3040')); lit(c, 1212, 346, 40, 170, '#FF3040')
    c.drawPath(P((1156, 351), (980, 620), (1290, 700)), sp(linear(0, 351, 0, 700, [col('#FF6070', 60), col('#FF6070', 0)])))
def tripod_phone(c, t, x=330, y=1050, s=1.0):
    """across the street: a phone on a tripod streams the house (its screen shows the same house, tiny)"""
    c.save(); c.translate(x, y); c.scale(s, s); [c.drawLine(0, -250, dx, 0, st(13, '#15182A')) for dx in (-96, 8, 104)]; contact(c, 0, 0, 120, 120); c.drawLine(0, -330, 0, -240, st(16, '#23273A')); g(c, -178, -520, 178, -322, '#23273A', '#0E1020', r=22); c.save(); c.clipRect(skia.Rect(-160, -504, 160, -338)); g(c, -160, -504, 160, -338, '#0B1230', '#4E3472')
    g(c, -160, -390, 160, -338, '#4E3E62', '#2A2244'); g(c, -96, -456, 110, -374, '#D09A72', '#8A5650', r=8); g(c, 20, -430, 56, -400, '#FFF3CE', '#FFD58A'); g(c, 72, -432, 98, -374, '#A8703E', '#6E4426'); g(c, -72, -424, -44, -402, '#2A2E56', '#141834'); c.restore()
    if t % 1.2 < .8: c.drawCircle(-134, -482, 9, fp('#FF3040'))
    text(c, 'LIVE', -118, -473, 26, '#FFFFFF'); lit(c, 0, -420, 240, 46, '#BFD9FF'); c.restore()
