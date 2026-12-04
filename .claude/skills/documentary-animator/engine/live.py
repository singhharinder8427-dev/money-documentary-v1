"""Live graphics (engine upgrade 4, Dec 2026): chapter titles, text cards, digital counters, tags, date tags and charts that
keep moving after they land, so no graphic ever sits frozen. Same fonts, palette and sizes as engine/widgets.py.

Opt-in: a video's shots.py sets `engine.widgets.LIVE = True`; then Wd.chapter_fade / text_card / counter / tag / date_tag /
line_chart / bar_chart draw these versions (same arguments, so shot code does not change). Off = the old graphics.
The shot clock comes from engine.camera.NOW['t'] (set by render for every frame), for the 'never frozen' hold motion.
  1 chapter titles - 'CHAPTER n' lights up like an LED sign (letters flicker on, the number in DSEG digits), title letters
    drop in one by one with a bounce, a gold glint sweeps across, slow drift while it holds, letters lift away at the end
  2 text cards     - gold key words punch in and get a gold underline that draws itself as each word is typed
  3 counters       - unlit '8' segments behind the digits like a real LED panel, flicker-on, digits ROLL like an odometer,
                     lock flash on landing, then a soft glow pulse + scanline shimmer; losses shudder while ticking down
  4 date tags      - split-flap letters (airport board) that flip and settle one by one; hanging tags swing and settle
  5 charts         - grid fades in, the line draws with a glowing pen tip and a value label riding on it, points pop as
                     the tip passes; bars grow with overshoot and their values count up
  6 hold motion    - every graphic keeps a small living movement while it is on screen (glow, shimmer, sway, glint)"""
import math, random
import skia
from engine.core import W, H, NAVY, NAVY2, NAVY3, BLACK, WHITE, GREY, GOLD, GOLD_EDGE, ORANGE, PAPER, F_COUNTER, F_TITLE, F_TYPE, F_LABEL, F_LABEL2
from engine.kit import fp as _kfp, ink as _kink, rect, circ, poly, pop, back, ease, ease_out, lerp, K, INK, mw, ds, _rf
from engine import camera as CM

def _f(tf, size): return skia.Font(tf, size)
def fp(v, a=255, blur=0): return _kfp(v, int(max(0, min(255, a))), blur=blur)
def ink(w, v=INK, a=255): return _kink(w, v, int(max(0, min(255, a))))
def _now(): return CM.NOW.get('t', 0.0)
def _sm(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def _col(v, a=255):
    if isinstance(v, str): h = v.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(a))
    return skia.Color(*v, int(a))

def _glint(c, x0, y0, x1, y1, pos, w=140, a=150):
    """Gold-white glint band across what was drawn since the last saveLayer (kSrcATop: only on the letters)."""
    x = lerp(x0 - w * 2, x1 + w, pos); p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(x - w, 0), (x + w, 0)], [_col(WHITE, 0), _col('#FFF4D6', a), _col(WHITE, 0)]))
    p.setBlendMode(skia.BlendMode.kSrcATop); c.save(); c.skew(-.35, 0); c.drawRect(skia.Rect(x0 - 400, y0, x1 + 400, y1), p); c.restore()

# ================================================================ 1. chapter titles
def chapter_fade(c, n, title, u):
    """Live chapter title over the moving scene (same timing envelope as widgets.chapter_fade: dim, long readable hold, out)."""
    dim = ease(K(u, 0, .3)) * (1 - ease(K(u, .65, .35))); c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY, int(215 * dim)))
    a_in, a_out = K(u, .12, .22), K(u, .6, .2)
    if a_in <= 0 or a_out >= 1: return
    t = _now(); rnd = random.Random(int(t * 30))
    # 'CHAPTER n': letters switch on one by one with an LED flicker; the number in DSEG digits with a glow
    lab = 'CHAPTER'; f = _f(F_LABEL, 50); fd = _f(F_COUNTER, 56); num = str(n) if n is not None else ''
    lw = f.measureText(lab + ' '); nw = fd.measureText('8') * len(num); x = W / 2 - (lw + nw) / 2; y = 440 - 6 * math.sin(t * .8)
    for i, ch in enumerate(lab):
        on = K(a_in, i * .07, .12); fl = 1 if on >= 1 else (on * (.4 + .6 * (rnd.random() > .35)))
        al = int(255 * fl * (1 - _sm(K(a_out, .0, .6))))
        if al > 0: c.drawString(ch, x, y, f, fp(GOLD, al))
        x += f.measureText(ch)
    x += f.measureText(' '); on = K(a_in, .55, .15)
    if num and on > 0:
        al = int(255 * (1 if on >= 1 else on * (.3 + .7 * (rnd.random() > .3))) * (1 - _sm(a_out)))
        for i_, ch_ in enumerate(num): c.drawString('8', x + i_ * fd.measureText('8'), y + 4, fd, fp(GOLD, 62 * min(on, 1) * (1 - _sm(a_out))))   # unlit segments
        for i_, ch_ in enumerate(num):
            xo = x + i_ * fd.measureText('8') + fd.measureText('8') - fd.measureText(ch_)
            c.drawString(ch_, xo, y + 4, fd, fp(GOLD, al * .35, blur=10)); c.drawString(ch_, xo, y + 4, fd, fp(GOLD, al))
    # title: letters drop in one by one with a bounce, slow drift while holding, lift away at the end
    T = title.upper(); ts = min(110, 110 * 1640 / max(_f(F_TITLE, 110).measureText(T), 1)); ft = _f(F_TITLE, ts)
    tw = ft.measureText(T); k = 1 + .025 * _sm(K(u, .2, .6)); cx, cy = W / 2, 570
    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
    c.saveLayer(None, None); x = cx - tw / 2; nl = max(len(T), 1)
    for i, ch in enumerate(T):
        d0 = .25 + .35 * i / nl; e = K(a_in, d0, .25); o = K(a_out, .5 * i / nl, .5)
        if e <= 0 or o >= 1: x += ft.measureText(ch); continue
        dy = -70 * (1 - back(e, 2.2)) - 60 * _sm(o); al = int(255 * min(e * 3, 1) * (1 - _sm(o)))
        c.drawString(ch, x, cy + dy, ft, fp(WHITE, al)); x += ft.measureText(ch)
    _glint(c, cx - tw / 2, cy - ts, cx + tw / 2, cy + 20, ((t * .45) % 1.6) / 1.2)     # the glint returns every ~3.5 s
    c.restore(); c.restore()
    wl = 420 * ease_out(K(a_in, .45, .35)) * (1 - _sm(a_out)); sh = .5 + .5 * math.sin(t * 2.4)
    if wl > 1: c.drawRect(skia.Rect(W / 2 - wl, 616, W / 2 + wl, 624), fp(GOLD)); c.drawRect(skia.Rect(W / 2 - wl, 610, W / 2 + wl, 630), fp(GOLD, 40 + 40 * sh, blur=6))

# ================================================================ 2. text cards
def text_card(c, s, t, gold_words=(), bg=BLACK, size=78, color=WHITE, dur=3.0, box=(0, 0, W, H), tf=F_TYPE, gold=GOLD, edge=False):
    """Typed card as before (letter by letter, gold cursor); gold key words punch in and get a self-drawing gold underline
    the moment they are typed; the whole card breathes very slightly while it holds."""
    from engine.widgets import wrap, type_times
    if bg: c.drawRect(skia.Rect(0, 0, W, H), fp(bg))
    words = s.split(); bw, bh = box[2] - box[0], box[3] - box[1]; maxw = min(1500, bw - 60)
    lines = wrap(words, tf, size, maxw)
    if not lines: return                                                                  # empty card: background only
    while size > 34 and len(lines) * size * 1.35 > bh - 40: size -= 4; lines = wrap(words, tf, size, maxw)
    times = type_times(s, dur); shown = max(1, sum(1 for x in times if x <= t)); f = _f(tf, size); lh = size * 1.35
    bx, by = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2; done = shown >= len(s)
    br = 1 + .006 * math.sin(t * 1.7) if done else 1.0                                    # gentle breathing once fully typed
    c.save(); c.translate(bx, by); c.scale(br, br); c.translate(-bx, -by)
    y0 = by - (len(lines) - 1) * lh / 2 + size * .3; k = 0; cx = cy = None
    gw = {g.lower().strip('.,!?') for g in gold_words}
    for i, ln in enumerate(lines):
        x = bx - mw(f, ' '.join(ln)) / 2; y = y0 + i * lh
        for wd in ln:
            is_g = wd.lower().strip('.,!?') in gw; col_ = gold if is_g else color
            vis = wd[:max(0, min(len(wd), shown - k))]; wwd = mw(f, wd)
            if vis:
                if is_g and len(vis) == len(wd):
                    te = times[min(k + len(wd) - 1, len(times) - 1)]; e = t - te          # seconds since the word finished
                    sc = 1 + .16 * math.sin(math.pi * min(e / .28, 1)) if e < .28 else 1
                    c.save(); c.translate(x + wwd / 2, y - size * .3); c.scale(sc, sc); c.translate(-(x + wwd / 2), -(y - size * .3))
                    c.drawString(vis, x, y, f, fp(col_, 70, blur=8 + 3 * math.sin(t * 3)))
                    if edge: ds(c, vis, x, y, f, _kink(max(3, size * .07), GOLD_EDGE))
                    ds(c, vis, x, y, f, fp(col_)); c.restore()
                    ul = wwd * ease_out(K(e, .05, .35))
                    if ul > 1: c.drawRect(skia.Rect(x, y + size * .16, x + ul, y + size * .16 + max(4, size * .07)), fp(gold))
                else: ds(c, vis, x, y, f, fp(col_))
                cx, cy = x + mw(f, vis) + 8, y
            x += mw(f, wd + ' '); k += len(wd) + 1
    if cx is None: cx, cy = bx - f.measureText(' '.join(lines[0])) / 2, y0
    if not done or int(t * 2.5) % 2 == 0: c.drawRect(skia.Rect(cx, cy - size * .78, cx + size * .45, cy + size * .08), fp(gold))
    c.restore()

# ================================================================ 3. digital counters
def _digits(v, decimals):
    s = f'{abs(v):,.{decimals}f}'; return s

def counter(c, x, y, v0, v1, u, unit='$', loss=False, size=96, label=None, panel=True, suffix='', decimals=0):
    """Live LED counter: same layout + centring as widgets.counter, plus unlit segments, flicker-on, rolling digits,
    lock flash, glow pulse + scanline shimmer while it holds, and a shudder on losses while counting."""
    t = _now(); uu = min(max(u, 0), 1); v = lerp(v0, v1, ease_out(uu)); col = ORANGE if loss else GOLD
    fd = _f(F_COUNTER, size); fb = _f(F_LABEL, size * 1.12); cw = fd.measureText('8'); gap = size * .06
    txt = _digits(round(v, decimals), decimals)                                          # layout follows the shown number: always centred (owner rule 4a)
    cells = []                                                                           # ('d', place) | (',', None) | ('.', None)
    places = sum(ch.isdigit() for ch in txt.split('.')[0]); p = places - 1
    for ch in txt:
        if ch.isdigit(): cells.append(('d', p)); p -= 1
        else: cells.append((ch, None))
    parts_w = (fb.measureText('-') + gap if loss else 0) + (fb.measureText(unit) + gap if unit else 0) + (gap + fb.measureText(suffix) if suffix else 0)
    tw = parts_w + sum(cw + gap * .3 if k == 'd' else fb.measureText(k) + gap * .3 for k, _ in cells); aw = size * .7 if loss else 0
    shud = 3.5 * math.sin(t * 47) * (1 - uu) if loss and 0 < uu < 1 else 0
    if panel:
        pw, ph = tw + aw + size * 1.1, size * 1.75
        rect(c, x - pw / 2, y - ph / 2, x + pw / 2, y + ph / 2, NAVY, 6, r=14)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - pw / 2 + 8, y - ph / 2 + 8, x + pw / 2 - 8, y + ph / 2 - 8), 10, 10), ink(3, col))
    r8, rb = skia.Rect(), skia.Rect(); fd.measureText('8', skia.TextEncoding.kUTF8, r8); fb.measureText(suffix or unit or '$', skia.TextEncoding.kUTF8, rb)
    ink_t, ink_b = min(r8.top(), rb.top()), max(r8.bottom(), rb.bottom())               # real ink height: centre on it (owner, 3 Dec 2026)
    xx = x - (tw + aw) / 2 + shud; yy = y - (ink_t + ink_b) / 2
    on = K(u, 0, .12); rnd = random.Random(int(t * 30)); flick = 1 if on >= 1 else on * (.35 + .65 * (rnd.random() > .4))
    lock = max(0.0, 1 - abs(uu - .985) / .03) if uu > .95 else 0                        # quick flash as the count locks
    pulse = .5 + .5 * math.sin(t * 2.6) if uu >= 1 else 0
    A = int(255 * flick)
    def label_char(s_):
        nonlocal xx
        c.drawString(s_, xx, yy, fb, fp(col, A)); xx += fb.measureText(s_) + gap
    if loss: label_char('-')
    if unit: label_char(unit)
    scale = 10 ** decimals; vi = abs(v) * scale + 1e-6
    if uu >= 1: vi = round(abs(v1) * scale)                                              # land exactly on the final value
    for ci, (kind, pl) in enumerate(cells):
        if kind != 'd':
            nxt = next((q for kk, q in cells[ci + 1:] if kk == 'd'), 0)
            if kind == '.' or abs(v) >= 10 ** (nxt + 1): c.drawString(kind, xx, yy, fb, fp(col, A))   # no comma in front of blank digits
            xx += fb.measureText(kind) + gap * .3; continue
        pp = pl + decimals; q = vi / 10 ** pp; base = int(q) % 10
        lower = vi % (10 ** pp) if pp > 0 else (vi - math.floor(vi)); span = 10 ** pp if pp > 0 else 1
        fr = q - math.floor(q) if pp == 0 else max(0.0, (lower / span - .9) / .1)          # lowest digit rolls freely, others on the carry
        if uu >= 1: fr = 0
        c.drawString('8', xx, yy, fd, fp(col, 26 * flick))                               # unlit segments, like a real LED panel
        c.save(); c.clipRect(skia.Rect(xx - 4, yy - size * 1.02, xx + cw + 4, yy + size * .1))
        for dd, off in ((base, -fr), ((base + 1) % 10, 1 - fr)):
            if abs(off) < 1:
                yo = yy + off * size * 1.1; ch = str(dd)
                if abs(v) < 10 ** pl and pl > 0 and dd == 0 and off == -fr: continue      # no leading zeros
                cwx = fd.measureText(ch); c.drawString(ch, xx + (cw - cwx), yo, fd, fp(col, A))
        c.restore(); xx += cw + gap * .3
    if suffix: xx += gap; c.drawString(suffix, xx, yy, fb, fp(col, A)); xx += fb.measureText(suffix)
    if loss: ax = xx + aw * .45 + gap; poly(c, [(ax - aw * .35, y - size * .2), (ax + aw * .35, y - size * .2), (ax, y + size * .32)], ORANGE, 0)
    if panel:
        pw, ph = tw + aw + size * 1.1, size * 1.75; l, r_, tp, b = x - pw / 2 + 8, x + pw / 2 - 8, y - ph / 2 + 8, y + ph / 2 - 8
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(l, tp, r_, b), 10, 10), True)
        sy = tp + ((t * 90) % (b - tp + 40)) - 20; c.drawRect(skia.Rect(l, sy, r_, sy + 10), fp(WHITE, 14))   # scanline shimmer
        if lock: c.drawRect(skia.Rect(l, tp, r_, b), fp(WHITE, 90 * lock))
        c.restore()
        if pulse: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l - 6, tp - 6, r_ + 6, b + 6), 14, 14), ink(6, col, int(40 + 50 * pulse)))
    if label:
        from engine.widgets import text as _t
        _t(c, label.upper(), x, y + size * 1.3, size * .5, WHITE, F_LABEL, 'center', stroke=8)

# ================================================================ 4. tags + date tags
def _pp(pts):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); return p

def tag(c, s, x, y, u, rot=-6, hang=None, size=40, color=NAVY):
    """Paper label that swings like real cardboard on its string and settles, then keeps a slow sway."""
    from engine.widgets import text as _t
    k = pop(u)
    if k <= 0: return
    t = _now(); f = _f(F_LABEL, size); w = f.measureText(s.upper()) + 70; h = size * 1.5; uu = max(u, 0)
    sw = 11 * math.exp(-uu * .9) * math.sin(uu * 5.5) + .9 * math.sin(t * 1.3 + x * .01)
    if hang: c.drawLine(hang[0], hang[1], x - w / 2 + 22, y, ink(3, '#C9B98F'))
    c.save(); c.translate(x - w / 2 + 22, y); c.rotate(rot + sw); c.translate(w / 2 - 22, 0); c.scale(k, k)
    pts = [(-w / 2 + 20, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2 + 20, h / 2), (-w / 2, 0)]
    c.drawPath(_pp([(px + 5, py + 7) for px, py in pts]), fp((0, 0, 0), 70, blur=6)); poly(c, pts, PAPER, 4)
    circ(c, -w / 2 + 22, 0, 6, '#C9B98F', 2); _t(c, s.upper(), 12, size * .36, size, color, F_LABEL, 'center')
    c.restore()

FLAP = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def date_tag(c, s, u, x=W - 80, y=70):
    """Date sticker top-right as before, its letters flipping like an airport split-flap board before they settle."""
    k = back(min(max(u / .35, 0), 1))
    if k <= 0: return
    t = _now(); S = s.upper(); f = _f(F_LABEL, 46); w = f.measureText(S) + 60
    c.save(); c.translate(x - w / 2, y + 40); c.rotate(-3 + .6 * math.sin(t * 1.1)); c.scale(k, k)
    c.drawRect(skia.Rect(-w / 2 + 6, -34, w / 2 + 6, 42), fp((0, 0, 0), 80, blur=8)); rect(c, -w / 2, -38, w / 2, 36, WHITE, 4)
    c.save(); c.rotate(-8); c.drawRect(skia.Rect(-w / 2 - 20, -52, -w / 2 + 50, -26), fp(GOLD, 200)); c.restore()
    xx = -f.measureText(S) / 2; n = max(len(S), 1)
    for i, ch in enumerate(S):
        settle = .5 + 1.6 * i / n; cw = f.measureText(ch)
        if ch != ' ' and u < settle:
            ph = (u * 14 + i) % 1; show = FLAP[int(u * 14 + i * 7) % len(FLAP)]; sq = abs(math.cos(ph * math.pi))
            c.save(); c.translate(0, 0); c.translate(xx + cw / 2, 0); c.scale(1, max(sq, .15)); c.translate(-(xx + cw / 2), 0)
            c.drawString(show, xx, 16, f, fp(NAVY)); c.restore()
        else: c.drawString(ch, xx, 16, f, fp(NAVY))
        xx += cw
    c.drawLine(-w / 2 + 14, 0, w / 2 - 14, 0, ink(1.5, '#B9C2D6'))                    # the flap seam
    c.restore()

# ================================================================ 5. charts
def line_chart(c, x0, y0, x1, y1, values, u, color=GOLD, dark=True, labels=None, area=True, fmt=None):
    """Grid fades in, the line draws with a glowing pen tip, a value label rides the tip (fmt=lambda v: f'{v:.1f}%'),
    points pop as the tip passes; while holding, the tip keeps glowing."""
    from engine.widgets import text as _t
    t = _now(); tc = WHITE if dark else NAVY; ga = int(60 * ease(K(u, 0, .25)))
    for k in range(1, 5): yy = y0 + (y1 - y0) * k / 5; c.drawLine(x0, yy, x1, yy, ink(2, tc, ga))
    c.drawLine(x0, y1, x1, y1, ink(5, tc)); c.drawLine(x0, y1, x0, y0, ink(5, tc))
    lo, hi = min(values), max(values); rng = (hi - lo) or 1; n = len(values)
    pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - 30 - (y1 - y0 - 60) * (v - lo) / rng) for i, v in enumerate(values)]
    m = (n - 1) * min(max(u, 0), 1); k = int(m); fr = m - k
    vis = pts[:k + 1] + ([(lerp(pts[k][0], pts[k + 1][0], fr), lerp(pts[k][1], pts[k + 1][1], fr))] if k + 1 < n else [])
    if len(vis) < 2: return
    p = skia.Path(); p.moveTo(*vis[0]); [p.lineTo(*q) for q in vis[1:]]
    if area:
        a = skia.Path(p); a.lineTo(vis[-1][0], y1); a.lineTo(vis[0][0], y1); a.close(); c.drawPath(a, fp(NAVY3 if dark else '#D6DEEC', 150))
    c.drawPath(p, ink(16, INK)); c.drawPath(p, ink(9, color))
    for i in range(1, k + 1):                                                            # points pop as the tip passes them
        e = min((m - i) / .6, 1); circ(c, pts[i][0], pts[i][1], 9 * pop(e), color, 3)
    hx_, hy_ = vis[-1]; gl = .6 + .4 * math.sin(t * 5)
    c.drawCircle(hx_, hy_, 34, fp(color, int(60 + 50 * gl), blur=14)); circ(c, hx_, hy_, 12, color, 4)
    if fmt:
        vv = lerp(values[min(k, n - 1)], values[min(k + 1, n - 1)], fr) if k + 1 < n else values[-1]
        _t(c, fmt(vv), hx_ + 26, hy_ - 30, 44, color, F_LABEL, stroke=8)
    if labels:
        for i, lb in enumerate(labels):
            if lb: _t(c, lb, pts[i][0], y1 + 44, 34, tc, F_LABEL2, 'center')

def bar_chart(c, x0, y0, x1, y1, values, labels, u, colors=None, fmt=lambda v: f'${v:,.0f}', dark=True, title=None):
    """Bars grow with a small overshoot one after another, their values count up with them, and a light glides over them."""
    from engine.widgets import text as _t
    t = _now(); tc = WHITE if dark else NAVY; n = len(values); vmax = max(values) or 1; bw = (x1 - x0) / n
    c.drawLine(x0, y1, x1, y1, ink(6, tc))
    if title: _t(c, title.upper(), x0, y0 - 30, 50, tc, F_LABEL)
    for i, (v, lb) in enumerate(zip(values, labels)):
        e = K(u, i * .12, .45); g = back(e, 1.4) if e < 1 else 1.0; h = (y1 - y0 - 70) * v / vmax * g; bx = x0 + i * bw + bw * .18; col = (colors or [GOLD] * n)[i]
        if h > 1:
            rect(c, bx, y1 - h, bx + bw * .64, y1, col, 5, r=6); c.drawRect(skia.Rect(bx + 10, y1 - h + 10, bx + 22, y1 - 10), fp(WHITE, 60))
            sy = y1 - ((t * 120 + i * 60) % (h + 80))
            c.save(); c.clipRect(skia.Rect(bx, y1 - h, bx + bw * .64, y1)); c.drawRect(skia.Rect(bx, sy, bx + bw * .64, sy + 18), fp(WHITE, 26)); c.restore()
        if e > .05: _t(c, fmt(v * min(ease_out(e), 1)), bx + bw * .32, y1 - h - 18, 40, col if col != NAVY3 else tc, F_LABEL, 'center')
        _t(c, lb.upper(), bx + bw * .32, y1 + 48, 36, tc, F_LABEL2, 'center')
