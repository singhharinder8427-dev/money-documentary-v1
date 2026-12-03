"""Motion pack (engine upgrade 6, Dec 2026): motion-graphics techniques studied from a motion-template reference (owner,
2 Dec 2026), rebuilt from scratch in code in OUR look - navy / gold / orange-for-losses / white / ink black, our fonts.
Only the MOVEMENT is borrowed; no design, logo, colour scheme or picture of the reference is copied.

Every function is f(c, t, ...) with t = seconds since the element started (screen or world space); most take out= (the
time its exit starts) so it leaves with a matching move instead of vanishing. Use them in a shot's hud (screen space)
or overlay (moves with the camera).

TOP PICKS (batch 1)
  redact(c, t, x, y, w, h, title)             black redaction bar slides over a face / line, then tilts into a gold title
  scramble(c, t, x, y, word)                  two bars of scattered letters collapse into one word ("CL SS F ED")
  strike_swap(c, t, x, y, old, new)           orange line strikes out a claim, the true one drops in
  dot_pill(c, t, x, y, text)                  a dot pops up and stretches into a label (and shrinks back on exit)
  focus_brackets(c, t, x, y, w, h)            four corner brackets fly in to frame a face / number / document
  arrow_burst(c, t, x0, y0, x1, y1)           an arrow draws itself and bursts at the tip
  circle_text(c, t, x, y, text)               a circle draws around a phrase while its letters tumble into place
  slash_title(c, t, x, y, text)               a thin line shoots out, thickens into a slanted gold bar, the title appears
  box_title(c, t, x, y, lines)                a border draws itself around stacked words that rise into place
  pill_tags(c, t, x, y, words, hi)            row of pills grow from dots; a gold highlight slides onto one of them
  bottom_bar(c, t, title, sub)                full-width fact bar rises from the bottom edge, contents slide in
  pip_card(c, t, x, y, w, h, pics)            framed picture card pops into a corner and swaps pictures as the story moves
  (transitions.py: 'circle' reveal, 'shutter', 'split' doors, 'slash2' two-tone diagonal)"""
import math, random
import skia
from engine.core import W, H, NAVY, NAVY2, NAVY3, WHITE, GREY, GOLD, GOLD_D, ORANGE, PAPER, F_TITLE, F_LABEL, F_LABEL2, F_TYPE
from engine.kit import fp as _kfp, ink as _kink, rect, circ, poly, pop, back, ease, ease_out, lerp, K, INK

INKC = '#0B0F1C'                                     # redaction / title-bar black (a hair of navy so it sits in the palette)
def fp(v, a=255, blur=0): return _kfp(v, int(max(0, min(255, a))), blur=blur)
def ink(w, v=INK, a=255): return _kink(w, v, int(max(0, min(255, a))))
def _f(tf, size): return skia.Font(tf, size)
def _tw(s, size, tf=F_LABEL): return _f(tf, size).measureText(s)
def _txt(c, s, x, y, size, col, tf=F_LABEL, align='left', a=255):
    f = _f(tf, size); w = f.measureText(s); ox = {'left': 0, 'center': -w / 2, 'right': -w}[align]; c.drawString(s, x + ox, y, f, fp(col, a)); return w
def _sm(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def _out(t, out, d=.35): return 0.0 if out is None else min(max((t - out) / d, 0.0), 1.0)
def _hex(v): v = v.lstrip('#'); return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))
def _mix(a, b, k):
    a, b = _hex(a), _hex(b); return '#%02X%02X%02X' % tuple(int(lerp(x, y, min(max(k, 0), 1))) for x, y in zip(a, b))
def _rr(c, x0, y0, x1, y1, r, col, a=255):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r), fp(col, a))

# ================================================================ 1. redaction bar -> title
def redact(c, t, x, y, w, h, title=None, flip=1.2, to=None, size=60, tilt=-5, word='REDACTED', out=None):
    """A black redaction bar slides across (x, y) = centre of what it covers (w x h), holds with a faint 'REDACTED',
    then at `flip` s tilts, moves to `to` (default: just below) and turns into a gold title bar with navy text."""
    o = _out(t, out); u = ease_out(K(t, 0, .3)); v = ease(K(t, flip, .45)) if title else 0.0
    if u <= 0 or o >= 1: return
    tx, ty = to or (x, y + h * 1.4 + 40); ft = _f(F_TITLE, size); tw_ = ft.measureText(title.upper()) + size if title else w
    cx, cy = lerp(x, tx, v), lerp(y, ty, v); ww, hh = lerp(w, tw_, v), lerp(h, size * 1.45, v); rot = tilt * v
    col = _mix(INKC, GOLD, K(v, .3, .5))
    c.save(); c.translate(cx, cy); c.rotate(rot); a = 255 * (1 - o)
    x0 = -ww / 2; x1 = x0 + ww * (u if v == 0 else 1) * (1 - o)
    c.drawRect(skia.Rect(x0 + 6, -hh / 2 + 8, x1 + 6, hh / 2 + 8), fp((0, 0, 0), 70 * (1 - o), blur=8)); c.drawRect(skia.Rect(x0, -hh / 2, x1, hh / 2), fp(col, a))
    if v < .2 and u >= 1 and h > 34:
        _txt(c, ' '.join(word), 0, min(h * .2, 12), min(h * .42, 26), '#3A4256', F_LABEL, 'center', a * (1 - v * 5))
    if title and v > .55:
        k = _sm((v - .55) / .45); c.save(); c.clipRect(skia.Rect(x0, -hh / 2, x0 + ww * k, hh / 2))
        _txt(c, title.upper(), 0, size * .36, size, NAVY, F_TITLE, 'center', a); c.restore()
    c.restore()

# ================================================================ 2. scrambled letters collapse into a word
def scramble(c, t, x, y, word, size=78, start=.5, settle=1.1, col=GOLD, bar=INKC, seed=7, out=None):
    """Two black bars hold the word's letters spread wide with gaps (some letters missing, flickering), then the bars
    merge and the letters slide together into `word`; missing letters lock in one by one; a gold underline grows."""
    o = _out(t, out); a0 = int(255 * _sm(t / .2) * (1 - o))
    if a0 <= 0: return
    W_ = word.upper(); f = _f(F_LABEL, size); widths = [f.measureText(ch) for ch in W_]; gap = size * .06
    tot = sum(widths) + gap * (len(W_) - 1); fx = []; xx = x - tot / 2
    for wd in widths: fx.append(xx); xx += wd + gap
    rnd = random.Random(seed); spread = 1.9; m = ease(K(t, start, settle))
    hide = {i for i in range(len(W_)) if W_[i] != ' ' and rnd.random() < .45}
    rows = [[i for i in range(len(W_)) if i % 2 == 0], [i for i in range(len(W_)) if i % 2 == 1]]
    for r, idx in enumerate(rows):
        if not idx: continue
        by = lerp(y + (r - .5) * size * 1.25, y, m); xs = [lerp(x + (fx[i] + widths[i] / 2 - x) * spread, fx[i] + widths[i] / 2, m) for i in idx]
        bw = lerp(tot * spread + size, tot + size * .8, m) if r == 0 or m < .98 else 0
        if bw: c.drawRect(skia.Rect(x - bw / 2, by - size * .62, x + bw / 2, by + size * .62), fp(bar, a0))
    rows_y = {}
    for r, idx in enumerate(rows):
        for i in idx: rows_y[i] = lerp(y + (r - .5) * size * 1.25, y, m)
    for i, ch in enumerate(W_):
        if ch == ' ': continue
        cxp = lerp(x + (fx[i] + widths[i] / 2 - x) * spread, fx[i] + widths[i] / 2, m); lock = start + settle * (.4 + .6 * i / max(len(W_), 1))
        if i in hide and t < lock:
            if t < start: continue
            ch = random.Random(int(t * 24) + i * 13).choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ$0123456789')
            colr = '#8C96AE'
        else: colr = col if m > .9 else WHITE
        c.drawString(ch, cxp - f.measureText(ch) / 2, rows_y[i] + size * .36, f, fp(colr, a0))
    ul = tot * ease_out(K(t, start + settle, .35))
    if ul > 1: c.drawRect(skia.Rect(x - ul / 2, y + size * .7, x + ul / 2, y + size * .7 + 6), fp(col, a0))

# ================================================================ 3. strike-through swap
def strike_swap(c, t, x, y, old, new, size=66, at=1.0, out=None):
    """`old` (white) is struck out by an orange line at `at` s, slides down and fades; `new` drops in gold with an underline."""
    o = _out(t, out); a = 255 * (1 - o); ow = _tw(old.upper(), size, F_TITLE); nw = _tw(new.upper(), size, F_TITLE)
    s = ease_out(K(t, at, .3)); g = ease(K(t, at + .35, .35)); al = a * _sm(t / .25) * (1 - g)
    if al > 1:
        _txt(c, old.upper(), x, y + 40 * g, size, WHITE, F_TITLE, 'center', al)
        if s > 0: c.drawRect(skia.Rect(x - ow / 2 - 14, y - size * .36 - 5 + 40 * g, x - ow / 2 - 14 + (ow + 28) * s, y - size * .36 + 5 + 40 * g), fp(ORANGE, al))
    d = K(t, at + .45, .4)
    if d > 0:
        yy = y - 60 * (1 - back(d, 1.8)); _txt(c, new.upper(), x, yy, size, GOLD, F_TITLE, 'center', a * min(d * 3, 1))
        ul = nw * ease_out(K(t, at + .7, .35))
        if ul > 1: c.drawRect(skia.Rect(x - ul / 2, yy + 16, x + ul / 2, yy + 24), fp(GOLD, a))

# ================================================================ 4. dot -> pill label
def dot_pill(c, t, x, y, text, size=42, col=GOLD, txt=NAVY, out=None, align='center'):
    """A dot pops up with a bounce, stretches into a pill revealing the text left to right; on exit the pill shrinks back
    into the dot, which drops away. align='left' grows to the right from x."""
    T = text.upper(); h = size * 1.5; w = _tw(T, size) + size * 1.3; r = h / 2
    o1, o2 = (K(t, out, .3), K(t, out + .3, .25)) if out is not None else (0, 0)
    if o2 >= 1: return
    p = back(K(t, 0, .3), 2.0); yy = y + 70 * (1 - p) + 90 * ease(o2); a = 255 * min(K(t, 0, .1) * 3, 1) * (1 - o2)
    g = ease_out(K(t, .3, .35)) * (1 - ease(o1)); ww = lerp(h, w, g)
    x0 = x - ww / 2 if align == 'center' else x; x1 = x0 + ww
    _rr(c, x0 + 4, yy - r + 6, x1 + 4, yy + r + 6, r, '#000000', 60 * a / 255); _rr(c, x0, yy - r, x1, yy + r, r, col, a)
    if g > .05:
        c.save(); c.clipRect(skia.Rect(x0, yy - r, x1, yy + r)); tx0 = (x - w / 2 if align == 'center' else x) + size * .65
        c.drawString(T, tx0, yy + size * .36, _f(F_LABEL, size), fp(txt, a)); c.restore()

# ================================================================ 5. focus brackets
def focus_brackets(c, t, x, y, w, h, col=GOLD, label=None, out=None, lw=7):
    """Four corner brackets fly in (staggered, with overshoot) to frame (x, y, w, h = centre + size); they breathe a little
    while holding; label = small dot_pill under the frame. On exit they fly back out."""
    o = ease(_out(t, out, .3)); L = min(w, h) * .24; br = 4 * math.sin(t * 2.6)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        k = back(K(t, i * .05, .4), 1.6); d = 140 * (1 - k) + 140 * o + br
        if k <= 0: continue
        cx, cy = x + sx * (w / 2 + d), y + sy * (h / 2 + d); a = 255 * min(k * 2, 1) * (1 - o)
        p = skia.Path(); p.moveTo(cx, cy - sy * L); p.lineTo(cx, cy); p.lineTo(cx - sx * L, cy)
        c.drawPath(p, ink(lw + 6, INK, a * .5)); c.drawPath(p, ink(lw, col, a))
    if label: dot_pill(c, t - .35, x, y + h / 2 + 60, label, 34, col, NAVY, None if out is None else out - .35)

# ================================================================ 6. arrow + burst
def arrow_burst(c, t, x0, y0, x1, y1, col=GOLD, dur=.45, out=None, lw=8):
    """An arrow draws itself from (x0, y0) to (x1, y1); when the tip arrives, a burst of short lines and a ring pop out."""
    o = _out(t, out); a = 255 * (1 - o); u = ease_out(K(t, 0, dur))
    if u <= 0 or a <= 0: return
    x, y = lerp(x0, x1, u), lerp(y0, y1, u); ang = math.atan2(y1 - y0, x1 - x0)
    c.drawLine(x0, y0, x, y, ink(lw + 6, INK, a * .5)); c.drawLine(x0, y0, x, y, ink(lw, col, a))
    hs = 30; pts = [(x + math.cos(ang) * 6, y + math.sin(ang) * 6), (x - math.cos(ang - .45) * hs, y - math.sin(ang - .45) * hs), (x - math.cos(ang + .45) * hs, y - math.sin(ang + .45) * hs)]
    poly(c, pts, col, 0)
    b = K(t, dur, .5)
    if 0 < b < 1:
        for k in range(10):
            th = ang + math.pi + (k - 4.5) * .32; r0, r1 = 26 + 60 * ease_out(b), 40 + 90 * ease_out(b)
            c.drawLine(x + math.cos(th) * r0, y + math.sin(th) * r0, x + math.cos(th) * r1, y + math.sin(th) * r1, ink(5, col, a * (1 - b)))
        c.drawCircle(x, y, 14 + 60 * ease_out(b), ink(4, WHITE, a * (1 - b)))
    if t > dur + .5: c.drawCircle(x, y, 18 + 4 * math.sin(t * 5), fp(col, 60 * (1 - o), blur=8))

# ================================================================ 7. circle around text, letters tumble in
def circle_text(c, t, x, y, text, size=46, col=GOLD, txt=WHITE, r=None, seed=3, out=None):
    """A circle strokes itself around a short phrase (1-2 lines) and keeps slowly turning; the letters start tumbled
    (offset + rotated) and settle into place one by one."""
    o = _out(t, out); a = 255 * (1 - o); words = text.upper().split()
    lines = [' '.join(words)] if len(words) < 3 else [' '.join(words[:len(words) // 2]), ' '.join(words[len(words) // 2:])]
    f = _f(F_LABEL, size); r = r or max(f.measureText(l) for l in lines) / 2 + size * .9
    sweep = 340 * ease_out(K(t, 0, .6)); st = -90 + t * 25
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + col.lstrip('#'), 16))); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(7); p.setAlphaf(a / 255)
    c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), st, sweep, False, p)
    rnd = random.Random(seed); n = 0
    for li, ln in enumerate(lines):
        yy = y + (li - (len(lines) - 1) / 2) * size * 1.15 + size * .36; xx = x - f.measureText(ln) / 2
        for ch in ln:
            k = ease_out(K(t, .2 + n * .035, .45)); dx, dy, rt = rnd.uniform(-40, 40), rnd.uniform(-50, 50), rnd.uniform(-90, 90); cw = f.measureText(ch)
            if k > 0:
                c.save(); c.translate(xx + cw / 2 + dx * (1 - k), yy + dy * (1 - k)); c.rotate(rt * (1 - k))
                c.drawString(ch, -cw / 2, 0, f, fp(txt, a * min(k * 2, 1))); c.restore()
            xx += cw; n += 1

# ================================================================ 8. line -> slanted bar -> title
def slash_title(c, t, x, y, text, size=62, bar=GOLD, txt=NAVY, angle=-4, out=None):
    """A thin line shoots out, thickens into a slanted bar and the title is revealed on it; on exit the text hides, the
    bar thins back to a line and the line pulls away to the right."""
    T = text.upper(); w = _tw(T, size, F_TITLE) + size * 1.1; h = size * 1.45
    o1, o2 = (K(t, out, .25), K(t, out + .25, .3)) if out is not None else (0, 0)
    if o2 >= 1: return
    L = ease_out(K(t, 0, .3)); th = lerp(6, h, back(K(t, .25, .35), 1.6) * (1 - ease(o1)))
    c.save(); c.translate(x, y); c.rotate(angle)
    x0 = -w / 2 + w * ease(o2); x1 = -w / 2 + w * L
    c.drawRect(skia.Rect(x0 + 6, -th / 2 + 8, x1 + 6, th / 2 + 8), fp((0, 0, 0), 70, blur=8)); c.drawRect(skia.Rect(x0, -th / 2, x1, th / 2), fp(bar))
    rv = _sm(K(t, .5, .35)) * (1 - _sm(o1 * 1.5))
    if rv > 0:
        c.save(); c.clipRect(skia.Rect(-w / 2, -th / 2, -w / 2 + w * rv, th / 2)); _txt(c, T, 0, size * .36, size, txt, F_TITLE, 'center'); c.restore()
    c.restore()

# ================================================================ 9. box title
def box_title(c, t, x, y, lines, size=70, col=WHITE, border=GOLD, out=None, gold=()):
    """A border draws itself around stacked words; each line rises into place inside its own slot (staggered). gold =
    words drawn in gold. On exit the lines rise out and the border un-draws."""
    o = _out(t, out, .5); f = _f(F_TITLE, size); L = [l.upper() for l in lines]; lh = size * 1.12
    bw = max(f.measureText(l) for l in L) + size * 1.0; bh = lh * len(L) + size * .5; x0, y0 = x - bw / 2, y - bh / 2
    p = skia.Path(); p.addRect(skia.Rect(x0, y0, x0 + bw, y0 + bh)); m = skia.PathMeasure(p, False); Lp = m.getLength()
    seg = skia.Path(); m.getSegment(0, Lp * ease_out(K(t, 0, .6)) * (1 - ease(K(o, .4, .6))), seg, True); c.drawPath(seg, ink(7, border))
    gw = {g.upper() for g in gold}
    for i, ln in enumerate(L):
        e = ease_out(K(t, .3 + i * .15, .4)); q = ease(K(o, i * .1, .4)); ly = y0 + size * .25 + lh * (i + 1) - size * .2
        c.save(); c.clipRect(skia.Rect(x0, ly - lh, x0 + bw, ly + size * .22)); yy = ly + lh * (1 - e) - lh * q
        xx = x - f.measureText(ln) / 2
        for wd in ln.split(' '):
            c.drawString(wd, xx, yy, f, fp(GOLD if wd.strip('.,!?') in gw else col)); xx += f.measureText(wd + ' ')
        c.restore()

# ================================================================ 10. pill tags + sliding highlight
def pill_tags(c, t, x, y, words, hi=None, hi_at=1.2, size=40, col=NAVY, txt=WHITE, hl=GOLD, hl_txt=NAVY, out=None):
    """Pills in a row (centred on x) grow out of dots one after another; at hi_at a gold highlight slides in from the first
    pill and settles on pill `hi` (its text turns navy). hi may also be a list [(time, index), ...] to move it along."""
    o = _out(t, out); a = 255 * (1 - o); f = _f(F_LABEL, size); h = size * 1.5; r = h / 2; gap = 18
    ws = [f.measureText(w.upper()) + size * 1.2 for w in words]; tot = sum(ws) + gap * (len(ws) - 1); xs = []; xx = x - tot / 2
    for w_ in ws: xs.append(xx); xx += w_ + gap
    steps = hi if isinstance(hi, list) else ([(hi_at, hi)] if hi is not None else [])
    for i, w in enumerate(words):
        g = ease_out(K(t, i * .12, .35)); ww = lerp(h, ws[i], g); cx = xs[i] + ws[i] / 2
        if g > 0: _rr(c, cx - ww / 2, y - r, cx + ww / 2, y + r, r, col, a); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - ww / 2, y - r, cx + ww / 2, y + r), r, r), ink(2.5, NAVY3, a))
    cur_i, kk = -1, 0.0
    if steps and t >= steps[0][0]:
        i0 = 0; ts, i1 = steps[0]
        for j, (st, ix) in enumerate(steps):
            if t >= st: ts, i1 = st, ix; i0 = steps[j - 1][1] if j > 0 else 0
        kk = back(K(t, ts, .45), 1.3); cur_i = i1
        hx0 = lerp(xs[i0], xs[i1], kk); hw = lerp(ws[i0], ws[i1], kk)
        _rr(c, hx0, y - r + 4, hx0 + hw, y + r - 4, r - 4, hl, a)
    for i, w in enumerate(words):
        g = K(t, i * .12 + .15, .2)
        if g <= 0: continue
        on = i == cur_i and kk > .6
        c.drawString(w.upper(), xs[i] + ws[i] / 2 - f.measureText(w.upper()) / 2, y + size * .36, f, fp(hl_txt if on else txt, a * g))

# ================================================================ 11. bottom fact bar
def bottom_bar(c, t, title, sub=None, icon=None, h=150, col=NAVY, line=GOLD, out=None):
    """Full-width bar rises from the bottom edge (gold top line draws across), icon(c, x, y, r) pops in, title + sub slide in
    from the left, staggered. On exit everything slides back down. Keep captions above it (or turn them off for the line)."""
    o = ease(_out(t, out, .35)); rise = ease_out(K(t, 0, .35)) * (1 - o); y0 = H - h * rise
    if rise <= 0: return
    c.drawRect(skia.Rect(0, y0, W, H), fp(col, 245)); c.drawRect(skia.Rect(0, y0, W * ease_out(K(t, .15, .45)), y0 + 6), fp(line))
    x = 80
    if icon:
        k = back(K(t, .25, .35), 1.8)
        if k > 0: c.save(); c.translate(x + 45, y0 + h / 2); c.scale(k, k); icon(c, 0, 0, 45); c.restore()
        x += 120
    for j, (s_, sz, cl) in enumerate(((title, 58, WHITE), (sub, 34, GOLD))):
        if not s_: continue
        e = ease_out(K(t, .3 + j * .12, .4)); yy = y0 + (h * .52 if not sub else (h * .45 if j == 0 else h * .78))
        c.save(); c.clipRect(skia.Rect(x, y0, W, H)); _txt(c, s_.upper(), x - 300 * (1 - e), yy, sz, cl, F_LABEL, 'left', 255 * e); c.restore()

# ================================================================ 12. picture-in-picture card
def pip_card(c, t, x, y, w, h, pics, label=None, rot=-3, out=None):
    """A framed card pops into place (x, y = centre) and shows pictures that swap as the story moves:
    pics = [(t_switch, draw(c, x0, y0, x1, y1, t)), ...]. Each swap slides the new picture in with a quick flash."""
    o = ease(_out(t, out, .3)); k = back(K(t, 0, .35), 1.6) * (1 - o)
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot + .6 * math.sin(t * 1.2)); c.scale(k, k)
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    c.drawRect(skia.Rect(x0 + 8, y0 + 12, x1 + 22, y1 + 26 + (44 if label else 0)), fp((0, 0, 0), 90, blur=10))
    rect(c, x0 - 12, y0 - 12, x1 + 12, y1 + 12 + (44 if label else 0), PAPER, 4, r=6)
    cur = [p for p in pics if p[0] <= t] or pics[:1]; i = len(cur) - 1
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); c.drawRect(skia.Rect(x0, y0, x1, y1), fp(NAVY2))
    ts, fn = cur[-1]; s = ease_out(K(t, ts, .3)) if i > 0 else 1.0
    if i > 0 and s < 1: cur[-2][1](c, x0, y0, x1, y1, t); c.save(); c.translate(w * (1 - s), 0); fn(c, x0, y0, x1, y1, t); c.restore()
    else: fn(c, x0, y0, x1, y1, t)
    if i > 0 and t - ts < .25: c.drawRect(skia.Rect(x0, y0, x1, y1), fp(WHITE, 160 * (1 - (t - ts) / .25)))
    c.restore()
    if label: _txt(c, label.upper(), 0, y1 + 44, 30, NAVY, F_LABEL, 'center')
    c.restore()

# ======================================================================================================================
# BATCH 2 - the remaining techniques (titles, logo / badge reveals, motion bits, opener). Same rules as batch 1.
#   lines_title  spaced_title  word_reveal  letter_block  hashtag  swing_title  bar_title  drop_letters  cursor_type
#   outline_pill  swoosh_tag  logo_morph  corner_badge  spin_ring  star_burst  speed_dashes  chevrons  dot_badge
#   (transitions.py: 'box', 'blob', 'tiles', 'iris', 'edges')
# ======================================================================================================================
def lines_title(c, t, x, y, text, size=56, col=WHITE, line=GOLD, angle=-6, out=None):
    """Two parallel slanted lines draw in (above + below), the text opens out between them from the centre."""
    o = _out(t, out); T = text.upper(); w = _tw(T, size, F_TITLE) + 60; L = ease_out(K(t, 0, .35)) * (1 - ease(o))
    c.save(); c.translate(x, y); c.rotate(angle)
    for sy, d in ((-1, 1), (1, -1)):
        yy = sy * size * .85; x0 = -w / 2 if d > 0 else w / 2; c.drawLine(x0, yy, x0 + d * w * L, yy, ink(6, line))
    k = ease_out(K(t, .25, .4)) * (1 - _sm(o * 1.4))
    if k > 0: c.save(); c.clipRect(skia.Rect(-w / 2 * k, -size, w / 2 * k, size)); _txt(c, T, 0, size * .36, size, col, F_TITLE, 'center'); c.restore()
    c.restore()

def spaced_title(c, t, x, y, text, size=64, col=WHITE, line=GOLD, out=None):
    """Letters pull together from wide spacing as they fade in, an underline grows; on exit the letters flip away one by one."""
    T = text.upper(); f = _f(F_TITLE, size); k = ease_out(K(t, 0, .7)); sp = lerp(size * .9, size * .12, k)
    ws = [f.measureText(ch) for ch in T]; tot = sum(ws) + sp * (len(T) - 1); xx = x - tot / 2
    for i, ch in enumerate(T):
        q = K(t, (out or 1e9) + i * .03, .25) if out is not None else 0; sy = math.cos(math.pi * q) if q < 1 else 0
        if abs(sy) > .02:
            c.save(); c.translate(xx + ws[i] / 2, y - size * .3); c.scale(1, sy); c.drawString(ch, -ws[i] / 2, size * .3, f, fp(col, 255 * k)); c.restore()
        xx += ws[i] + sp
    ul = (tot - sp * 0) * ease_out(K(t, .4, .4)) * (1 - _out(t, out))
    if ul > 1: c.drawRect(skia.Rect(x - ul / 2, y + 18, x + ul / 2, y + 25), fp(line))

def word_reveal(c, t, x, y, text, size=54, col=WHITE, every=.18, maxw=1300, tf=F_LABEL, out=None):
    """Words appear one after another (centred lines); the newest word arrives grey and turns white."""
    o = _out(t, out); f = _f(tf, size); words = text.split(); lines, cur = [], []
    for w in words:
        if cur and f.measureText(' '.join(cur + [w])) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    if cur: lines.append(cur)
    n = 0; lh = size * 1.3
    for li, ln in enumerate(lines):
        xx = x - f.measureText(' '.join(ln)) / 2; yy = y + (li - (len(lines) - 1) / 2) * lh
        for w in ln:
            u = t - n * every
            if u > 0:
                k = ease_out(min(u / .25, 1)); cl = _mix('#7D879E', col, K(u, .2, .3))
                c.drawString(w, xx, yy + 14 * (1 - k), f, fp(cl, 255 * k * (1 - o)))
            xx += f.measureText(w + ' '); n += 1

def letter_block(c, t, x, y, word, size=90, col=WHITE, frame=GOLD, out=None):
    """A small square grows into a frame and the letters of a 4-letter word pop into a 2 x 2 grid (e.g. 'DEBT')."""
    o = ease(_out(t, out)); W_ = (word.upper() + '    ')[:4]; s = size * 1.2 * lerp(.15, 1, back(K(t, 0, .4), 1.6)) * (1 - o * .85)
    c.drawRect(skia.Rect(x - s, y - s, x + s, y + s), ink(8, frame, 255 * (1 - o)))
    f = _f(F_TITLE, size)
    for i, ch in enumerate(W_):
        k = pop(K(t, .3 + i * .1, .3)) * (1 - o)
        if k <= 0 or ch == ' ': continue
        cx, cy = x + (i % 2 - .5) * s, y + (i // 2 - .5) * s
        c.save(); c.translate(cx, cy); c.scale(k, k); c.drawString(ch, -f.measureText(ch) / 2, size * .36, f, fp(col)); c.restore()

def hashtag(c, t, x, y, text, size=56, col=WHITE, mark=GOLD, out=None):
    """A gold # pops in, then the words slide out from behind it to the right, one by one."""
    o = _out(t, out); a = 255 * (1 - o); k = pop(K(t, 0, .3)); f = _f(F_TITLE, size); hw = f.measureText('#')
    c.save(); c.translate(x + hw / 2, y - size * .3); c.scale(k, k); c.drawString('#', -hw / 2, size * .36, f, fp(mark, a)); c.restore()
    xx = x + hw + 16; c.save(); c.clipRect(skia.Rect(x + hw + 8, y - size, W, y + size * .3))
    for i, w in enumerate(text.upper().split()):                         # each word rises into its own place (no overlap)
        e = ease_out(K(t, .25 + i * .15, .35)); ww = f.measureText(w)
        c.drawString(w, xx, y + size * 1.1 * (1 - e), f, fp(col, a)); xx += ww + f.measureText(' ')
    c.restore()

def swing_title(c, t, x, y, text, sub=None, size=60, col=WHITE, line=GOLD, out=None):
    """Title swings in from a steep tilt and settles at a slight angle with a drawn underline (+ small subtitle)."""
    o = _out(t, out); k = back(K(t, 0, .5), 1.8); rot = lerp(-28, -5, k) - 12 * ease(o); a = 255 * min(K(t, 0, .15) * 3, 1) * (1 - o)
    T = text.upper(); w = _tw(T, size, F_TITLE)
    c.save(); c.translate(x, y); c.rotate(rot); _txt(c, T, 0, 0, size, col, F_TITLE, 'center', a)
    ul = w * ease_out(K(t, .35, .35)); c.drawRect(skia.Rect(-w / 2, 16, -w / 2 + ul, 24), fp(line, a))
    if sub: _txt(c, sub.upper(), 0, 62, size * .42, line, F_LABEL, 'center', a * _sm(K(t, .5, .3)))
    c.restore()

def bar_title(c, t, x, y, text, size=52, outline=False, col=INKC, txt=WHITE, line=GOLD, out=None):
    """Solid version: a bar fills left to right, then the text appears. outline=True: a box draws itself around the text."""
    o = _out(t, out); T = text.upper(); w = _tw(T, size) + size * 1.2; h = size * 1.6; x0, y0 = x - w / 2, y - h / 2
    if outline:
        p = skia.Path(); p.addRect(skia.Rect(x0, y0, x0 + w, y0 + h)); m = skia.PathMeasure(p, False); s = skia.Path()
        m.getSegment(0, m.getLength() * ease_out(K(t, 0, .5)) * (1 - ease(o)), s, True); c.drawPath(s, ink(5, line))
        _txt(c, T, x, y + size * .36, size, txt, F_LABEL, 'center', 255 * _sm(K(t, .35, .3)) * (1 - o))
    else:
        f_ = ease_out(K(t, 0, .35)); c.drawRect(skia.Rect(x0, y0, x0 + w * f_ * (1 - ease(o)), y0 + h), fp(col))
        c.drawRect(skia.Rect(x0, y0 + h - 6, x0 + w * f_ * (1 - ease(o)), y0 + h), fp(line))
        if t > .3 and o < .5: c.save(); c.clipRect(skia.Rect(x0, y0, x0 + w * ease_out(K(t, .3, .3)), y0 + h)); _txt(c, T, x, y + size * .36, size, txt, F_LABEL, 'center'); c.restore()

def drop_letters(c, t, x, y, text, size=72, col=WHITE, every=.05, out=None):
    """Letters drop in from above one by one and land with a small bounce; on exit they fall away in the same order."""
    T = text.upper(); f = _f(F_TITLE, size); ws = [f.measureText(ch) for ch in T]; xx = x - sum(ws) / 2
    for i, ch in enumerate(T):
        k = back(K(t, i * every, .35), 2.2); q = ease(K(t, (out if out is not None else 1e9) + i * every * .6, .3))
        if k > 0 and q < 1: c.drawString(ch, xx, y - 90 * (1 - k) + 120 * q, f, fp(col, 255 * min(k * 2, 1) * (1 - q)))
        xx += ws[i]

def cursor_type(c, t, x, y, lines, size=54, col=WHITE, cur=GOLD, cps=16, out=None):
    """Lines type out (left-aligned at x) with a solid square block cursor that blinks when finished."""
    o = _out(t, out); f = _f(F_LABEL, size); n = int(t * cps); used = 0; cx = cy = None
    for i, ln in enumerate(lines):
        vis = ln[:max(0, n - used)]; yy = y + i * size * 1.2
        if vis: c.drawString(vis, x, yy, f, fp(col, 255 * (1 - o))); cx, cy = x + f.measureText(vis) + 6, yy
        used += len(ln)
        if n < used: break
    if cx is not None and (n < used or int(t * 2.4) % 2 == 0) and o < 1:
        c.drawRect(skia.Rect(cx, cy - size * .72, cx + size * .5, cy + size * .06), fp(cur))

def outline_pill(c, t, x, y, text, size=48, col=WHITE, line=GOLD, out=None):
    """A pill outline draws itself around the word while the letters fade in from the middle out."""
    o = _out(t, out); T = text.upper(); w = _tw(T, size) + size * 1.4; h = size * 1.55; r = h / 2
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - r, x + w / 2, y + r), r, r)); m = skia.PathMeasure(p, False); s = skia.Path()
    m.getSegment(0, m.getLength() * ease_out(K(t, 0, .55)) * (1 - ease(o)), s, True); c.drawPath(s, ink(5, line))
    f = _f(F_LABEL, size); xx = x - f.measureText(T) / 2; n = len(T)
    for i, ch in enumerate(T):
        d = abs(i - (n - 1) / 2) / max(n / 2, 1); k = _sm(K(t, .25 + d * .3, .25)) * (1 - o)
        if k > 0: c.drawString(ch, xx, y + size * .36, f, fp(col, 255 * k))
        xx += f.measureText(ch)

def swoosh_tag(c, t, x, y, text, sub=None, size=54, col=WHITE, line=GOLD, angle=-7, out=None):
    """Tilted word with a curved swoosh underline that sweeps in, plus a small subtitle under it."""
    o = _out(t, out); a = 255 * (1 - o); T = text.upper(); w = _tw(T, size, F_TITLE)
    c.save(); c.translate(x, y); c.rotate(angle); e = ease_out(K(t, 0, .35))
    c.save(); c.clipRect(skia.Rect(-w / 2 - 10, -size, -w / 2 + (w + 20) * e, size * .3)); _txt(c, T, 0, 0, size, col, F_TITLE, 'center', a); c.restore()
    sw = skia.Path(); sw.moveTo(-w / 2 - 10, 26); sw.quadTo(0, 46, w / 2 + 30, 14); m = skia.PathMeasure(sw, False); s = skia.Path()
    m.getSegment(0, m.getLength() * ease_out(K(t, .25, .35)), s, True); c.drawPath(s, ink(8, line, a))
    if sub: _txt(c, sub.upper(), 0, 76, size * .38, line, F_LABEL, 'center', a * _sm(K(t, .5, .3)))
    c.restore()

def logo_morph(c, t, x, y, size=120, icon=None, col=GOLD, out=None):
    """A dot rises and grows into a ring, the ring morphs into a rounded square that fills, then icon(c, x, y, s) pops in
    (for a company's rough 2D logo, CLAUDE.md 3b). On exit it shrinks back to a dot and drops."""
    o1 = ease(_out(t, out, .3)); rise = back(K(t, 0, .3), 1.8); g = ease_out(K(t, .25, .35)); m = ease(K(t, .55, .35)); fill = K(t, .75, .2)
    s = lerp(size * .18, size, g) * (1 - o1 * .82); rr = lerp(s, s * .28, m); yy = y + 80 * (1 - rise) + 60 * o1
    if rise <= 0: return
    rect_ = skia.Rect(x - s, yy - s, x + s, yy + s)
    if fill > 0: c.drawRRect(skia.RRect.MakeRectXY(rect_, rr, rr), fp(col, 255 * fill * (1 - o1)))
    c.drawRRect(skia.RRect.MakeRectXY(rect_, rr, rr), ink(max(6, s * .12 * (1 - fill)), col, 255 * (1 - o1)))
    k = pop(K(t, .9, .35)) * (1 - o1)
    if icon and k > 0: c.save(); c.translate(x, yy); c.scale(k, k); icon(c, 0, 0, s * .7); c.restore()

def corner_badge(c, t, icon, corner='tr', size=54, col=GOLD, label=None, out=None):
    """A small rounded badge pops into a screen corner with a gentle bob (e.g. a case-file mark or a company logo)."""
    o = ease(_out(t, out)); k = back(K(t, 0, .35), 1.8) * (1 - o)
    if k <= 0: return
    x = W - 90 if 'r' in corner else 90; y = 90 if 't' in corner else H - 90
    c.save(); c.translate(x, y + 3 * math.sin(t * 2)); c.scale(k, k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-size, -size, size, size), size * .3, size * .3), fp(NAVY)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-size, -size, size, size), size * .3, size * .3), ink(5, col))
    icon(c, 0, 0, size * .65); c.restore()
    if label: _txt(c, label.upper(), x, y + size + 40, 28, WHITE, F_LABEL, 'center', 255 * k)

def spin_ring(c, t, x, y, r=70, col=GOLD, out=None):
    """A gold arc spins around a point inside a ring of dots turning the other way (a 'look here' accent)."""
    o = _out(t, out); a = 255 * _sm(t / .25) * (1 - o); g = ease_out(K(t, 0, .4))
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + col.lstrip('#'), 16))); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(7); p.setAlphaf(a / 255)
    c.drawArc(skia.Rect(x - r * g, y - r * g, x + r * g, y + r * g), t * 240, 110, False, p)
    for i in range(12):
        th = i * math.pi / 6 - t * 1.2; rr = r * 1.45 * g; c.drawCircle(x + math.cos(th) * rr, y + math.sin(th) * rr, 4, fp(WHITE, a * .8))

def star_burst(c, t, x, y, r=90, n=10, col=GOLD, at=0.0):
    """Impact burst: short lines shoot out from a point and fade (pair with a stamp, a number landing, a reveal)."""
    u = K(t, at, .5)
    if u <= 0 or u >= 1: return
    for i in range(n):
        th = i * 2 * math.pi / n; r0, r1 = r * .25 + r * .6 * ease_out(u), r * .5 + r * ease_out(u)
        c.drawLine(x + math.cos(th) * r0, y + math.sin(th) * r0, x + math.cos(th) * r1, y + math.sin(th) * r1, ink(6, col, 255 * (1 - u)))

def speed_dashes(c, t, x, y, w=600, n=5, d=1, col=WHITE, period=1.2):
    """Short dashes zip across (x, y) left-to-right (d=1) or back - a sense of speed behind a moving object or number."""
    for i in range(n):
        u = ((t + i * period / n) % period) / period; xx = x - w / 2 + w * (u if d > 0 else 1 - u); yy = y + (i - n / 2) * 18
        ln = 40 + 60 * math.sin(math.pi * u); c.drawLine(xx - d * ln, yy, xx, yy, ink(4, col, 200 * math.sin(math.pi * u)))

def chevrons(c, t, x, y, n=3, d=-1, col=GOLD, size=26):
    """Chevrons pop one after another pointing at (x, y) (d=-1 = pointing left, from the right side), looping softly."""
    for i in range(n):
        u = ((t * 1.4 - i * .18) % 1.2); a = 255 * max(0, math.sin(math.pi * min(u / .8, 1)))
        cx = x - d * (40 + i * size * 1.4); p = skia.Path(); p.moveTo(cx - d * size * .5, y - size); p.lineTo(cx + d * size * .5, y); p.lineTo(cx - d * size * .5, y + size)
        c.drawPath(p, ink(7, col, a))

def dot_badge(c, t, x, y, name, sub=None, face=None, r=90, col=GOLD, out=None):
    """Opener / character intro: a dot drops in and bounces, grows into a round badge (face(c, x, y, r) drawn inside,
    clipped), then the name and subtitle slide out from behind it to the right."""
    o = ease(_out(t, out)); fall = K(t, 0, .35); yy = y - 240 * (1 - fall) ** 2 - 30 * abs(math.sin(math.pi * K(t, .35, .25))) * (1 - K(t, .35, .25))
    g = back(K(t, .55, .35), 1.6) * (1 - o); rr = lerp(14, r, g)
    if fall <= 0: return
    c.drawCircle(x, yy, rr + 6, fp(col, 255 * (1 - o))); p = skia.Path(); p.addCircle(x, yy, rr)
    c.save(); c.clipPath(p, True); c.drawCircle(x, yy, rr, fp(NAVY2))
    if face and g > .3: face(c, x, yy, rr)
    c.restore()
    e = ease_out(K(t, .85, .4)) * (1 - o); c.save(); c.clipRect(skia.Rect(x + r + 4, y - r, W, y + r))
    _txt(c, name.upper(), x + r + 30 - 260 * (1 - e), y + (0 if sub else 18), 58, WHITE, F_LABEL, 'left', 255 * e)
    if sub: _txt(c, sub.upper(), x + r + 30 - 260 * (1 - e), y + 46, 34, col, F_LABEL2, 'left', 255 * e)
    c.restore()

def char_face(who, face=.2, **kw):
    """Face function for dot_badge / logo_morph / pip-style circles: any cast character's head centred in a circle of
    radius r. Example: MG.dot_badge(c, t, x, y, 'Jensen Huang', 'Nvidia CEO', face=MG.char_face('jensen'))."""
    from engine import kit
    from engine.cast import CAST
    spec = CAST[who] if isinstance(who, str) else who
    return lambda c, x, y, r: kit.draw_char(c, x, y + r * 3.95, r / 120, spec, face=face, **kw)
