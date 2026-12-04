"""Smooth transitions between shots (engine upgrade 1, Dec 2026). Opt-in: a shot without 'trans' starts on a hard cut,
exactly as before.

How it works: the transition plays over the FIRST frames of the incoming shot B. During those frames the outgoing shot A
keeps running past its end (its draw, camera and HUD continue), and the two pictures are blended. Shot lengths, the
timeline and the audio do not change, and the shot files are still joined without re-encoding. Captions are drawn once,
on top of the blend, so they never double or slide.

Kinds (shot['trans'] = 'kind' or ('kind', direction)):
  'match'    8 frames  - quick dissolve; same place, new angle (feels like one continuous scene)
  'dissolve' 12 frames - soft crossfade; time passing, after chapter / title cards, into the ending
  'push'     10 frames - A slides out, B slides in with a little motion blur; a jump to a NEW place
                         (direction 1 = new picture comes from the right, -1 = from the left)
  'wipe'     12 frames - a slanted brand-gold edge sweeps B over A; into and out of text / graphic stages
  'zoom'     10 frames - zoom-through: A rushes forward and fades, B settles from slightly close; 'going deeper'
  Motion pack (upgrade 6):
  'circle'   14 frames - a circle grows from the bottom centre (or ('circle', (x, y))) and uncovers B, gold ring on its edge
  'shutter'  12 frames - B arrives in 6 horizontal stripes sliding in from alternate sides
  'split'    12 frames - A splits down the middle and opens like doors onto B (gold seam)
  'slash2'   14 frames - a gold band and a navy band sweep across diagonally, B is behind them
  'box'      12 frames - B appears inside a rounded box growing from the centre (gold border)
  'blob'     14 frames - a soft organic blob spreads from a corner and uncovers B
  'tiles'    14 frames - a grid of rounded tiles grows from the centre outward, each showing B
  'iris'     16 frames - a navy ring closes in to the centre over A, then opens out onto B
  'edges'    14 frames - four navy bars slide in from the edges, meet, and pull back to reveal B (gold inner lines)
auto(shots) picks a kind for every join (a shots.py sets TRANSITIONS = 'auto'); an explicit shot['trans'] always wins."""
import math, skia
from engine.core import W, H, GOLD, NAVY

# Seamless / motivated kinds (owner, 4 Dec 2026 - "too many slides, same whoosh"):
#  'through'  14 frames - push-through: the camera rushes INTO a point of A (a screen, a document, a window: ('through', (x, y)))
#                         and comes out of the same point into B
#  'whip'      9 frames - whip pan: one continuous fast camera move with horizontal motion blur, lands in B (('whip', -1) = to the left)
#  'objwipe'  14 frames - object wipe: a dark out-of-focus shape (a passer-by's shoulder / a pillar) crosses the lens and reveals B
#  'flash'     8 frames - photo-flash cut: A blows out to white like a camera flash and B comes out of it (premieres, press)
SEAMLESS = ('match', 'through', 'whip', 'objwipe', 'flash', 'zoom')
SLIDES = ('push', 'wipe', 'slash2', 'shutter')          # owner: at most 2 of these in any 10 s, never inside a conversation
# Every transition plays its own sound, matched to its motion (make_video.shot_list adds it; the SFX spreader varies repeats):
SFX = {'through': ('lib:whoosh-deep', 1.0, .4), 'whip': ('lib:whoosh-short', None, .45), 'objwipe': ('lib:whoosh-wind-transition', None, .35),
       'flash': ('lib:camera-shutter', None, .45), 'push': ('lib:whoosh-plain', None, .35), 'wipe': ('lib:paper-slide', None, .45),
       'zoom': ('lib:whoosh-fast-2', None, .35), 'match': ('lib:click-transition', None, .25), 'dissolve': ('lib:whoosh-memory', 1.4, .25)}

FRAMES = {'match': 8, 'dissolve': 12, 'push': 10, 'wipe': 12, 'zoom': 10, 'cut': 0, 'through': 14, 'whip': 9, 'objwipe': 14, 'flash': 8,
          'circle': 14, 'shutter': 12, 'split': 12, 'slash2': 14,   # engine upgrade 6 (motion pack)
          'box': 12, 'blob': 14, 'tiles': 14, 'iris': 16, 'edges': 14}

def spec(tr):
    """'push' | ('push', -1) | None -> (kind, direction)."""
    if not tr: return 'cut', 1
    if isinstance(tr, (tuple, list)): return tr[0], (tr[1] if len(tr) > 1 else 1)   # direction, or a point for 'circle'
    return tr, 1

def frames(tr): return FRAMES.get(spec(tr)[0], 0)

def _e(u): u = min(max(u, 0.0), 1.0); return u * u * u * (u * (u * 6 - 15) + 10)

def _paint(alpha=1.0, blur=0.0):
    p = skia.Paint(); p.setAlphaf(min(max(alpha, 0.0), 1.0))
    if blur > .5: p.setImageFilter(skia.ImageFilters.Blur(blur, 0.01, skia.TileMode.kClamp))
    return p

S = skia.SamplingOptions(skia.FilterMode.kLinear)

def blend(c, a, b, u, tr):
    """Draw the mix of image a (outgoing) and image b (incoming) at progress u (0..1) onto canvas c."""
    kind, d = spec(tr); e = _e(u)
    c.clear(skia.Color(0, 0, 0))
    if kind in ('dissolve', 'match'):
        c.drawImage(a, 0, 0, S, _paint()); c.drawImage(b, 0, 0, S, _paint(e))
    elif kind == 'push':
        sp = math.sin(math.pi * u) * 26                                       # motion blur peaks mid-move
        c.drawImage(a, -W * e * d, 0, S, _paint(1, sp)); c.drawImage(b, W * (1 - e) * d, 0, S, _paint(1, sp))
        x = W * (1 - e) * d + (0 if d > 0 else W)                             # thin navy seam between the two pictures
        c.drawRect(skia.Rect(x - 3, 0, x + 3, H), skia.Paint(Color=skia.Color4f.FromColor(skia.ColorSetRGB(0x14, 0x21, 0x3D))))
    elif kind == 'wipe':
        slant = 260; x = -slant - 60 + (W + 2 * slant + 120) * e             # leading edge (bottom point)
        if d < 0: x = W + slant + 60 - (W + 2 * slant + 120) * e
        c.drawImage(a, 0, 0, S, _paint())
        p = skia.Path()
        if d > 0: p.moveTo(-10, 0); p.lineTo(x + slant, 0); p.lineTo(x, H); p.lineTo(-10, H)
        else: p.moveTo(W + 10, 0); p.lineTo(x - slant, 0); p.lineTo(x, H); p.lineTo(W + 10, H)
        p.close(); c.save(); c.clipPath(p, True); c.drawImage(b, 0, 0, S, _paint()); c.restore()
        for off, w, col in ((0, 22, GOLD), (-d * 22, 10, NAVY)):          # brand-gold edge with a navy shadow line
            q = skia.Path(); x0 = x + off
            q.moveTo(x0 + slant, 0); q.lineTo(x0 + slant + w * d, 0); q.lineTo(x0 + w * d, H); q.lineTo(x0, H); q.close()
            c.drawPath(q, skia.Paint(Color=skia.Color4f.FromColor(int('FF' + col.lstrip('#'), 16)), AntiAlias=True))
    elif kind == 'zoom':
        za, zb = 1 + .32 * e, 1.16 - .16 * e; bl = math.sin(math.pi * u) * 10
        c.save(); c.translate(W / 2, H / 2); c.scale(za, za); c.translate(-W / 2, -H / 2); c.drawImage(a, 0, 0, S, _paint(1, bl)); c.restore()
        c.save(); c.translate(W / 2, H / 2); c.scale(zb, zb); c.translate(-W / 2, -H / 2); c.drawImage(b, 0, 0, S, _paint(e, bl * (1 - e))); c.restore()
    elif kind == 'circle':
        cx, cy = (d if isinstance(d, (tuple, list)) else (W / 2, H + 120)); R = math.hypot(max(cx, W - cx), max(cy, H - cy) + 40) * e
        c.drawImage(a, 0, 0, S, _paint()); p = skia.Path(); p.addCircle(cx, cy, max(R, .1))
        c.save(); c.clipPath(p, True); c.drawImage(b, 0, 0, S, _paint()); c.restore()
        c.drawCircle(cx, cy, R, _stroke(GOLD, 14 * (1 - e) + 3))
    elif kind == 'shutter':
        c.drawImage(a, 0, 0, S, _paint()); n = 6; sh = H / n
        for i in range(n):
            k = _e(min(max((u - i * .06) / .7, 0), 1)); dx = (1 - k) * W * (1 if i % 2 == 0 else -1)
            c.save(); c.clipRect(skia.Rect(0, i * sh, W, (i + 1) * sh + 1)); c.drawImage(b, dx, 0, S, _paint()); c.restore()
    elif kind == 'split':
        c.drawImage(b, 0, 0, S, _paint()); off = W / 2 * e
        c.save(); c.clipRect(skia.Rect(0, 0, W / 2, H)); c.drawImage(a, -off, 0, S, _paint()); c.restore()
        c.save(); c.clipRect(skia.Rect(W / 2, 0, W, H)); c.drawImage(a, off, 0, S, _paint()); c.restore()
        for xx in (W / 2 - off, W / 2 + off): c.drawRect(skia.Rect(xx - 4, 0, xx + 4, H), skia.Paint(Color=skia.Color4f.FromColor(int('FF' + GOLD.lstrip('#'), 16))))
    elif kind == 'slash2':
        sl = H * .6; span = W + 2 * sl + 900; x = -sl - 900 + span * e      # leading edge; gold band 450 px, navy band 450 px behind it
        def band(x0, x1):
            q = skia.Path(); q.moveTo(x0 + sl, 0); q.lineTo(x1 + sl, 0); q.lineTo(x1, H); q.lineTo(x0, H); q.close(); return q
        c.drawImage(a, 0, 0, S, _paint())
        rev = skia.Path(); rev.moveTo(-10, 0); rev.lineTo(x - 900 + sl, 0); rev.lineTo(x - 900, H); rev.lineTo(-10, H); rev.close()
        c.save(); c.clipPath(rev, True); c.drawImage(b, 0, 0, S, _paint()); c.restore()
        c.drawPath(band(x - 900, x - 450), skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + NAVY.lstrip('#'), 16))))
        c.drawPath(band(x - 450, x), skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + GOLD.lstrip('#'), 16))))
    elif kind == 'box':
        c.drawImage(a, 0, 0, S, _paint()); bw, bh = W * e, H * e; r = 60 * (1 - e)
        rr = skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2, H / 2 - bh / 2, W / 2 + bw / 2, H / 2 + bh / 2), r, r)
        c.save(); c.clipRRect(rr, True); c.drawImage(b, 0, 0, S, _paint()); c.restore(); c.drawRRect(rr, _stroke(GOLD, 10 * (1 - e) + 2))
    elif kind == 'blob':
        c.drawImage(a, 0, 0, S, _paint()); p = skia.Path(); R = math.hypot(W, H) * 1.1 * e
        for i in range(9):
            th = i * math.pi / 16; rr_ = R * (.55 + .2 * math.sin(i * 1.7)); p.addCircle(math.cos(th) * R * .55, H - math.sin(th) * R * .55, max(rr_, .1))
        p.addCircle(0, H, max(R * .75, .1)); c.save(); c.clipPath(p, True); c.drawImage(b, 0, 0, S, _paint()); c.restore()
    elif kind == 'tiles':
        c.drawImage(a, 0, 0, S, _paint()); nx, ny = 8, 5; tw, th = W / nx, H / ny; p = skia.Path()
        for i in range(nx):
            for j in range(ny):
                dd = math.hypot(i - (nx - 1) / 2, j - (ny - 1) / 2) / 4.7; k = _e(min(max((u - dd * .45) / .55, 0), 1))
                if k <= 0: continue
                cx, cy = (i + .5) * tw, (j + .5) * th; hw, hh = tw / 2 * k + 1, th / 2 * k + 1; rr = 18 * (1 - k)
                p.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx - hw, cy - hh, cx + hw, cy + hh), rr, rr))
        c.save(); c.clipPath(p, True); c.drawImage(b, 0, 0, S, _paint()); c.restore()
    elif kind == 'iris':
        R = math.hypot(W, H) / 2 + 10; ph = u < .5; k = _e(u * 2) if ph else _e((u - .5) * 2)
        c.drawImage(a if ph else b, 0, 0, S, _paint()); r_ = R * (1 - k) if ph else R * k
        p = skia.Path(); p.addRect(skia.Rect(-10, -10, W + 10, H + 10)); p.addCircle(W / 2, H / 2, max(r_, .1)); p.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + NAVY.lstrip('#'), 16)))); c.drawCircle(W / 2, H / 2, r_, _stroke(GOLD, 6))
    elif kind == 'edges':
        ph = u < .5; k = _e(u * 2) if ph else 1 - _e((u - .5) * 2); c.drawImage(a if ph else b, 0, 0, S, _paint())
        nv = skia.Paint(Color=skia.Color4f.FromColor(int('FF' + NAVY.lstrip('#'), 16))); hx, hy = W / 2 * k, H / 2 * k
        for rr in (skia.Rect(0, 0, W, hy), skia.Rect(0, H - hy, W, H), skia.Rect(0, 0, hx, H), skia.Rect(W - hx, 0, W, H)): c.drawRect(rr, nv)
        if 0 < k < 1: c.drawRect(skia.Rect(hx, hy, W - hx, H - hy), _stroke(GOLD, 5))
    elif kind == 'through':
        px, py = d if isinstance(d, (tuple, list)) else (W / 2, H / 2)
        ea = _e(min(u / .6, 1)); za = 1 + 2.4 * ea * ea; bl = 14 * math.sin(math.pi * min(u / .6, 1))
        c.save(); c.translate(px, py); c.scale(za, za); c.translate(-px, -py); c.drawImage(a, 0, 0, S, _paint(1 - _e(min(max((u - .35) / .3, 0), 1)), bl)); c.restore()
        eb = _e(min(max((u - .35) / .65, 0), 1)); zb = 1.5 - .5 * eb
        c.save(); c.translate(px, py); c.scale(zb, zb); c.translate(-px, -py); c.drawImage(b, 0, 0, S, _paint(eb, 10 * (1 - eb))); c.restore()
    elif kind == 'whip':
        dd = d if d in (1, -1) else 1; sx = 60 * math.sin(math.pi * u)
        p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(sx, .01, skia.TileMode.kClamp))
        c.drawImage(a, -W * .9 * e * dd, 0, S, p); c.save(); c.clipRect(skia.Rect(0, 0, W, H))
        c.drawImage(b, W * .9 * (1 - e) * dd, 0, S, _paint(min(1, e * 2.2), sx)); c.restore()
    elif kind == 'objwipe':
        dd = d if d in (1, -1) else 1; span = W + 1500; x = (W + 750) - span * e if dd > 0 else -750 + span * e   # centre of the passing shape
        c.drawImage(a, 0, 0, S, _paint())
        rev = skia.Path()
        if dd > 0: rev.addRect(skia.Rect(x, -10, W + 10, H + 10))
        else: rev.addRect(skia.Rect(-10, -10, x, H + 10))
        c.save(); c.clipPath(rev, True); c.drawImage(b, 0, 0, S, _paint()); c.restore()
        sh = skia.Path(); sh.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 330, 330, x + 330, H + 400), 260, 260))   # shoulders
        sh.addOval(skia.Rect(x - 170, 20, x + 170, 400))                                                                # head
        p = skia.Paint(AntiAlias=True, Color=skia.Color(11, 18, 48, 250)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
        c.drawPath(sh, p)
    elif kind == 'flash':
        c.drawImage(a if u < .45 else b, 0, 0, S, _paint())
        k = math.exp(-((u - .45) / .2) ** 2)
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(255, 250, 240, int(255 * min(1, k * 1.15)))))
    else:
        c.drawImage(b, 0, 0)

def _stroke(col, w):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + col.lstrip('#'), 16))); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); return p

def _place(x):
    a = getattr(x['draw'], 'amb_sound', None); return a[0] if a else None

def _is_card(x):
    st = getattr(x['draw'], 'stage', None); return bool(st) or x.get('name', '').startswith(('chapter', 'title', 'outro', 'endscreen'))

def _slides(hist, t, win=10.0): return sum(1 for tt, k in hist if k in SLIDES and t - tt < win)

def auto(shots, min_len=1.0):
    """Pick a transition for every join that has none yet (owner's budget, 4 Dec 2026):
    - never the same kind twice in a row; at most 2 slides (push / wipe) in any 10 s; at least half of all joins seamless
      (match cut, push-through, whip pan, object wipe, flash); no slide inside a conversation (a dialogue is ONE shot anyway);
    - hard cut when a shot is very short or opens on a stamp shake; after a chapter / title card and into the outro: dissolve;
    - into / out of a typed card: the gold wipe (the owner's favourite) when the budget allows, else a push-through into the card;
    - same place, new angle: match cut or a short whip pan; new place: push-through, whip pan, object wipe, then (rarely) push.
    A shot may name the point a push-through goes into: shot['through_pt'] = (x, y) (default: the screen centre)."""
    hist = []; t = 0.0; prev = None; side = 1
    def ok(k, t_):
        if k == prev: return False
        if k in SLIDES and _slides(hist, t_) >= 2: return False
        return True
    for i in range(len(shots)):
        b = shots[i]
        if i == 0: t += b['dur']; continue
        a = shots[i - 1]; t0 = t; t += b['dur']
        if 'trans' in b:
            k = spec(b['trans'])[0] if b['trans'] else 'cut'
            if k != 'cut': hist.append((t0, k)); prev = k
            continue
        nm_a, nm_b = a.get('name', ''), b.get('name', '')
        if a['dur'] < min_len or b['dur'] < min_len or b.get('whip_in') or a.get('whip_out') or b.get('no_trans') or (b.get('shake') and b['shake'](0.15) != (0, 0)):
            b['trans'] = None; continue
        pt = b.get('through_pt', (W / 2, H / 2))
        if nm_a.startswith(('chapter', 'title')) or nm_b.startswith(('outro', 'endscreen')): cands = ['dissolve', ('through', pt)]
        elif _is_card(a) or _is_card(b): cands = [('wipe', side), ('through', pt), ('whip', side)]
        elif _place(a) and _place(a) == _place(b): cands = ['match', ('whip', side), ('through', pt)]
        else:
            seam = sum(1 for _, k in hist if k in SEAMLESS); rot = [('through', pt), ('whip', side), ('objwipe', side)]
            rot = rot[i % 3:] + rot[:i % 3]
            cands = rot + ([('push', side)] if seam >= .6 * max(len(hist), 1) else [])
        pick = next((c_ for c_ in cands if ok(spec(c_)[0], t0)), None) or next((c_ for c_ in (('through', pt), 'match', ('whip', side)) if ok(spec(c_)[0], t0)), 'match')
        b['trans'] = pick; k = spec(pick)[0]; hist.append((t0, k)); prev = k
        if k in ('push', 'wipe', 'whip', 'objwipe'): side = -side
    return shots

def budget(shots):
    """QA list of every transition (time, kind) + rule breaks. Used by scripts/qa_check.py."""
    out, rows, t, prev, hist = [], [], 0.0, None, []
    for i, x in enumerate(shots):
        k = spec(x.get('trans'))[0] if i else 'cut'
        if i and k != 'cut':
            rows.append((round(t, 2), x['name'], k))
            if k == prev: out.append(f"SAME TRANSITION TWICE {t:.1f}s {x['name']}: {k}")
            if k in SLIDES and _slides(hist, t) >= 2: out.append(f"TOO MANY SLIDES {t:.1f}s {x['name']}: 3rd slide within 10 s")
            if k in SLIDES and x.get('dialogue'): out.append(f"SLIDE IN DIALOGUE {x['name']}")
            hist.append((t, k)); prev = k
        t += x['dur']
    n = len(rows); seam = sum(1 for r in rows if r[2] in SEAMLESS)
    if n and seam < n / 2: out.append(f"SEAMLESS SHARE {seam}/{n} below half")
    return rows, out
