"""Shared kit for 'How GTA 6 Sold $3.79 Billion in One Day' (flat 2.5D, the Elon pipeline).
THIS VIDEO ONLY (owner, 7 Dec 2026): brand colours OFF, neon "Vice City" palette everywhere (places AND graphics); sunset / night /
day skies as each scene needs; NO characters, no dialogue; crowds = faceless silhouettes with NO joints visible (FIXES 72).
No game art is copied: the game appears only as its box / rough logo (rule 3b); places are real-world Miami-style places.
Generic helpers (camera, layers, glow, text, easing) are in gta_base.py (copied from the Elon kit flat25.py)."""
import sys, math, random, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
import skia
from gta_base import (P, poly, rr, rect, font, W, H, AL, BC, TY, FPS, SC, _rgb, _rgba, grad, gpath, box, drop, shadow, glow, txt,
                    ease, clamp, pop, lerp, surf, mono, cam_path, cam_scene, to_screen, Place, window_view, letterbox, cam,
                    fading, run_seq, in_world, star)
from engine import paper

# ------------------------------------------------------------------ the Vice City palette (visual_plan.md section 2)
PINK, YEL, YEL_G, LOSS, CYAN = '#FF2E88', '#FFD23F', '#FFB12E', '#FF4D2E', '#19E3FF'
VIOLET, MINT, HOT = '#9B5CFF', '#2EF2C0', '#FF3E9A'
PANEL, PANEL_2, WHITE, LILAC = '#1A0B3B', '#2B1257', '#FFFFFF', '#E6D9FF'
STAMP = '#FF2E5E'
SUNSET = (('#2A1458', 0.0), ('#7B2FBF', .36), ('#FF3E9A', .68), ('#FF7A59', .88), ('#FFD23F', 1.0))
NIGHT = (('#0E0626', 0.0), ('#24093F', .55), ('#3A0F5C', .85), ('#6A1E6E', 1.0))
DAY = (('#3FC5F0', 0.0), ('#8FDDF7', .7), ('#BDEFFF', 1.0))
DECO = {'peach': ('#F8B79C', '#E59A85'), 'lav': ('#C9A8FF', '#A98BE6'), 'sea': ('#9FE8D6', '#7FCDBD'), 'cream': ('#FFF1D6', '#EBD6B5'),
        'pink': ('#FFB3D1', '#E894B6'), 'white': ('#F4F1FA', '#D8D2E6')}
OCEAN = ('#22C7C9', '#0E7C8C')
LEAF, LEAF_D, TRUNK, TRUNK_D = '#2E9E6B', '#1E6E4C', '#B0835B', '#8A6242'

def stops(c, r_, st, vertical=True, a=255):
    """Gradient fill with several stops ((colour, position), ...)."""
    pts = [(r_.left(), r_.top()), (r_.left(), r_.bottom())] if vertical else [(r_.left(), r_.top()), (r_.right(), r_.top())]
    c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(pts, [_rgba(col, a) for col, _ in st], [p for _, p in st])))

# ------------------------------------------------------------------ skies
def sky(c, x0, y0, x1, y1, kind='sunset', sun=None, seed=2):
    """Sunset / night / day sky. sun=(x, y, r) puts the low sun (sunset) or the moon (night) in it; thin flat clouds."""
    stops(c, skia.Rect(x0, y0, x1, y1), {'sunset': SUNSET, 'night': NIGHT, 'day': DAY}[kind])
    rnd = random.Random(seed)
    if sun and kind == 'sunset':
        sx, sy, sr = sun; glow(c, sx, sy, sr * 3.2, '#FFB35C', 120); glow(c, sx, sy, sr * 1.8, '#FFE08A', 150)
        c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
        p = skia.Path().addCircle(sx, sy, sr)
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(sx, sy - sr), (sx, sy + sr)], [_rgb('#FFF0A0'), _rgb('#FF8A5C')])))
        c.restore()
    if sun and kind == 'night':
        sx, sy, sr = sun; glow(c, sx, sy, sr * 3, '#E6D9FF', 70); c.drawCircle(sx, sy, sr, P('#FFF6E6'))
        c.drawCircle(sx - sr * .3, sy - sr * .2, sr * .18, P('#EDE2D0')); c.drawCircle(sx + sr * .25, sy + sr * .3, sr * .12, P('#EDE2D0'))
    cloud = {'sunset': ('#FF9DC4', 120), 'night': ('#5A2A7E', 90), 'day': ('#FFFFFF', 170)}[kind]
    for i in range(int((x1 - x0) / 420)):
        cx, cy, cw = rnd.uniform(x0, x1), rnd.uniform(y0 + (y1 - y0) * .12, y0 + (y1 - y0) * .62), rnd.uniform(160, 420)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - cw, cy - 7, cx + cw, cy + 7), 7, 7), P(cloud[0], a=cloud[1]))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - cw * .55, cy - 18, cx + cw * .4, cy), 9, 9), P(cloud[0], a=int(cloud[1] * .8)))

# ------------------------------------------------------------------ neon
def neon_text(c, s, x, y, size, col, f=BC, align='center', on=1.0):
    """Neon tube lettering: wide soft glow + tinted tube + bright core. on<1 dims it (flicker / switching on)."""
    if on <= 0.02:
        return txt(c, s, x, y, size, '#3B2050', f, align, a=200)
    fo = font(f, size); w = fo.measureText(s); xx = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    for blur, a in ((size * .45, 150), (size * .18, 210)):
        c.drawString(s, xx, y, fo, P(col, blur=blur, a=int(a * on)))
    c.drawString(s, xx, y, fo, P(col, a=int(255 * on)))
    core = skia.Paint(AntiAlias=True, Color=_rgba('#FFFFFF', int(150 * on))); core.setStyle(skia.Paint.kStroke_Style); core.setStrokeWidth(max(1.2, size * .025))
    c.drawString(s, xx, y, fo, core); return w
def neon_path(c, path, col, wdt=6, on=1.0):
    for blur, a, k in ((wdt * 3, 140, 3.2), (wdt, 200, 1.8)):
        p = P(col, stroke=wdt * k, blur=blur, a=int(a * on)); c.drawPath(path, p)
    c.drawPath(path, P(col, stroke=wdt, a=int(255 * on))); c.drawPath(path, P('#FFFFFF', stroke=max(1, wdt * .35), a=int(170 * on)))
def neon_rect(c, x0, y0, x1, y1, col, wdt=6, r=10, on=1.0): neon_path(c, rr(x0, y0, x1, y1, r), col, wdt, on)

# ------------------------------------------------------------------ palm tree (real colours by day / uplit at night / silhouette at sunset)
def palm(c, x, base, h, lean=.12, mode='day', seed=1):
    """Curved tapered trunk with ring marks, 9 drooping fronds, coconuts. mode: 'day' | 'night' (uplit) | 'sil' (sunset silhouette)."""
    rnd = random.Random(seed); top = (x + lean * h, base - h)
    tr, trd, lf, lfd = (TRUNK, TRUNK_D, LEAF, LEAF_D) if mode == 'day' else (('#7A4E6E', '#4A2A4E', '#2C6B5A', '#173F38') if mode == 'night' else ('#2A1238',) * 4)
    n = 14; wb, wt = (h * .032, h * .02) if mode == 'sil' else (h * .045, h * .028); left, right = [], []
    for i in range(n + 1):
        u = i / n; px = x + lean * h * (u ** 1.6); py = base - h * u; wd = lerp(wb, wt, u)
        left.append((px - wd, py)); right.append((px + wd, py))
    trunk = poly(left + right[::-1]); gpath(c, trunk, tr, trd, vertical=False)
    if mode != 'sil':
        for i in range(1, n):
            a, b = left[i], right[i]; c.drawLine(a[0], a[1], b[0], b[1], P(trd, stroke=1.6, a=160))
    for i in range(9):
        ang = -math.pi * (.05 + .9 * i / 8) + rnd.uniform(-.08, .08); ln = h * rnd.uniform(.36, .46); droop = h * rnd.uniform(.12, .2)
        ex, ey = top[0] + math.cos(ang) * ln, top[1] + math.sin(ang) * ln * .55 + droop
        mx, my = top[0] + math.cos(ang) * ln * .55, top[1] + math.sin(ang) * ln * .55 - h * .05
        nx, ny = -math.sin(ang), math.cos(ang); wv = h * .045
        p = skia.Path(); p.moveTo(*top); p.quadTo(mx + nx * wv, my + ny * wv, ex, ey); p.quadTo(mx - nx * wv * .4, my - ny * wv * .4, *top); p.close()
        c.drawPath(p, P(lf if i % 2 else lfd))
        if mode != 'sil':
            for k in range(1, 7):      # leaflet cuts: thin darker strokes along the frond
                u = k / 7; qx, qy = lerp(top[0], ex, u), lerp(top[1], ey, u) - math.sin(u * math.pi) * h * .03
                c.drawLine(qx, qy, qx + nx * wv * .9, qy + ny * wv * .9, P(lfd, stroke=1.4, a=180))
    for dx in (-1, 0, 1):
        c.drawCircle(top[0] + dx * h * .025, top[1] + h * .03, h * .02, P('#5E3A22' if mode == 'day' else '#2A1238'))
    if mode == 'night': glow(c, x, base - h * .25, h * .35, PINK, 60)

# ------------------------------------------------------------------ art-deco hotel (Ocean Drive)
def deco_hotel(c, x0, base, w, h, body='peach', trim=CYAN, sign=None, mode='night', seed=3, lit=.55, rows=None, door=90):
    """Ocean Drive art-deco hotel: stepped centre fin above the roof, eyebrow ledges over each window row, porthole windows,
    a neon trim along the roof + fin, an optional vertical neon sign, a lit entrance with an awning. Flat, no outlines."""
    rnd = random.Random(seed); a, b = DECO[body]
    if mode == 'night': a, b = mix(a, '#3A1E66', .5), mix(b, '#24103F', .6)
    if mode == 'sunset': a, b = mix(a, '#FF7AA8', .25), mix(b, '#7B2FBF', .45)
    drop(c, x0, base - h, x0 + w, base, r=4, a=70, blur=14, dx=10, dy=0)
    box(c, x0, base - h, x0 + w, base, a, b)
    fx0, fx1 = x0 + w * .42, x0 + w * .58                                  # centre fin, stepped top
    for k, (dx, up) in enumerate(((0, h * .16), (w * .025, h * .24), (w * .05, h * .3))):
        box(c, fx0 + dx, base - h - up, fx1 - dx, base - h + 2, a, b)
    rows = rows or max(3, int(h / 70)); cols = max(4, int(w / 60))
    for r_ in range(rows):
        yy = base - h + 40 + r_ * (h - 120) / rows
        c.drawRect(skia.Rect(x0 - 6, yy - 10, x0 + w + 6, yy - 2), P(mix(a, '#FFFFFF', .35)))   # eyebrow ledge
        c.drawRect(skia.Rect(x0, yy - 2, x0 + w, yy + 6), P('#000000', a=45))                       # its shadow
        for k in range(cols):
            wx = x0 + 18 + k * (w - 36) / cols; ww = (w - 36) / cols - 14
            if fx0 - 6 < wx + ww / 2 < fx1 + 6: continue
            on = rnd.random() < lit and mode != 'day'
            col = rnd.choice(('#FFD58A', '#FFC060', '#FF9DC4', '#9EE8FF')) if on else ('#3B2A5C' if mode != 'day' else '#5FA9C9')
            c.drawRect(skia.Rect(wx, yy + 12, wx + ww, yy + 12 + (h - 120) / rows * .52), P(col))
            if mode == 'day': c.drawRect(skia.Rect(wx, yy + 12, wx + ww * .35, yy + 12 + (h - 120) / rows * .52), P('#FFFFFF', a=70))
    for k in range(3):                                                    # portholes on the fin
        c.drawCircle((fx0 + fx1) / 2, base - h + 60 + k * 46, min(w * .03, 13), P('#FFD58A' if mode != 'day' else '#5FA9C9'))
    ex0, ex1 = x0 + w * .38, x0 + w * .62                                  # entrance + awning
    c.drawRect(skia.Rect(ex0, base - door, ex1, base), P('#FFD58A' if mode != 'day' else '#3B2A5C'))
    c.drawPath(poly([(ex0 - 20, base - door - 6), (ex1 + 20, base - door - 6), (ex1 + 6, base - door + 14), (ex0 - 6, base - door + 14)]), P(mix(trim, '#000000', .2)))
    if mode != 'day':
        glow(c, (ex0 + ex1) / 2, base - 40, 120, '#FFC060', 70)
        neon_path(c, poly([(x0, base - h), (fx0, base - h), (fx0, base - h - h * .16), (fx1, base - h - h * .16), (fx1, base - h), (x0 + w, base - h)]), trim, 3.5)
    if sign:
        sx = x0 + w * .2; letters = list(sign)
        box(c, sx - 24, base - h + 30, sx + 24, base - h + 40 + len(letters) * 52, '#24103F' if mode != 'day' else '#FFFFFF')
        for i, ch in enumerate(letters):
            yy = base - h + 82 + i * 52
            if mode == 'day': txt(c, ch, sx, yy, 46, PINK, BC)
            else: neon_text(c, ch, sx, yy, 46, PINK if seed % 2 else CYAN, BC)

def mix(a, b, u):
    ca, cb = [int(a.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)], [int(b.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{int(lerp(x, y, u)):02X}' for x, y in zip(ca, cb))

# ------------------------------------------------------------------ crowd silhouette: ONE smooth shape, no joints (FIXES 72)
def crowd_sil(c, x, feet, h, seed=0, a=200, col='#120624', facing=0):
    """Faceless person as ONE filled outline: head runs into the neck and shoulders, arms hang as part of the body, legs one
    tapered shape with only a slit below the hips. Built with path union, filled once (no darker overlaps), contact shadow under the feet."""
    rnd = random.Random(seed); wf = rnd.uniform(.9, 1.15); s = h / 100.0
    shadow(c, x, feet, 16 * s * wf, 60)
    def P_(pts):
        p = skia.Path(); p.moveTo(*pts[0])
        for i in range(1, len(pts) - 1, 2): p.quadTo(*pts[i], *pts[i + 1])
        p.close(); return p
    X = lambda dx: x + dx * s * wf; Y = lambda dy: feet - dy * s
    body = P_([(X(-3), Y(84)), (X(-6), Y(83)), (X(-12), Y(80)), (X(-17), Y(77)), (X(-17), Y(68)), (X(-18), Y(56)), (X(-17), Y(44)),
               (X(-15), Y(40)), (X(-12), Y(44)), (X(-11), Y(30)), (X(-9), Y(2)), (X(-6), Y(0)), (X(-3), Y(1)), (X(-1), Y(22)),
               (X(0), Y(40)), (X(1), Y(22)), (X(3), Y(1)), (X(6), Y(0)), (X(9), Y(2)), (X(11), Y(30)), (X(12), Y(44)), (X(15), Y(40)),
               (X(17), Y(44)), (X(18), Y(56)), (X(17), Y(68)), (X(17), Y(77)), (X(12), Y(80)), (X(6), Y(83)), (X(3), Y(84))])
    head = skia.Path().addOval(skia.Rect(X(-7.5), Y(100), X(7.5), Y(83)))
    neck = skia.Path().addRect(skia.Rect(X(-4), Y(88), X(4), Y(81)))
    out = skia.Op(skia.Op(body, head, skia.PathOp.kUnion_PathOp), neck, skia.PathOp.kUnion_PathOp)
    extra = rnd.random()
    if extra < .25:   # ponytail / hair bun
        out = skia.Op(out, skia.Path().addOval(skia.Rect(X(5), Y(97), X(11), Y(88))), skia.PathOp.kUnion_PathOp)
    elif extra < .45:  # cap
        out = skia.Op(out, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(X(-8), Y(101), X(12 if facing >= 0 else 8), Y(95)), 3 * s, 3 * s)), skia.PathOp.kUnion_PathOp)
    elif extra < .6:   # backpack
        out = skia.Op(out, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(X(-21), Y(76), X(-12), Y(50)), 4 * s, 4 * s)), skia.PathOp.kUnion_PathOp)
    c.drawPath(out, P(col, a=a))
def crowd(c, x0, x1, feet, h, n, seed=5, a=200, col='#120624', depth=0.0):
    """A line / crowd of jointless silhouettes; depth>0 adds a second, smaller and fainter row behind."""
    rnd = random.Random(seed)
    if depth > 0:
        for i in range(int(n * 1.2)):
            crowd_sil(c, rnd.uniform(x0, x1), feet - h * depth, h * .82, seed + 100 + i, int(a * .7), col)
    xs = sorted(rnd.uniform(x0, x1) for _ in range(n))
    for i, xx in enumerate(xs): crowd_sil(c, xx, feet + rnd.uniform(-4, 4), h * rnd.uniform(.92, 1.06), seed + i, a, col)

# ------------------------------------------------------------------ sports car (side view, flat)
def car(c, x, base, w, col='#FF2E88', mode='night', facing=1, under=CYAN):
    """Low wedge sports car, side view: body gradient, dark glass cabin, wheels with rims, head/tail lights, neon underglow at night."""
    c.save(); c.translate(x, base); c.scale(facing * w / 400.0, w / 400.0)
    shadow(c, 0, 0, 190, 90)
    if mode == 'night': glow(c, 0, -6, 200, under, 70)
    body = skia.Path(); body.moveTo(-195, -28); body.quadTo(-200, -62, -150, -66); body.lineTo(-70, -72); body.quadTo(-30, -110, 40, -108)
    body.quadTo(95, -104, 130, -76); body.lineTo(185, -66); body.quadTo(205, -56, 200, -28); body.close()
    gpath(c, body, mix(col, '#FFFFFF', .2), mix(col, '#000000', .35))
    glass = skia.Path(); glass.moveTo(-50, -74); glass.quadTo(-20, -100, 38, -100); glass.quadTo(80, -98, 108, -76); glass.close()
    c.drawPath(glass, P('#1A1030')); c.drawPath(poly([(10, -100), (22, -100), (6, -74), (-6, -74)]), P('#FFFFFF', a=50))
    c.drawLine(-160, -46, 180, -46, P('#000000', stroke=2, a=60))
    for wx in (-120, 125):
        c.drawCircle(wx, -26, 34, P('#0B0614')); c.drawCircle(wx, -26, 20, P('#B9B2C8')); c.drawCircle(wx, -26, 7, P('#0B0614'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(184, -62, 200, -52), 3, 3), P('#FFF6D0'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-198, -60, -186, -50), 3, 3), P('#FF2E5E'))
    if mode != 'day': glow(c, 200, -57, 60, '#FFF6D0', 120); glow(c, -194, -55, 40, '#FF2E5E', 120)
    c.restore()

# ------------------------------------------------------------------ logos: rough 2D versions drawn fresh (rule 3b; never traced)
GTA_GRAD = ['#FF4FA0', '#FF7A3C', '#FFB347', '#8E44FF']     # TODO before lock: sample from Rockstar's official GTA VI logo art
def gta6_logo(c, x, y, s=1.0):
    """Rough GTA VI mark: small 'GRAND THEFT AUTO' above a big sunset-gradient 'VI' (simplified, not the real artwork)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    fo = font(AL, 200); wv = fo.measureText('VI')
    c.drawString('VI', -wv / 2 + 6, 8, fo, P('#000000', blur=10, a=120))
    c.drawString('VI', -wv / 2, 0, fo, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-wv / 2, -150), (wv / 2, 10)], [_rgb(k) for k in GTA_GRAD])))
    txt(c, 'GRAND THEFT AUTO', 0, -168, 34, WHITE, BC)
    c.restore()
def rockstar_logo(c, x, y, s=1.0):
    """Rough Rockstar mark: yellow rounded square, black R with a small star."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-60, -60, 60, 60), 18, 18), P('#FCAF17'))
    txt(c, 'R', -8, 36, 96, '#111111', AL); star(c, 34, 26, 20, '#111111'); star(c, 34, 26, 12, '#FFFFFF')
    c.restore()
def taketwo_logo(c, x, y, s=1.0, col=WHITE):
    """Rough Take-Two wordmark."""
    c.save(); c.translate(x, y); c.scale(s, s); txt(c, 'TAKE-TWO', 0, 0, 64, col, AL); txt(c, 'INTERACTIVE', 0, 34, 26, col, BC); c.restore()

# ------------------------------------------------------------------ the GTA VI box (hero 2) - closed / open with the empty disc tray
def cover_art(c, x0, y0, x1, y1):
    """Our own cover: sunset sky, low sun, deco skyline + palm silhouettes, the rough logo (no Rockstar artwork)."""
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); w_, h_ = x1 - x0, y1 - y0
    sky(c, x0, y0, x1, y1, 'sunset', sun=(x0 + w_ * .5, y0 + h_ * .72, w_ * .22), seed=9)
    rnd = random.Random(4); bx = x0
    while bx < x1:
        bw = rnd.uniform(.08, .16) * w_; bh = rnd.uniform(.12, .3) * h_
        c.drawRect(skia.Rect(bx, y1 - h_ * .12 - bh, bx + bw, y1), P('#3A1458')); bx += bw + 2
    c.drawRect(skia.Rect(x0, y1 - h_ * .12, x1, y1), P('#2A1238'))
    palm(c, x0 + w_ * .12, y1 - h_ * .05, h_ * .55, .1, 'sil', 2); palm(c, x1 - w_ * .1, y1 - h_ * .05, h_ * .48, -.14, 'sil', 3)
    sc = min(w_ / 520, h_ / 560); gta6_logo(c, x0 + w_ * .5, y0 + h_ * .2 + 200 * sc, sc)
    c.restore()
def gta_box(c, x, y, w, rot=0.0, state='closed', code_state='code'):
    """Game case centred at (x, y), width w (closed ratio 1:1.38). state 'open' shows the inside: code card left, EMPTY disc tray right."""
    h_ = w * 1.38; c.save(); c.translate(x, y); c.rotate(rot)
    if state == 'closed':
        drop(c, -w / 2, -h_ / 2, w / 2, h_ / 2, r=10, a=120, blur=16)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h_ / 2, w / 2, h_ / 2), 10, 10), P('#1B1030'))
        cover_art(c, -w / 2 + w * .03, -h_ / 2 + h_ * .1, w / 2 - w * .03, h_ / 2 - h_ * .02)
        c.drawRect(skia.Rect(-w / 2 + w * .03, -h_ / 2 + h_ * .02, w / 2 - w * .03, -h_ / 2 + h_ * .09), P('#F4F1FA'))   # generic top band
        txt(c, 'CODE IN BOX', 0, -h_ / 2 + h_ * .075, h_ * .045, '#1B1030', BC)
        c.drawRect(skia.Rect(-w / 2 + w * .03, -h_ / 2 + h_ * .1, -w / 2 + w * .1, h_ / 2 - h_ * .02), P('#FFFFFF', a=30))
    else:
        W2 = w * 2; drop(c, -W2 / 2, -h_ / 2, W2 / 2, h_ / 2, r=10, a=120, blur=16)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-W2 / 2, -h_ / 2, W2 / 2, h_ / 2), 10, 10), P('#16101F'))
        c.drawRect(skia.Rect(-4, -h_ / 2, 4, h_ / 2), P('#0B0712'))
        code_card(c, -w / 2, 0, w * .62, code_state)                       # left: the code card in its clips
        for yy in (-h_ * .3, h_ * .3): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 - w * .2, yy - 6, -w / 2 + w * .2, yy + 6), 4, 4), P('#2A2235'))
        cx, cy, R = w / 2, 0, w * .4                                       # right: the disc tray, EMPTY
        c.drawCircle(cx, cy, R, P('#221A2E')); c.drawCircle(cx, cy, R, P('#3A3048', stroke=3))
        for k in range(10):
            ang = k * math.pi / 5; c.drawLine(cx + math.cos(ang) * R * .12, cy + math.sin(ang) * R * .12, cx + math.cos(ang) * R * .22, cy + math.sin(ang) * R * .22, P('#5A4E6A', stroke=3))
        c.drawCircle(cx, cy, R * .12, P('#0B0712'))
    c.restore()
def code_card(c, x, y, w, state='code'):
    """Download code card: white card, rough logo strip, the code (or blank / ALREADY REDEEMED round stamp)."""
    h_ = w * 1.45; c.save(); c.translate(x - w / 2, y - h_ / 2)
    paper.fill(c, rr(0, 0, w, h_, 8), '#FFFFFF', '#EEE8F6', shadow=8)
    c.save(); c.clipPath(rr(0, 0, w, h_ * .38, 8)); cover_art(c, 0, 0, w, h_ * .38); c.restore()
    txt(c, 'DOWNLOAD CODE', w / 2, h_ * .5, w * .1, '#1B1030', BC)
    bx = skia.Rect(w * .1, h_ * .56, w * .9, h_ * .7); c.drawRRect(skia.RRect.MakeRectXY(bx, 6, 6), P('#E6DEF0'))
    if state == 'code': txt(c, 'XK4F-9QZ2-T7VB', w / 2, h_ * .655, w * .085, '#1B1030', TY)
    elif state == 'blank': c.drawRRect(skia.RRect.MakeRectXY(bx, 6, 6), P('#C9C2D6'))
    txt(c, 'Redeem on your console store', w / 2, h_ * .8, w * .06, '#6B6080', BC)
    if state == 'redeemed': paper.round_stamp(c, 'ALREADY USED', 'REDEEMED', w / 2, h_ * .64, r=w * .46, col=STAMP, rot=-8)
    c.restore()

# ------------------------------------------------------------------ HERO: the $79.99 receipt (paper.py look, thermal paper)
RECEIPT_LINES = [('MIDNIGHT GAMES', None), ('11/19/2026   12:00 AM', None), ('', None),
                 ('GRAND THEFT AUTO VI', '79.99'), ('STANDARD EDITION', ''), ('', None), ('SUBTOTAL', '79.99')]
def old_receipt_lines(date, game='GRAND THEFT AUTO V', price='59.99', store='GAME WORLD'):
    return [(store, None), (date, None), ('', None), (game, price), ('', ''), ('', None), ('SUBTOTAL', price)]
def receipt(c, x, y, w, shown=1.0, rot=0.0, total='$79.99', slices=(), cut=0.0, lines=None):
    """Thermal receipt centred on its top edge at (x, y). shown 0..1 = how much has printed out (grows downward).
    slices = [(label, from, to, colour)] tint bands of the receipt (chapter 4: STORE / CONSOLE STORE / TAKE-TWO);
    cut>0 slides the bottom slice away (the store's share leaving)."""
    RL = lines or RECEIPT_LINES; lh = w * .085; h_ = lh * (len(RL) + 4.2); vis = h_ * clamp(shown)
    if vis <= 1: return
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w / 2, 0)
    c.save(); c.clipRect(skia.Rect(-60, -10, w + 600, vis + 30))
    edge = [(w * i / 24, h_ + (8 if i % 2 else 0)) for i in range(25)]
    paper.fill(c, poly([(0, 0), (w, 0)] + edge[::-1]), '#FFFFFF', '#F3EFE8', shadow=12)
    yy = lh * 1.3
    for a, b in RL:
        if a:
            if b is None: txt(c, a, w / 2, yy, lh * .62, '#2A2238', TY)
            else:
                txt(c, a, w * .07, yy, lh * .6, '#2A2238', TY, 'left')
                if b: txt(c, b, w * .93, yy, lh * .6, '#2A2238', TY, 'right')
        yy += lh
    c.drawLine(w * .07, yy - lh * .5, w * .93, yy - lh * .5, P('#2A2238', stroke=2))
    txt(c, 'TOTAL', w * .07, yy + lh * .55, lh * .85, '#2A2238', AL, 'left'); txt(c, total, w * .93, yy + lh * .6, lh * 1.05, PINK, AL, 'right')
    yy += lh * 1.6
    for k in range(26): c.drawRect(skia.Rect(w * .2 + k * w * .023, yy, w * .2 + k * w * .023 + (w * .012 if k % 3 else w * .006), yy + lh * .8), P('#2A2238'))
    for lab, f0, f1, col in slices:
        y0, y1 = h_ * f0, h_ * f1; c.drawRect(skia.Rect(0, y0, w, y1), P(col, a=70))
        c.drawLine(0, y0, w, y0, P(col, stroke=3))
        fo = font(BC, lh * .7); tw = fo.measureText(lab); ty = (y0 + y1) / 2
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(w + 14, ty - lh * .55, w + 44 + tw, ty + lh * .45), 8, 8), P(col))
        c.drawPath(poly([(w + 2, ty), (w + 16, ty - lh * .25), (w + 16, ty + lh * .25)]), P(col))
        txt(c, lab, w + 29, ty + lh * .22, lh * .7, PANEL, BC, 'left')
    c.restore(); c.restore()
    return h_

def receipt_printing(c, sx, sy, w, shown, **kw):
    """The receipt coming UP out of a printer slot at (sx, sy): the first line (store name) leaves first; paper below the slot hidden."""
    lh = w * .085; h_ = lh * (len(kw.get('lines') or RECEIPT_LINES) + 4.2); vis = h_ * clamp(shown)
    c.save(); c.clipRect(skia.Rect(sx - w, sy - h_ - 40, sx + w + 600, sy)); receipt(c, sx, sy - vis, w, 1.0, **kw); c.restore()

# ------------------------------------------------------------------ neon number display (counters ALWAYS on their object, centred with padding)
def display(c, x0, y0, x1, y1, value_txt, col=YEL, label=None, frame=CYAN, on=1.0):
    """A store / arena display: dark purple screen in a neon frame; the value auto-fits inside with clear padding (CLAUDE.md 4c-7)."""
    drop(c, x0, y0, x1, y1, r=14, a=120, blur=18)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 14, 14), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x0, y0), (x0, y1)], [_rgb(PANEL_2), _rgb(PANEL)])))
    neon_rect(c, x0, y0, x1, y1, frame, 4, 14, on)
    pad = (y1 - y0) * .18; top = y0 + pad + ((y1 - y0) * .2 if label else 0)
    if label: txt(c, label, (x0 + x1) / 2, y0 + pad + (y1 - y0) * .1, (y1 - y0) * .12, LILAC, BC)
    size = (y1 - top - pad) * 1.15; fo = font(AL, size)
    while fo.measureText(value_txt) > (x1 - x0) - 2 * pad and size > 8: size *= .94; fo = font(AL, size)
    b = skia.Rect(); fo.measureText(value_txt, bounds=b)
    cy = (top + y1 - pad) / 2 - (b.top() + b.bottom()) / 2
    neon_text(c, value_txt, (x0 + x1) / 2, cy, size, col, AL, on=on)
def money(v): return '$' + f'{int(round(v)):,}'

# ------------------------------------------------------------------ tags + date tags + chapter card (neon palette)
def tag(c, s, x, y, size=34, col=CYAN, align='center'):
    """Small label on a story prop: dark purple pill, neon edge, cyan text."""
    fo = font(BC, size); w_ = fo.measureText(s); x0 = x - w_ / 2 - 18 if align == 'center' else x
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y - size * .95, x0 + w_ + 36, y + size * .35), 10, 10), P(PANEL, a=225))
    neon_rect(c, x0, y - size * .95, x0 + w_ + 36, y + size * .35, col, 2, 10)
    txt(c, s, x0 + 18, y, size, col, BC, 'left')
def date_tag(c, s, u=1.0):
    """Top-right date tag on every time jump (slides in)."""
    x = 1880 + (1 - ease(u)) * 420; fo = font(AL, 44); w_ = fo.measureText(s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w_ - 44, 40, x, 112), 12, 12), P(PANEL, a=230)); neon_rect(c, x - w_ - 44, 40, x, 112, PINK, 3, 12)
    txt(c, s, x - 22, 94, 44, WHITE, AL, 'right')
_CINE = []
def cine_bg(c, behind=None, blur=24.0):
    """Title / chapter card background: the next place out of focus under a deep purple grade with a soft pink glow (FIXES 69, neon palette)."""
    if behind is not None:
        if blur > .5: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur))); behind(c); c.restore()
        else: behind(c)
    if not _CINE:
        b = surf(); k = b.getCanvas()
        k.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 540), 1150, [_rgba('#1A0B3B', 150), _rgba('#07020F', 236)])))
        glow(k, 960, 560, 560, PINK, 34); _CINE.append(b.makeImageSnapshot())
    c.drawImage(_CINE[0], 0, 0)
def chapter_card(c, t, t0, title, sub, behind=None, blur_out=None, t_end=999):
    """Chapter page: next place blurred, white Alfa title, a neon pink rule that draws on, cyan sub-line; pulls focus at blur_out=(t0, d)."""
    bl = 24.0 if blur_out is None else 24 * (1 - ease((t - blur_out[0]) / blur_out[1]))
    cine_bg(c, behind, bl); a = ease((t - t0) / .6) * (1 - ease((t - t_end) / .35))
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a)); dy = 24 * (1 - ease((t - t0) / .6))
    txt(c, title.upper(), 960, 540 - dy, 120, WHITE, AL); txt(c, sub.upper(), 960, 650 - dy, 46, CYAN, BC)
    u = ease((t - t0 - .3) / .6); rp = skia.Path(); rp.moveTo(960 - 260 * u, 580); rp.lineTo(960 + 260 * u, 580); neon_path(c, rp, PINK, 4)
    c.restore()
