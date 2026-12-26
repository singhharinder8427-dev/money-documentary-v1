"""Shared shot pieces for Malone Lam (case 003): the office with props ON the desk, the evidence board with this case's exhibits, hands, blade, small props."""
from ml_core import *                                            # noqa: F401,F403
from ml_places4 import *                                         # noqa: F401,F403
from engine import props as EP, props_btc as PB, paper as PP
from hk_props import FG                                           # flat_gta: jointless crowd silhouettes (rule 72)
import skia
SMOOTH = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
DESK_Y = 776                                                     # where things sit on the office desk (front layer)
def office(c, t, cam, actors=None, desk=None, board=None):
    """detective's office; desk(c) draws on the desk top (front layer space), board(c, t) on the cork board (mid layer space)"""
    OF.frame(c, t, cam, actors=actors, mid_live=board)
    if desk: c.save(); OF._cam(c, cam, OF.DEPTH['front']); desk(c); c.restore()
def blurred(c, r, fn): c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(r, r))); fn(c); c.restore()
def fist(c, x, y, s=1.0, rot=0, sleeve=('#26262E', '#101014'), skin='#E9B98F', cuff='#FFFFFF', L=460):
    """a hand reaching in, arm running off to the right (rot turns it); fingers at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawPath(P((84, -44), (L, -78), (L, 78), (84, 44)), sp(linear(0, -80, 0, 80, [col(sleeve[0]), col(sleeve[1])])))
    if cuff: g(c, 66, -46, 98, 46, cuff, '#C9CEDC', r=8)
    c.drawPath(_hand(), fp(skin)); [c.drawLine(-34 + k * 3, -20 + k * 17, 4, -22 + k * 17, st(3, '#000000', 60)) for k in range(4)]; c.restore()
def _hand():
    p = curve((78, -36), ((40, -46), (0, -48), (-26, -40)), ((-46, -34), (-48, 32), (-26, 38)), ((0, 46), (40, 44), (78, 36))); p.close(); return p
def blade(c, x, y, s=1.0, rot=0):
    """brass letter opener, tip at (x, y), handle up and to the right"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawPath(P((0, 0), (16, -26), (150, -26), (150, -4)), sp(linear(0, -26, 0, 0, [col('#F4F6FB'), col('#9AA2BC')]))); g(c, 146, -34, 160, 6, '#D9B36A', '#8E6A34', r=4); g(c, 158, -28, 270, 0, '#8E3A2E', '#54201A', r=10); c.restore()
def seam_pt(u):
    p = skia.Path(); p.moveTo(*SEAM[0]); p.cubicTo(*SEAM[1], *SEAM[2], *SEAM[3]); m = skia.PathMeasure(p, False); q, _ = m.getPosTan(m.getLength() * u); return q.x(), q.y()
def bear_cut(c, x, y, h, u):
    """closed bear with the seam cut open up to u (0..1); returns the blade tip in canvas coords"""
    plush(c, x, y, h); k = h / 420; c.save(); c.translate(x, y); c.scale(k, k); n = 14; pts = [seam_pt(u * i / n) for i in range(n + 1)]
    if u > .02: a = [(px + 15 * math.sin(math.pi * min(1, i / n * 1.05)), py - 5) for i, (px, py) in enumerate(pts)]; b = [(px - 13 * math.sin(math.pi * min(1, i / n * 1.05)), py + 5) for i, (px, py) in enumerate(pts)]; c.drawPath(path(a + b[::-1]), fp('#3A2B24')); [c.drawCircle(px - 13, py + 6, 6, fp(STUFF)) for px, py in b[2:-1:2]]
    c.restore(); px, py = pts[-1]; return x + px * k, y + py * k
def bearimg(c, x, y, h, i=0, a=255, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.drawImageRect(bear_img(i % 3), skia.Rect(-h * .475, -h, h * .475, 0), SMOOTH, fp('#FFFFFF', a)); c.restore()

# ------------------------------------------------------------------ the evidence board of this case (office board space 110..860 x 150..600)
def photo(c, x, y, w, h, inner, label, rot=0, k=1.0):
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot); c.drawRect(skia.Rect(-w / 2 + 5, -h / 2 + 7, w / 2 + 7, h / 2 + 9), fp('#000000', 100, blur=7)); g(c, -w / 2, -h / 2, w / 2, h / 2, '#FFFFFF', '#F0EEE8'); c.save(); c.translate(-w / 2 + 7, -h / 2 + 7); c.clipRect(skia.Rect(0, 0, w - 14, h - 34)); inner(c, w - 14, h - 34); c.restore()
    text(c, label, 0, h / 2 - 9, 19, '#1B2340', F_TYPE, 'center'); c.restore(); OF.pin(c, x, y - h * k / 2 + 6)
def pic_phone(c, w, h): g(c, 0, 0, w, h, '#4A3426', '#2A1C14'); c.save(); c.translate(w / 2 - 1330 * .62, h * .55 - 846 * .62); c.scale(.62, .62); ring(c, 0, 1); c.restore()
def pic_bear(c, w, h): g(c, 0, 0, w, h, '#2E3770', '#171C44'); bearimg(c, w / 2, h + 4, h * 1.02)
def pic_street(c, w, h): g(c, 0, 0, w, h, '#8FB8E8', '#DCEBF6'); g(c, 0, h * .6, w, h, '#7CB458', '#5E9A4A'); g(c, 0, h * .8, w, h, '#6E7284', '#4A4D60'); g(c, w * .3, h * .3, w * .72, h * .66, '#FBFCFE', '#D9E0EA'); c.drawPath(P((w * .26, h * .32), (w * .51, h * .1), (w * .76, h * .32)), fp('#5A6078')); [c.drawRect(skia.Rect(w * a, h * .4, w * a + 9, h * .54), fp('#4E6E9E')) for a in (.36, .46, .56, .64)]; c.drawCircle(w * .14, h * .4, h * .2, fp('#4E8A45')); c.drawCircle(w * .88, h * .42, h * .19, fp('#4E8A45'))
def pic_receipt(c, w, h): g(c, 0, 0, w, h, '#1A1440', '#2E1C56'); c.save(); c.translate(w / 2, h * .56); c.scale(h / 900, h / 900); club_receipt(c, 0, 0, 569000, 860, 0); c.restore()
def pic_dock(c, w, h): g(c, 0, 0, w, h, '#3E58B4', '#0B1230'); cell(c, w / 2, h * .52, 1.2, 24)
PICS = dict(phone=(pic_phone, 'THE CALL', 225, 262, -4), bear=(pic_bear, 'THE MAIL', 484, 246, 3), street=(pic_street, 'DANBURY', 738, 266, -3), receipt=(pic_receipt, 'THE CLUBS', 300, 482, 3), dock=(pic_dock, 'THE PHONE', 600, 486, -3))
def exhibits(c, t, st, strings=()):
    """st = {name: 0..1}; strings = ((a, b, u), ...)"""
    for a, b, u in strings:
        pa, pb = [(PICS[q][2], PICS[q][3] - 64) if isinstance(q, str) else q for q in (a, b)]; string(c, pa, pb, u, 34, 4)
    for nm, k in st.items():
        if k: fn, lab, x, y, rot = PICS[nm]; photo(c, x, y, 172, 152, fn, lab, rot, k)
def note(c, x, y, s, k=1.0, rot=4, w=120, h=104, size=70, v=('#FFF6C9', '#F0DF98'), tc='#1B2340'):
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot); c.drawRect(skia.Rect(-w / 2 + 5, -h / 2 + 7, w / 2 + 7, h / 2 + 9), fp('#000000', 100, blur=7)); g(c, -w / 2, -h / 2, w / 2, h / 2, *v)
    for i, q in enumerate(s.split('|')): text(c, q, 0, size * .36 + (i - (s.count('|')) / 2) * size * 1.05, size, tc, F_TITLE if size > 50 else F_LABEL, 'center')
    c.restore(); OF.pin(c, x, y - h * k / 2 + 6)

# ------------------------------------------------------------------ small props of the shots
def carkeys(c, x, y, s=1.0, rot=0):
    """a plain car key on a ring (NO bow: the bow belongs to the gift car only)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shadow(c, -90, 6, 110, 34, 120, 9); c.drawCircle(-46, 0, 30, st(8, '#C9CEDC')); g(c, -22, -26, 74, 26, '#2E3248', '#12142A', r=20); [c.drawCircle(4 + k * 24, 0, 8, fp('#8A92AC')) for k in range(3)]; g(c, 70, -9, 132, 9, '#D9DEEE', '#8A92AC', r=3); c.restore()
def headset(c, x, y, s=1.0, rot=0):
    """call-center headset lying on a table (top view)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); [shadow(c, a, -24, a + 60, 74, 110, 10, 22) for a in (-122, 78)]; c.drawArc(skia.Rect(-94, -102, 106, 98), 180, 180, False, st(20, '#000000', 50)); c.drawArc(skia.Rect(-100, -110, 100, 90), 180, 180, False, st(18, '#2A2E44')); c.drawArc(skia.Rect(-100, -110, 100, 90), 200, 60, False, st(5, '#6E7690'))
    for sx in (-1, 1): g(c, sx * 100 - 26, -30, sx * 100 + 26, 62, '#3A4058', '#15182A', r=20); g(c, sx * 100 - 15 - sx * 14, -18, sx * 100 + 15 - sx * 14, 50, '#5A6078', '#2A2E44', r=14)
    c.drawPath(curve((-108, 58), ((-104, 110), (-60, 124), (-14, 116))), st(8, '#2A2E44')); g(c, -20, 104, 22, 126, '#15182A', '#0B0C16', r=10); c.restore()
def crew_table(c, t=0, x0=0, x1=W, clutter=True):
    """top-down view of the crew's plastic folding table: cable, can, pizza crust box"""
    g(c, x0, 0, x1, H, '#D3D0DA', '#9A95A8'); r = random.Random(6); [c.drawCircle(r.uniform(x0, x1), r.uniform(0, H), r.uniform(1, 2.2), fp('#7E7A90', 60)) for _ in range(int((x1 - x0) / 5))]; [c.drawLine(x, 0, x, H, st(5, '#7E7A90', 90)) for x in range(int(x0) + 960, int(x1) + 1, 1920)]; glow(c, (x0 + x1) / 2, 380, 1100, '#FFE9C8', 70)
    c.drawPath(curve((x0 - 20, 90), ((x0 + 400, 20), (x0 + 700, 150), (x0 + 1200, 60)), ((x0 + 1500, 10), (x0 + 1700, 120), (x1 + 40, 50))), st(12, '#23273A'))
    if clutter:
        for cx, cy, v in ((x0 + 150, 250, '#C8102E'), (x1 - 150, 880, '#5C7FB8')): shadow(c, cx - 46, cy - 40, cx + 56, cy + 60, 110, 10, 50); c.drawCircle(cx, cy, 50, fp(v)); c.drawCircle(cx, cy, 43, sp(linear(0, cy - 43, 0, cy + 43, [col('#E4E8F2'), col('#8A92AC')]))); g(c, cx - 11, cy - 26, cx + 11, cy + 6, '#6E7690', '#4A5068', r=8)
WHITE_L = (840, 530, 1120, 696)                                  # the glass of the kitchen laptop (table layer)
def laptop2(c, t, k=0.0, red=None, white=(905, 652), tagv=None):
    """the locked laptop with the safe; red=(x, y) puts the second cursor in, None = nobody else is there yet"""
    laptop(c, t, 'plain', -1); c.save(); c.clipRect(skia.Rect(*WHITE_L)); g(c, 840, 548, 1120, 696, '#DCE8FA', '#A9C0E4'); safe(c, 980, 618, .95, k)
    c.drawCircle(1070, 640, 13, st(6, GOLD_D)); c.drawLine(1070, 653, 1070, 684, st(6, GOLD_D)); c.drawLine(1070, 672, 1082, 672, st(6, GOLD_D)); c.drawLine(1070, 682, 1079, 682, st(6, GOLD_D)); text(c, 'KEY', 1070, 616, 15, '#23406C', align='center')
    if tagv: text(c, tagv, 880, 600, 23, '#14213D', align='center'); text(c, 'BITCOIN', 880, 620, 15, '#23406C', align='center')
    cursor(c, white[0], white[1], .8); cursor(c, red[0], red[1], 1.0, RED) if red else None; c.restore()
def big_monitor(c, r_, fn, t=0, stand=True):
    """a monitor facing us; fn(c) draws inside the glass (clipped)"""
    x0, y0, x1, y1 = r_; glow(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * .9, '#BFD9FF', 70)
    if stand: g(c, (x0 + x1) / 2 - 50, y1 + 20, (x0 + x1) / 2 + 50, y1 + 130, '#2A2E40', '#12142A'); g(c, (x0 + x1) / 2 - 170, y1 + 116, (x0 + x1) / 2 + 170, y1 + 140, '#2A2E40', '#12142A', r=8)
    shadow(c, x0 - 20, y0 - 10, x1 + 30, y1 + 40, 120, 20, 16); g(c, x0 - 22, y0 - 22, x1 + 22, y1 + 34, '#2E3248', '#12142A', r=16); c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); fn(c); c.restore(); c.drawPath(P((x0 + (x1 - x0) * .62, y0), (x0 + (x1 - x0) * .74, y0), (x0 + (x1 - x0) * .5, y1), (x0 + (x1 - x0) * .38, y1)), fp('#FFFFFF', 12))
def leather_boots(c, x, y, s=1.0):
    """feet up on the table: two sneaker soles toward us, (x, y) = table top"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, dx in enumerate((-32, 34)): c.save(); c.translate(dx, -k * 6); c.rotate((-7, 6)[k]); g(c, -26, -104, 26, 0, '#F4F2EC', '#B9B4AC', r=24); g(c, -18, -94, 18, -52, '#C8323E', '#8E1420', r=15); [c.drawLine(-16, -42 + j * 11, 16, -42 + j * 11, st(4, '#8A857C')) for j in range(4)]; c.restore()
    c.restore()

def folk(c, x, feet, h, seed=0, a=255, v='#1B2046'): FG.crowd_sil(c, x, feet, h, seed, a, v)
def chalk(c, s, x, y, size, k=1.0, v='#F4F6F0', align='center'):
    """chalk lettering, written left to right with k"""
    f = skia.Font(F_LABEL, size); w = f.measureText(s); x0 = x - w / 2 if align == 'center' else x; c.save(); c.clipRect(skia.Rect(x0 - 10, y - size * 1.1, x0 - 10 + (w + 20) * clamp(k), y + size * .4)); c.drawString(s, x0, y, f, fp(v, 235)); r = random.Random(len(s)); [c.drawCircle(x0 + r.uniform(0, w), y - r.uniform(0, size * .72), r.uniform(1, 2.6), fp('#24403A', 150)) for _ in range(int(w / 5))]; c.restore()
def chalkboard(c, t, fn):
    """the detective's chalkboard, filling the frame: wood frame, ledge with chalk; fn(c) writes on it"""
    g(c, 0, 0, W, H, '#34407A', '#222A5A'); shadow(c, 150, 70, 1790, 900, 130, 26); g(c, 130, 50, 1790, 890, '#8A5A38', '#54341E', r=8); g(c, 164, 84, 1756, 856, '#2A3E48', '#1E2C36'); r = random.Random(5); [c.drawOval(skia.Rect(x := r.uniform(160, 1500), y := r.uniform(90, 800), x + r.uniform(120, 380), y + r.uniform(10, 40)), fp('#FFFFFF', 9)) for _ in range(40)]; glow(c, 960, 380, 900, '#FFD58A', 34); fn(c)
    shadow(c, 120, 906, 1800, 930, 130, 12); g(c, 110, 868, 1810, 906, '#A8744A', '#6A4228', r=6); [g(c, x, 856, x + 54, 868, v, v, r=5) for x, v in ((1380, '#F4F6F0'), (1452, '#F4F6F0'), (1530, GOLD))]; g(c, 1620, 838, 1730, 868, '#C9CEDC', '#5A6078', r=6)
def bars_band(c, a=1.0): c.drawRect(skia.Rect(0, 0, W, 90), fp('#0B1230', int(255 * a)))
