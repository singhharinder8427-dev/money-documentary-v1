"""GTA 6 video: generic flat 2.5D helpers COPIED from videos/elon-trillionaire/flat25.py (the Elon timing / caption parts removed).
Original doc: Shared kit for the flat 2.5D "fake 3D" chapters of the Elon video (style LOCKED by the owner on flat_trial_bank30_v4.mp4, 5 Dec 2026).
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

AL, BC, TY = 'AlfaSlabOne-Regular.ttf', 'BarlowCondensed-Bold.ttf', 'SpecialElite-Regular.ttf'
FPS, SC = 30, 2
WHITE, SOFT, NAVY, NAVY_D, PEN = '#FFFFFF', '#AFC0E2', '#14213D', '#0B1230', '#E8505B'

# ------------------------------------------------------------------ real word times
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())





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
def window_view(c, rect, draw):
    """Everything seen THROUGH a window (sky, moon, stars, trees, street) is drawn only inside the glass (owner, 5 Dec 2026:
    a tree leaked out of the bedroom window onto the wall). Draw the frame / bars / curtains AFTER this call, on top."""
    c.save(); c.clipRect(skia.Rect(*rect)); draw(c); c.restore()

def vignette(c, x=960, y=520):
    """Brand vignette (LOCKED) in screen space, over the background layers only (call before characters / papers / graphics)."""
    brandvig.paint(c, x, y, atop=False)

# ------------------------------------------------------------------ people
SIL = 150   # owner: all faceless silhouettes translucent black, with arms and legs

# ------------------------------------------------------------------ cinematic dark cards (owner: no "chapter N", just what it is about)
_CINE = []


def letterbox(c, k):
    k = clamp(k) * 96
    if k > 0: c.drawRect(skia.Rect(0, 0, W, k), P('#000000')); c.drawRect(skia.Rect(0, H - k, W, H), P('#000000'))

# ------------------------------------------------------------------ chapter-file helpers (Chapters 2-5 use these; Chapter 1 has its own copies)
def cam(path, t, wd, top=True):
    """The camera of a place, kept inside its picture (never shows past an edge - FIXES 69 'black strips')."""
    z, fx, fy = cam_path(path, t); hw, hh = 960 / z, 540 / z
    fx = min(max(fx, hw), wd - hw)
    if top: fy = min(max(fy, hh), H - hh)
    return z, fx, fy

def fading(c, t, t0, t1, fn, fade=.3):
    """HUD item shown from t0 to t1 (fades out over `fade`); fn(u) gets the 0..1 entry progress."""
    a = clamp((t1 - t) / fade)
    if t0 <= t < t1 and a > 0: c.saveLayerAlpha(None, int(255 * a)); fn(clamp((t - t0) / .6)); c.restore()
def run_seq(c, t, seq):
    """Draw every SEQ entry live at t; overlapping entries dissolve (the later one fades in over the overlap)."""
    live = [(a, b, f) for a, b, f in seq if a <= t < b]
    for i, (a, b, f) in enumerate(live):
        if i == 0: f(c, t); continue
        al = ease((t - a) / max(live[i - 1][1] - a, 1e-3)); c.saveLayerAlpha(None, int(255 * al)); f(c, t); c.restore()
def in_world(c, z, fx, fy, k, fn):
    c.save(); cam_scene(c, z, fx, fy, k); fn(c); c.restore()
def star(c, x, y, r, col, a=255, inner=.45):
    c.drawPath(poly([(x + (r if i % 2 == 0 else r * inner) * math.cos(-math.pi / 2 + i * math.pi / 5), y + (r if i % 2 == 0 else r * inner) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]), P(col, a=a))

_LAST = {}
def free_places(mod, t):
    """Free the baked layers of places that are not on screen now (memory: every place is ~4 big images at 2x)."""
    cur = {mod.PLACES.get(fn) for a, b, fn in mod.SEQ if a - 1.0 <= t < b}
    for pl in set(mod.PLACES.values()):
        if pl is not None and pl.img is not None and pl not in cur: pl.drop()
