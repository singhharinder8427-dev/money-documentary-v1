"""Props for Malone Lam (case 003), flat vector, no ink outlines. R1 stuffed animal, R3 cash bundle.
Real sizes (SCALE_REFERENCE.md, px at s=1): plush sits 100 px tall (30 cm); a US bill is 51 px wide. TEAL belongs to the plush only."""
import sys, math, random, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'gta6-hacker'))
from hk_lib import *                                             # noqa: F401,F403
HERE = pathlib.Path(__file__).resolve().parent                   # hk_lib brings its own HERE
TEAL, TEAL_L, TEAL_D, CREAM, THREAD, STUFF = '#1FA79C', '#4CC9BC', '#13776F', '#F3E8D3', '#FFFFFF', '#FBF7EE'

def _soft(c, p, y0, y1, a=TEAL_L, b=TEAL, d=TEAL_D):
    c.drawPath(p, sp(linear(0, y0, 0, y1, [col(a), col(b), col(d)], [0, .5, 1])))
def _fur(c, p, seed, n, colr, a=255, ln=7):
    """soft tufts round the edge of a shape (three passes, short and dense), so it reads as plush and not plastic"""
    m = skia.PathMeasure(p, True); L = m.getLength(); r = random.Random(seed); b_ = p.getBounds()
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.2, StrokeCap=skia.Paint.kRound_Cap,
                    Shader=linear(0, b_.top(), 0, b_.bottom(), [col(TEAL_L), col(TEAL), col(TEAL_D)], [0, .5, 1]))
    for k in range(int(L / 3.2)):
        pos, tan = m.getPosTan(L * ((k * 3.2 / L) % 1)); s_ = r.uniform(.35, 1) * ln; w = .7 + r.uniform(-.35, .35)
        c.drawLine(pos.x(), pos.y(), pos.x() + (tan.y() + tan.x() * w) * s_, pos.y() + (-tan.x() + tan.y() * w) * s_, pt)
def _oval(x, y, rx, ry, rot=0):
    p = skia.Path(); p.addOval(skia.Rect(-rx, -ry, rx, ry)); m = skia.Matrix(); m.setRotate(rot); m.postTranslate(x, y); p.transform(m); return p

def bill(c, x, y, w=200, rot=0, band=True, thick=10):
    """a strapped bundle of $100 bills, face up; w = bill width"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(w / 200, w / 200)
    c.drawRoundRect(skia.Rect(-98, -36, 104, 52 + thick), 6, 6, fp('#000000', 90, blur=8))
    for k in range(thick, -1, -2): c.drawRoundRect(skia.Rect(-100, -42 + k, 100, 42 + k), 3, 3, fp('#7F9474' if (k // 2) % 2 else '#DCE5CF'))
    g(c, -100, -42, 100, 42, '#DDE7D0', '#B9CBA8', r=3)
    pr = skia.Paint(Color=col('#5F7D58'), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4)
    c.drawRoundRect(skia.Rect(-92, -35, 92, 35), 3, 3, pr); c.drawPath(_oval(-8, 0, 24, 29), fp('#9DB48D')); c.drawPath(_oval(-8, 0, 24, 29), pr)
    c.drawCircle(-8, -8, 9, fp('#6F8C66')); c.drawPath(_oval(-8, 15, 15, 10), fp('#6F8C66'))
    text(c, '100', 62, 28, 26, '#4F6E49', align='center'); text(c, '100', -72, -14, 20, '#4F6E49', align='center')
    if band: g(c, 22, -43, 46, 43 + thick, '#F7F2E6', '#D9D0BC'); c.drawLine(24, -42, 24, 42 + thick, kit.ink(1.4, '#B9AE96'))
    c.restore()

def _stitches(c, pts, n, seed=3, a=255):
    p = skia.Path(); p.moveTo(*pts[0]); p.cubicTo(*pts[1], *pts[2], *pts[3]); m = skia.PathMeasure(p, False); L = m.getLength(); r = random.Random(seed)
    c.drawPath(p, kit.ink(3, TEAL_D, a))
    for k in range(n):
        q, tn = m.getPosTan(L * (k + .5) / n); nx, ny = -tn.y(), tn.x(); l_ = r.uniform(8, 13); sk = r.uniform(-5, 5)
        c.drawLine(q.x() - nx * l_ + tn.x() * sk, q.y() - ny * l_ + tn.y() * sk, q.x() + nx * l_, q.y() + ny * l_, kit.ink(4.4, THREAD, a))
SEAM = ((-46, -168), (-10, -140), (-2, -108), (38, -62))           # the crooked belly seam (the detail viewers learn)

def plush(c, x, y, h=420, rot=0, state='closed', open_k=1.0, cash=1.0, shade=True):
    """Stuffed bear sitting, (x, y) = where it sits, h = height. state: closed | open (cash pushes out) | empty (limp, seam gaping, stuffing)."""
    k = h / 420; limp = state == 'empty'
    if shade: contact(c, x, y - 4 * k, 150 * k, 130)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * (1.04 if limp else 1), k * (.93 if limp else 1))
    body = _oval(0, -118, 122 if not limp else 116, 122); head = _oval(8 if limp else 0, -292, 112, 98, 7 if limp else 0)
    for sx in (-1, 1):                                              # ears behind the head
        e = _oval(sx * 82 + (12 if limp else 0), -366 + (sx * 9 if limp else 0), 36, 36); _soft(c, e, -404, -330); _fur(c, e, 5 + sx, 46, TEAL)
        c.drawPath(_oval(sx * 82 + (12 if limp else 0), -362 + (sx * 9 if limp else 0), 19, 19), fp(CREAM))
    _soft(c, body, -240, 4); _fur(c, body, 1, 130, TEAL)
    c.drawPath(_oval(0, -112, 86, 92), sp(linear(0, -204, 0, -20, [col('#FBF3E2'), col('#E2D2B4')])))
    for sx in (-1, 1):                                              # arms and feet
        a_ = _oval(sx * 122, -150 + (22 if limp else 0), 32, 62, sx * (-28 if not limp else -8)); _soft(c, a_, -214, -84); _fur(c, a_, 7 + sx, 60, TEAL)
        f_ = _oval(sx * 84, -30, 50, 44, sx * 8); _soft(c, f_, -76, 16); _fur(c, f_, 11 + sx, 64, TEAL)
        c.drawPath(_oval(sx * 86, -28, 28, 25), fp(CREAM)); c.drawPath(_oval(sx * 86, -22, 11, 9), fp('#D9C7A6'))
    def seam():
     if state == 'closed': _stitches(c, SEAM, 9)
     else:                                                           # the seam is cut: a dark slit, stuffing at the lips
         o = 34 * open_k; p = skia.Path(); p.moveTo(*SEAM[0]); p.cubicTo(-10 + o, -160 - o * .3, 24 + o, -112, *SEAM[3]); p.cubicTo(-6 - o, -84 + o * .3, -44 - o * .6, -120, *SEAM[0]); p.close()
         c.drawPath(p, fp('#3A2B24'))
         if state == 'open':
             c.save(); cp = skia.Path(); cp.addRect(skia.Rect(-300, -260, 300, -112)); c.restore()
             for (bx, by, br, bw) in ((-6, -150, -66, 132), (26, -120, -44, 138), (56, -78, -20, 146))[:max(1, round(3 * cash))]: bill(c, bx * cash, by, bw, br, thick=14)
         r = random.Random(8); m = skia.PathMeasure(p, True); L = m.getLength()
         for i in range(24):
             q, _ = m.getPosTan(L * i / 24)
             if state == 'open' and i < 12: continue
             c.drawCircle(q.x() + r.uniform(-5, 5), q.y() + r.uniform(-4, 4), r.uniform(7, 13), fp(STUFF if i % 3 else '#E6DECE'))
         for i in range(3): c.drawLine(SEAM[0][0] - 6 + i * 8, SEAM[0][1] - 10 + i * 9, SEAM[0][0] + 10 + i * 8, SEAM[0][1] + 2 + i * 3, kit.ink(4, THREAD))
    if state != 'open': seam()
    _soft(c, head, -394, -192); _fur(c, head, 2, 130, TEAL)
    dx, tl = (12, 6) if limp else (0, 0); c.save(); c.translate(dx, 0); c.rotate(tl, 0, -290)
    c.drawPath(_oval(-40, -352, 44, 18, -14), fp('#FFFFFF', 46, blur=9))
    c.drawPath(_oval(0, -262, 50, 38), sp(linear(0, -300, 0, -224, [col('#FBF3E2'), col('#E2D2B4')])))
    for sx in (-1, 1): c.drawCircle(sx * 47, -304, 13, fp('#1B1B22')); c.drawCircle(sx * 47 - 4, -309, 4.4, fp('#FFFFFF'))
    n_ = skia.Path(); n_.addRoundRect(skia.Rect(-16, -286, 16, -266), 10, 10); c.drawPath(n_, fp('#3A2B24'))
    mo = skia.Path(); mo.moveTo(0, -266); mo.lineTo(0, -254); mo.moveTo(-17, -254 + (8 if limp else 0)); mo.quadTo(0, -238 if not limp else -256, 17, -254 + (8 if limp else 0)); c.drawPath(mo, kit.ink(4.4, '#3A2B24'))
    c.restore()
    if state == 'open': seam()                                      # the cash comes out in front of everything
    c.restore()
