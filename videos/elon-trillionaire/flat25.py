"""Shared kit for the flat 2.5D "fake 3D" chapters of the Elon video (style LOCKED by the owner on flat_trial_bank30_v4.mp4, 5 Dec 2026).
The opening (flat_trial_bank30.py) stays as approved; later chapters import these helpers so every part looks and moves the same:
layers drawn once at 2x and moved at different speeds (one continuous camera), soft light sprites, contact shadows, translucent
faceless silhouettes, the cinematic dark chapter card, captions on the REAL spoken word times (flat_words_all.json)."""
import sys, math, json, random, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator')); sys.path.insert(0, str(REPO / 'experiments' / 'style-looks'))
import skia
from detailed import P, poly, rr, rect, font
from engine.core import W, H, GOLD
from engine import brandvig

FULL = REPO / '.claude' / 'skills' / 'documentary-animator' / 'engine3d' / 'public' / 'elon-trillionaire' / 'full'
TIM = json.loads((FULL / 'timing.json').read_text(encoding='utf-8'))
WORDS = json.loads((HERE / 'flat_words_all.json').read_text(encoding='utf-8'))   # [word, start, end] for every script word (make_words.py)
AL, BC, TY = 'AlfaSlabOne-Regular.ttf', 'BarlowCondensed-Bold.ttf', 'SpecialElite-Regular.ttf'
FPS, SC = 30, 2
WHITE, SOFT, NAVY, NAVY_D, PEN = '#FFFFFF', '#AFC0E2', '#14213D', '#0B1230', '#E8505B'

# ------------------------------------------------------------------ real word times
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def line_words(lid):
    """The [word, start, end] list of one script line (by its position in timing.json)."""
    ids = sorted(TIM['lines']); i = ids.index(lid); n0 = sum(len(TIM['lines'][k]['text'].split()) for k in ids[:i])
    return WORDS[n0:n0 + len(TIM['lines'][lid]['text'].split())]
def wt(lid, word, n=1):
    """Start time of the n-th time this word is spoken in line lid."""
    return [a for w, a, b in line_words(lid) if _norm(w) == _norm(word)][n - 1]
def wend(lid, word, n=1): return [b for w, a, b in line_words(lid) if _norm(w) == _norm(word)][n - 1]
def make_caps(lids):
    """Captions: a new caption after a comma / full stop or every 6 words; every word lights up on its real time."""
    caps = []
    for lid in lids:
        cur = []
        for w in line_words(lid):
            cur.append(list(w))
            if w[0][-1] in ',.?!"' or len(cur) == 6: caps.append(cur); cur = []
        if cur: caps.append(cur)
    caps = [dict(t0=g[0][1], t1=g[-1][2] + .25, words=g) for g in caps]
    for a, b in zip(caps, caps[1:]): a['t1'] = min(a['t1'], b['t0'])
    return caps
def captions(c, t, caps):
    cp = next((x for x in caps if x['t0'] <= t < x['t1']), None)
    if not cp: return
    fo = font(BC, 60); words = cp['words']; gap = 16; total = sum(fo.measureText(w[0] + ' ') + gap for w in words); x = 960 - total / 2
    stroke = P('#000000', stroke=10); stroke.setStrokeJoin(skia.Paint.kRound_Join)
    for w, a, b in words:
        s = w + ' '; c.drawString(s, x, 1010, fo, stroke); c.drawString(s, x, 1010, fo, P(GOLD if a <= t < b else WHITE)); x += fo.measureText(s) + gap

# ------------------------------------------------------------------ drawing helpers (same as the approved opening)
def _rgb(h): h = h.lstrip('#'); return skia.Color(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))
def _rgba(h, a): h = h.lstrip('#'); return skia.Color(*(int(h[i:i + 2], 16) for i in (0, 2, 4)), int(a))
def grad(c, r_, a, b, vertical=True):
    pts = [(r_.left(), r_.top()), (r_.left(), r_.bottom())] if vertical else [(r_.left(), r_.top()), (r_.right(), r_.top())]
    c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(pts, [_rgb(a), _rgb(b)])))
def gpath(c, path, a, b, vertical=True):
    r_ = path.getBounds(); pts = [(r_.left(), r_.top()), (r_.left(), r_.bottom())] if vertical else [(r_.left(), r_.top()), (r_.right(), r_.top())]
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(pts, [_rgb(a), _rgb(b)])))
def box(c, x0, y0, x1, y1, a, b=None, r=0):
    """Flat shape with a soft vertical gradient (no outlines - flat-vector rule)."""
    p = rr(x0, y0, x1, y1, r) if r else rect(x0, y0, x1, y1)
    if b: gpath(c, p, a, b)
    else: c.drawPath(p, P(a))
def drop(c, x0, y0, x1, y1, r=6, a=110, blur=10, dx=6, dy=10):   # soft drop shadow under an object
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + dx, y0 + dy, x1 + dx, y1 + dy), r, r), P('#000000', blur=blur, a=a))
def shadow(c, x, y, w, a=110): c.drawOval(skia.Rect(x - w, y - w * .13, x + w, y + w * .13), P('#000000', blur=w * .12 + 4, a=a))
_GLOW = {}
def glow(c, x, y, r_, col, a):   # soft light sprite, drawn once per (size, colour, alpha) then reused
    key = (int(r_), col, int(a)); R_ = int(r_ * 1.3)
    if key not in _GLOW:
        g = surf(2 * R_, 2 * R_); g.getCanvas().drawCircle(R_, R_, R_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((R_, R_), R_, [_rgba(col, a), _rgba(col, 0)])))
        _GLOW[key] = g.makeImageSnapshot()
    c.drawImage(_GLOW[key], x - R_, y - R_)
def txt(c, s, x, y, size, col, f=AL, align='center', a=255):
    fo = font(f, size); w = fo.measureText(s); x = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    c.drawString(s, x, y, fo, P(col, a=a)); return w
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def clamp(u): return min(max(u, 0.0), 1.0)
def pop(t, t0, d=.25):
    u = clamp((t - t0) / d)
    return 0 if u <= 0 else (1 + .12 * math.sin(u * math.pi) * (1 - u) if u < 1 else 1.0)
def lerp(a, b, u): return a + (b - a) * u
def surf(w=W, h=H): s = skia.Surface(int(w), int(h)); s.getCanvas().clear(skia.ColorTRANSPARENT); return s

# ------------------------------------------------------------------ one continuous camera through layered pictures
def mono(xs, ys, t):
    """Smooth (C1) monotone cubic through the keys: no overshoot, zero speed at both ends."""
    n = len(xs)
    if t <= xs[0]: return ys[0]
    if t >= xs[-1]: return ys[-1]
    i = max(k for k in range(n - 1) if xs[k] <= t)
    d = [(ys[k + 1] - ys[k]) / (xs[k + 1] - xs[k]) for k in range(n - 1)]
    def m(k):
        if k in (0, n - 1) or d[k - 1] * d[k] <= 0: return 0.0
        h0, h1 = xs[k] - xs[k - 1], xs[k + 1] - xs[k]
        return 3 * (h0 + h1) / ((2 * h1 + h0) / d[k - 1] + (h1 + 2 * h0) / d[k])
    h = xs[i + 1] - xs[i]; u = clamp((t - xs[i]) / h)
    return (ys[i] * (2 * u**3 - 3 * u**2 + 1) + h * m(i) * (u**3 - 2 * u**2 + u) + ys[i + 1] * (-2 * u**3 + 3 * u**2) + h * m(i + 1) * (u**3 - u**2))
def cam_path(path, t):
    """path = [(t, zoom, focus x, focus y)] -> (zoom, fx, fy); zoom moves on a log scale so push-ins feel even."""
    ts = [p[0] for p in path]
    return (math.exp(mono(ts, [math.log(p[1]) for p in path], t)), mono(ts, [p[2] for p in path], t), mono(ts, [p[3] for p in path], t))
def cam_scene(c, z, fx, fy, k):
    """Camera for layer depth k: world point (fx, fy) at the frame centre; near layers grow and slide more."""
    sk = 1 + (z - 1) * k; c.translate(960, 540); c.scale(sk, sk); c.translate(-(960 + (fx - 960) * k), -(540 + (fy - 540) * k))
def to_screen(x, y, z, fx, fy, k=1.0):
    sk = 1 + (z - 1) * k; return (960 + (x - (960 + (fx - 960) * k)) * sk, 540 + (y - (540 + (fy - 540) * k)) * sk)

class Place:
    """A flat place = named layers, each (depth k, draw fn, width). Baked once at 2x (SC) on first use, freed with drop()."""
    def __init__(self, name, layers, subject=(960, 520)):
        self.name, self.layers, self.subject, self.img = name, layers, subject, None
    def bake(self):
        if self.img is None:
            self.img = {}
            for nm, (k, fn, wp) in self.layers.items():
                s = surf(wp * SC, H * SC); c = s.getCanvas(); c.scale(SC, SC); fn(c); self.img[nm] = s.makeImageSnapshot()
        return self.img
    def drop(self): self.img = None
    def layer(self, c, nm, z, fx, fy, live=None):
        k = self.layers[nm][0]; c.save(); cam_scene(c, z, fx, fy, k)
        c.save(); c.scale(1 / SC, 1 / SC); c.drawImage(self.bake()[nm], 0, 0); c.restore()
        if live: live(c)
        c.restore()
def vignette(c, x=960, y=520):
    """Brand vignette (LOCKED) in screen space, over the background layers only (call before characters / papers / graphics)."""
    brandvig.paint(c, x, y, atop=False)

# ------------------------------------------------------------------ people
SIL = 150   # owner: all faceless silhouettes translucent black, with arms and legs
def sil(c, x, feet, h, arm_up=0.0, push=0.0, step=None, a=SIL):
    """Faceless person (translucent black, one layer). arm_up lifts the right arm, push swings the left arm out, step = walk phase."""
    shadow(c, x, feet, .2 * h, 70)
    hip, sh = feet - .47 * h, feet - .78 * h
    hand = (lerp(x + .19 * h, x + .12 * h, arm_up), lerp(hip + .02 * h, feet - 1.1 * h, arm_up))
    lhand = (lerp(x - .19 * h, x - .36 * h, push), lerp(hip + .02 * h, sh + .05 * h, push))
    c.saveLayerAlpha(None, a); k = P('#000000'); limb = P('#000000', stroke=.085 * h); limb.setStrokeCap(skia.Paint.kRound_Cap)
    sw = math.sin(step) * .09 * h if step is not None else 0
    for sx in (-1, 1): c.drawLine(x + sx * .05 * h, hip, x + sx * .065 * h + sx * sw, feet - .03 * h, limb)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - .13 * h, sh - .03 * h, x + .13 * h, hip + .05 * h), .07 * h, .07 * h), k)
    c.drawCircle(x, feet - .9 * h, .09 * h, k)
    limb.setStrokeWidth(.068 * h); c.drawLine(x - .14 * h, sh + .03 * h, *lhand, limb); c.drawLine(x + .14 * h, sh + .03 * h, *hand, limb)
    c.restore(); return hand

# ------------------------------------------------------------------ cinematic dark cards (owner: no "chapter N", just what it is about)
_CINE = []
def cine_bg(c, t, t0):
    if not _CINE:
        b = surf(); k = b.getCanvas(); k.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 520), 1100, [_rgb('#1C2A5A'), _rgb('#070A16')])))
        glow(k, 960, 520, 520, GOLD, 26); _CINE.append(b.makeImageSnapshot())
    c.drawImage(_CINE[0], 0, 0)
    rnd = random.Random(9)
    for k in range(60):
        x = (rnd.uniform(0, W) + (t - t0) * rnd.uniform(-12, 12)) % W; y = (rnd.uniform(0, H) - (t - t0) * rnd.uniform(8, 26)) % H
        c.drawCircle(x, y, rnd.uniform(1.5, 3.5), P(WHITE, a=int(rnd.uniform(30, 90))))
def cine_text(c, t, t_in, t_out, lines):
    a = ease((t - t_in) / .6) * (1 - ease((t - t_out) / .35)); s = 1 + .04 * min(1, max(0, (t - t_in) / 3))
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a)); c.translate(960, 540); c.scale(s, s); c.translate(-960, -540 - 24 * (1 - ease((t - t_in) / .6)))
    for (s_, y, size, col, f) in lines: txt(c, s_, 960, y, size, col, f)
    sx = -400 + 2800 * ((t - t_in - .3) / 1.4)
    sweep = skia.Paint(Shader=skia.GradientShader.MakeLinear([(sx - 200, 0), (sx + 200, 0)], [skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, 150), skia.Color(255, 255, 255, 0)]))
    sweep.setBlendMode(skia.BlendMode.kSrcATop); c.drawRect(skia.Rect(0, 0, W, H), sweep); c.restore()
def letterbox(c, k):
    k = clamp(k) * 96
    if k > 0: c.drawRect(skia.Rect(0, 0, W, k), P('#000000')); c.drawRect(skia.Rect(0, H - k, W, H), P('#000000'))
def chapter_card(c, t, t0, title, sub, rule_t=None):
    """The chapter page exactly as at the end of the opening: dark radial page, drifting dust, title + gold rule + place line."""
    cine_bg(c, t, t0); cine_text(c, t, t0, 999, [(title.upper(), 540, 120, WHITE, AL), (sub.upper(), 640, 46, SOFT, BC)])
    u = ease((t - t0 - .3) / .6); c.drawRect(skia.Rect(960 - 260 * u, 576, 960 + 260 * u, 580), P(GOLD))
