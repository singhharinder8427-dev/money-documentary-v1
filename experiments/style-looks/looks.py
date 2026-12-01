"""Style-look samples: the same scene (a bank, a man, a pile of cash) drawn in 7 code-only looks.
Run: D:\\pyenv\\Scripts\\python.exe experiments\\style-looks\\looks.py [n]   -> experiments/style-looks/look_<n>.png"""
import math, random, sys, os
import numpy as np, skia

W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.path.join(HERE, '..', '..', 'fonts')
def font(name, size): return skia.Font(skia.Typeface.MakeFromFile(os.path.join(FONTS, name)), size)
def hx(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def P(color, stroke=0, aa=True, blur=0, a=255):
    p = skia.Paint(AntiAlias=aa, Color=hx(color, a) if isinstance(color, str) else color)
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def text(c, s, x, y, f, color, align='left', a=255):
    w = f.measureText(s); x = x - w / 2 if align == 'center' else x - w if align == 'right' else x
    c.drawString(s, x, y, f, P(color, a=a))
def grad_rect(c, r, top, bot, vertical=True):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(r.left(), r.top()), (r.left(), r.bottom()) if vertical else (r.right(), r.top())], [hx(top), hx(bot)]))
    c.drawRect(r, p)
def save(surf, n):
    surf.makeImageSnapshot().save(os.path.join(HERE, f'look_{n}.png'), skia.kPNG); print('saved look', n)

# ---------------------------------------------------------------------------------------------------------- 1
def look1():
    """Flat vector + soft shading: clean shapes, gradients, glows, depth layers."""
    s = skia.Surface(W, H); c = s.getCanvas()
    grad_rect(c, skia.Rect(0, 0, W, H), '#0E1736', '#3B2D6B')
    c.drawCircle(1500, 230, 260, P('#FFD27A', blur=120, a=90)); c.drawCircle(1500, 230, 95, P('#FFE7B0'))
    rnd = random.Random(3)
    for _ in range(90): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 520), rnd.uniform(1, 2.6), P('#FFFFFF', a=rnd.randint(80, 220)))
    for layer, (col, base, hmin, hmax) in enumerate([('#2A2F66', 700, 180, 380), ('#1F2350', 760, 120, 300)]):
        x = -40
        while x < W:
            w = rnd.uniform(90, 170); h = rnd.uniform(hmin, hmax)
            c.drawRect(skia.Rect(x, base - h, x + w, H), P(col))
            for wy in range(int(base - h + 24), base, 34):
                for wx in range(int(x + 16), int(x + w - 16), 28):
                    if rnd.random() < .33: c.drawRect(skia.Rect(wx, wy, wx + 12, wy + 16), P('#FFC85C', a=150 - layer * 40))
            x += w + rnd.uniform(4, 20)
    # bank
    c.drawRect(skia.Rect(0, 830, W, H), P('#151937'))
    grad_rect(c, skia.Rect(620, 470, 1300, 840), '#E9E2F5', '#9C93C2')
    c.drawPath(poly([(580, 470), (960, 300), (1340, 470)]), P('#F3EEFA'))
    c.drawPath(poly([(580, 470), (960, 300), (960, 470)]), P('#FFFFFF', a=60))
    c.drawRect(skia.Rect(600, 470, 1320, 500), P('#CFC6E6'))
    for i in range(6):
        x = 665 + i * 112; grad_rect(c, skia.Rect(x, 500, x + 46, 800), '#FFFFFF', '#B8AFD6'); c.drawRect(skia.Rect(x + 30, 500, x + 46, 800), P('#8D84B8', a=120))
    c.drawRect(skia.Rect(590, 800, 1330, 840), P('#BDB3DD'))
    c.drawRect(skia.Rect(890, 640, 1030, 800), P('#FFB347', blur=30, a=160)); c.drawRect(skia.Rect(900, 650, 1020, 800), P('#FFD58A'))
    text(c, 'FIRST TRUST BANK', 960, 455, font('AlfaSlabOne-Regular.ttf', 40), '#5B4E91', 'center')
    c.drawOval(skia.Rect(700, 840, 1220, 900), P('#FFB347', blur=40, a=70))
    # cash pile
    for i, (x, y) in enumerate([(380, 880), (450, 880), (520, 880), (415, 850), (485, 850), (450, 820)]):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 60, y - 26, x + 60, y), 6, 6), P('#3E9B5F'))
        c.drawRect(skia.Rect(x - 60, y - 26, x + 60, y - 18), P('#7FD39A'))
        c.drawRect(skia.Rect(x - 10, y - 26, x + 10, y), P('#F6E7B8'))
    c.drawOval(skia.Rect(300, 875, 610, 905), P('#000000', blur=10, a=90))
    # man (flat vector, soft shading)
    cx = 1480
    c.drawOval(skia.Rect(cx - 120, 900, cx + 120, 935), P('#000000', blur=12, a=110))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 70, 700, cx - 18, 915), 18, 18), P('#1D2142'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx + 18, 700, cx + 70, 915), 18, 18), P('#1D2142'))
    body = skia.RRect.MakeRectXY(skia.Rect(cx - 95, 560, cx + 95, 760), 60, 60); grad_rect_r = skia.Paint(Shader=skia.GradientShader.MakeLinear([(cx - 95, 0), (cx + 95, 0)], [hx('#3E4FA8'), hx('#252F70')]), AntiAlias=True)
    c.drawRRect(body, grad_rect_r)
    c.drawPath(poly([(cx - 30, 565), (cx, 640), (cx + 30, 565)]), P('#FFFFFF')); c.drawPath(poly([(cx - 9, 580), (cx + 9, 580), (cx + 6, 650), (cx, 662), (cx - 6, 650)]), P('#E8A33D'))
    c.drawCircle(cx, 470, 92, P('#F2C4A0')); c.drawCircle(cx + 22, 470, 92, P('#D9A57E', a=0))
    c.save(); c.clipPath(skia.Path().addCircle(cx, 470, 92), doAntiAlias=True); c.drawCircle(cx + 60, 490, 92, P('#D89C76', a=110)); c.restore()
    c.drawPath(poly([(cx - 95, 445), (cx - 80, 390), (cx - 20, 368), (cx + 60, 375), (cx + 98, 430), (cx + 40, 410), (cx - 40, 412)]), P('#2B1C14'))
    for ex in (-32, 32): c.drawCircle(cx + ex, 470, 9, P('#1A1A2E'))
    c.drawPath(skia.Path().moveTo(cx - 28, 520).quadTo(cx + 8, 538, cx + 34, 512), P('#7A3B2A', stroke=6))
    c.drawPath(skia.Path().moveTo(cx - 50, 440).lineTo(cx - 14, 448), P('#2B1C14', stroke=7)); c.drawPath(skia.Path().moveTo(cx + 50, 440).lineTo(cx + 14, 448), P('#2B1C14', stroke=7))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx + 75, 600, cx + 120, 720), 22, 22), P('#2E3B8A'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx + 85, 690, cx + 205, 760), 8, 8), P('#3E9B5F')); c.drawRect(skia.Rect(cx + 135, 690, cx + 155, 760), P('#F6E7B8'))
    text(c, '1  FLAT VECTOR + SOFT SHADING', 60, 90, font('BarlowCondensed-Bold.ttf', 52), '#FFFFFF')
    save(s, 1)

# ---------------------------------------------------------------------------------------------------------- 2
def iso(x, y, z, ox=960, oy=330, k=38): return (ox + (x - y) * k * 0.866, oy + (x + y) * k * 0.5 - z * k)
def iso_box(c, x, y, w, d, h, top, left, right, windows=None, rnd=None):
    A = lambda a, b, z: iso(a, b, z)
    c.drawPath(poly([A(x, y + d, 0), A(x + w, y + d, 0), A(x + w, y + d, h), A(x, y + d, h)]), P(left))
    c.drawPath(poly([A(x + w, y, 0), A(x + w, y + d, 0), A(x + w, y + d, h), A(x + w, y, h)]), P(right))
    c.drawPath(poly([A(x, y, h), A(x + w, y, h), A(x + w, y + d, h), A(x, y + d, h)]), P(top))
    if windows and h > .6:
        for zz in np.arange(.35, h - .2, .45):
            for xx in np.arange(x + .2, x + w - .15, .35):
                col = windows if rnd.random() < .55 else '#2B3360'
                c.drawPath(poly([A(xx, y + d, zz), A(xx + .2, y + d, zz), A(xx + .2, y + d, zz + .25), A(xx, y + d, zz + .25)]), P(col))
            for yy in np.arange(y + .2, y + d - .15, .35):
                col = windows if rnd.random() < .4 else '#232A52'
                c.drawPath(poly([A(x + w, yy, zz), A(x + w, yy + .2, zz), A(x + w, yy + .2, zz + .25), A(x + w, yy, zz + .25)]), P(col, a=210))
def look2():
    """Isometric world: a city block built from rules, every window lit, tiny cars and people."""
    s = skia.Surface(W, H); c = s.getCanvas(); rnd = random.Random(7)
    grad_rect(c, skia.Rect(0, 0, W, H), '#101633', '#1C2450')
    c.drawPath(poly([iso(-6, -6, 0), iso(16, -6, 0), iso(16, 16, 0), iso(-6, 16, 0)]), P('#262E5C'))
    for r in (2.5, 7.5):   # roads
        c.drawPath(poly([iso(-6, r, 0), iso(16, r, 0), iso(16, r + 1.2, 0), iso(-6, r + 1.2, 0)]), P('#3A3F57'))
        c.drawPath(poly([iso(r, -6, 0), iso(r + 1.2, -6, 0), iso(r + 1.2, 16, 0), iso(r, 16, 0)]), P('#3A3F57'))
        for t in np.arange(-6, 16, 1): c.drawPath(poly([iso(t, r + .58, 0), iso(t + .45, r + .58, 0), iso(t + .45, r + .64, 0), iso(t, r + .64, 0)]), P('#E9D9A6'))
    blocks = []
    for bx in (-5, 0, 3.9, 8.9, 12.5):
        for by in (-5, 0, 3.9, 8.9, 12.5):
            if (bx, by) == (3.9, 3.9): continue
            blocks.append((bx, by, rnd.uniform(1.4, 2.2), rnd.uniform(1.4, 2.2), rnd.uniform(.8, 5.5)))
    order = sorted(blocks + [('BANK',)], key=lambda b: (4.9 + 4.9) if b[0] == 'BANK' else b[0] + b[1])
    for b in order:
        if b[0] == 'BANK':
            iso_box(c, 4.0, 4.0, 3.2, 3.2, .3, '#D9D2C1', '#A69E8B', '#8C8471')
            iso_box(c, 4.2, 4.2, 2.8, 2.8, 1.6, '#EDE7D6', '#C2B9A2', '#A39A83')
            for i in range(5):
                xx = 4.35 + i * .58; c.drawPath(poly([iso(xx, 7.02, .3), iso(xx + .16, 7.02, .3), iso(xx + .16, 7.02, 1.6), iso(xx, 7.02, 1.6)]), P('#FFFFFF'))
            cx, cy = iso(5.6, 5.6, 1.6)
            c.drawCircle(cx, cy - 28, 52, P('#FCA311', blur=30, a=120)); c.drawPath(skia.Path().addArc(skia.Rect(cx - 50, cy - 75, cx + 50, cy + 20), 180, 180), P('#F2B43A'))
            c.drawPath(poly([iso(5.3, 7.02, .3), iso(5.9, 7.02, .3), iso(5.9, 7.02, 1.0), iso(5.3, 7.02, 1.0)]), P('#FFD58A'))
            c.drawOval(skia.Rect(cx - 160, cy + 200, cx + 160, cy + 260), P('#FFC85C', blur=40, a=60))
        else:
            x, y, w, d, h = b; tone = rnd.choice([('#5C6BB0', '#3D4A8A', '#2D386E'), ('#7A6FB0', '#544A8A', '#40386E'), ('#4D7FA8', '#355D82', '#284A68')])
            iso_box(c, x, y, w, d, h, *tone, windows='#FFC85C', rnd=rnd)
    # money truck + cars
    def car(x, y, col, L=.8):
        iso_box(c, x, y, L, .45, .32, col, '#20263F', '#2A3150'); px, py = iso(x + L, y + .22, .15); c.drawCircle(px + 6, py, 7, P('#FFF2B0', blur=6))
    car(1.0, 2.7, '#E85D3A'); car(9.5, 7.8, '#3FA7D6'); car(13.0, 2.75, '#F2F2F2'); car(4.6, 7.75, '#FCA311', 1.2)
    tx, ty = iso(5.2, 8.0, .6); text(c, '$', tx, ty, font('AlfaSlabOne-Regular.ttf', 30), '#14213D', 'center')
    for i in range(14):   # tiny people
        px, py = iso(rnd.uniform(-5, 15), rnd.choice([2.35, 3.8, 7.35, 8.8]), 0); c.drawLine(px, py, px, py - 14, P('#14213D', stroke=4)); c.drawCircle(px, py - 18, 4, P('#F2C4A0'))
    text(c, '2  ISOMETRIC WORLD', 60, 90, font('BarlowCondensed-Bold.ttf', 52), '#FFFFFF')
    save(s, 2)

# ---------------------------------------------------------------------------------------------------------- 3
def look3():
    """Engraving / banknote: every shade is made of rule-based line hatching, like the art on a dollar bill."""
    s = skia.Surface(W, H); c = s.getCanvas(); INK = '#1E2A22'
    c.clear(hx('#EFE6CF')); rnd = random.Random(11)
    for _ in range(9000): c.drawPoint(rnd.uniform(0, W), rnd.uniform(0, H), P('#B8A57A', a=rnd.randint(20, 60)))
    def hatch(path, angle, gap, w=1.3, col=INK):
        c.save(); c.clipPath(path, doAntiAlias=True); b = path.getBounds(); d = math.hypot(b.width(), b.height())
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle)); cx, cy = b.centerX(), b.centerY()
        t = -d
        while t < d:
            c.drawLine(cx + ca * -d - sa * t, cy + sa * -d + ca * t, cx + ca * d - sa * t, cy + sa * d + ca * t, P(col, stroke=w)); t += gap
        c.restore()
    def shade(path, level):   # level 0 (light) .. 3 (dark) -> stacked hatch layers
        if level >= 1: hatch(path, 30, 9 - level * 1.6)
        if level >= 2: hatch(path, -30, 9 - level * 1.4)
        if level >= 3: hatch(path, 90, 6)
    # ornate banknote frame
    fr = skia.Rect(70, 70, W - 70, H - 70); c.drawRect(fr, P(INK, stroke=4)); c.drawRect(skia.Rect(90, 90, W - 90, H - 90), P(INK, stroke=1.5))
    for i in range(0, 360, 3):   # guilloche rosettes in the corners
        for (gx, gy) in ((200, 200), (W - 200, 200), (200, H - 200), (W - 200, H - 200)):
            a = math.radians(i); r = 85 + 18 * math.sin(a * 7)
            c.drawCircle(gx, gy, 2, P(INK, a=0)); c.drawLine(gx + math.cos(a) * 30, gy + math.sin(a) * 30, gx + math.cos(a) * r, gy + math.sin(a) * r, P(INK, stroke=.8))
    for (gx, gy) in ((200, 200), (W - 200, 200), (200, H - 200), (W - 200, H - 200)):
        c.drawCircle(gx, gy, 46, P('#EFE6CF')); c.drawCircle(gx, gy, 46, P(INK, stroke=2)); text(c, '100', gx, gy + 14, font('AlfaSlabOne-Regular.ttf', 38), INK, 'center')
    # the bank, engraved (centre-left)
    bx0, bx1, by0, by1 = 380, 1080, 470, 860
    roof = poly([(bx0 - 40, by0), ((bx0 + bx1) / 2, 330), (bx1 + 40, by0)]); c.drawPath(roof, P(INK, stroke=3)); shade(poly([(bx0 - 40, by0), ((bx0 + bx1) / 2, 330), ((bx0 + bx1) / 2, by0)]), 1)
    shade(poly([((bx0 + bx1) / 2, 330), (bx1 + 40, by0), ((bx0 + bx1) / 2, by0)]), 2)
    c.drawRect(skia.Rect(bx0 - 30, by0, bx1 + 30, by0 + 36), P(INK, stroke=3)); hatch(skia.Path().addRect(skia.Rect(bx0 - 30, by0 + 24, bx1 + 30, by0 + 36)), 0, 3)
    shade(skia.Path().addRect(skia.Rect(bx0, by0 + 36, bx1, by1)), 3)
    for i in range(6):
        x = bx0 + 40 + i * 118; col = skia.Rect(x, by0 + 36, x + 60, by1 - 30)
        c.drawRect(col, P('#EFE6CF')); hatch(skia.Path().addRect(skia.Rect(x + 34, by0 + 36, x + 60, by1 - 30)), 90, 4)
        hatch(skia.Path().addRect(skia.Rect(x + 46, by0 + 36, x + 60, by1 - 30)), 90, 2.2); c.drawRect(col, P(INK, stroke=2.5))
    for k in range(3): c.drawRect(skia.Rect(bx0 - 40 - k * 20, by1 - 30 + k * 18, bx1 + 40 + k * 20, by1 - 12 + k * 18), P(INK, stroke=2.5))
    text(c, 'FIRST TRUST BANK', (bx0 + bx1) / 2, by0 + 27, font('SpecialElite-Regular.ttf', 26), '#EFE6CF', 'center')
    # portrait oval (right): the man, engraved
    ox, oy, rx, ry = 1460, 520, 250, 300; oval = skia.Path().addOval(skia.Rect(ox - rx, oy - ry, ox + rx, oy + ry))
    for k in range(14): c.drawOval(skia.Rect(ox - rx - 18 - k * 3, oy - ry - 18 - k * 3, ox + rx + 18 + k * 3, oy + ry + 18 + k * 3), P(INK, stroke=.9))
    hatch(oval, 0, 4.5)
    c.save(); c.clipPath(oval, doAntiAlias=True)
    shoulders = skia.Path(); shoulders.moveTo(ox - 260, oy + 320); shoulders.cubicTo(ox - 230, oy + 120, ox - 120, oy + 110, ox, oy + 110); shoulders.cubicTo(ox + 120, oy + 110, ox + 230, oy + 120, ox + 260, oy + 320); shoulders.close()
    c.drawPath(shoulders, P('#EFE6CF')); shade(shoulders, 3)
    collar = poly([(ox - 60, oy + 112), (ox, oy + 220), (ox + 60, oy + 112)]); c.drawPath(collar, P('#EFE6CF')); hatch(collar, 0, 7)
    head = skia.Path().addOval(skia.Rect(ox - 100, oy - 190, ox + 100, oy + 120)); c.drawPath(head, P('#EFE6CF'))
    c.save(); c.clipPath(head, doAntiAlias=True)
    for i in range(70):   # contour lines that follow the face (curved hatching)
        y = oy - 190 + i * 4.6; bend = 20 * math.sin((i / 70) * math.pi)
        p = skia.Path(); p.moveTo(ox + 20, y); p.quadTo(ox + 70, y + bend, ox + 110, y + 4); c.drawPath(p, P(INK, stroke=1.1 + .9 * (i % 3 == 0)))
    for i in range(40):
        y = oy - 190 + i * 7; p = skia.Path(); p.moveTo(ox - 110, y); p.quadTo(ox - 80, y + 10, ox - 60, y + 2); c.drawPath(p, P(INK, stroke=.8))
    c.restore()
    hair = skia.Path(); hair.moveTo(ox - 104, oy - 60); hair.cubicTo(ox - 120, oy - 200, ox + 110, oy - 230, ox + 104, oy - 70); hair.cubicTo(ox + 60, oy - 150, ox - 50, oy - 150, ox - 104, oy - 60); hair.close()
    c.drawPath(hair, P('#EFE6CF')); hatch(hair, 60, 3.2); hatch(hair, 20, 5)
    for ex in (-38, 38):
        c.drawPath(skia.Path().moveTo(ox + ex - 24, oy - 50).quadTo(ox + ex, oy - 62, ox + ex + 24, oy - 50), P(INK, stroke=4))
        c.drawOval(skia.Rect(ox + ex - 15, oy - 38, ox + ex + 15, oy - 24), P(INK, stroke=2)); c.drawCircle(ox + ex, oy - 31, 5, P(INK))
    c.drawPath(skia.Path().moveTo(ox - 4, oy - 30).quadTo(ox - 16, oy + 18, ox + 6, oy + 22), P(INK, stroke=2.5))
    c.drawPath(skia.Path().moveTo(ox - 34, oy + 58).quadTo(ox, oy + 72, ox + 38, oy + 54), P(INK, stroke=3))
    c.drawPath(head, P(INK, stroke=2.5)); c.restore(); c.drawPath(oval, P(INK, stroke=3))
    text(c, 'THE MAN WITH THE FUND', ox, oy + ry + 75, font('SpecialElite-Regular.ttf', 34), INK, 'center')
    text(c, 'ONE HUNDRED DOLLARS', (bx0 + bx1) / 2, 960, font('AlfaSlabOne-Regular.ttf', 54), INK, 'center')
    text(c, '3  ENGRAVING / BANKNOTE', 120, 160, font('BarlowCondensed-Bold.ttf', 48), '#7A1F1F')
    save(s, 3)

# ---------------------------------------------------------------------------------------------------------- 4
def look4():
    """Papercut: stacked cut-paper layers with real drop shadows and paper grain - parallax-ready."""
    s = skia.Surface(W, H); c = s.getCanvas(); rnd = random.Random(5)
    grad_rect(c, skia.Rect(0, 0, W, H), '#F6C58F', '#E77F5D')
    def layer(path, col, sh=18):
        c.drawPath(path, P('#000000', blur=sh * .6, a=95)) if False else None
        c.save(); c.translate(0, sh * .4); c.drawPath(path, P('#3A1F2A', blur=sh * .7, a=110)); c.restore(); c.drawPath(path, P(col))
    sun = skia.Path().addCircle(1450, 300, 120); layer(sun, '#FFE9B8', 10)
    def hills(base, amp, col, seed, sh):
        r = random.Random(seed); p = skia.Path(); p.moveTo(0, H); p.lineTo(0, base)
        for x in range(0, W + 120, 120): p.quadTo(x + 60, base - r.uniform(0, amp), x + 120, base + r.uniform(-amp / 3, amp / 3))
        p.lineTo(W, H); p.close(); layer(p, col, sh)
    hills(520, 140, '#D9675A', 1, 14)
    sky = skia.Path(); x = 0
    while x < W:
        w = rnd.uniform(70, 140); h = rnd.uniform(120, 300); sky.addRect(skia.Rect(x, 640 - h, x + w, 760)); x += w + rnd.uniform(10, 40)
    layer(sky, '#B34A55', 16)
    hills(700, 90, '#8E3550', 2, 18)
    bank = skia.Path(); bank.addRect(skia.Rect(600, 520, 1250, 860)); bank.addPoly([(560, 525), (925, 360), (1290, 525)], True)
    layer(bank, '#FFF4E3', 22)
    for i in range(5):
        x = 660 + i * 120; col = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x, 560, x + 60, 840), 10, 10)); layer(col, '#F2D9BF', 10)
    door = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(865, 690, 985, 860), 50, 50)); layer(door, '#5C2340', 8)
    layer(skia.Path().addRect(skia.Rect(0, 840, W, H)), '#5C2340', 24)
    # man, cut from paper
    m = skia.Path(); m.addCircle(1500, 560, 70); m.addRRect(skia.RRect.MakeRectXY(skia.Rect(1415, 640, 1585, 830), 50, 50)); m.addRect(skia.Rect(1435, 800, 1480, 940)); m.addRect(skia.Rect(1520, 800, 1565, 940))
    layer(m, '#2C2140', 22)
    layer(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(1585, 700, 1700, 760), 8, 8)), '#7DBE8A', 10)
    for i, (x, y) in enumerate([(330, 900), (440, 900), (385, 860)]):
        layer(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 55, y - 34, x + 55, y), 6, 6)), '#7DBE8A', 12)
        c.drawRect(skia.Rect(x - 10, y - 34, x + 10, y), P('#F6EBC8'))
    text(c, 'FIRST TRUST BANK', 925, 505, font('AlfaSlabOne-Regular.ttf', 38), '#8E3550', 'center')
    img = np.random.default_rng(2).integers(0, 40, (H, W), dtype=np.uint8)   # paper fibre grain
    rgba = np.dstack([img, img, img, (img * 1.6).astype(np.uint8)]).copy()
    c.drawImage(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType), 0, 0, skia.SamplingOptions(), P('#000000', a=255))
    text(c, '4  PAPERCUT LAYERS', 60, 90, font('BarlowCondensed-Bold.ttf', 52), '#3A1F2A')
    save(s, 4)

# ---------------------------------------------------------------------------------------------------------- 5
def look5():
    """Pixel art: drawn on a 320x180 grid, scaled up with hard edges - crisp, no AI blur."""
    w, h = 320, 180; s = skia.Surface(w, h); c = s.getCanvas(); rnd = random.Random(9)
    def R(x0, y0, x1, y1, col): c.drawRect(skia.Rect(x0, y0, x1, y1), P(col, aa=False))
    for y in range(0, 140, 10): R(0, y, w, y + 10, ['#1B1F4B', '#22265A', '#2A2D68', '#33357A', '#3D3B85', '#4B428F', '#5E4A98', '#744FA0', '#8B55A3', '#A05AA0', '#B4629B', '#C56D93', '#D47A8A', '#E08A80'][y // 10])
    for _ in range(40): R(*(lambda x, y: (x, y, x + 1, y + 1))(rnd.randrange(w), rnd.randrange(80)), '#FFFFFF')
    R(250, 18, 266, 34, '#FFE9B0'); R(248, 22, 268, 30, '#FFE9B0')
    x = 0
    while x < w:
        bw = rnd.randint(14, 26); bh = rnd.randint(30, 70); R(x, 140 - bh, x + bw, 140, '#26244F')
        for wy in range(140 - bh + 4, 136, 6):
            for wx in range(x + 3, x + bw - 3, 5):
                if rnd.random() < .35: R(wx, wy, wx + 2, wy + 3, '#FFC85C')
        x += bw + rnd.randint(1, 4)
    R(0, 140, w, h, '#2B2540'); [R(xx, 150, xx + 10, 151, '#4A4060') for xx in range(0, w, 20)]
    R(100, 82, 220, 142, '#E7DCC7'); [R(96 + i, 82 - i // 2, 224 - i, 83 - i // 2, '#F3EADB') for i in range(0, 60, 2)]
    for i in range(6): R(108 + i * 19, 90, 116 + i * 19, 138, '#FFFFFF'); R(114 + i * 19, 90, 116 + i * 19, 138, '#B8AC96')
    R(150, 112, 170, 142, '#FFC85C'); R(96, 138, 224, 142, '#B8AC96')
    R(140, 70, 180, 76, '#14213D')
    # man
    R(250, 112, 266, 128, '#F2C4A0'); R(248, 108, 268, 113, '#2B1C14'); R(254, 118, 256, 120, '#14213D'); R(260, 118, 262, 120, '#14213D'); R(255, 124, 262, 125, '#7A3B2A')
    R(246, 128, 270, 152, '#2E3B8A'); R(256, 128, 260, 140, '#FFFFFF'); R(257, 130, 259, 140, '#E8A33D'); R(250, 152, 256, 166, '#1D2142'); R(260, 152, 266, 166, '#1D2142')
    R(270, 136, 286, 144, '#3E9B5F'); R(277, 136, 279, 144, '#F6E7B8')
    for (x, y) in [(40, 156), (54, 156), (47, 150)]: R(x, y, x + 12, y + 6, '#3E9B5F'); R(x + 5, y, x + 7, y + 6, '#F6E7B8')
    for (x, y) in [(70, 160), (76, 158), (66, 157)]: R(x, y, x + 4, y + 4, '#FCA311'); R(x + 1, y + 1, x + 2, y + 2, '#FFE9A0')
    small = s.makeImageSnapshot(); big = skia.Surface(W, H); bc = big.getCanvas()
    bc.drawImageRect(small, skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kNearest))
    text(bc, '5  PIXEL ART', 60, 90, font('BarlowCondensed-Bold.ttf', 52), '#FFFFFF')
    save(big, 5)

# ---------------------------------------------------------------------------------------------------------- 6
def look6():
    """Low-poly 3D: real 3D boxes projected by a camera, each face flat-shaded from a light direction."""
    s = skia.Surface(W, H); c = s.getCanvas(); rnd = random.Random(4)
    grad_rect(c, skia.Rect(0, 0, W, H), '#0D1230', '#2C3A78')
    cam = np.array([9.0, -14.0, 7.0]); tgt = np.array([0.0, 0.0, 1.5]); f = 1350
    fwd = (tgt - cam) / np.linalg.norm(tgt - cam); right = np.cross(fwd, [0, 0, 1]); right /= np.linalg.norm(right); up = np.cross(right, fwd)
    light = np.array([-.5, -.7, .9]); light /= np.linalg.norm(light)
    def proj(p): v = p - cam; z = v @ fwd; return (W / 2 + f * (v @ right) / z, H / 2 - f * (v @ up) / z), z
    faces = []
    def box(x, y, z, w, d, h, rgb, emissive=False):
        v = [np.array(p, float) for p in [(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z), (x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)]]
        for idx, n in [((0, 1, 5, 4), (0, -1, 0)), ((1, 2, 6, 5), (1, 0, 0)), ((2, 3, 7, 6), (0, 1, 0)), ((3, 0, 4, 7), (-1, 0, 0)), ((4, 5, 6, 7), (0, 0, 1))]:
            ctr = sum(v[i] for i in idx) / 4
            if np.dot(np.array(n), cam - ctr) <= 0: continue
            k = 1.0 if emissive else .35 + .65 * max(0, np.dot(n, light))
            faces.append((np.linalg.norm(ctr - cam), [proj(v[i])[0] for i in idx], tuple(int(min(255, ch * k)) for ch in rgb)))
    def pyramid(x, y, z, w, d, h, rgb):
        base = [np.array(p, float) for p in [(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z)]]; apex = np.array([x + w / 2, y + d / 2, z + h])
        for i in range(4):
            a, b = base[i], base[(i + 1) % 4]; n = np.cross(b - a, apex - a); n /= np.linalg.norm(n)
            if np.dot(n, cam - (a + b + apex) / 3) <= 0: continue
            k = .35 + .65 * max(0, np.dot(n, light)); faces.append((np.linalg.norm((a + b + apex) / 3 - cam), [proj(p)[0] for p in (a, b, apex)], tuple(int(ch * k) for ch in rgb)))
    box(-12, -12, -.1, 24, 24, .1, (60, 70, 120))
    box(-3, -2, 0, 6, 4, .4, (230, 222, 200)); box(-2.6, -1.6, .4, 5.2, 3.2, 2.6, (238, 232, 214)); pyramid(-2.9, -1.9, 3.0, 5.8, 3.8, 1.3, (245, 238, 220))
    for i in range(6): box(-2.4 + i * .9, -2.05, .4, .32, .32, 2.6, (255, 252, 240))
    box(-.45, -1.65, .4, .9, .05, 1.4, (255, 200, 110), True)
    for _ in range(26):
        x, y = rnd.uniform(-11, 11), rnd.uniform(3, 11)
        if abs(x) < 4 and y < 4: continue
        box(x, y, 0, rnd.uniform(.8, 1.6), rnd.uniform(.8, 1.6), rnd.uniform(1, 6), rnd.choice([(80, 100, 170), (110, 95, 170), (70, 120, 160)]))
    for (x, y) in [(-5.5, -4), (-4.6, -4.2), (-5, -3.4)]: box(x, y, 0, .8, .4, .25, (70, 160, 100))
    box(4.2, -3.6, 0, .5, .35, 1.0, (40, 52, 120)); box(4.25, -3.55, 1.0, .4, .3, .4, (242, 196, 160)); box(4.0, -3.62, .55, .9, .1, .2, (70, 160, 100))
    for _, pts, rgb in sorted(faces, key=lambda t: -t[0]):
        p = poly(pts); c.drawPath(p, P(skia.Color(*rgb))); c.drawPath(p, P(skia.Color(0, 0, 0, 40), stroke=1.2))
    (dx, dy), _ = proj(np.array([0, -1.7, 1.0])); c.drawCircle(dx, dy, 120, P('#FFC85C', blur=60, a=80))
    text(c, '6  LOW-POLY 3D', 60, 90, font('BarlowCondensed-Bold.ttf', 52), '#FFFFFF')
    save(s, 6)

# ---------------------------------------------------------------------------------------------------------- 7
def look7():
    """Blueprint / infographic: exact lines, dimensions, real numbers and readable labels."""
    s = skia.Surface(W, H); c = s.getCanvas(); BL, LN = '#123A73', '#DCEBFF'
    c.clear(hx(BL))
    for x in range(0, W, 40): c.drawLine(x, 0, x, H, P(LN, stroke=1, a=40 if x % 200 else 80))
    for y in range(0, H, 40): c.drawLine(0, y, W, y, P(LN, stroke=1, a=40 if y % 200 else 80))
    lab = font('BarlowCondensed-SemiBold.ttf', 28); mono = font('SpecialElite-Regular.ttf', 24)
    # bank cross-section
    c.drawPath(poly([(220, 420), (560, 280), (900, 420)]), P(LN, stroke=3)); c.drawRect(skia.Rect(250, 420, 870, 820), P(LN, stroke=3))
    c.drawRect(skia.Rect(250, 620, 870, 624), P(LN)); c.drawRect(skia.Rect(250, 820, 870, 940), P(LN, stroke=3))
    for i in range(5): c.drawRect(skia.Rect(290 + i * 120, 440, 320 + i * 120, 610), P(LN, stroke=2))
    c.drawCircle(560, 880, 42, P(LN, stroke=3)); [c.drawLine(560, 880, 560 + 42 * math.cos(a), 880 + 42 * math.sin(a), P(LN, stroke=2)) for a in np.linspace(0, 2 * math.pi, 9)]
    text(c, 'VAULT  (EMPTY)', 560, 965, lab, '#FFB37A', 'center'); text(c, 'LOBBY', 560, 720, lab, LN, 'center')
    c.drawLine(250, 1000, 870, 1000, P(LN, stroke=2)); [c.drawLine(x, 985, x, 1015, P(LN, stroke=2)) for x in (250, 870)]
    text(c, '62 FT', 560, 990, mono, LN, 'center')
    c.drawLine(190, 420, 190, 820, P(LN, stroke=2)); text(c, '40 FT', 175, 630, mono, LN, 'right')
    # money flow diagram
    def node(x, y, t1, t2, col=LN):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 150, y - 55, x + 150, y + 55), 12, 12), P(col, stroke=3))
        text(c, t1, x, y - 6, lab, col, 'center'); text(c, t2, x, y + 30, mono, col, 'center')
    def arrow(x0, y0, x1, y1, col=LN, t=''):
        c.drawLine(x0, y0, x1, y1, P(col, stroke=3)); a = math.atan2(y1 - y0, x1 - x0)
        c.drawPath(poly([(x1, y1), (x1 - 22 * math.cos(a - .4), y1 - 22 * math.sin(a - .4)), (x1 - 22 * math.cos(a + .4), y1 - 22 * math.sin(a + .4))]), P(col))
        if t: text(c, t, (x0 + x1) / 2 + 14, (y0 + y1) / 2 - 10, mono, col)
    node(1400, 260, '2,000 INVESTORS', 'paid in $600M')
    node(1400, 520, 'THE "AI" FUND', 'no real trading', '#FFB37A')
    node(1150, 800, 'OLD INVESTORS', '$250M "profits"'); node(1660, 800, 'THE FOUNDERS', 'homes, cars, jets', '#FFB37A')
    arrow(1400, 315, 1400, 462, LN, '$600M'); arrow(1330, 575, 1190, 742); arrow(1470, 575, 1620, 742, '#FFB37A')
    arrow(1050, 745, 1250, 300, LN); text(c, 'new money pays old', 960, 520, mono, LN)
    # mini bar chart
    bars = [('2022', 40), ('2023', 150), ('2024', 330), ('2025', 600)]
    for i, (yr, v) in enumerate(bars):
        x = 1080 + i * 90; c.drawRect(skia.Rect(x, 1000 - v * .18, x + 56, 1000), P('#FCA311')); text(c, yr, x + 28, 1030, mono, LN, 'center')
    text(c, 'RAISED ($M)', 1260, 880, lab, LN, 'center') if False else None
    c.drawRect(skia.Rect(60, 40, 760, 130), P(LN, stroke=2)); text(c, '7  BLUEPRINT / INFOGRAPHIC', 80, 105, font('BarlowCondensed-Bold.ttf', 52), LN)
    text(c, 'SHEET 07  /  DRAWN IN CODE', W - 60, 1055, mono, LN, 'right')
    save(s, 7)

if __name__ == '__main__':
    todo = [int(a) for a in sys.argv[1:]] or range(1, 8)
    for n in todo: globals()[f'look{n}']()
