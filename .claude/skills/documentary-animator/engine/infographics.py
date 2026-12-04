"""Infographic kit (engine upgrade 5, Dec 2026): eight animated explainer graphics drawn fully in code, in the locked style
(navy / gold for money / orange for losses only / white, no green; Barlow labels, Alfa Slab titles, DSEG numbers).
Every function is f(c, t, ...) with t = seconds since the graphic started; each builds in step by step and keeps a small
living motion while it holds (glow, shimmer, coins moving), like the live graphics (engine/live.py).
dark=True draws for dark stages (framed / monitor / blur / night sets); dark=False for paper stages (desk / cork).
Place them on a stage (shots.plain(overlay, stage=...)) or over a set; never the same stage within ~60 s.

  timeline(c, t, events)                      dates appear one by one along a line, a marker glides to each
  us_map(c, t, pins, routes)                  rough flat U.S. outline, pins drop in, routes draw with money moving
  money_flow(c, t, nodes, links)              who pays whom: boxes, arrows draw, coins travel along them
  donut(c, t, x, y, r, parts)                 segments sweep in, the first part's share counts up in the middle
  icon_count(c, t, x, y, n, hi)               rows of little people, `hi` of them light up ("3 in 10 Americans")
  size_compare(c, t, items)                   cash stacks grow to scale side by side, the biggest towers over the rest
  ranking(c, t, rows)                         a countdown list: rows slide in from the bottom, bars fill, values count
  connection_board(c, t, cards, links)        who's connected: cards pinned on a board, red string pulls tight between them
Numbers always come from the script's sources (sources.md)."""
import math
import skia
from engine.core import W, H, NAVY, NAVY2, NAVY3, WHITE, GREY, GOLD, GOLD_D, ORANGE, PAPER, F_COUNTER, F_TITLE, F_LABEL, F_LABEL2
from engine.kit import fp as _kfp, ink as _kink, rect, circ, poly, pop, back, ease, ease_out, lerp, K, INK
from engine.core import JEWEL, OBJ_AMBER_E8B33A  # theme colours (owner, 4 Dec 2026)

STRING = '#B3202A'          # red string on the connection board (same red as the flag pins in the kit)
def fp(v, a=255, blur=0): return _kfp(v, int(max(0, min(255, a))), blur=blur)
def ink(w, v=INK, a=255): return _kink(w, v, int(max(0, min(255, a))))
def _f(tf, size): return skia.Font(tf, size)
def _txt(c, s, x, y, size, col, tf=F_LABEL, align='left', a=255, stroke=0):
    f = _f(tf, size); w = f.measureText(s); ox = {'left': 0, 'center': -w / 2, 'right': -w}[align]
    if stroke: c.drawString(s, x + ox, y, f, ink(stroke, INK, a))
    c.drawString(s, x + ox, y, f, fp(col, a)); return w
def _sm(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def _fg(dark): return WHITE if dark else NAVY
def _coin(c, x, y, r=16, a=255):
    circ(c, x, y, r, GOLD, 3); circ(c, x, y, r * .68, None, 2, v=GOLD_D); _txt(c, '$', x, y + r * .42, r * 1.1, GOLD_D, F_TITLE, 'center', a)
def _arrow(c, x0, y0, x1, y1, u, col, w=8):
    """Arrow that draws itself from (x0, y0) to (x1, y1); u 0..1. Returns the tip."""
    if u <= 0: return x0, y0
    x, y = lerp(x0, x1, u), lerp(y0, y1, u); c.drawLine(x0, y0, x, y, ink(w, col))
    a = math.atan2(y1 - y0, x1 - x0); s = 22
    poly(c, [(x + math.cos(a) * 6, y + math.sin(a) * 6), (x - math.cos(a - .5) * s, y - math.sin(a - .5) * s), (x - math.cos(a + .5) * s, y - math.sin(a + .5) * s)], col, 0)
    return x, y
def _fmt(v, unit='$', suffix=''):
    s = f'{v:,.1f}' if abs(v) < 100 and v != int(v) else f'{v:,.0f}'; return f'{unit}{s}{suffix}'

# ================================================================ 1. timeline
def timeline(c, t, events, x0=200, x1=1720, y=560, every=.9, start=.3, dark=True, title=None):
    """events = [('1971', 'Nixon ends the gold standard'), ...]. The line draws, then each date pops in `every` s apart
    (alternating above / below), and a gold marker glides to the newest one."""
    fg = _fg(dark); n = len(events); L = ease_out(K(t, 0, .6))
    if title: _txt(c, title.upper(), (x0 + x1) / 2, y - 300, 54, fg, F_LABEL, 'center', int(255 * L))
    c.drawLine(x0, y, x0 + (x1 - x0) * L, y, ink(8, fg, 200))
    xs = [x0 + (x1 - x0) * (i + .5) / n for i in range(n)]; last = -1
    for i, (date, label) in enumerate(events):
        u = t - start - i * every
        if u < 0: continue
        last = i; k = pop(min(u / .35, 1)); up = i % 2 == 0; x = xs[i]
        circ(c, x, y, 16 * k, GOLD, 4)
        sy = -1 if up else 1; c.drawLine(x, y + sy * 22, x, y + sy * 22 + sy * 60 * _sm(u / .3), ink(4, fg, 160))
        a = int(255 * _sm(u / .3))
        lines = _wrap(label, 36, 330)
        if up:
            _txt(c, date.upper(), x, y - 112, 58, GOLD, F_LABEL, 'center', a, stroke=8 if dark else 0)
            for j, ln in enumerate(lines): _txt(c, ln, x, y - 170 - (len(lines) - 1 - j) * 40, 36, fg, F_LABEL2, 'center', a)
        else:
            _txt(c, date.upper(), x, y + 150, 58, GOLD, F_LABEL, 'center', a, stroke=8 if dark else 0)
            for j, ln in enumerate(lines): _txt(c, ln, x, y + 198 + j * 40, 36, fg, F_LABEL2, 'center', a)
    if last >= 0:
        u = t - start - last * every; px = lerp(xs[max(last - 1, 0)], xs[last], ease(min(u / .5, 1))) if last else xs[0]
        g = .6 + .4 * math.sin(t * 4); c.drawCircle(px, y, 34, fp(GOLD, 70 * g, blur=12)); circ(c, px, y, 10, WHITE, 3)

def _wrap(s, size, maxw, tf=F_LABEL2):
    f = _f(tf, size); out, cur = [], []
    for w in s.split():
        if cur and f.measureText(' '.join(cur + [w])) > maxw: out.append(' '.join(cur)); cur = [w]
        else: cur.append(w)
    if cur: out.append(' '.join(cur))
    return out

# ================================================================ 2. U.S. map with pins + routes
US = [(-124.7, 48.4), (-122.8, 49.0), (-95.2, 49.0), (-94.8, 49.3), (-89.6, 48.0), (-84.8, 46.6), (-83.0, 46.1), (-82.4, 43.0),
      (-79.0, 43.3), (-76.8, 43.6), (-74.9, 45.0), (-71.5, 45.0), (-69.2, 47.4), (-67.8, 47.1), (-67.0, 44.8), (-70.2, 43.7),
      (-70.7, 42.2), (-70.0, 41.7), (-71.9, 41.3), (-74.0, 40.6), (-74.3, 39.5), (-75.5, 38.5), (-76.3, 37.0), (-75.6, 35.3),
      (-77.9, 33.9), (-79.2, 33.2), (-81.4, 30.7), (-80.0, 26.8), (-80.4, 25.2), (-81.8, 26.1), (-82.8, 27.9), (-84.4, 30.0),
      (-86.5, 30.4), (-89.6, 30.2), (-89.4, 29.2), (-91.2, 29.3), (-93.8, 29.7), (-95.0, 29.2), (-97.2, 27.7), (-97.4, 26.0),
      (-99.1, 26.4), (-100.3, 28.2), (-101.4, 29.8), (-103.1, 29.0), (-104.5, 29.6), (-106.5, 31.8), (-108.2, 31.8), (-111.1, 31.3),
      (-114.8, 32.5), (-117.1, 32.5), (-118.5, 34.0), (-120.6, 34.6), (-121.9, 36.6), (-122.5, 37.8), (-123.8, 39.8), (-124.2, 41.9),
      (-124.0, 46.3)]
CITIES = {'washington': (-77.04, 38.9), 'new york': (-74.0, 40.71), 'boston': (-71.06, 42.36), 'chicago': (-87.63, 41.88),
          'atlanta': (-84.39, 33.75), 'miami': (-80.19, 25.76), 'houston': (-95.37, 29.76), 'dallas': (-96.8, 32.78),
          'denver': (-104.99, 39.74), 'phoenix': (-112.07, 33.45), 'los angeles': (-118.24, 34.05), 'san francisco': (-122.42, 37.77),
          'seattle': (-122.33, 47.61), 'las vegas': (-115.14, 36.17), 'detroit': (-83.05, 42.33), 'nashville': (-86.78, 36.16)}

def us_xy(lon, lat, box=(260, 150, 1660, 900)):
    """Lon / lat -> screen point inside box (simple flat projection, good for a rough national map)."""
    x0, y0, x1, y1 = box; return x0 + (lon + 125) / 58 * (x1 - x0), y0 + (49.5 - lat) / 25 * (y1 - y0)

def us_map(c, t, pins=(), routes=(), box=(260, 150, 1660, 900), dark=True, start=.5, every=.5, fill=None):
    """Rough flat U.S. outline (draws itself), pins drop in (`every` s apart), routes arc between pins with coins moving.
    pins = [('new york', 'WALL STREET'), ((-90.2, 38.6), 'ST. LOUIS', 'left'), ...] (a CITIES name or (lon, lat); label side
    'right' (default) | 'left' | 'below' - use it to keep crowded East-Coast labels apart).
    routes = [(0, 1), ...] pin indexes, drawn after all pins landed."""
    fg = _fg(dark); pts = [us_xy(lo, la, box) for lo, la in US]; L = ease(K(t, 0, .9))
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close()
    c.drawPath(p, fp(fill or (NAVY2 if dark else '#E9E2D0'), 255 * L))
    m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * L, seg, True)
    c.drawPath(seg, ink(5, GOLD if dark else NAVY, 230))
    xy = []
    for i, pin in enumerate(pins):
        where = pin[0]; lo, la = CITIES[where.lower()] if isinstance(where, str) else where; xy.append(us_xy(lo, la, box))
    t0 = start + len(pins) * every
    for j, (a, b) in enumerate(routes):                                   # routes first: they pass UNDER pins and labels
        u = t - t0 - j * .5
        if u <= 0 or a >= len(xy) or b >= len(xy): continue
        (xa, ya), (xb, yb) = xy[a], xy[b]; mx, my = (xa + xb) / 2, min(ya, yb) - abs(xb - xa) * .25 - 40
        r = skia.Path(); r.moveTo(xa, ya - 30); r.quadTo(mx, my, xb, yb - 30); rm = skia.PathMeasure(r, False); Lr = rm.getLength()
        sg = skia.Path(); rm.getSegment(0, Lr * ease_out(min(u / .8, 1)), sg, True); c.drawPath(sg, ink(6, GOLD))
        if u > .8:
            for k in range(3):
                pos, _ = rm.getPosTan(Lr * (((t - t0) * .35 + k / 3) % 1)); _coin(c, pos.x(), pos.y(), 12)
    for i, pin in enumerate(pins):
        label = pin[1]; side = pin[2] if len(pin) > 2 else 'right'; x, y = xy[i]
        u = t - start - i * every
        if u < 0: continue
        loss = label.startswith('-'); col = ORANGE if loss else GOLD
        drop = 1 - ease_out(min(u / .35, 1)); yy = y - 80 * drop
        c.drawCircle(x, y, 26 + 10 * math.sin(t * 3 + i), fp(col, 50, blur=8))
        circ(c, x, yy - 30, 18, col, 4); poly(c, [(x - 13, yy - 22), (x + 13, yy - 22), (x, yy)], col, 0); circ(c, x, yy - 30, 6, NAVY, 0)
        if u > .2:
            al = int(255 * _sm((u - .2) / .3)); L_ = label.upper().lstrip('-'); f = _f(F_LABEL, 36); w = f.measureText(L_) + 28
            lx = x + 30 if side == 'right' else x - 30 - w; ly = yy - 58 if side != 'below' else yy + 10
            if side == 'below': lx = x - w / 2
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(lx, ly, lx + w, ly + 48), 8, 8), fp(NAVY if dark else PAPER, al * .92))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(lx, ly, lx + w, ly + 48), 8, 8), ink(2.5, col, al))
            _txt(c, L_, lx + 14, ly + 37, 36, fg, F_LABEL, 'left', al)

# ================================================================ 3. money flow
def money_flow(c, t, nodes, links, dark=True, start=.2, every=.6):
    """nodes = [(x, y, 'TAXPAYERS'), ...]; links = [(from, to, '$1.2T'), ...]. Boxes pop in, then each arrow draws with its
    label, then coins keep flowing along every arrow (orange label starting with '-' = a loss)."""
    fg = _fg(dark)
    for i, (x, y, label) in enumerate(nodes):
        u = t - start - i * .15
        if u < 0: continue
        k = back(min(u / .35, 1)); f = _f(F_LABEL, 46); w = f.measureText(label.upper()) + 70
        c.save(); c.translate(x, y); c.scale(k, k)
        rect(c, -w / 2, -48, w / 2, 48, NAVY if dark else PAPER, 5, r=14); c.drawRect(skia.Rect(-w / 2 + 6, -42, -w / 2 + 16, 42), fp(GOLD))
        _txt(c, label.upper(), 6, 16, 46, WHITE if dark else NAVY, F_LABEL, 'center'); c.restore()
    t0 = start + len(nodes) * .15 + .2
    for j, (a, b, lab) in enumerate(links):
        u = t - t0 - j * every
        if u <= 0: continue
        (xa, ya, _), (xb, yb, _) = nodes[a], nodes[b]; d = math.hypot(xb - xa, yb - ya) or 1; ux, uy = (xb - xa) / d, (yb - ya) / d
        off = 34 if any(l2[0] == b and l2[1] == a for l2 in links) else 0     # two-way pair: the arrows sit side by side
        sx, sy, ex, ey = xa + ux * 120 - uy * off, ya + uy * 70 + ux * off, xb - ux * 130 - uy * off, yb - uy * 80 + ux * off
        loss = lab.startswith('-'); col = ORANGE if loss else GOLD; _arrow(c, sx, sy, ex, ey, ease_out(min(u / .5, 1)), col)
        if u > .4:
            _txt(c, lab, (sx + ex) / 2 - uy * (44 + off * 1.6), (sy + ey) / 2 + ux * (44 + off * 1.6) + 14, 44, col, F_LABEL, 'center', int(255 * _sm((u - .4) / .3)), stroke=8 if dark else 0)
            for k in range(3):
                q = ((t - t0 - j * every) * .5 + k / 3) % 1; _coin(c, lerp(sx, ex, q), lerp(sy, ey, q), 13)

# ================================================================ 4. donut
def donut(c, t, x, y, r, parts, dark=True, center_label=None, start=.2, unit='%'):
    """parts = [(value, 'U.S. INVESTORS', GOLD), (value, 'FOREIGN', NAVY3), ...]. Segments sweep in one after another with a
    small gap, the first part's share counts up in the middle, labels pop beside each segment; a soft glow breathes."""
    fg = _fg(dark); tot = sum(v for v, _, _ in parts) or 1; a0 = -90.0; th = r * .36
    c.drawCircle(x, y, r, ink(th + 10, '#0B1430' if dark else '#E2DACA'))
    for i, (v, lab, col) in enumerate(parts):
        sweep = 360 * v / tot; u = ease_out(K(t, start + i * .35, .6))
        if u > 0:
            ov = skia.Rect(x - r, y - r, x + r, y + r); pa = skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + col.lstrip('#'), 16)))
            pa.setStyle(skia.Paint.kStroke_Style); pa.setStrokeWidth(th); c.drawArc(ov, a0 + 1, max(sweep * u - 2, 0), False, pa)
        if u > .8:
            mid = math.radians(a0 + sweep / 2); lx, ly = x + math.cos(mid) * (r + th * .5 + 70), y + math.sin(mid) * (r + th * .5 + 70)
            al = int(255 * _sm((u - .8) / .2)); _txt(c, f'{100 * v / tot:.0f}{unit}', lx, ly - 6, 48, col if col != NAVY3 else fg, F_LABEL, 'center', al, stroke=8 if dark else 0)
            _txt(c, lab.upper(), lx, ly + 34, 30, fg, F_LABEL2, 'center', al)
        a0 += sweep
    v0 = parts[0][0] / tot * 100 * ease_out(K(t, start, .9)); g = .5 + .5 * math.sin(t * 2.4)
    c.drawCircle(x, y, r * .55, fp(parts[0][2], 30 + 25 * g, blur=20))
    _txt(c, f'{v0:.0f}{unit}', x, y + r * .14, r * .42, parts[0][2] if parts[0][2] != NAVY3 else fg, F_LABEL, 'center')
    if center_label: _txt(c, center_label.upper(), x, y + r * .42, r * .13, fg, F_LABEL2, 'center')

# ================================================================ 5. icon count
def _person(c, x, y, s, col, a=255):
    circ(c, x, y - 58 * s, 17 * s, col, 0); p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 22 * s, y - 38 * s, x + 22 * s, y + 18 * s), 14 * s, 14 * s))
    c.drawPath(p, fp(col, a))

def icon_count(c, t, x, y, n=10, hi=3, cols=10, s=2.0, dark=True, loss=False, label=None, start=.2):
    """n little people in rows (centred on x, top row at y); after they pop in, the first `hi` light up gold (or orange
    with loss=True) one by one; the lit ones keep a soft pulse. label = 'IN 10 AMERICANS' shown under the count."""
    fg = _fg(dark); rows = math.ceil(n / cols); gx, gy = 66 * s, 110 * s; lit = ORANGE if loss else GOLD
    for i in range(n):
        r_, k_ = divmod(i, cols); px = x + (k_ - (min(cols, n) - 1) / 2) * gx; py = y + r_ * gy + 60 * s
        u = t - start - i * .04
        if u < 0: continue
        k = pop(min(u / .3, 1)); on = t - start - n * .04 - .3 - i * .22
        col = lit if (i < hi and on > 0) else (NAVY3 if dark else '#B9C2D6')
        c.save(); c.translate(px, py); c.scale(k, k); c.translate(-px, -py)
        if i < hi and on > 0: c.drawCircle(px, py - 30 * s, 46 * s, fp(lit, 60 + 40 * math.sin(t * 3 + i), blur=12))
        _person(c, px, py, s, col); c.restore()
    if label:
        u = t - start - n * .04 - .3 - hi * .22
        if u > 0:
            yy = y + rows * gy + 120 * s; al = int(255 * _sm(u / .4))
            w = _txt(c, str(hi), x - 10, yy, 110, lit, F_LABEL, 'right', al, stroke=10 if dark else 0)
            _txt(c, label.upper(), x + 10, yy - 8, 54, fg, F_LABEL, 'left', al, stroke=8 if dark else 0)

# ================================================================ 6. size comparison (cash stacks to scale)
def _stack(c, x, base, w, h, col=GOLD, band=NAVY):
    """A stack of cash h px tall (bundles with bands), front face + top."""
    n = max(1, int(h / 26)); bh = h / n
    for k in range(n):
        y1 = base - k * bh; rect(c, x - w / 2, y1 - bh, x + w / 2, y1, col if k % 2 else OBJ_AMBER_E8B33A, 3, r=3)
        c.drawRect(skia.Rect(x - 6, y1 - bh, x + 6, y1), fp(band, 200))
    poly(c, [(x - w / 2, base - h), (x - w / 2 + 18, base - h - 14), (x + w / 2 + 18, base - h - 14), (x + w / 2, base - h)], JEWEL, 3)

def size_compare(c, t, items, base=900, x0=300, x1=1620, max_h=640, dark=True, start=.2, every=.5, unit='$', suffix=''):
    """items = [(value, 'NASA BUDGET'), (value, 'INTEREST ON THE DEBT')]. Each stack grows to its true scale (height ~ value),
    one after another, value counting up above it; the biggest gets a glow. Loss items: label starting with '-' -> orange."""
    fg = _fg(dark); n = len(items); vmax = max(v for v, _ in items) or 1; w = min(220, (x1 - x0) / n * .55)
    c.drawLine(x0 - 40, base, x1 + 40, base, ink(5, fg, 200))
    for i, (v, lab) in enumerate(items):
        x = x0 + (x1 - x0) * (i + .5) / n; u = ease_out(K(t, start + i * every, .9)); h = max_h * v / vmax * u
        loss = lab.startswith('-'); col = ORANGE if loss else GOLD
        if v == vmax and u >= 1: c.drawRect(skia.Rect(x - w / 2 - 20, base - h - 30, x + w / 2 + 30, base), fp(col, 40 + 30 * math.sin(t * 2.5), blur=24))
        if h > 2: _stack(c, x, base, w, h, col)
        _txt(c, _fmt(v * u, unit, suffix), x + 9, base - h - 34, 52, col, F_LABEL, 'center', 255 if u > 0 else 0, stroke=8 if dark else 0)
        _txt(c, lab.upper().lstrip('-'), x, base + 56, 34, fg, F_LABEL2, 'center')

# ================================================================ 7. ranking (countdown list)
def ranking(c, t, rows, x0=360, y0=220, w=1200, row_h=120, dark=True, start=.2, every=.55, unit='$', suffix='', title=None):
    """rows = [('JAPAN', 1130), ('CHINA', 760), ...] in rank order (#1 first). Rows arrive as a countdown (last place first),
    sliding up into place; the bar fills and the value counts; #1 gets a gold glow and a slow shine."""
    fg = _fg(dark); n = len(rows); vmax = max(v for _, v in rows) or 1
    if title: _txt(c, title.upper(), x0, y0 - 40, 54, fg, F_LABEL, 'left', int(255 * _sm(t / .4)))
    for rank, (lab, v) in enumerate(rows):
        order = n - 1 - rank; u = t - start - order * every
        if u < 0: continue
        e = ease_out(min(u / .45, 1)); y = y0 + rank * row_h + 80 * (1 - e); a = int(255 * min(u / .25, 1))
        _txt(c, f'#{rank + 1}', x0, y + 66, 64, GOLD if rank == 0 else fg, F_TITLE, 'left', a)
        _txt(c, lab.upper(), x0 + 130, y + 46, 46, fg, F_LABEL, 'left', a)
        fill = ease_out(K(u, .2, .7)); bw = (w - 420) * v / vmax * fill; bx = x0 + 130; by = y + 62
        rect(c, bx, by, bx + max(bw, 2), by + 30, GOLD if rank == 0 else (NAVY3 if dark else '#9DB0D3'), 3, r=8)
        if rank == 0 and fill >= 1:
            sx = bx + ((t * 260) % (bw + 200)) - 100; c.save(); c.clipRect(skia.Rect(bx, by, bx + bw, by + 30)); c.drawRect(skia.Rect(sx, by, sx + 50, by + 30), fp(WHITE, 90)); c.restore()
            c.drawRect(skia.Rect(bx - 8, by - 8, bx + bw + 8, by + 38), fp(GOLD, 30 + 25 * math.sin(t * 2.6), blur=12))
        _txt(c, _fmt(v * fill, unit, suffix), bx + bw + 20, by + 28, 44, GOLD if rank == 0 else fg, F_LABEL, 'left', a)

# ================================================================ 8. connection board
def connection_board(c, t, cards, links, dark=True, start=.2, every=.45, board=True, s=1.35):
    """Who's connected to whom. cards = [(x, y, 'TITLE', 'sub', draw_face)] - draw_face(c, x, y) optional (e.g. a small
    character / logo); links = [(a, b, 'PAID $2M'), ...]. Cork board, cards pin on one by one, then red string pulls tight
    between them (label on the string); pins glint, string sways slightly."""
    if board:
        c.drawRect(skia.Rect(0, 0, W, H), fp('#8A5E3A')); c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY, 120 if dark else 40))
        for k in range(0, 900):
            rx, ry = (k * 197) % W, (k * 331) % H; c.drawCircle(rx, ry, 2.2, fp('#5E3A22', 90))
    pos = []
    for i, cd in enumerate(cards):
        x, y, title, sub = cd[:4]; face = cd[4] if len(cd) > 4 else None; pos.append((x, y - 120 * s))
        u = t - start - i * every
        if u < 0: continue
        k = back(min(u / .35, 1), 1.4); rot = (-4 + 8 * ((i * 37) % 10) / 10)
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * s, k * s)
        c.drawRect(skia.Rect(-150 + 8, -130 + 10, 150 + 8, 130 + 10), fp((0, 0, 0), 90, blur=8)); rect(c, -150, -130, 150, 130, PAPER, 4, r=4)
        rect(c, -120, -104, 120, 40, NAVY2, 3); (face(c, 0, -32) if face else _person(c, 0, 24, 1.3, NAVY3))
        _txt(c, title.upper(), 0, 82, 36, NAVY, F_LABEL, 'center'); _txt(c, sub.upper(), 0, 114, 24, '#7A5A3C', F_LABEL2, 'center')
        c.restore()
        circ(c, x, y - 120 * s, 13, STRING, 3); c.drawCircle(x - 4, y - 120 * s - 4, 4, fp(WHITE, 120 + 100 * math.sin(t * 3 + i)))
    t0 = start + len(cards) * every
    for j, (a, b, lab) in enumerate(links):
        u = t - t0 - j * .55
        if u <= 0 or a >= len(pos) or b >= len(pos): continue
        (xa, ya), (xb, yb) = pos[a], pos[b]; e = ease_out(min(u / .5, 1)); sag = 70 * (1 - e) + 8 + 4 * math.sin(t * 1.6 + j)
        xe, ye = lerp(xa, xb, e), lerp(ya, yb, e); p = skia.Path(); p.moveTo(xa, ya); p.quadTo((xa + xe) / 2, (ya + ye) / 2 + sag, xe, ye)
        c.drawPath(p, ink(5, STRING))
        if u > .5 and lab:
            mx, my = (xa + xb) / 2, (ya + yb) / 2 + 8; f = _f(F_LABEL, 34); w = f.measureText(lab.upper()) + 30; k = pop(min((u - .5) / .3, 1))
            c.save(); c.translate(mx, my); c.rotate(-3); c.scale(k, k); rect(c, -w / 2, -26, w / 2, 22, WHITE, 3, r=4); _txt(c, lab.upper(), 0, 10, 34, STRING, F_LABEL, 'center'); c.restore()
