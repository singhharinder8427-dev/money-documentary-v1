import math, random, os, re
import numpy as np, skia, soundfile as sf

W, H, FPS = 1920, 1080, 30
from engine.core import FONT_DIR as FD
from engine.core import F_HAND as FONT_HAND, F_KALAM as KALAM, F_MARKER as MARKER, JEWEL
from engine.core import FLAG_NAURU_GOLD, GOLD as BRAND_GOLD, GOLD_DEEP, GOLD_SHADOW, OBJ_AMBER_C99A2E  # theme colours (owner, 4 Dec 2026); kit.GOLD below = JEWEL (cast details)
def _rf(f):
    """Our locked fonts have no rupee sign (Hindi videos, owner 26 Nov 2026): draw just the sign with core.rupee_face."""
    from engine.core import rupee_face
    return skia.Font(rupee_face(f.getTypeface().fontStyle().weight()) or f.getTypeface(), f.getSize())
def mw(f, s): return sum((_rf(f) if p == '₹' else f).measureText(p) for p in re.split('(₹)', s) if p)   # measureText that knows the rupee sign
def ds(c, s, x, y, f, paint):
    """c.drawString that also draws the rupee sign."""
    if '₹' not in s: c.drawString(s, x, y, f, paint); return
    for p in re.split('(₹)', s):
        if p: ff = _rf(f) if p == '₹' else f; c.drawString(p, x, y, ff, paint); x += ff.measureText(p)
INK = (24, 22, 27); LW = 6.0
GOLD = JEWEL; RED = '#C8242C'; LIME = '#B8F04A'; CREAM = '#FFF6DC'

def C(rgb, a=255): return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(a))
def hx(h, a=255):
    h = h.lstrip('#'); return C((int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)), a)
def col(v, a=255): return hx(v, a) if isinstance(v, str) else C(v, a)
def radial(cx, cy, r, colors, pos=None): return skia.GradientShader.MakeRadial(center=(cx, cy), radius=r, colors=colors, positions=pos)
def linear(x0, y0, x1, y1, colors, pos=None): return skia.GradientShader.MakeLinear(points=[(x0, y0), (x1, y1)], colors=colors, positions=pos)
def ease(u): u = min(max(u, 0), 1); return 0.5 - 0.5 * math.cos(math.pi * u)
def ease_out(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
def pop(u):  # 0 -> 1.15 -> 1
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    return 1.15 * ease_out(u / 0.6) if u < 0.6 else 1.15 - 0.15 * ease((u - 0.6) / 0.4)
def back(u, k=1.9):  # snappy overshoot for pose changes
    u = min(max(u, 0.0), 1.0) - 1; return 1 + (k + 1) * u ** 3 + k * u ** 2
def lerp(a, b, k): return a + (b - a) * k
def K(t, t0, d): return min(max((t - t0) / d, 0.0), 1.0)
def blink(t, period=2.7, phase=0.0): return ((t + phase) % period) < 0.1

def mouth_track(wav, hold=3):  # per-frame 'open'/'mid'/'closed' from loudness, held 3 frames
    s, sr = sf.read(wav); s = s.mean(1) if s.ndim > 1 else s
    hop = sr // FPS; n = len(s) // hop + 1
    rms = np.array([np.sqrt(np.mean(s[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    m = rms.max(); out = []; cur = 'closed'; held = hold
    for v in rms:
        tgt = 'open' if v > .45 * m else 'mid' if v > .14 * m else 'closed'
        if tgt != cur and held >= hold: cur = tgt; held = 0
        held += 1; out.append(cur)
    out[-1] = 'closed'; return out

def fp(v, a=255, blur=0, blend=None):
    p = skia.Paint(AntiAlias=True, Color=col(v, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if blend: p.setBlendMode(blend)
    return p
def sp(shader, blend=None, blur=0):
    p = skia.Paint(AntiAlias=True); p.setShader(shader)
    if blend: p.setBlendMode(blend)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def ink(w=LW, v=INK, a=255):
    p = skia.Paint(AntiAlias=True, Color=col(v, a)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p
def shape(c, path, fill, w=LW, v=INK):
    if fill is not None: c.drawPath(path, fill if isinstance(fill, skia.Paint) else fp(fill))   # fill=None -> outline only
    if w: c.drawPath(path, ink(w, v))
def rect(c, x0, y0, x1, y1, fill, w=LW, r=0, v=INK):
    p = skia.Path()
    if r: p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r))
    else: p.addRect(skia.Rect(x0, y0, x1, y1))
    shape(c, p, fill, w, v); return p
def circ(c, x, y, r, fill, w=LW, v=INK): p = skia.Path(); p.addCircle(x, y, r); shape(c, p, fill, w, v); return p
def oval(c, x0, y0, x1, y1, fill, w=LW, v=INK): p = skia.Path(); p.addOval(skia.Rect(x0, y0, x1, y1)); shape(c, p, fill, w, v); return p
def line(c, x0, y0, x1, y1, w=LW, v=INK, a=255): c.drawLine(x0, y0, x1, y1, ink(w, v, a))
def poly(c, pts, fill, w=LW, v=INK):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); shape(c, p, fill, w, v); return p
def text_w(s, size, font=None): return skia.Font(font or KALAM, size).measureText(s)
def label(c, s, x, y, size, color, font=None, align='left', stroke=0, stroke_col=INK, skew=-0.16, alpha=1.0, rot=0.0):
    f = skia.Font(font or KALAM, size); w = mw(f, s)
    ox = -w / 2 if align == 'center' else -w if align == 'right' else 0
    c.save(); c.translate(x, y); c.rotate(rot); c.skew(skew, 0)
    if stroke: ds(c, s, ox, 0, f, ink(stroke, stroke_col, 255 * alpha))
    ds(c, s, ox, 0, f, fp(color, 255 * alpha)); c.restore(); return w

# ---------------- lighting
def night(c, lights, ambient='#4C5CA0'):
    """Multiply navy darkness over everything drawn so far, with soft holes for lights.
    lights: ('pool',x,y,r,a) | ('oval',x,y,rx,ry,a) | ('path',skia.Path,a,blur)"""
    p = skia.Paint(); p.setBlendMode(skia.BlendMode.kMultiply); c.saveLayer(None, p); c.drawPaint(fp(ambient))
    for L in lights:
        if L[0] == 'pool':
            _, x, y, r, a = L
            c.drawCircle(x, y, r, sp(radial(x, y, r, [C((0,0,0), 255*a), C((0,0,0), 255*a*.75), C((0,0,0), 0)], [0, .5, 1]), blend=skia.BlendMode.kDstOut))
        elif L[0] == 'oval':
            _, x, y, rx, ry, a = L; c.save(); c.translate(x, y); c.scale(1, ry / rx)
            c.drawCircle(0, 0, rx, sp(radial(0, 0, rx, [C((0,0,0), 255*a), C((0,0,0), 255*a*.7), C((0,0,0), 0)], [0, .55, 1]), blend=skia.BlendMode.kDstOut)); c.restore()
        else:
            _, path, a, blur = L; c.drawPath(path, fp((0, 0, 0), 255 * a, blur=blur, blend=skia.BlendMode.kDstOut))
    c.restore()
def add_light(c, x, y, r, v, a):
    c.drawCircle(x, y, r, sp(radial(x, y, r, [col(v, a), col(v, a * .4), col(v, 0)], [0, .5, 1]), blend=skia.BlendMode.kPlus))
def cone_path(x, y, top_w, bot_w, length, lean=0):
    p = skia.Path(); p.moveTo(x - top_w/2, y); p.lineTo(x + top_w/2, y); p.lineTo(x + lean + bot_w/2, y + length); p.lineTo(x + lean - bot_w/2, y + length); p.close(); return p
def blur_begin(c, sigma):  # depth blur for everything until c.restore()
    p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(sigma, sigma)); c.saveLayer(None, p)
def vignette(c, strength=0.64, inner=.42):
    c.drawRect(skia.Rect(0, 0, W, H), sp(radial(W/2, H/2, W*.74, [C((0,0,0), 0), C((0,0,0), 0), C((2,3,12), 255*strength)], [0, inner, 1])))
def _sat(s, contrast, lift):
    lr, lg, lb = 0.2126, 0.7152, 0.0722
    m = [lr*(1-s)+s, lg*(1-s), lb*(1-s), lr*(1-s), lg*(1-s)+s, lb*(1-s), lr*(1-s), lg*(1-s), lb*(1-s)+s]
    out = []
    for r in range(3): out += [m[r*3+i] * contrast for i in range(3)] + [0, lift]
    return out + [0, 0, 0, 1, 0]
GRADE_CF = skia.ColorFilters.Matrix(_sat(0.94, 0.97, 0.012))
THRESH_CF = skia.ColorFilters.Matrix([1.7,0,0,0,-0.78, 0,1.7,0,0,-0.78, 0,0,1.7,0,-0.78, 0,0,0,1,0])
def finish(surf, bloom=0.40, sigma=20):  # grade + bloom; call after drawing a frame
    c = surf.getCanvas(); img = surf.makeImageSnapshot(); c.clear(C((0, 0, 0)))
    p = skia.Paint(); p.setColorFilter(GRADE_CF); c.drawImage(img, 0, 0, skia.SamplingOptions(), p)
    b = skia.Paint(); b.setImageFilter(skia.ImageFilters.Blur(sigma, sigma, skia.TileMode.kClamp, skia.ImageFilters.ColorFilter(THRESH_CF)))
    b.setBlendMode(skia.BlendMode.kScreen); b.setAlphaf(bloom); c.drawImage(img, 0, 0, skia.SamplingOptions(), b)

# ---------------- puppet character
def head_rrect(cx, cy, R):
    """slightly rectangular head: soft top corners, a much rounder chin"""
    rr = skia.RRect(); top, chin = R * .42, R * .86
    rr.setRectRadii(skia.Rect(cx - R * .96, cy - R, cx + R * .96, cy + R),
                    [skia.Point(top, top), skia.Point(top, top), skia.Point(R * .88, chin), skia.Point(R * .88, chin)])
    return rr
BODY_TOP, BODY_BOT, HEAD_R = -345, -128, 100
HEAD_CY = BODY_TOP - 116
SHOULDER = (-56, BODY_TOP + 54)
ARM = {  # left arm: (elbow, hand, show_hand); right arm is mirrored
    'down': ((-90, -235), (-96, -168), True), 'pocket': ((-96, -232), (-70, -176), False),
    'hip': ((-128, -238), (-84, -190), True), 'present': ((-128, -306), (-208, -338), True),
    'gesture': ((-136, -262), (-152, -352), True), 'chin': ((-128, -262), (-62, -322), True),
    'hat': ((-140, -400), (-104, -482), True), 'hold': ((-96, -236), (-44, -214), True),
    'push': ((-120, -270), (-190, -262), True),
    # added for the documentary animator
    'point': ((-150, -300), (-250, -318), True),   # arm straight out, pointing
    'phone': ((-128, -300), (-96, -452), True),    # hand at the ear
    'facepalm': ((-118, -310), (-22, -440), True), # hand over the face
    'cheer': ((-134, -420), (-120, -548), True),   # arm up
    'shrug': ((-134, -258), (-178, -316), True),   # palm out at the side
    'cross': ((-112, -246), (40, -262), True),     # arm across the chest
    'wave': ((-150, -380), (-176, -470), True),    # hand up by the head
    'count': ((-126, -300), (-120, -372), True)}   # hand raised in front (counting / listing)
FRONT_POSES = ('facepalm', 'phone')
HAIR_STYLES = ('bald', 'slick', 'silver', 'bob', 'curly', 'buzz', 'bun', 'long', 'quiff', 'swoop', 'fringe', None)
OUTFITS = ('suit', 'open', 'sweater', 'hoodie', 'jacket', 'vest', 'trench', 'inverness')   # suit = jacket+tie (locked default); open = jacket, open collar, no tie; trench / inverness (Sherlock cape coat) = money detective (8 Dec 2026)

def _arm(spec):  # 'name' or ('from', 'to', k) blended with overshoot; ('from', 'to', k, 'raw') = k already shaped (engine/motion.py)
    if isinstance(spec, str): return ARM[spec]
    a, b, k = spec[:3]; k = k if len(spec) > 3 else back(k, 1.6); ea, ha, sa = ARM[a]; eb, hb, sb = ARM[b]
    return (lerp(ea[0], eb[0], k), lerp(ea[1], eb[1], k)), (lerp(ha[0], hb[0], k), lerp(ha[1], hb[1], k)), (sb if k > .5 else sa)

def KALAM_DOLLAR():
    from engine.core import F_TITLE
    return F_TITLE


def _star(c, x, y, r, fill, lw):   # 5-point star (police rank stars)
    p = skia.Path()
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr_ = r if k % 2 == 0 else r * .45
        (p.moveTo if k == 0 else p.lineTo)(x + rr_ * math.cos(a), y + rr_ * math.sin(a))
    p.close(); shape(c, p, fill, lw)

def _body_acc(c, spec, lw):
    """Optional accessories on the torso (flat-vector test, 1 Dec 2026). All default off -> LOCKED looks unchanged."""
    gold_d = GOLD_DEEP
    if spec.get('rank_stars'):   # police / security epaulettes with rank stars
        n = int(spec['rank_stars'])
        for sx in (-1, 1):
            rect(c, min(sx * 86, sx * 34), BODY_TOP + 2, max(sx * 86, sx * 34), BODY_TOP + 22, spec.get('epaulette', '#1B2340'), lw * .55, r=4)
            for k in range(n): _star(c, sx * (60 + (k - (n - 1) / 2) * 15), BODY_TOP + 12, 6.5, GOLD, lw * .3)
    if spec.get('chain'):   # gold neck chain (links) with a small pendant
        ch = skia.Path(); ch.moveTo(-30, BODY_TOP - 4); ch.quadTo(0, BODY_TOP + 70, 30, BODY_TOP - 4)
        m = skia.PathMeasure(ch, False); L = m.getLength()
        for k in range(18):
            pos, _ = m.getPosTan(L * k / 17); circ(c, pos.x(), pos.y(), 3.6, GOLD, lw * .28, v=gold_d)
        if spec.get('chain') == 'pendant': circ(c, 0, BODY_TOP + 40, 8, GOLD, lw * .4, v=gold_d)
    if spec.get('pearls'):   # pearl necklace
        ch = skia.Path(); ch.moveTo(-32, BODY_TOP - 4); ch.quadTo(0, BODY_TOP + 44, 32, BODY_TOP - 4)
        m = skia.PathMeasure(ch, False); L = m.getLength()
        for k in range(15):
            pos, _ = m.getPosTan(L * k / 14); circ(c, pos.x(), pos.y(), 4.6, '#FBF6EA', lw * .25, v='#9A8E78')
    if spec.get('tie_clip') and spec.get('tie') and not spec.get('bowtie'):   # gold tie bar across the tie
        rect(c, -16, BODY_TOP + 56, 16, BODY_TOP + 62, GOLD, lw * .35, r=2, v=gold_d)

def _off(path, dx, dy): q = skia.Path(path); q.offset(dx, dy); return q

def _tweed(c, x0, y0, x1, y1, spec, step=22):
    """Check tweed over the current clip (money detective's Sherlock look, 8 Dec 2026): thin dark lines both ways + a sparse accent overcheck."""
    d, a2 = spec.get('check', '#00000033'), spec.get('check2')
    dk = ink(2.2, d[:7], int(d[7:9], 16) if len(d) > 7 else 70)
    for k, xx in enumerate(range(int(x0), int(x1) + 1, step)):
        c.drawLine(xx, y0, xx, y1, ink(2.6, a2, 110) if a2 and k % 3 == 1 else dk)
    for k, yy in enumerate(range(int(y0), int(y1) + 1, step)):
        c.drawLine(x0, yy, x1, yy, ink(2.6, a2, 110) if a2 and k % 3 == 1 else dk)

def draw_char(c, x, y, s, spec, face=0.0, eyes='dot', mouth='smile', brow=0.0, brow_tilt=0.0, arms=('down', 'down'),
              tilt=0.0, bob=0.0, squash=0.0, sweat=-1.0, light=-1, rim=None, hat=False, legs=None, pupil=0.0, sparkle=0.0, brow_lift=0.0, tear=0.0):
    """x,y = feet. s=1 -> head radius 100 px (s=1 wide shot, s~2.15 close-up with feet at y~1390).
    face -1..1 = 3/4 turn. light -1 = key from left. eyes: dot/half/wide/closed/happy. mouth: smile/smirk/flat/o/mid/open/grit/frown/wavy.
    brow_lift 0..1 raises only the screen-right brow (arrogant / doubtful); tear 0..1 = a tear under the screen-left eye (sad) - 8 Dec 2026."""
    lw = max(5.2, 4.0 / s); R = HEAD_R
    c.save(); c.translate(x, y); c.scale(s, s)
    pants = spec.get('pants', spec['suit_d'])
    for (hx0, fx, lift) in (legs or ((-26, 0, 0), (26, 0, 0))):
        x0, y0, x1, y1 = hx0, BODY_BOT - 14, hx0 + fx, -lift - 16
        lp = skia.Path(); lp.moveTo(x0 - 21, y0); lp.lineTo(x0 + 21, y0); lp.lineTo(x1 + 18, y1); lp.lineTo(x1 - 18, y1); lp.close()
        shape(c, lp, pants, lw)
        side = -1 if hx0 < 0 else 1
        sh = skia.Path(); sh.addRRect(skia.RRect.MakeRectXY(skia.Rect(x1 - 22 + side * 8, y1 - 4, x1 + 22 + side * 8, y1 + 16), 9, 9)); shape(c, sh, spec.get('shoes', '#23201E'), lw)
    c.translate(0, -bob); c.scale(1 + squash * .6, 1 - squash)
    if spec.get('hair') in ('bob', 'long'):   # back of the hair sits behind the neck and body
        c.save(); c.translate(0, HEAD_CY); c.rotate(tilt); bk = skia.Path(); bot = 96 if spec['hair'] == 'bob' else 190
        bk.addRRect(skia.RRect.MakeRectXY(skia.Rect(-R - 16, -R - 6, R + 16, bot), 44, 44)); shape(c, bk, spec.get('hair_col', '#1C1B22'), lw); c.restore()
    nk = skia.Path(); nk.addRRect(skia.RRect.MakeRectXY(skia.Rect(-22, HEAD_CY + 70, 22, BODY_TOP + 16), 8, 8)); shape(c, nk, spec['skin_d'], lw)
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect(-86, BODY_TOP, 86, BODY_BOT), 22, 22))
    if spec.get('outfit') in ('trench', 'inverness'):   # trench / Inverness coat (money detective, 8 Dec 2026): one garment from the shoulders to the knees
        sk_ = skia.Path(); sk_.moveTo(-84, BODY_BOT - 40); sk_.lineTo(84, BODY_BOT - 40); sk_.lineTo(98, -66); sk_.quadTo(0, -56, -98, -66); sk_.close()
        body = skia.Op(body, sk_, skia.PathOp.kUnion_PathOp)
    c.drawPath(body, fp(spec['suit'])); c.save(); c.clipPath(body, doAntiAlias=True)
    if spec.get('gloss', True): c.drawRect(skia.Rect(-74, BODY_TOP + 10, -50, BODY_BOT - 14), fp((255, 255, 255), 55, blur=8))
    sh = skia.Path(body); sh.offset(light * 16, -5); c.drawPath(skia.Op(body, sh, skia.PathOp.kDifference_PathOp), fp(spec['suit_d']))
    outfit = spec.get('outfit', 'suit')
    if outfit in ('sweater', 'hoodie'):
        if outfit == 'hoodie':
            hd = skia.Path(); hd.addRRect(skia.RRect.MakeRectXY(skia.Rect(-64, BODY_TOP - 12, 64, BODY_TOP + 34), 20, 20)); shape(c, hd, spec['suit_d'], lw * .7)
            for sx in (-1, 1): c.drawLine(sx * 16, BODY_TOP + 20, sx * 18, BODY_TOP + 92, ink(lw * .55)); circ(c, sx * 18, BODY_TOP + 96, 4, spec.get('shirt', '#F4EFE2'), lw * .45)
            pk = skia.Path(); pk.addRRect(skia.RRect.MakeRectXY(skia.Rect(-52, BODY_BOT - 74, 52, BODY_BOT - 26), 12, 12)); c.drawPath(pk, ink(lw * .6))
        else:
            nk2 = skia.Path(); nk2.addArc(skia.Rect(-38, BODY_TOP - 26, 38, BODY_TOP + 24), 20, 140); c.drawPath(nk2, ink(lw * .7))
            if spec.get('shirt'): cl = skia.Path(); cl.moveTo(-24, BODY_TOP + 2); cl.lineTo(0, BODY_TOP + 22); cl.lineTo(24, BODY_TOP + 2); c.drawPath(cl, ink(lw * .5))
            for yy in (BODY_BOT - 22,): c.drawLine(-80, yy, 80, yy, ink(lw * .5))
        if spec.get('chest'): from engine import logos; logos.badge(c, spec['chest'], 44, BODY_TOP + 70)
        _body_acc(c, spec, lw)
        c.restore(); c.drawPath(body, ink(lw))
    else:
     if spec.get('wing_collar'):
        for sx in (-1, 1): poly(c, [(sx * 4, BODY_TOP - 10), (sx * 30, BODY_TOP - 14), (sx * 22, BODY_TOP + 10)], '#FFFFFF', lw * .55)
     v = skia.Path(); v.moveTo(-34, BODY_TOP - 4); v.lineTo(0, BODY_TOP + 96 if outfit == 'suit' else BODY_TOP + 100 if outfit in ('trench', 'inverness') else BODY_TOP + 64); v.lineTo(34, BODY_TOP - 4); v.close(); c.drawPath(v, fp(spec['shirt']))
     if outfit == 'open' or spec.get('tie') is None:
        for sx in (-1, 1): poly(c, [(sx * 4, BODY_TOP + 2), (sx * 34, BODY_TOP - 4), (sx * 26, BODY_TOP + 22)], spec['shirt'], lw * .6)
     elif spec.get('bowtie'):
        by = BODY_TOP + 40; bt = skia.Path(); bt.moveTo(0, by); bt.lineTo(-24, by - 14); bt.lineTo(-24, by + 14); bt.close()
        bt.moveTo(0, by); bt.lineTo(24, by - 14); bt.lineTo(24, by + 14); bt.close(); shape(c, bt, spec['tie'], lw * .75); circ(c, 0, by, 5, spec['tie'], lw * .7)
     else:
        poly(c, [(-9, BODY_TOP + 24), (9, BODY_TOP + 24), (13, BODY_TOP + 82), (0, BODY_TOP + 98), (-13, BODY_TOP + 82)], spec['tie'], lw * .75)
     for sx in ((-1, 1) if outfit not in ('robe', 'trench', 'inverness') else ()):   # robe (judge, 29 Nov 2026): no suit lapels; trench draws its own
        lp = skia.Path(); lp.moveTo(sx * 36, BODY_TOP - 2); lp.lineTo(sx * 2, BODY_TOP + 98); lp.lineTo(sx * 2, BODY_BOT); c.drawPath(lp, ink(lw * .75))
        c.drawLine(sx * 22, BODY_TOP + 58, sx * 40, BODY_TOP + 44, ink(lw * .6))
     if spec.get('pin') == 'nauru':   # Nauru flag lapel pin (Ocean Floor, 30 Nov 2026): blue, gold stripe, white star
        rect(c, 34, BODY_TOP + 52, 54, BODY_TOP + 64, '#002B7F', lw * .4); c.drawRect(skia.Rect(34, BODY_TOP + 57, 54, BODY_TOP + 59), fp(FLAG_NAURU_GOLD)); circ(c, 39, BODY_TOP + 62, 1.8, '#FFFFFF', 0)
     elif spec.get('pin'):   # small flag lapel pin (viewer's right lapel)
        rect(c, 34, BODY_TOP + 52, 54, BODY_TOP + 64, '#F4EFE2', lw * .4); c.drawRect(skia.Rect(34, BODY_TOP + 55, 54, BODY_TOP + 58), fp('#B3202A')); c.drawRect(skia.Rect(34, BODY_TOP + 61, 54, BODY_TOP + 64), fp('#B3202A')); c.drawRect(skia.Rect(34, BODY_TOP + 52, 44, BODY_TOP + 58), fp('#2B4A7A'))
     if spec.get('hanky') and spec.get('hanky_style') == 'puff':
        hp_ = skia.Path(); hp_.moveTo(30, BODY_TOP + 96); hp_.cubicTo(28, BODY_TOP + 72, 40, BODY_TOP + 70, 42, BODY_TOP + 80); hp_.cubicTo(46, BODY_TOP + 68, 58, BODY_TOP + 76, 52, BODY_TOP + 94); hp_.close(); shape(c, hp_, spec['hanky'], lw * .55)
     elif spec.get('hanky'): poly(c, [(30, BODY_TOP+96), (52, BODY_TOP+92), (48, BODY_TOP+76), (40, BODY_TOP+86), (33, BODY_TOP+76)], spec['hanky'], lw * .55)
     # ---- Nvidia-files outfit pieces (added; every other cast member is untouched)
     if outfit == 'jacket':   # leather jacket: wide folded lapels, centre zip, chest zip pocket, collar band
        for sx in (-1, 1):
            poly(c, [(sx * 2, BODY_TOP + 2), (sx * 46, BODY_TOP - 8), (sx * 64, BODY_TOP + 58), (sx * 22, BODY_TOP + 44)], spec.get('lapel', spec['suit_d']), lw * .7)
            c.drawLine(sx * 40, BODY_TOP + 2, sx * 56, BODY_TOP + 46, ink(lw * .9, (170, 170, 190), 150))                # lapel shine
            c.drawLine(sx * 62, BODY_TOP + 70, sx * 70, BODY_BOT - 40, ink(lw * 1.1, (150, 150, 170), 70))               # sleeve-side sheen
        c.drawLine(0, BODY_TOP + 44, 0, BODY_BOT, ink(lw * .7))
        for yy in range(BODY_TOP + 56, BODY_BOT - 6, 22): c.drawLine(-5, yy, 5, yy, ink(lw * .45, (190, 190, 200)))
        c.drawLine(34, BODY_TOP + 96, 70, BODY_TOP + 96, ink(lw * .6))
     if outfit == 'robe':   # judge's robe: front opening + soft pleats
        c.drawLine(0, BODY_TOP + 60, 0, BODY_BOT, ink(lw * .7))
        for sx in (-1, 1):
            for k_ in (1, 2): c.drawLine(sx * 22 * k_, BODY_TOP + 70, sx * 26 * k_, BODY_BOT - 4, ink(lw * .4, (70, 70, 84)))
     if outfit == 'trench':   # trench coat (money detective, 8 Dec 2026): epaulettes, wide notched lapels, double-breasted buttons, belt + gold buckle
        lap = spec.get('lapel', spec['suit_d'])
        for sx in (-1, 1):
            rect(c, min(sx * 84, sx * 46), BODY_TOP + 2, max(sx * 84, sx * 46), BODY_TOP + 18, lap, lw * .55, r=5)
            circ(c, sx * 54, BODY_TOP + 10, 4.5, spec['suit_d'], lw * .35)
            poly(c, [(sx * 30, BODY_TOP - 6), (sx * 4, BODY_TOP + 100), (sx * 34, BODY_TOP + 76), (sx * 72, BODY_TOP + 30), (sx * 58, BODY_TOP + 20),
                     (sx * 62, BODY_TOP + 6), (sx * 52, BODY_TOP - 10)], lap, lw * .7)
            for yy in (BODY_TOP + 114, BODY_TOP + 136): circ(c, sx * 26, yy, 6, spec['suit_d'], lw * .45)
        if spec.get('gloss', True): c.drawRect(skia.Rect(-74, BODY_BOT - 14, -52, -76), fp((255, 255, 255), 55, blur=8))
        c.drawLine(0, BODY_TOP + 100, 3, -58, ink(lw * .7))
        for sx in (-1, 1): c.drawLine(sx * 42, -112, sx * 70, -96, ink(lw * .6))
        by_ = BODY_BOT - 52; belt = spec.get('belt', spec['suit_d'])
        rect(c, -90, by_ - 11, 90, by_ + 11, belt, lw * .6)
        poly(c, [(15, by_ - 9), (40, by_ + 26), (30, by_ + 32), (8, by_ + 2)], belt, lw * .5)
        rect(c, -15, by_ - 15, 15, by_ + 15, BRAND_GOLD, lw * .55, r=3); rect(c, -8, by_ - 8, 8, by_ + 8, belt, lw * .4, r=2)
     if outfit == 'inverness':   # Inverness coat under the cape (money detective, 8 Dec 2026): check tweed, single-breasted, knee length
        _tweed(c, -100, BODY_TOP, 100, -50, spec)
        c.drawLine(0, BODY_TOP + 100, 3, -58, ink(lw * .7))
        for yy in (BODY_TOP + 150, BODY_TOP + 178, BODY_TOP + 206): circ(c, -8, yy, 6, spec['suit_d'], lw * .45)
        for sx in (-1, 1): c.drawLine(sx * 42, -112, sx * 70, -96, ink(lw * .6))
     if outfit == 'vest':   # hi-vis vest (gold) with grey reflective stripes
        for sx in (-1, 1):
            poly(c, [(sx * 10, BODY_TOP + 4), (sx * 62, BODY_TOP + 4), (sx * 86, BODY_BOT), (sx * 10, BODY_BOT)], spec.get('vest_col', BRAND_GOLD), lw * .8)
            if spec.get('vest_stripes', True):   # hi-vis stripes (off for a waistcoat, Jho Low video 3 Dec 2026)
                for yy in (BODY_TOP + 118, BODY_TOP + 146): c.drawLine(sx * 12, yy, sx * 84, yy, ink(lw * 1.5, '#D9DCE4'))
        c.drawLine(0, BODY_TOP + 20, 0, BODY_BOT, ink(lw * .6))
        if spec.get('vest_label'):   # word patch on the chest, e.g. POLICE on a UK stab vest (GTA 6 hacker, 9 Dec 2026)
            from engine.core import F_TITLE
            f = skia.Font(F_TITLE, 24); lab = spec['vest_label']; tw = f.measureText(lab)
            rect(c, -tw / 2 - 12, BODY_TOP + 34, tw / 2 + 12, BODY_TOP + 66, spec.get('vest_label_bg', '#F4F4F4'), lw * .45, r=4)
            c.drawString(lab, -tw / 2, BODY_TOP + 59, f, fp(spec.get('vest_label_col', '#14141A')))
     if spec.get('apron'):   # shop apron with a pocket and neck strap
        c.drawLine(-30, BODY_TOP + 4, -40, BODY_TOP + 60, ink(lw * .6, spec['apron'])); c.drawLine(30, BODY_TOP + 4, 40, BODY_TOP + 60, ink(lw * .6, spec['apron']))
        rect(c, -60, BODY_TOP + 60, 60, BODY_BOT + 4, spec['apron'], lw * .7, r=8); rect(c, -30, BODY_TOP + 120, 30, BODY_TOP + 160, None, lw * .4, r=4)
     if spec.get('badge'):   # police badge on the left chest
        circ(c, 44, BODY_TOP + 70, 16, GOLD, lw * .55); circ(c, 44, BODY_TOP + 70, 8, None, lw * .3, v=GOLD_DEEP)
     if spec.get('chest'):   # company logo badge on the left chest (owner, 24 Nov 2026: main characters carry their company mark)
        from engine import logos; logos.badge(c, spec['chest'], 44, BODY_TOP + 70)
     if spec.get('lanyard'):   # lanyard + ID card
        lp2 = skia.Path(); lp2.moveTo(-26, BODY_TOP - 6); lp2.lineTo(0, BODY_TOP + 108); lp2.lineTo(26, BODY_TOP - 6); c.drawPath(lp2, ink(lw * .7, spec['lanyard']))
        rect(c, -17, BODY_TOP + 104, 17, BODY_TOP + 146, '#F4EFE2', lw * .5, r=4); c.drawRect(skia.Rect(-11, BODY_TOP + 112, 11, BODY_TOP + 124), fp(spec['lanyard']))
     _body_acc(c, spec, lw)
     c.restore(); c.drawPath(body, ink(lw))
     if outfit == 'trench':   # turned-up collar standing round the neck, above the shoulder line
        for sx in (-1, 1): poly(c, [(sx * 14, BODY_TOP + 8), (sx * 22, BODY_TOP - 16), (sx * 50, BODY_TOP - 20), (sx * 62, BODY_TOP + 4), (sx * 40, BODY_TOP + 12)], spec.get('lapel', spec['suit_d']), lw * .7)
    def _draw_arm(side, a):
        e, h, show = _arm(a); m = 1 if side < 0 else -1
        sx, sy = SHOULDER[0] * m, SHOULDER[1]; ex, ey, hx_, hy_ = e[0] * m, e[1], h[0] * m, h[1]
        ap = skia.Path(); ap.moveTo(sx, sy); ap.quadTo(1.35*ex - .175*(sx+hx_), 1.35*ey - .175*(sy+hy_), hx_, hy_); c.drawPath(ap, ink(lw))
        if (a if isinstance(a, str) else a[1]) == 'phone':   # the phone pose ALWAYS holds a phone (QA 22 Nov: never an empty hand at the ear)
            c.save(); c.translate(hx_ + 6 * m, hy_ - 4); c.rotate(-12 * m)
            rect(c, -15, -46, 15, 40, '#1B1D26', lw * .7, r=7); c.drawRect(skia.Rect(-10, -38, 10, 30), fp('#2B4A7A')); c.restore()
        if show:
            dx_, dy_ = hx_ - ex, hy_ - ey; dl = math.hypot(dx_, dy_) or 1; ux, uy = dx_ / dl, dy_ / dl
            wx_, wy_ = hx_ - ux * 26, hy_ - uy * 26                       # wrist, just behind the hand
            if spec.get('cufflinks') and spec.get('outfit', 'suit') in ('suit', 'open'):
                circ(c, wx_ + ux * 4, wy_ + uy * 4, 3.0, GOLD, lw * .25, v=GOLD_DEEP)
            if spec.get('watch') and side == spec.get('watch_side', 1):   # wrist watch: strap across the wrist + round face
                band = OBJ_AMBER_C99A2E if spec['watch'] == 'gold' else ('#9AA0B0' if spec['watch'] == 'steel' else '#3A2A20')
                c.drawLine(wx_ - uy * 9, wy_ + ux * 9, wx_ + uy * 9, wy_ - ux * 9, ink(6, band))
                circ(c, wx_, wy_, 6.0, '#F4EFE2', lw * .45, v='#5A4A2A' if spec['watch'] != 'steel' else '#4A4E5E')
                c.drawLine(wx_, wy_, wx_ - uy * 3.5, wy_ + ux * 3.5, ink(1.2, '#1A1A1A'))
            circ(c, hx_, hy_, 13, spec['skin'], lw * .8)
            if spec.get('ring') and side != spec.get('watch_side', 1):   # gold ring on the hand
                circ(c, hx_ + ux * 6 - uy * 4, hy_ + uy * 6 + ux * 4, 3.6, GOLD, lw * .3, v=GOLD_DEEP)
    front = [(sd, a) for sd, a in ((-1, arms[0]), (1, arms[1])) if (a if isinstance(a, str) else a[1]) in FRONT_POSES]
    for side, a in ((-1, arms[0]), (1, arms[1])):
        if (side, a) not in front: _draw_arm(side, a)
    if spec.get('outfit') == 'inverness':   # Inverness shoulder cape: the arms come out from under it; open at the front over the tie
        for sx in (-1, 1):
            cp = skia.Path(); cp.moveTo(sx * 30, BODY_TOP - 8); cp.cubicTo(sx * 84, BODY_TOP - 14, sx * 108, BODY_TOP + 10, sx * 112, BODY_TOP + 60)
            cp.lineTo(sx * 118, BODY_TOP + 122); cp.quadTo(sx * 70, BODY_TOP + 136, sx * 14, BODY_TOP + 128); cp.lineTo(sx * 30, BODY_TOP + 40); cp.close()
            c.drawPath(cp, fp(spec['suit'])); c.save(); c.clipPath(cp, doAntiAlias=True)
            if spec.get('gloss', True) and sx < 0: c.drawRect(skia.Rect(-96, BODY_TOP + 10, -74, BODY_TOP + 110), fp((255, 255, 255), 55, blur=8))
            if sx > 0: c.drawPath(skia.Op(cp, _off(cp, light * 16, -5), skia.PathOp.kDifference_PathOp), fp(spec['suit_d']))
            _tweed(c, -130, BODY_TOP - 20, 130, BODY_TOP + 140, spec); c.restore(); c.drawPath(cp, ink(lw))
        for sx in (-1, 1): poly(c, [(sx * 14, BODY_TOP + 8), (sx * 22, BODY_TOP - 16), (sx * 50, BODY_TOP - 20), (sx * 64, BODY_TOP + 6), (sx * 40, BODY_TOP + 16)], spec.get('lapel', spec['suit_d']), lw * .7)
    c.save(); c.translate(0, HEAD_CY); c.rotate(tilt)
    fw, fh = spec.get('face_shape', (1.0, 1.0)); c.scale(fw, fh)   # real people: face cut (wide / long / narrow), e.g. (1.08, .94)
    head = skia.Path(); head.addRRect(head_rrect(0, 0, R)); hair = spec.get('hair')
    if spec.get('hood'):   # hood up (hooded figure, GTA 6 hacker video, 8 Dec 2026): the hood's back + sides frame the head
        hb_ = skia.Path(); hb_.addRRect(skia.RRect.MakeRectXY(skia.Rect(-R - 30, -R - 38, R + 30, R + 24), R * .9, R * .9)); shape(c, hb_, spec.get('hood_col', spec['suit']), lw)
        c.save(); c.clipPath(hb_, doAntiAlias=True); c.drawRect(skia.Rect(-R - 30, 0, R + 30, R + 30), fp(spec.get('suit_d', '#000000'))); c.restore()
    if hair == 'bald':
        for sx in (-1, 1):
            tf = skia.Path(); tf.moveTo(sx * 84, -44)
            for (px, py) in ((112, -34), (98, -18), (118, -4), (100, 10), (112, 26), (86, 34)): tf.lineTo(sx * px, py)
            tf.close(); shape(c, tf, spec.get('hair_col', '#8A8A92'), lw * .8)
    hcol = spec.get('hair_col', '#1C1B22')
    if hair == 'bun': circ(c, 0, -R - 22, 40, hcol, lw)
    if hair == 'curly':
        cp = skia.Path()
        for i in range(11):
            a = math.pi * (1.05 + i * 0.09); cp.addCircle(math.cos(a) * (R + 4), math.sin(a) * (R - 6) - 10, 30)
        shape(c, cp, hcol, lw)
    c.drawPath(head, fp(spec['skin'])); c.save(); c.clipPath(head, doAntiAlias=True)
    lit = skia.Path(head); lit.offset(light * 7, -17); c.drawPath(skia.Op(head, lit, skia.PathOp.kDifference_PathOp), fp(spec['skin_d']))
    if rim: rm = skia.Path(head); rm.offset(-light * 11, 4); c.drawPath(skia.Op(head, rm, skia.PathOp.kDifference_PathOp), fp(rim, 215))
    if spec.get('gloss', True):
        c.drawOval(skia.Rect(-72, -86, -8, -48), fp((255, 255, 255), 95, blur=7)); c.drawOval(skia.Rect(-60, -80, -34, -64), fp((255, 255, 255), 150, blur=3))
    c.restore()
    if spec.get('earrings'):   # small gold earrings at the ear line
        for sx in (-1, 1): circ(c, sx * (R + 2), 46, 5.5, GOLD, lw * .3, v=GOLD_DEEP)
    if hair == 'silver':
        fs = face * 10; hc = spec.get('hair_col', '#E9E9EE'); c.save(); c.clipPath(head, doAntiAlias=True)
        hp = skia.Path(); hp.moveTo(-R - 10, -R - 10); hp.lineTo(R + 10, -R - 10); hp.lineTo(R + 10, -34)
        hp.cubicTo(R - 14, -60, 62 + fs, -88, 30 + fs, -80)      # sweep from the right
        hp.lineTo(18 + fs, -66)                                   # the side part
        hp.cubicTo(-10 + fs, -84, -60, -84, -R - 10, -40); hp.close()
        c.drawPath(hp, fp(hc)); c.drawPath(hp, ink(lw))
        for sx in (-1, 1):                                        # silver temples over the ears
            tp = skia.Path(); tp.moveTo(sx * (R + 10), -44); tp.lineTo(sx * 80, -40); tp.lineTo(sx * 74, -10); tp.lineTo(sx * 84, 8); tp.lineTo(sx * (R + 10), 12); tp.close()
            c.drawPath(tp, fp(hc)); c.drawPath(tp, ink(lw * .8))
        st = skia.Path(); st.moveTo(26 + fs, -86); st.cubicTo(50 + fs, -92, 70 + fs, -84, 82, -66); c.drawPath(st, ink(lw * .55, (150, 150, 160)))   # comb lines
        st2 = skia.Path(); st2.moveTo(-20 + fs, -86); st2.cubicTo(-46, -88, -70, -78, -84, -60); c.drawPath(st2, ink(lw * .55, (150, 150, 160)))
        c.restore()
    if hair == 'slick':
        fs = face * 14; c.save(); c.clipPath(head, doAntiAlias=True)
        hp = skia.Path(); hp.moveTo(-R - 10, -R - 10); hp.lineTo(R + 10, -R - 10); hp.lineTo(R + 10, -6)
        hp.cubicTo(R - 20, -46, 56 + fs, -64, 6 + fs, -54); hp.cubicTo(-34 + fs, -50, -72, -40, -R - 10, -2); hp.close()
        c.drawPath(hp, fp(spec.get('hair_col', '#1C1B22'))); c.drawPath(hp, ink(lw))
        if spec.get('hair_part'):   # crisp side parting + comb lines (slicked-back 1920s look)
            for k_ in (0, 1, 2):   # glossy comb lines sweeping back from a left parting
                cl = skia.Path(); cl.moveTo(-40 + fs + k_ * 26, -62 + k_ * 2); cl.quadTo(-10 + fs + k_ * 26, -92, 30 + k_ * 24, -96); c.drawPath(cl, ink(lw * .45, (110, 110, 130)))
        c.restore()
        shn = skia.Path(); shn.moveTo(-50 if light < 0 else 20, -82); shn.lineTo(-14 if light < 0 else 56, -88); c.drawPath(shn, ink(lw * 1.3, (92, 96, 122)))
    if hair in ('bob', 'long'):   # bangs / side-swept fringe
        c.save(); c.clipPath(head, doAntiAlias=True); b = skia.Path()
        if hair == 'bob':
            b.moveTo(-R - 10, -18); b.lineTo(-R - 10, -R - 10); b.lineTo(R + 10, -R - 10); b.lineTo(R + 10, -18)
            for i in range(6): b.lineTo(R + 10 - (i + 0.5) * 36.6, -(44 if i % 2 else 30))
        else:
            fs = face * 12; b.moveTo(-R - 10, -R - 10); b.lineTo(R + 10, -R - 10); b.lineTo(R + 10, 10)
            b.cubicTo(R - 10, -40, 40 + fs, -60, -10 + fs, -66); b.cubicTo(-50, -64, -80, -30, -R - 10, 20)
        b.close(); c.drawPath(b, fp(hcol)); c.drawPath(b, ink(lw * .9)); c.restore()
    if hair in ('bun', 'curly', 'buzz'):
        c.save(); c.clipPath(head, doAntiAlias=True); cap = skia.Path()
        top = {'bun': -52, 'curly': -40, 'buzz': -64}[hair]
        cap.moveTo(-R - 10, -R - 10); cap.lineTo(R + 10, -R - 10); cap.lineTo(R + 10, top + 30); cap.cubicTo(R - 20, top, -R + 20, top, -R - 10, top + 30); cap.close()
        c.drawPath(cap, fp(hcol)); c.drawPath(cap, ink(lw * (0.7 if hair == 'buzz' else 0.9))); c.restore()
    c.drawPath(head, ink(lw))
    if hair == 'swoop':   # tall, thick swept-up-and-over hair with a big front lock hanging over the forehead (Trump-style volume)
        fs = face * 8; hs = skia.Path(); hs.moveTo(-R - 6, -2); hs.lineTo(-R - 12, -56)
        hs.cubicTo(-R - 26, -R - 26, -60, -R - 66, 24 + fs, -R - 62); hs.cubicTo(96 + fs, -R - 60, R + 26, -R - 18, R + 12, -50); hs.lineTo(R + 6, -2); hs.lineTo(R - 12, -30)
        hs.cubicTo(R - 24, -52, 80 + fs, -60, 40 + fs, -52)              # hairline across the forehead
        hs.cubicTo(20 + fs, -46, -4 + fs, -34, -52 + fs, -22)             # the big front lock hangs over the brow
        hs.cubicTo(-66 + fs, -40, -R + 8, -48, -R + 12, -30); hs.close()
        c.drawPath(hs, fp(spec.get('hair_col', '#E4C68C'))); c.drawPath(hs, ink(lw))
        if spec.get('hair_grey'):   # lighter highlight sweeping over the top
            hl = skia.Path(); hl.moveTo(-70, -R - 22); hl.cubicTo(-30, -R - 58, 40 + fs, -R - 62, 92 + fs, -R - 34); hl.cubicTo(50 + fs, -R - 40, -10, -R - 36, -70, -R - 22); hl.close()
            c.drawPath(hl, fp(spec['hair_grey'])); c.drawPath(hl, ink(lw * .5))
        for k_ in (0, 1, 2, 3):   # strand lines sweeping up and back
            cl = skia.Path(); cl.moveTo(-54 + fs + k_ * 24, -52 - k_ * 2); cl.quadTo(-34 + fs + k_ * 26, -R - 36, 14 + fs + k_ * 22, -R - 42 + k_ * 4); c.drawPath(cl, ink(lw * .45, (150, 120, 70)))
    if hair in ('quiff', 'tousled'):   # quiff: thick swept-back hair, volume on top, side part, optional grey temples (hair_grey)
        fs = face * 10; hq = skia.Path(); hq.moveTo(-R - 4, -6); hq.lineTo(-R - 8, -58)                # tousled: same base + messy tufts pushed UP (Sam Altman, 24 Nov 2026)
        hq.cubicTo(-R - 14, -R - 16, -56, -R - 44, 18 + fs, -R - 40); hq.cubicTo(84 + fs, -R - 36, R + 18, -R - 8, R + 8, -56); hq.lineTo(R + 4, -6); hq.lineTo(R - 14, -34)
        hq.cubicTo(R - 30, -64, 60 + fs, -80, 14 + fs, -72); hq.cubicTo(-30 + fs, -68, -R + 26, -60, -R + 14, -34); hq.close()
        if hair == 'tousled':
            for k_, (tx, tw, th) in enumerate(((-58, 46, 20), (-22, 50, 28), (16, 52, 30), (54, 46, 22))):   # soft rounded tufts, textured volume
                tp = skia.Path(); bx = tx + fs; by = -R - 28 + abs(tx) * .16
                tp.moveTo(bx - tw / 2, by + 12); tp.cubicTo(bx - tw * .45, by - th, bx + tw * .1, by - th * 1.15, bx + tw * .3, by - th * .7)
                tp.quadTo(bx + tw * .5, by - th * .3, bx + tw / 2, by + 12); tp.close(); hq.addPath(tp)
            hq.setFillType(skia.PathFillType.kWinding); hq = skia.Op(hq, skia.Path(), skia.PathOp.kUnion_PathOp) or hq
        c.drawPath(hq, fp(spec.get('hair_col', '#2A2A33'))); c.drawPath(hq, ink(lw))
        if spec.get('hair_grey'):
            for sx in (-1, 1):
                gp = skia.Path(); gp.moveTo(sx * (R + 6), -10); gp.lineTo(sx * (R + 9), -54); gp.cubicTo(sx * (R - 4), -84, sx * 70, -90, sx * 50, -78); gp.cubicTo(sx * 66, -52, sx * 72, -30, sx * (R - 14), -34); gp.close()
                c.drawPath(gp, fp(spec['hair_grey'])); c.drawPath(gp, ink(lw * .7))
        for k_ in (0, 1, 2):   # comb lines sweeping back
            cl = skia.Path(); cl.moveTo(-30 + fs + k_ * 34, -R - 30 + k_ * 4); cl.quadTo(10 + fs + k_ * 30, -R - 38, 50 + fs + k_ * 24, -R - 22 + k_ * 6); c.drawPath(cl, ink(lw * .45, (120, 120, 140)))
    if hair == 'fringe':   # thick straight fringe down to the brows, full rounded top, choppy tips (Malone Lam, 24 Dec 2026)
        fs = face * 10; hf = skia.Path(); hf.moveTo(-R - 7, 6); hf.cubicTo(-R - 20, -40, -R - 16, -R - 6, -R + 34, -R - 26)
        hf.cubicTo(-30, -R - 46, 44, -R - 46, R - 30, -R - 24); hf.cubicTo(R + 18, -R - 4, R + 20, -40, R + 7, 6)
        hf.lineTo(R - 7, -16)
        for tx, ty in ((80, -58), (67, -46), (50, -66), (33, -52), (16, -69), (-2, -48), (-19, -68), (-37, -51), (-54, -66), (-69, -46), (-81, -57)): hf.lineTo(tx + fs, ty)
        hf.lineTo(-R + 7, -16); hf.close(); c.drawPath(hf, fp(hcol)); c.save(); c.clipPath(hf, doAntiAlias=True)
        gl = skia.Path(); gl.moveTo(-70 + fs, -98); gl.quadTo(-52 + fs, -122, -14 + fs, -128); gl.quadTo(-44 + fs, -108, -58 + fs, -86); gl.close(); c.drawPath(gl, fp((104, 108, 136), 200, blur=2.5))   # soft shine on one side
        for k_ in range(6): cl = skia.Path(); cl.moveTo(-8 + fs * .5 + (k_ - 2.5) * 10, -R - 30); cl.quadTo((k_ - 2.5) * 30 + fs, -R + 4, (k_ - 2.5) * 32 + fs, -66); c.drawPath(cl, ink(lw * .4, (70, 72, 92), 170))
        c.restore(); c.drawPath(hf, ink(lw))
    if hat and spec.get('hat_style') == 'boater':   # flat straw boater (1920s)
        oval(c, -R - 38, -70, R + 38, -44, spec.get('hat_col', '#E8C77A'), lw)
        cr = skia.Path(); cr.addRRect(skia.RRect.MakeRectXY(skia.Rect(-R + 8, -R - 18, R - 8, -54), 8, 8)); shape(c, cr, spec.get('hat_col', '#E8C77A'), lw)
        c.save(); c.clipPath(cr, doAntiAlias=True); c.drawRect(skia.Rect(-R, -82, R, -60), fp(spec.get('hat_band', '#14213D'))); c.restore(); c.drawPath(cr, ink(lw))
        for k in range(-3, 4): c.drawLine(k * 22, -R - 14, k * 22 + 4, -84, ink(lw * .3, (180, 140, 70)))
    elif hat and spec.get('hat_style') == 'cap':   # baseball cap, front view (GTA 6 hacker, 8 Dec 2026): round crown, panel seams, top button, curved brim
        c.save(); c.translate(0, -16)   # sits high enough that the brows (the emotion) stay visible under the brim
        hc = spec.get('hat_col', '#1C1C22'); cr = skia.Path(); cr.moveTo(-R + 2, -48); cr.cubicTo(-R - 6, -R - 74, R + 6, -R - 74, R - 2, -48); cr.close()
        shape(c, cr, hc, lw); c.save(); c.clipPath(cr, doAntiAlias=True)
        c.drawRect(skia.Rect(-R + 16, -R - 50, -R + 38, -70), fp((255, 255, 255), 40, blur=6))
        for sx in (-1, 1): sm = skia.Path(); sm.moveTo(0, -R - 46); sm.quadTo(sx * 46, -R - 30, sx * 60, -52); c.drawPath(sm, ink(lw * .35, '#000000', 160))
        c.restore(); c.drawPath(cr, ink(lw)); circ(c, 0, -R - 46, 7, hc, lw * .5)
        br = skia.Path(); br.moveTo(-R - 4, -54); br.quadTo(0, -74, R + 4, -54); br.quadTo(R + 2, -26, 0, -22); br.quadTo(-R - 2, -26, -R - 4, -54); br.close()
        shape(c, br, spec.get('hat_brim', hc), lw); c.drawPath(br, fp('#000000', 60))
        c.restore()
    elif hat and spec.get('hat_style') == 'peaked':   # police / officer peaked cap: flat top, band, gold badge, black visor
        top = skia.Path(); top.moveTo(-R - 14, -R - 40); top.lineTo(R + 14, -R - 40); top.lineTo(R - 4, -64); top.lineTo(-R + 4, -64); top.close()
        shape(c, top, spec.get('hat_col', '#1E2A40'), lw)
        c.drawRect(skia.Rect(-R + 4, -96, R - 4, -64), fp(spec.get('hat_band', '#0E1424')))
        if spec.get('hat_check'):   # UK police "Sillitoe tartan" band: 3 rows of black-and-white squares (GTA 6 hacker, 9 Dec 2026)
            sq = 32 / 3
            for row in range(3):
                for k in range(int((2 * R - 8) / sq) + 1):
                    if (k + row) % 2 == 0: c.drawRect(skia.Rect(-R + 4 + k * sq, -96 + row * sq, min(R - 4, -R + 4 + (k + 1) * sq), -96 + (row + 1) * sq), fp('#F2F2F2'))
        c.drawLine(-R + 4, -96, R - 4, -96, ink(lw * .6))
        circ(c, 0, -R - 14 + 6, 16, spec.get('hat_badge', GOLD), lw * .6)
        vz = skia.Path(); vz.moveTo(-R + 2, -66); vz.quadTo(0, -36, R - 2, -66); vz.close(); shape(c, vz, '#14141A', lw * .8)
    elif hat and spec.get('hat_style') == 'wig':   # English court wig, front view (GTA 6 hacker, 9 Dec 2026): pale grey horsehair cap, 3 rows of side curls
        wc = spec.get('hat_col', '#E4E0D6'); wd = spec.get('hat_band', '#BDB7A8')
        dm = skia.Path(); dm.moveTo(-R - 4, -30); dm.cubicTo(-R - 10, -R - 66, R + 10, -R - 66, R + 4, -30); dm.quadTo(R - 10, -70, 0, -76); dm.quadTo(-R + 10, -70, -R - 4, -30); dm.close()
        shape(c, dm, wc, lw)
        for k in range(4):   # crown texture: soft curved rows
            rw = skia.Path(); yy = -R - 34 + k * 16; rw.moveTo(-R + 6 + k * 6, yy + 10); rw.quadTo(0, yy - 8, R - 6 - k * 6, yy + 10); c.drawPath(rw, ink(lw * .3, wd))
        for sx in (-1, 1):
            for k, yy in enumerate((-40, -10, 20)):   # the side rolls
                cx_ = sx * (R + 6); oval(c, cx_ - 20, yy - 13, cx_ + 20, yy + 13, wc, lw * .8)
                c.drawArc(skia.Rect(cx_ - 12, yy - 7, cx_ + 12, yy + 7), 200 if sx < 0 else -20, 140, False, ink(lw * .3, wd))
    elif hat and spec.get('hat_style') == 'hard':   # safety hard hat (Ocean Floor, 30 Nov 2026): dome, centre ridge, short brim
        dome = skia.Path(); dome.moveTo(-R - 6, -60); dome.cubicTo(-R - 8, -R - 70, R + 8, -R - 70, R + 6, -60); dome.close()
        shape(c, dome, spec.get('hat_col', BRAND_GOLD), lw)
        rd = skia.Path(); rd.addRRect(skia.RRect.MakeRectXY(skia.Rect(-14, -R - 50, 14, -62), 10, 10)); shape(c, rd, spec.get('hat_band', GOLD_SHADOW), lw * .6)
        oval(c, -R - 26, -72, R + 26, -50, spec.get('hat_col', BRAND_GOLD), lw)
    elif hat and spec.get('hat_style') == 'songkok':   # Malaysian songkok (Jho Low video, 3 Dec 2026): black velvet oval cap, flat top, straight sides
        sk = skia.Path(); sk.moveTo(-R + 2, -58); sk.lineTo(-R + 10, -R - 34); sk.quadTo(0, -R - 44, R - 10, -R - 34); sk.lineTo(R - 2, -58); sk.quadTo(0, -48, -R + 2, -58); sk.close()
        shape(c, sk, spec.get('hat_col', '#15141A'), lw)
        c.save(); c.clipPath(sk, doAntiAlias=True); c.drawRect(skia.Rect(-R + 14, -R - 40, -R + 34, -60), fp((255, 255, 255), 40, blur=6)); c.restore()
    elif hat and spec.get('hat_style') == 'deerstalker':   # Sherlock deerstalker (money detective, 8 Dec 2026): check tweed dome, front peak, ear flaps tied up on top with a gold bow
        hc = spec.get('hat_col', '#8A6A44'); hd_ = spec.get('hat_d', spec.get('suit_d', '#6A5034'))
        cr = skia.Path(); cr.moveTo(-R + 2, -58); cr.cubicTo(-R + 2, -R - 74, R - 2, -R - 74, R - 2, -58); cr.quadTo(0, -50, -R + 2, -58); cr.close()
        c.drawPath(cr, fp(hc)); c.save(); c.clipPath(cr, doAntiAlias=True); _tweed(c, -R, -R - 70, R, -50, spec, 18)
        c.drawRect(skia.Rect(-R + 12, -R - 40, -R + 32, -70), fp((255, 255, 255), 45, blur=6)); c.restore(); c.drawPath(cr, ink(lw))
        c.drawLine(0, -R - 54, 0, -58, ink(lw * .45))
        for sx in (-1, 1):
            fl = skia.Path(); fl.moveTo(sx * (R + 4), -60); fl.quadTo(sx * (R + 8), -R - 18, sx * 34, -R - 46); fl.lineTo(sx * 16, -R - 38)
            fl.quadTo(sx * (R - 16), -R - 8, sx * (R - 18), -60); fl.close(); shape(c, fl, hd_, lw * .8)
            c.drawLine(sx * (R - 4), -66, sx * 30, -R - 36, ink(lw * .35, (255, 255, 255), 70))
        for sx in (-1, 1): oval(c, sx * 14 - 11, -R - 57, sx * 14 + 11, -R - 39, spec.get('hat_band', '#C8A04A'), lw * .45)
        circ(c, 0, -R - 46, 6, spec.get('hat_band', '#C8A04A'), lw * .45)
        pk = skia.Path(); pk.moveTo(-80, -64); pk.cubicTo(-34, -74, 34, -74, 80, -64); pk.cubicTo(70, -46, 34, -40, 0, -40); pk.cubicTo(-34, -40, -70, -46, -80, -64); pk.close()
        shape(c, pk, hd_, lw)
    elif hat and spec.get('hat_style') == 'fedora':   # fedora (money detective, 8 Dec 2026): tapered crown with a centre dent + front pinches, band, wide snap brim dipping at the front
        hc = spec.get('hat_col', '#2E2E38'); hb = spec.get('hat_band', '#7E1C24')
        bm = skia.Path(); bm.moveTo(-R - 46, -64); bm.cubicTo(-R - 46, -76, -80, -82, 0, -82); bm.cubicTo(80, -82, R + 46, -76, R + 46, -64)
        bm.cubicTo(R + 46, -54, 80, -47, 0, -45); bm.cubicTo(-80, -47, -R - 46, -54, -R - 46, -64); bm.close(); shape(c, bm, hc, lw)
        cr = skia.Path(); cr.moveTo(-R + 4, -66); cr.lineTo(-R + 16, -R - 46); cr.quadTo(-R + 22, -R - 66, -40, -R - 64); cr.quadTo(-12, -R - 62, 0, -R - 50)
        cr.quadTo(12, -R - 62, 40, -R - 64); cr.quadTo(R - 22, -R - 66, R - 16, -R - 46); cr.lineTo(R - 4, -66); cr.quadTo(0, -58, -R + 4, -66); cr.close()
        c.drawPath(cr, fp(hc)); c.save(); c.clipPath(cr, doAntiAlias=True)
        c.drawRect(skia.Rect(-R + 14, -R - 52, -R + 34, -96), fp((255, 255, 255), 45, blur=6))
        c.drawRect(skia.Rect(-R, -94, R, -50), fp(hb)); c.drawLine(-R, -94, R, -94, ink(lw * .7)); c.restore(); c.drawPath(cr, ink(lw))
        for sx in (-1, 1): pn = skia.Path(); pn.moveTo(sx * 28, -R - 54); pn.quadTo(sx * 18, -R - 32, sx * 24, -R - 12); c.drawPath(pn, ink(lw * .5))
    elif hat:
        crown = skia.Path(); crown.moveTo(-R + 6, -56); crown.cubicTo(-R - 2, -R - 82, R + 2, -R - 82, R - 6, -56); crown.close()
        shape(c, crown, spec.get('hat_col', '#2E2E38'), lw); c.save(); c.clipPath(crown, doAntiAlias=True)
        c.drawRect(skia.Rect(-R, -86, R, -56), fp(spec.get('hat_band', '#7E1C24'))); c.drawLine(-R, -86, R, -86, ink(lw * .7)); c.restore()
        c.drawPath(crown, ink(lw)); oval(c, -R - 40, -70, R + 40, -40, spec.get('hat_col', '#2E2E38'), lw)
    if spec.get('hood'):   # hood rim over the forehead + a shadow over the upper face (eyes stay readable)
        c.save(); c.clipPath(head, doAntiAlias=True)
        c.drawRect(skia.Rect(-R, -R, R, 34), sp(linear(0, -R, 0, 34, [col('#0B0E1A', int(255 * spec.get('hood_shadow', .8))), col('#0B0E1A', int(140 * spec.get('hood_shadow', .8))), col('#0B0E1A', 0)], [0, .55, 1])))
        c.restore()
        rim = skia.Path(); rim.moveTo(-R - 14, 40); rim.cubicTo(-R - 18, -R - 30, R + 18, -R - 30, R + 14, 40)
        rim.lineTo(R - 6, 40); rim.cubicTo(R - 2, -R + 8, -R + 2, -R + 8, -R + 6, 40); rim.close()
        shape(c, rim, spec.get('hood_col', spec['suit']), lw)
        c.drawPath(rim, fp(spec.get('suit_d', '#000000'), 90))
    if spec.get('headset'):   # headset over the head with a boom mic (Ocean Floor, 30 Nov 2026)
        c.drawArc(skia.Rect(-R - 8, -R - 34, R + 8, R - 20), 180, 180, False, ink(lw * 1.6, '#2A2E36'))
        for sx in (-1, 1): rect(c, sx * (R + 2) - 12, -30, sx * (R + 2) + 12, 20, '#2A2E36', lw * .6, r=8)
        bm = skia.Path(); bm.moveTo(-R - 2, 10); bm.quadTo(-R + 10, 60, -24, 62); c.drawPath(bm, ink(lw * .8, '#2A2E36')); circ(c, -22, 62, 7, '#2A2E36', lw * .5)
    if spec.get('blush'):   # ruddy cheeks
        c.save(); c.clipPath(head, doAntiAlias=True)
        for sx in (-1, 1): c.drawOval(skia.Rect(sx * 62 - 24, 12, sx * 62 + 24, 44), fp(spec['blush'], 120, blur=8))
        c.restore()
    if spec.get('beard'):   # close-trimmed beard: sideburns down the jaw to the chin; cheeks and mouth stay clear (beard_col)
        c.save(); c.clipPath(head, doAntiAlias=True); bp = skia.Path(); bp.moveTo(-R - 10, -14)
        bp.lineTo(-R + 10, -10); bp.cubicTo(-R + 6, 20, -80, 48, -50, 62); bp.cubicTo(-30, 70, -14, 66, 0, 66)
        bp.cubicTo(14, 66, 30, 70, 50, 62); bp.cubicTo(80, 48, R - 6, 20, R - 10, -10); bp.lineTo(R + 10, -14)
        bp.lineTo(R + 10, R + 20); bp.lineTo(-R - 10, R + 20); bp.close()
        c.drawPath(bp, fp(spec.get('beard_col', '#B9B9C0'))); c.drawPath(bp, ink(lw * .8))
        for k_ in (-2, -1, 0, 1, 2): c.drawLine(k_ * 24, 80, k_ * 26 + 3, 94, ink(lw * .4, (140, 140, 150)))
        c.restore()
    if spec.get('goatee'):   # small chin goatee under the mouth (Chen Zhi, 29 Nov 2026); moves with the head turn
        gx = face * 34; gp = skia.Path(); gp.moveTo(gx - 15, 62); gp.quadTo(gx, 58, gx + 15, 62)
        gp.cubicTo(gx + 14, 74, gx + 7, 82, gx, 84); gp.cubicTo(gx - 7, 82, gx - 14, 74, gx - 15, 62); gp.close()
        c.save(); c.clipPath(head, doAntiAlias=True); c.drawPath(gp, fp(spec.get('hair_col', '#1C1B22'))); c.drawPath(gp, ink(lw * .55)); c.restore()
    fx = face * 40; eyy = -6
    for ex0 in (-30, 30):
        ex = ex0 + fx; far = (face > 0 and ex0 > 0) or (face < 0 and ex0 < 0); sq = 1 - .3 * abs(face) if far else 1.0
        if eyes == 'dollar':   # money-crazy: big white eyes with a gold $ instead of the pupil
            oval(c, ex - 26*sq, eyy - 26, ex + 26*sq, eyy + 26, '#FBFBF7', lw * .7)
            fd = skia.Font(KALAM_DOLLAR(), 48); dw = fd.measureText('$')
            c.save(); c.translate(ex, eyy); c.scale(sq, 1)
            c.drawString('$', -dw / 2, 17, fd, ink(lw * .9)); c.drawString('$', -dw / 2, 17, fd, fp(BRAND_GOLD)); c.restore()
        elif eyes == 'wide':
            oval(c, ex - 17*sq, eyy - 17, ex + 17*sq, eyy + 17, '#FBFBF7', lw * .7)
            c.drawOval(skia.Rect(ex - 5.5*sq + pupil*6, eyy - 5.5, ex + 5.5*sq + pupil*6, eyy + 5.5), fp(INK))
        elif eyes == 'happy':   # squinting happy / laughing eyes: upward arcs (8 Dec 2026)
            e = skia.Path(); e.moveTo(ex - 12*sq, eyy + 4); e.quadTo(ex, eyy - 12, ex + 12*sq, eyy + 4); c.drawPath(e, ink(lw * .85))
        elif eyes == 'closed':
            e = skia.Path(); e.moveTo(ex - 11*sq, eyy); e.quadTo(ex, eyy + 9, ex + 11*sq, eyy); c.drawPath(e, ink(lw * .8))
        elif eyes == 'half':
            c.save(); c.clipRect(skia.Rect(ex - 20, eyy - 3, ex + 20, eyy + 22)); oval(c, ex - 14*sq, eyy - 14, ex + 14*sq, eyy + 14, '#FBFBF7', lw * .65)
            c.drawOval(skia.Rect(ex - 6.5*sq, eyy - 4, ex + 6.5*sq, eyy + 10), fp(INK)); c.restore()
            c.drawLine(ex - 13*sq, eyy - 4, ex + 13*sq, eyy - 4, ink(lw * .8))
        else:
            eh = spec.get('eye_h', 1.0)
            oval(c, ex - 14*sq, eyy - 16*eh, ex + 14*sq, eyy + 16*eh, '#FBFBF7', lw * .65)
            px = ex + pupil * 5 + (face * 3)
            c.drawOval(skia.Rect(px - 7*sq, eyy - 6*eh, px + 7*sq, eyy + 9*eh), fp(INK)); c.drawCircle(px + 2.5, eyy - 1, 2.6*eh, fp((255, 255, 255), 235))
        inner = 1 if ex0 < 0 else -1; by = eyy - 29 - brow * 9 - (brow_lift * 13 if ex0 > 0 else 0)
        _b = (ex - 13*sq, by + (brow_tilt*7 if inner < 0 else -brow_tilt*7), ex + 13*sq, by + (brow_tilt*7 if inner > 0 else -brow_tilt*7))
        if spec.get('brow_col'):   # thick light brows (outlined)
            c.drawLine(*_b, ink(lw * 2.2, INK)); c.drawLine(*_b, ink(lw * 1.4, spec['brow_col']))
        else: c.drawLine(*_b, ink(lw * .78))
    if spec.get('glasses'):
        for ex0 in (-30, 30):
            ex = ex0 + fx; far = (face > 0 and ex0 > 0) or (face < 0 and ex0 < 0); sq = 1 - .3 * abs(face) if far else 1.0
            g = skia.Path()
            if spec.get('glasses_style') == 'rect': g.addRRect(skia.RRect.MakeRectXY(skia.Rect(ex - 27*sq, eyy - 20, ex + 27*sq, eyy + 21), 8, 8)); gw = lw * 1.15   # rectangular dark frames
            else: g.addOval(skia.Rect(ex - 24*sq, eyy - 24, ex + 24*sq, eyy + 24)); gw = lw * .7
            c.drawPath(g, fp((225, 240, 255), 55)); c.drawPath(g, ink(gw))
        c.drawLine(fx - 7, eyy - 3, fx + 7, eyy - 3, ink(lw * .7))
    mx, my = face * 34, 42
    if spec.get('moustache'):
        my = my + spec.get('moustache_dy', 0)
        mu = skia.Path()
        if spec.get('moustache_style') == 'pencil':   # thin trimmed 1920s moustache (Ponzi)
            mu.moveTo(mx - 26, my - 14); mu.quadTo(mx - 12, my - 22, mx - 2, my - 18); mu.lineTo(mx + 2, my - 18)
            mu.quadTo(mx + 12, my - 22, mx + 26, my - 14); mu.quadTo(mx + 12, my - 13, mx, my - 13); mu.quadTo(mx - 12, my - 13, mx - 26, my - 14); mu.close()
        else:
            mu.moveTo(mx, my - 20)
            mu.cubicTo(mx-12, my-28, mx-30, my-22, mx-40, my-30); mu.cubicTo(mx-30, my-10, mx-12, my-12, mx, my-15)
            mu.cubicTo(mx+12, my-12, mx+30, my-10, mx+40, my-30); mu.cubicTo(mx+30, my-22, mx+12, my-28, mx, my-20); mu.close()
        c.drawPath(mu, fp(spec.get('moustache_col', spec.get('hair_col', '#1C1B22'))))
        if spec.get('moustache_outline'): c.drawPath(mu, ink(lw * .55))
    if tear > 0:   # a tear rolling down under the screen-left eye (8 Dec 2026)
        tx_, ty_ = -30 + face * 40, 22 + 26 * min(tear, 1.0); td = skia.Path(); td.moveTo(tx_, ty_ - 14); td.cubicTo(tx_ + 9, ty_ - 2, tx_ + 8, ty_ + 8, tx_, ty_ + 8)
        td.cubicTo(tx_ - 8, ty_ + 8, tx_ - 9, ty_ - 2, tx_, ty_ - 14); td.close(); shape(c, td, '#8FC8EE', lw * .55)
    if mouth == 'frown': m = skia.Path(); m.moveTo(mx - 16, my + 8); m.quadTo(mx, my - 6, mx + 16, my + 8); c.drawPath(m, ink(lw * .8))
    elif mouth == 'wavy':
        m = skia.Path(); m.moveTo(mx - 18, my + 3)
        for k_ in range(4): m.quadTo(mx - 13.5 + k_ * 9, my + (-5 if k_ % 2 == 0 else 9), mx - 9 + k_ * 9, my + 3)
        c.drawPath(m, ink(lw * .75))
    if mouth == 'grit':
        my = my + 12
        gp = skia.Path(); gp.addRRect(skia.RRect.MakeRectXY(skia.Rect(mx - 34, my - 14, mx + 34, my + 16), 10, 10))
        c.drawPath(gp, fp('#FAFAF4')); c.save(); c.clipPath(gp, doAntiAlias=True)
        for tx in range(-22, 34, 14): c.drawLine(mx + tx, my - 14, mx + tx, my + 16, ink(lw * .45))
        c.drawLine(mx - 34, my + 1, mx + 34, my + 1, ink(lw * .5)); c.restore(); c.drawPath(gp, ink(lw * .8))
    if mouth == 'smile': m = skia.Path(); m.moveTo(mx - 17, my - 2); m.quadTo(mx, my + 13, mx + 17, my - 2); c.drawPath(m, ink(lw * .8))
    elif mouth == 'smirk':
        d = 1 if face >= 0 else -1; m = skia.Path(); m.moveTo(mx - 15*d, my + 3); m.quadTo(mx + 4*d, my + 12, mx + 20*d, my - 6); c.drawPath(m, ink(lw * .8))
    elif mouth == 'flat': c.drawLine(mx - 12, my + 2, mx + 12, my + 2, ink(lw * .8))
    elif mouth == 'o': oval(c, mx - 8, my - 9, mx + 8, my + 11, '#5A1A1E', lw * .7)
    elif mouth == 'mid': oval(c, mx - 12, my - 4, mx + 12, my + 10, '#5A1A1E', lw * .7)
    elif mouth == 'open':
        mp = skia.Path(); mp.moveTo(mx - 20, my - 5); mp.lineTo(mx + 20, my - 5); mp.cubicTo(mx + 19, my + 24, mx - 19, my + 24, mx - 20, my - 5); mp.close()
        c.drawPath(mp, fp('#5A1A1E')); c.save(); c.clipPath(mp, doAntiAlias=True)
        c.drawRect(skia.Rect(mx - 22, my - 6, mx + 22, my + 2), fp('#FAFAF4')); c.drawOval(skia.Rect(mx - 11, my + 9, mx + 11, my + 26), fp('#D05860')); c.restore()
        c.drawPath(mp, ink(lw * .7))
    if sparkle > 0:
        k = pop(sparkle) * (1 if sparkle < 1 else max(0, 2 - sparkle)); sx_, sy_ = mx + 26 * (1 if face >= 0 else -1), my - 8; st = skia.Path()
        for i in range(8):
            r_ = (20 if i % 2 == 0 else 5) * k; a = i * math.pi / 4; (st.moveTo if i == 0 else st.lineTo)(sx_ + r_ * math.cos(a), sy_ + r_ * math.sin(a))
        st.close(); c.drawPath(st, fp('#FFFFFF'))
    if spec.get('mask'):   # black face mask over nose + mouth (GTA 6 hacker, 8 Dec 2026): eyes stay visible, ear loops at the sides
        mk = skia.Path(); mk.moveTo(-R + 4, 34); mk.quadTo(0, 4, R - 4, 34); mk.lineTo(R, R); mk.lineTo(-R, R); mk.close()
        mk = skia.Op(mk, head, skia.PathOp.kIntersect_PathOp); mc = spec['mask'] if isinstance(spec['mask'], str) else '#17171D'
        c.drawPath(mk, fp(mc)); c.save(); c.clipPath(mk, doAntiAlias=True)
        for yy in (56, 76): fl = skia.Path(); fl.moveTo(-R * .62, yy); fl.quadTo(0, yy - 8, R * .62, yy); c.drawPath(fl, ink(lw * .35, '#3A3A46'))
        c.drawRect(skia.Rect(-R * .7, 30, -R * .45, 80), fp((255, 255, 255), 30, blur=6)); c.restore(); c.drawPath(mk, ink(lw))
        for sx in (-1, 1): c.drawLine(sx * (R - 6), 36, sx * (R + 2), 6, ink(lw * .55, mc))
    c.restore(); c.save()   # back to body space: arms that go in front of the face
    for side, a in front: _draw_arm(side, a)
    c.translate(0, HEAD_CY); c.rotate(tilt)
    if sweat >= 0:
        sx0, sy0 = (-1 if face > 0 else 1) * 62, -66 + 30 * (sweat % 1.0)
        d = skia.Path(); d.moveTo(sx0, sy0 - 19); d.cubicTo(sx0 + 12, sy0 - 3, sx0 + 11, sy0 + 10, sx0, sy0 + 10); d.cubicTo(sx0 - 11, sy0 + 10, sx0 - 12, sy0 - 3, sx0, sy0 - 19); d.close()
        shape(c, d, '#8FC8EE', lw * .7)
    c.restore(); c.restore()

def cane(c, x, y, s, arms, side=1, bob=0.0):
    """Walking cane with a gold handle held in one hand (Ponzi's signature prop). Draw after the character."""
    hx, hy = hand_pos(x, y, s, arms, side, bob)
    c.drawLine(hx, hy + 6 * s, hx + side * 6 * s, y, ink(13 * s, INK)); c.drawLine(hx, hy + 6 * s, hx + side * 6 * s, y, ink(7 * s, (40, 26, 18)))
    p = skia.Path(); p.addArc(skia.Rect(hx - 4 * s, hy - 16 * s, hx + 26 * s * side if side > 0 else hx + 4 * s, hy + 14 * s), 180, 180)
    hd = skia.Path(); hd.moveTo(hx, hy + 8 * s); hd.quadTo(hx, hy - 16 * s, hx + side * 18 * s, hy - 14 * s); hd.quadTo(hx + side * 32 * s, hy - 12 * s, hx + side * 30 * s, hy + 2 * s)
    c.drawPath(hd, ink(15 * s, INK)); c.drawPath(hd, ink(9 * s, BRAND_GOLD))

def magnifier(c, x, y, s, arms, side=1, bob=0.0, angle=-15, skin=None):
    """The money detective's magnifying glass (8 Dec 2026) held in one hand: dark wood handle, brand-gold rim, glass with a shine.
    angle = handle direction in degrees from straight up (negative leans to screen-left). Draw after the character; pass skin and
    the hand is drawn again over the handle so it grips it."""
    hx_, hy_ = hand_pos(x, y, s, arms, side, bob); a = math.radians(angle); ux, uy = math.sin(a), -math.cos(a)
    L, Rg = 62 * s, 40 * s; tx, ty = hx_ + ux * L, hy_ + uy * L; cx, cy = tx + ux * Rg, ty + uy * Rg
    for w, v in ((15, INK), (8, '#5A3A22')): c.drawLine(hx_ - ux * 14 * s, hy_ - uy * 14 * s, tx, ty, ink(w * s, v))
    c.drawCircle(cx, cy, Rg, fp('#BFE4FF', 215)); c.drawCircle(cx + Rg * .18, cy + Rg * .18, Rg * .72, fp('#8EC8F0', 120, blur=6 * s))
    c.drawArc(skia.Rect(cx - Rg * .68, cy - Rg * .68, cx + Rg * .36, cy + Rg * .36), 190, 80, False, ink(7 * s, '#FFFFFF', 235))
    c.drawCircle(cx + Rg * .42, cy + Rg * .3, 4 * s, fp('#FFFFFF', 200))
    c.drawCircle(cx, cy, Rg, ink(15 * s)); c.drawCircle(cx, cy, Rg, ink(8 * s, BRAND_GOLD))
    if skin: circ(c, hx_, hy_, 13 * s, skin, max(5.2, 4.0 / s) * .8 * s)
    return cx, cy

def notebook(c, x, y, s, arms, side=-1, bob=0.0, tilt=8, skin=None):
    """The money detective's pocket notepad (8 Dec 2026) held up in one hand: cream ruled pages, navy top binding, gold elastic.
    Draw after the character; pass skin and the thumb is drawn again over the pad's edge."""
    from engine.core import NAVY as _NV, PAPER as _PP
    hx_, hy_ = hand_pos(x, y, s, arms, side, bob)
    c.save(); c.translate(hx_ - side * 20 * s, hy_ - 30 * s); c.rotate(tilt * side); c.scale(s, s)
    c.drawRect(skia.Rect(-28, -36, 40, 52), fp((0, 0, 0), 60, blur=6))
    rect(c, -34, -46, 34, 46, _PP, 5, r=5); rect(c, -34, -46, 34, -28, _NV, 5, r=5)
    for k in range(4): c.drawLine(-22, -12 + k * 14, 22, -12 + k * 14, ink(2.5, '#9AA3B8'))
    c.drawLine(24, -28, 24, 46, ink(4, BRAND_GOLD)); c.restore()
    if skin: circ(c, hx_, hy_, 13 * s, skin, max(5.2, 4.0 / s) * .8 * s)

def hand_pos(x, y, s, arms, side, bob=0.0):
    """World position of a character's hand (side -1 = screen-left hand, 1 = screen-right) for props held in hand."""
    e, h, _ = _arm(arms[0] if side < 0 else arms[1]); m = 1 if side < 0 else -1
    return x + h[0] * m * s, y + (h[1] - bob) * s

def walk_legs(phase, stride=46, lift=20):  # pass as legs=walk_legs((t-t0)*11) with bob=7*abs(sin(phase))
    a = math.sin(phase)
    return ((-10, a * stride, max(0, math.cos(phase)) * lift), (10, -a * stride, max(0, -math.cos(phase)) * lift))

# example cast (always invent new looks per video: hair, glasses, suit colour, hat)
HERO = dict(skin='#E6BE8E', skin_d='#C99F70', suit='#3B4660', suit_d='#2B3348', shirt='#F4EFE2', tie='#A8232B', hair='slick', moustache=True, hanky='#F4EFE2')
MARK = dict(skin='#EBC79C', skin_d='#CFA677', suit='#7A5A3C', suit_d='#5E432B', shirt='#F4EFE2', tie='#2F6B4E', bowtie=True, hair='bald', glasses=True)
