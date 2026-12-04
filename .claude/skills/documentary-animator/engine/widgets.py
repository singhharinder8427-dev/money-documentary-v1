"""On-screen graphics in the locked style. Every function draws onto a skia canvas at time u.
Colour rules: gold = money / brand, orange = losses ONLY and always with a minus sign or a down arrow,
gains in navy (on paper) or white (on dark) with an up arrow, never green. Fonts: DSEG counters, Alfa Slab
titles/stamps, Special Elite typed text, Barlow labels."""
import math, random
import skia
from engine.core import W, H, NAVY, NAVY2, NAVY3, BLACK, WHITE, GREY, GOLD, GOLD_D, GOLD_EDGE, ORANGE, PAPER, F_COUNTER, F_TITLE, F_TYPE, F_LABEL, F_LABEL2, TYPE_FONT
from engine.kit import fp, ink, hx, rect, circ, poly, shape, pop, back, ease, ease_out, lerp, K, INK, mw, ds, _rf
from engine.core import GOLD_DEEP, GOLD_DEEPER, GOLD_HI  # theme colours (owner, 4 Dec 2026)

LIVE = False   # engine upgrade 4: a video's shots.py sets Wd.LIVE = True -> live graphics (engine/live.py), same arguments
def _live(): from engine import live; return live

def _font(tf, size): return skia.Font(tf, size)
def text(c, s, x, y, size, color, tf=F_LABEL, align='left', stroke=0, stroke_col=INK, alpha=255):
    f = _font(tf, size); w = mw(f, s); ox = {'left': 0, 'center': -w / 2, 'right': -w}[align]
    if stroke: ds(c, s, x + ox, y, f, ink(stroke, stroke_col, alpha))
    ds(c, s, x + ox, y, f, fp(color, alpha)); return w
def wrap(words, tf, size, maxw):
    f = _font(tf, size); lines, cur = [], []
    for w in words:
        if cur and f.measureText(' '.join(cur + [w])) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    if cur: lines.append(cur)
    return lines

# ---------------- framed stage (owner's reference for diagram / document / newspaper shots)
_FRAME = None
def framed_bg(c):
    """Navy stage with a soft dotted vignette and a double rounded light-navy border around the whole frame."""
    global _FRAME
    if _FRAME is None:
        import numpy as np
        yy, xx = np.mgrid[0:H, 0:W].astype(float); d = np.sqrt(((xx - W / 2) / (W * .55)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
        a = np.radians(45); P = 8.0; u = (xx * np.cos(a) + yy * np.sin(a)) * 2 * np.pi / P; v = (-xx * np.sin(a) + yy * np.cos(a)) * 2 * np.pi / P
        scr = (np.cos(u) + np.cos(v) + 2) / 4; t = np.clip((d - .45) / .55, 0, 1)
        centre = np.array([66, 92, 150], float); edge = np.array([14, 24, 52], float)
        base = centre * (1 - np.clip(d / 1.1, 0, 1))[..., None] + edge * np.clip(d / 1.1, 0, 1)[..., None]
        out = np.where((t > (1 - scr) * 1.05)[..., None], edge, base)
        img = np.dstack([np.clip(out, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
        s = skia.Surface(W, H); cc = s.getCanvas(); cc.drawImage(skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType), 0, 0)
        for inset, wdt, col_ in ((26, 12, '#9DB0DA'), (60, 5, '#9DB0DA')):
            cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect(inset, inset, W - inset, H - inset), 34, 34), ink(wdt + 6, '#0A1124'))
            cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect(inset, inset, W - inset, H - inset), 34, 34), ink(wdt, col_))
        _FRAME = s.makeImageSnapshot()
    c.drawImage(_FRAME, 0, 0)

_MAT = None
def framed_mat(c):
    """The framed stage's border drawn in SCREEN space (render calls it for draw.framed shots), so a camera push-in never crops it
    (owner QA, 30 Nov): navy mat outside the inner border + both border lines."""
    global _MAT
    if _MAT is None:
        s = skia.Surface(W, H); cc = s.getCanvas()
        outside = skia.Path(); outside.addRect(skia.Rect(-10, -10, W + 10, H + 10)); inner = skia.Path(); inner.addRRect(skia.RRect.MakeRectXY(skia.Rect(60, 60, W - 60, H - 60), 34, 34))
        cc.drawPath(skia.Op(outside, inner, skia.PathOp.kDifference_PathOp), fp((14, 24, 52)))
        for inset, wdt, col_ in ((26, 12, '#9DB0DA'), (60, 5, '#9DB0DA')):
            cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect(inset, inset, W - inset, H - inset), 34, 34), ink(wdt + 6, '#0A1124'))
            cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect(inset, inset, W - inset, H - inset), 34, 34), ink(wdt, col_))
        _MAT = s.makeImageSnapshot()
    c.drawImage(_MAT, 0, 0)

def paper_card(c, x, y, title, lines, u, w=760, h=560, rot=3, slam=False):
    """Big paper card (owner's coupon reference): Barlow heading + rule, Special Elite lines.
    Default: flutters in from below (swaying, shadow lifting off the table) and settles with a small bounce.
    slam=True: drops from above, shadow shrinks to contact, lands with a bounce (pair with a 'stamp' SFX)."""
    k = min(max(u / .45, 0), 1)
    if slam:
        kk = k ** 2.2; sc = lerp(1.4, 1.0, kk); dy = 0; sway = 0
        land = max(0, u - .45); bump = math.exp(-land * 10) * math.sin(land * 34) * .025 if land > 0 else 0; sc += bump
        lift = (1 - kk) * 60
    else:
        e = back(k, 1.3); dy = (1 - e) * 640; sway = math.sin(k * math.pi * 3) * (1 - k) * 9; sc = 1.0; lift = (1 - k) * 50
    c.save(); c.translate(x, y + dy); c.rotate(rot + sway); c.scale(sc, sc)
    c.drawRect(skia.Rect(-w / 2 + 14 + lift, -h / 2 + 18 + lift, w / 2 + 14 + lift, h / 2 + 18 + lift), fp((0, 0, 0), int(90 - lift * .6), blur=14 + lift * .3))
    rect(c, -w / 2, -h / 2, w / 2, h / 2, PAPER, 6)
    c.drawRect(skia.Rect(w / 2 - 70, -h / 2, w / 2, -h / 2 + 70), fp('#E9DFC8'))                  # folded corner
    poly(c, [(w / 2 - 70, -h / 2), (w / 2, -h / 2 + 70), (w / 2 - 70, -h / 2 + 70)], '#D9CDB2', 4)
    text(c, title.upper(), -w / 2 + 50, -h / 2 + 100, 76, NAVY, F_LABEL); c.drawRect(skia.Rect(-w / 2 + 50, -h / 2 + 128, w / 2 - 90, -h / 2 + 136), fp(NAVY))
    for i_, ln in enumerate(lines): text(c, ln, -w / 2 + 50, -h / 2 + 220 + i_ * 72, 52, NAVY, F_TYPE)
    c.restore()

def big_label(c, s, x, y, u, color=WHITE, size=110, maxw=760):
    """Large Alfa Slab label with ink stroke (EUROPE / UNITED STATES style); shrinks to fit maxw."""
    size = min(size, size * maxw / max(_font(F_TITLE, size).measureText(s.upper()), 1))
    k = .85 + .15 * pop(u); c.save(); c.translate(x, y); c.scale(k, k); text(c, s.upper(), 0, 0, size, color, F_TITLE, 'center', stroke=14); c.restore()

def arrow(c, x0, y0, x1, y1, u, color=GOLD, wdt=60):
    """Big flat arrow that grows from x0 to x1."""
    k = ease_out(min(max(u, 0), 1)); xe = lerp(x0, x1, k); hd = wdt * 1.1
    if xe - x0 < hd: return
    poly(c, [(x0, y0 - wdt / 2), (xe - hd, y0 - wdt / 2), (xe - hd, y0 - wdt), (xe, y0), (xe - hd, y0 + wdt), (xe - hd, y0 + wdt / 2), (x0, y0 + wdt / 2)], color, 7)

# ---------------- cards (full screen)
TYPE_CPS = (14.0, 40.0)   # typing speed range (characters per second). Owner QA 22 Nov: typing finishes by HALF the line so it can be read
def type_times(s, dur):
    """Reveal time of every character of a typed card (same times drive the typewriter sound)."""
    n = max(len(s), 1); cps = min(max(n / max(dur * .5, .1), TYPE_CPS[0]), TYPE_CPS[1])
    return [i / cps for i in range(len(s))]
def text_card(c, s, t, gold_words=(), bg=BLACK, size=78, color=WHITE, dur=3.0, box=(0, 0, W, H), tf=TYPE_FONT, gold=GOLD, edge=False):
    """edge=True: gold letters get a thin navy edge (light paper stages). Typed text card: Special Elite, revealed LETTER BY LETTER at a typewriter pace (type_times), gold block cursor.
    t = seconds into the card, dur = the voice line length. First letter visible on frame 1. Max ~12 words.
    box/tf/gold: type inside a stage's area (engine/stages.py) - text shrinks to fit the box; bg=None draws no background."""
    if LIVE: return _live().text_card(c, s, t, gold_words, bg, size, color, dur, box, tf, gold, edge)
    if bg: c.drawRect(skia.Rect(0, 0, W, H), fp(bg))
    words = s.split(); bw, bh = box[2] - box[0], box[3] - box[1]; maxw = min(1500, bw - 60)
    lines = wrap(words, tf, size, maxw)
    while size > 34 and len(lines) * size * 1.35 > bh - 40: size -= 4; lines = wrap(words, tf, size, maxw)
    times = type_times(s, dur); shown = max(1, sum(1 for x in times if x <= t)); f = _font(tf, size); lh = size * 1.35
    bx, by = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    y0 = by - (len(lines) - 1) * lh / 2 + size * .3; k = 0; cx = cy = None
    gw = {g.lower().strip('.,!?') for g in gold_words}
    for i, ln in enumerate(lines):
        x = bx - mw(f, ' '.join(ln)) / 2; y = y0 + i * lh
        for wd in ln:
            col_ = gold if wd.lower().strip('.,!?') in gw else color
            vis = wd[:max(0, min(len(wd), shown - k))]
            if vis and edge and col_ == gold: ds(c, vis, x, y, f, ink(max(3, size * .07), GOLD_EDGE))
            if vis: ds(c, vis, x, y, f, fp(col_)); cx, cy = x + mw(f, vis) + 8, y
            x += mw(f, wd + ' '); k += len(wd) + 1
    if cx is None: cx, cy = bx - f.measureText(' '.join(lines[0])) / 2, y0
    if shown < len(s) or int(t * 2.5) % 2 == 0: c.drawRect(skia.Rect(cx, cy - size * .78, cx + size * .45, cy + size * .08), fp(gold))

def chapter_card(c, n, title, u):
    """Navy chapter card: 'CHAPTER n' in gold Barlow, title in Alfa Slab popping in, gold rule growing."""
    c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY))
    a = .45 + .55 * ease(K(u, 0, .25)); text(c, f'CHAPTER {n}', W / 2, 420, 52, GOLD, F_LABEL, 'center', alpha=int(255 * a))
    ts = min(120, 120 * 1640 / max(_font(F_TITLE, 120).measureText(title.upper()), 1))
    k = .8 + .2 * pop(K(u, 0, .35)); c.save(); c.translate(W / 2, 560); c.scale(k, k); text(c, title.upper(), 0, 0, ts, WHITE, F_TITLE, 'center', stroke=0); c.restore()
    wl = 520 * (.25 + .75 * ease_out(K(u, .1, .4))); c.drawRect(skia.Rect(W / 2 - wl, 618, W / 2 + wl, 628), fp(GOLD))

def chapter_fade(c, n, title, u):
    """Cinematic chapter card (owner, 24 Nov 2026), drawn OVER the moving scene, never a hard cut: the picture dims to navy,
    'CHAPTER n' + title fade in, then fade out while the next scene rises underneath. u = 0..1 over the fade.
    Use it as a screen-space overlay spanning the end of one shot and the start of the next."""
    if LIVE: return _live().chapter_fade(c, n, title, u)
    dim = ease(K(u, 0, .3)) * (1 - ease(K(u, .65, .35))); c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY, int(215 * dim)))
    a = ease(K(u, .15, .25)) * (1 - ease(K(u, .6, .25)))
    if a <= 0: return
    text(c, f'CHAPTER {n}', W / 2, 440, 50, GOLD, F_LABEL, 'center', alpha=int(255 * a))
    ts = min(110, 110 * 1640 / max(_font(F_TITLE, 110).measureText(title.upper()), 1))
    text(c, title.upper(), W / 2, 570, ts, WHITE, F_TITLE, 'center', alpha=int(255 * a))
    wl = 420 * a; c.drawRect(skia.Rect(W / 2 - wl, 616, W / 2 + wl, 624), fp(GOLD, int(255 * a)))

def title_card(c, title, u, gold_word=None, sub=None):
    """Black title card after the hook: Alfa Slab title, one gold word, optional Barlow subtitle."""
    c.drawRect(skia.Rect(0, 0, W, H), fp(BLACK)); k = .82 + .18 * pop(K(u, 0, .4)); f = _font(F_TITLE, 130)
    words = title.upper().split(); tw = f.measureText(' '.join(words)); c.save(); c.translate(W / 2, H / 2 + 30); c.scale(k, k); x = -tw / 2
    for w in words:
        c.drawString(w, x, 0, f, fp(GOLD if gold_word and w.strip('.,!?') == gold_word.upper() else WHITE)); x += f.measureText(w + ' ')
    c.restore()
    if sub: text(c, sub.upper(), W / 2, H / 2 + 120, 44, GREY, F_LABEL2, 'center', alpha=int(255 * ease(K(u, .3, .3))))

# ---------------- counters
def money_str(v, unit='$', decimals=0):
    s = f'{abs(v):,.{decimals}f}'; return s
def _counter_layout(v, unit, loss, size, suffix, decimals):
    """Parts + real ink extent of one counter value: (parts, fd, wd, gap, aw, full_width, ink_top, ink_bottom), y relative to the baseline."""
    groups = money_str(v, unit, decimals).split(','); fd = _font(F_COUNTER, size); fb = _font(F_LABEL, size * 1.12)
    parts = ([('-', fb)] if loss else []) + ([(unit, _rf(fb) if unit == '₹' else fb)] if unit else [])
    for i, g in enumerate(groups): parts += [(g, fd)] + ([(',', fb)] if i < len(groups) - 1 else [])
    if suffix: parts.append((suffix, fb))
    def wd(t, f):                                                       # DSEG '1' sits on the right of a full cell: narrow it (owner QA, 30 Nov)
        return sum(f.measureText(ch) * (.58 if ch == '1' else 1) for ch in t) if f is fd else f.measureText(t)
    gap = size * .06; aw = size * .7 if loss else 0
    full = sum(wd(t, f) for t, f in parts) + gap * (len(parts) - 1) + (gap + aw * .8 if loss else 0)   # arrow drawn up to xx + .8 aw
    top, bot = (-size * .58, -size * .06) if loss else (0, 0)
    for t, f in parts:
        r = skia.Rect(); f.measureText(t.strip() or t, skia.TextEncoding.kUTF8, r)
        if t.strip(): top, bot = min(top, r.top()), max(bot, r.bottom())
    return parts, fd, wd, gap, aw, full, top, bot

def counter(c, x, y, v0, v1, u, unit='$', loss=False, size=96, label=None, panel=True, suffix='', decimals=0, box=None):
    """Digital counter (DSEG digits, Barlow $ , and commas). Gold for money; loss=True -> orange with a minus and
    a down arrow. (x, y) = centre of the panel. u 0..1 counts with ease-out.
    Owner, 3 Dec 2026 (digits touched the border): the value is centred on its real ink, the panel keeps clear padding, and
    box=(l, t, r, b) = a screen / frame the shot draws itself - the counter centres in it and shrinks so the widest value fits."""
    if box:   # size from the widest value, so it never jumps during the count
        l, t_, r, b = box; fw = max(_counter_layout(vv, unit, loss, size, suffix, decimals)[5] for vv in (v0, v1))
        _, _, _, _, _, _, tp, bt = _counter_layout(v1, unit, loss, size, suffix, decimals)
        size *= min(1.0, (r - l) * .84 / fw, (b - t_) * .62 / (bt - tp)); x, y = (l + r) / 2, (t_ + b) / 2
    if LIVE: return _live().counter(c, x, y, v0, v1, u, unit, loss, size, label, panel, suffix, decimals)
    v = lerp(v0, v1, ease_out(min(max(u, 0), 1))); col = ORANGE if loss else GOLD
    parts, fd, wd, gap, aw, full, top, bot = _counter_layout(v, unit, loss, size, suffix, decimals)
    if panel:
        pw, ph = full + size * 1.1, (bot - top) + size * .8
        rect(c, x - pw / 2, y - ph / 2, x + pw / 2, y + ph / 2, NAVY, 6, r=14); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - pw / 2 + 8, y - ph / 2 + 8, x + pw / 2 - 8, y + ph / 2 - 8), 10, 10), ink(3, col))
    xx = x - full / 2; yy = y - (top + bot) / 2
    for t, f in parts:
        if f is fd:
            x0 = xx
            for ch in t:
                cw = f.measureText(ch); c.drawString(ch, x0 - (cw * .42 if ch == '1' else 0), yy, f, fp(col)); x0 += cw * (.58 if ch == '1' else 1)
        else: c.drawString(t, xx, yy, f, fp(col))
        xx += wd(t, f) + gap
    if loss: ax = xx + aw * .45; poly(c, [(ax - aw * .35, yy - size * .58), (ax + aw * .35, yy - size * .58), (ax, yy - size * .06)], ORANGE, 0)
    if label: text(c, label.upper(), x, y + size * 1.3, size * .5, WHITE, F_LABEL, 'center', stroke=8)

# ---------------- stamps, labels, tags
def stamp(c, s, x, y, t, color=GOLD, rot=-8, size=110):
    """Stamp slam: t = seconds since the hit. Scale 2.6 -> 1 in 0.2 s. Returns camera shake (dx, dy)."""
    if t < 0: return (0, 0)
    k = lerp(2.6, 1.0, ease_out(min(t / .2, 1))); a = min(t / .08, 1)
    f = _font(F_TITLE, size); tw = f.measureText(s.upper())
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    for inset, w in ((0, 12), (22, 5)):   # thick dark outline first, then the gold (standing rule: stamps have the outline stroke)
        rr = skia.RRect.MakeRectXY(skia.Rect(-tw / 2 - 46 + inset, -size * .78 + inset, tw / 2 + 46 - inset, size * .52 - inset), 18, 18)
        c.drawRRect(rr, ink(w + 8, INK, int(255 * a))); c.drawRRect(rr, ink(w, color, int(255 * a)))
    c.drawString(s.upper(), -tw / 2, size * .3, f, ink(max(6, size * .09), INK, int(255 * a)))
    c.drawString(s.upper(), -tw / 2, size * .3, f, fp(color, int(255 * a))); c.restore()
    if t < .35: r = random.Random(int(t * 100)); amp = 14 * (1 - t / .35); return (r.uniform(-amp, amp), r.uniform(-amp, amp))
    return (0, 0)

def pop_label(c, s, x, y, u, color=WHITE, size=84, rot=-4, stroke=16):
    """Barlow label with a thick ink stroke that pops in with overshoot."""
    k = pop(u)
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); text(c, s.upper(), 0, 0, size, color, F_LABEL, 'center', stroke=stroke); c.restore()

def lower_third(c, name, role, u, x=80, y=830):   # clear of the captions
    """Name tag: navy box, gold bar, Barlow name + gold role. Scales in with back()."""
    k = back(min(max(u / .4, 0), 1)); fn, fr = _font(F_LABEL, 84), _font(F_LABEL2, 48)
    w = max(fn.measureText(name.upper()), fr.measureText(role.upper())) + 90
    c.save(); c.translate(x, y); c.scale(k, 1)
    rect(c, 0, -40, w, 130, NAVY, 5, r=8); c.drawRect(skia.Rect(4, -36, 24, 126), fp(GOLD))
    c.drawString(name.upper(), 48, 44, fn, fp(WHITE)); c.drawString(role.upper(), 48, 104, fr, fp(GOLD)); c.restore()

def place_tag(c, place, u, sub=None, y=120):
    """Location tag top-left: gold pin + Barlow place name (+ date)."""
    a = int(255 * ease(K(u, 0, .3))); x = 80
    if a <= 0: return
    c.saveLayerAlpha(None, a); circ(c, x, y - 40, 20, GOLD, 4); poly(c, [(x - 15, y - 30), (x + 15, y - 30), (x, y)], GOLD, 0); c.restore()   # pin fades with the text
    text(c, place.upper(), x + 42, y - 14, 66, WHITE, F_LABEL, stroke=10, alpha=a)
    if sub: text(c, sub.upper(), x + 42, y + 36, 44, GOLD, F_LABEL2, stroke=8, alpha=a)

def tag(c, s, x, y, u, rot=-6, hang=None, size=40, color=NAVY):
    """Small paper label on a prop (owner, 30 Nov 2026: label every story object - TAXES, 30 YEARS, SEIZED...).
    (x, y) = tag centre; hang=(hx, hy) draws the string to the prop. Pops in with a small swing."""
    if LIVE: return _live().tag(c, s, x, y, u, rot, hang, size, color)
    k = pop(u)
    if k <= 0: return
    f = _font(F_LABEL, size); w = f.measureText(s.upper()) + 70; h = size * 1.5
    if hang: c.drawLine(hang[0], hang[1], x - w / 2 + 22, y, ink(3, '#C9B98F'))
    sw = math.sin(min(max(u, 0), 1) * 9) * (1 - min(max(u, 0), 1)) * 8
    c.save(); c.translate(x, y); c.rotate(rot + sw); c.scale(k, k)
    pts = [(-w / 2 + 20, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2 + 20, h / 2), (-w / 2, 0)]
    c.drawPath(_poly_path([(px + 5, py + 7) for px, py in pts]), fp((0, 0, 0), 70, blur=6)); poly(c, pts, PAPER, 4)
    circ(c, -w / 2 + 22, 0, 6, '#C9B98F', 2); text(c, s.upper(), 12, size * .36, size, color, F_LABEL, 'center')
    c.restore()

_ICONS = {}
def icon(c, name, x, y, u, size=160, rot=0, pack='3d-premium', alpha=255):
    """Library icon (assets/icons/<pack>/<name>.png, see ASSET_LIBRARY.md) centred at (x, y), pops in with u.
    Use small: on screens, phones, desks, next to tags - glossy 3D renders, not scene props."""
    k = pop(u)
    if k <= 0: return
    key = (pack, name)
    if key not in _ICONS:
        from engine.core import REPO
        p = REPO / 'assets' / 'icons' / pack / f'{name}.png'
        if not p.exists(): raise FileNotFoundError(f'icon {name!r} not in {p.parent} - see ASSET_LIBRARY.md Icons')
        _ICONS[key] = skia.Image.open(str(p))
    img = _ICONS[key]; s = size / img.width() * k
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), fp(WHITE, alpha))
    c.restore()

def _poly_path(pts):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); return p

def date_tag(c, s, u, x=W - 80, y=70):
    """Date sticker top-RIGHT (place_tag owns top-left): white paper strip + gold tape, navy Barlow, e.g. 'THU 1 JUN 2023'.
    Use on every time jump; put it in the shot's hud so the camera never crops it."""
    if LIVE: return _live().date_tag(c, s, u, x, y)
    k = back(min(max(u / .35, 0), 1))
    if k <= 0: return
    f = _font(F_LABEL, 46); w = f.measureText(s.upper()) + 60
    c.save(); c.translate(x - w / 2, y + 40); c.rotate(-3); c.scale(k, k)
    c.drawRect(skia.Rect(-w / 2 + 6, -34, w / 2 + 6, 42), fp((0, 0, 0), 80, blur=8)); rect(c, -w / 2, -38, w / 2, 36, WHITE, 4)
    c.save(); c.rotate(-8); c.drawRect(skia.Rect(-w / 2 - 20, -52, -w / 2 + 50, -26), fp(GOLD, 200)); c.restore()
    text(c, s.upper(), 0, 16, 46, NAVY, F_LABEL, 'center'); c.restore()

def sticky(c, s, x, y, u, rot=-5, w=220):
    """Gold-paper sticky note with navy Barlow text."""
    k = pop(u)
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    c.drawRect(skia.Rect(-w / 2 + 8, -w / 2 + 12, w / 2 + 8, w / 2 + 12), fp((0, 0, 0), 70, blur=8)); rect(c, -w / 2, -w / 2, w / 2, w / 2, '#FFE2A0', 4)
    lines = wrap(s.upper().split(), F_LABEL, 44, w - 30)
    for i, ln in enumerate(lines): text(c, ' '.join(ln), 0, -len(lines) * 24 + 40 + i * 48, 44, NAVY, F_LABEL, 'center')
    c.restore()

def document(c, x, y, title, lines, u, w=560, h=700, rot=-3, stamp_txt=None, stamp_t=-1):
    """Paper document sliding in; title in Barlow, lines typed in Special Elite (navy on paper)."""
    k = back(min(max(u / .35, 0), 1)); c.save(); c.translate(x, y + (1 - k) * 500); c.rotate(rot)
    c.drawRect(skia.Rect(-w / 2 + 14, -h / 2 + 18, w / 2 + 14, h / 2 + 18), fp((0, 0, 0), 80, blur=12)); rect(c, -w / 2, -h / 2, w / 2, h / 2, PAPER, 5)
    text(c, title.upper(), -w / 2 + 36, -h / 2 + 70, 48, NAVY, F_LABEL); c.drawRect(skia.Rect(-w / 2 + 36, -h / 2 + 92, w / 2 - 36, -h / 2 + 97), fp(NAVY))
    total = sum(len(l) for l in lines); shown = int(max(u - .2, 0) / .8 * total); k2 = 0
    for i, ln in enumerate(lines):
        vis = ln[:max(0, min(len(ln), shown - k2))]; k2 += len(ln)
        text(c, vis, -w / 2 + 36, -h / 2 + 160 + i * 56, 34, NAVY, F_TYPE)
    if stamp_txt and stamp_t >= 0: stamp(c, stamp_txt, w * .12, h * .22, stamp_t, ORANGE if stamp_txt.upper() in ('FRAUD', 'DENIED', 'GUILTY', 'LOSS', 'SCAM') else GOLD, rot=-12, size=80)
    c.restore()

# ---------------- charts
def bar_chart(c, x0, y0, x1, y1, values, labels, u, colors=None, fmt=lambda v: f'${v:,.0f}', dark=True, title=None):
    """Bars grow in one after another. colors: list of GOLD / ORANGE (loss) / NAVY3. Axis + labels in white (dark bg) or navy."""
    if LIVE: return _live().bar_chart(c, x0, y0, x1, y1, values, labels, u, colors, fmt, dark, title)
    tc = WHITE if dark else NAVY; n = len(values); vmax = max(values) or 1; bw = (x1 - x0) / n
    c.drawLine(x0, y1, x1, y1, ink(6, tc))
    if title: text(c, title.upper(), x0, y0 - 30, 50, tc, F_LABEL)
    for i, (v, lb) in enumerate(zip(values, labels)):
        g = ease_out(K(u, i * .12, .45)); h = (y1 - y0 - 70) * v / vmax * g; bx = x0 + i * bw + bw * .18; col = (colors or [GOLD] * n)[i]
        if h > 1: rect(c, bx, y1 - h, bx + bw * .64, y1, col, 5, r=6); c.drawRect(skia.Rect(bx + 10, y1 - h + 10, bx + 22, y1 - 10), fp(WHITE, 60))
        if g > .9: text(c, fmt(v), bx + bw * .32, y1 - h - 18, 40, col if col != NAVY3 else tc, F_LABEL, 'center')
        text(c, lb.upper(), bx + bw * .32, y1 + 48, 36, tc, F_LABEL2, 'center')

def line_chart(c, x0, y0, x1, y1, values, u, color=GOLD, dark=True, labels=None, area=True):
    """Line draws on left to right with a glowing dot at the head. Use ORANGE only for a falling (loss) line."""
    if LIVE: return _live().line_chart(c, x0, y0, x1, y1, values, u, color, dark, labels, area)
    tc = WHITE if dark else NAVY; c.drawLine(x0, y1, x1, y1, ink(5, tc)); c.drawLine(x0, y1, x0, y0, ink(5, tc))
    lo, hi = min(values), max(values); rng = (hi - lo) or 1; n = len(values)
    pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - 30 - (y1 - y0 - 60) * (v - lo) / rng) for i, v in enumerate(values)]
    m = (n - 1) * min(max(u, 0), 1); k = int(m); fr = m - k; vis = pts[:k + 1] + ([(lerp(pts[k][0], pts[k + 1][0], fr), lerp(pts[k][1], pts[k + 1][1], fr))] if k + 1 < n else [])
    if len(vis) < 2: return
    p = skia.Path(); p.moveTo(*vis[0]); [p.lineTo(*q) for q in vis[1:]]
    if area:
        a = skia.Path(p); a.lineTo(vis[-1][0], y1); a.lineTo(vis[0][0], y1); a.close(); c.drawPath(a, fp(NAVY3 if dark else '#D6DEEC', 150))
    c.drawPath(p, ink(16, INK)); c.drawPath(p, ink(9, color)); hx_, hy_ = vis[-1]
    c.drawCircle(hx_, hy_, 26, fp(color, 70, blur=10)); circ(c, hx_, hy_, 11, color, 4)
    if labels:
        for i, lb in enumerate(labels):
            if lb: text(c, lb, pts[i][0], y1 + 44, 34, tc, F_LABEL2, 'center')

# ---------------- money props
def bill(c, x, y, rot=0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -80, -36, 80, 36, '#F4F1E8', 4); rect(c, -70, -27, 70, 27, None, 2.5, v=NAVY); circ(c, 0, 0, 20, GOLD, 2.5); text(c, '$', 0, 11, 30, NAVY, F_TITLE, 'center'); c.restore()
def coin(c, x, y, r=22): circ(c, x, y, r, GOLD, 3.5); circ(c, x, y, r * .7, None, 2, v=GOLD_DEEP); text(c, '$', x, y + r * .4, r * 1.05, GOLD_DEEPER, F_TITLE, 'center')
def cash_stack(c, x, y, n=6, s=1.0):
    for i in range(n): bill(c, x + (i % 2) * 4, y - i * 10 * s, 0, s)
def gold_bar(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); poly(c, [(-90, 30), (90, 30), (64, -30), (-64, -30)], GOLD, 5); poly(c, [(-64, -30), (64, -30), (52, -44), (-52, -44)], GOLD_HI, 4); c.restore()
def falling_money(c, t, seed=3, n=18, area=(0, 0, W, H)):
    r = random.Random(seed)
    for _ in range(n):
        x0, sp, ph, rot = r.uniform(area[0], area[2]), r.uniform(120, 260), r.uniform(0, 10), r.uniform(-40, 40)
        y = area[1] - 80 + ((t + ph) * sp) % (area[3] - area[1] + 160); x = x0 + math.sin((t + ph) * 2) * 40
        bill(c, x, y, rot + math.sin(t * 3 + ph) * 25, .8)

# ---------------- ending
def polaroid(c, frame, u, caption=None, ring=None):
    """Freeze-frame polaroid ending. frame = skia.Image of the last frame. ring = (x, y, r) in frame coords to circle in gold."""
    c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY)); k = ease_out(K(u, 0, .3)); s = lerp(1.0, .67, k); rot = lerp(0, -4, k)
    c.save(); c.translate(W / 2, H / 2 - 20 * k); c.rotate(rot); c.scale(s, s)
    rect(c, -W / 2 - 40, -H / 2 - 40, W / 2 + 40, H / 2 + 200, '#FBF8F0', 6 / s); c.drawImageRect(frame, skia.Rect(-W / 2, -H / 2, W / 2, H / 2), skia.SamplingOptions())
    if ring and u > .35:
        rx, ry, rr = ring; sw = 360 * ease_out(K(u, .35, .5)); p = skia.Path(); p.addArc(skia.Rect(rx - W / 2 - rr, ry - H / 2 - rr, rx - W / 2 + rr, ry - H / 2 + rr), -100, sw); c.drawPath(p, ink(16 / s, GOLD))
    if caption and u > .5: text(c, caption, 0, H / 2 + 130, 80, NAVY, F_TYPE, 'center')
    c.restore()
    if u < .12: c.drawRect(skia.Rect(0, 0, W, H), fp(WHITE, int(255 * (1 - u / .12))))
