"""Shot framework for the GTA 6 video (flat 2.5D, no characters, narrator only).
- Every shot is a function draw(c, t) registered with @shot(first line, ...); it runs from its start to the next shot's start.
- All times come from WORDS (gta_timing.wt / wend): K('n004', 'three') = when "three" is spoken. Real narration re-times everything.
- view() draws a place through one continuous camera path [(time, zoom, focus x, focus y), ...] kept inside the picture (cam()).
- Transitions between shots: cut / match (hard cut on a matching object) / dissolve / through (push into an object, 0.3 s blend) /
  whip (fast pan with motion blur) / flash. Checked by the plan QA (never the same type twice in a row, slides budget).
- Cards: chapter cards (next place blurred, FIXES 69) and typed cards (Special Elite, M5) are drawn OVER the narration (max pause 0.1 s).
- Every number sits on its object: counters are drawn in the place (world coordinates) or on a prop, never floating on screen."""
import math, skia
from gta_base import *                                            # noqa: F401,F403
from flat_gta import *                                            # noqa: F401,F403
from gta_timing import wt, wend, L0, L1, IDS, TEXT, T_VID, T_ES, T_END, T_CTA, CTA, captions, ESTIMATE
from places_hook import draw_place
from places_all import flashback

SHOTS = []
def shot(lid0, lid1=None, trans='cut', at=None, beats=(), place='', name=None):
    """Register a shot. at = start time override (default: just before the first word of lid0). beats = the beat times (QA)."""
    def deco(fn):
        SHOTS.append(dict(name=name or lid0, lid0=lid0, lid1=lid1 or lid0, at=at, draw=fn, trans=trans, beats=beats, place=place)); return fn
    return deco
def finish():
    """Sort shots, set start / end times; the first shot starts at 0, the last story shot ends at the end screen."""
    for s in SHOTS: s['t0'] = (s['at']() if callable(s['at']) else s['at']) if s['at'] is not None else max(0.0, L0(s['lid0']) - .08)
    SHOTS.sort(key=lambda s: s['t0']); SHOTS[0]['t0'] = 0.0
    for a, b in zip(SHOTS, SHOTS[1:]): a['t1'] = b['t0']
    SHOTS[-1]['t1'] = T_ES
    for s in SHOTS: s['dur'] = s['t1'] - s['t0']; s['beats'] = [b() if callable(b) else b for b in s['beats']]
    return SHOTS

# ------------------------------------------------------------------ word times
def K(lid, word=None, dt=0.0, n=1): return (wt(lid, word, n) if word else L0(lid)) + dt
def E(lid, word=None, dt=0.0, n=1): return (wend(lid, word, n) if word else L1(lid)) + dt
def u(t, t0, d=.5): return ease((t - t0) / d)
def lin(t, t0, d): return clamp((t - t0) / d)
def count(t, t0, d, to, fr=0.0):
    """Counter value: eases from fr to `to` over d seconds from t0 (ends exactly on the value)."""
    k = clamp((t - t0) / d); return fr + (to - fr) * (1 - (1 - k) ** 3)
def count_to(t, t0, t1, to, fr=0.0, hold=.45):
    """Counter that LANDS on its final value `hold` s before t1 (QA 7 Dec: several counters were still running at the cut,
    so the viewer never read the real number). 0 before t0."""
    return 0 if t < t0 else count(t, t0, max(.5, t1 - hold - t0), to, fr)
def scr_rect(rect, z, fx, fy, k=1.0):
    """Screen rect of a world rect on a layer of depth k (for measuring framings)."""
    a = to_screen(rect[0], rect[1], z, fx, fy, k); b = to_screen(rect[2], rect[3], z, fx, fy, k); return (a[0], a[1], b[0], b[1])
def fit(rect, k=1.0, pad=70, bottom=130):
    """(zoom, fx, fy) that frames a world rect of a depth-k layer whole, with `pad` px around it and the caption band
    (`bottom` px) kept clear. Use it in camera paths instead of guessing numbers."""
    x0, y0, x1, y1 = rect; sk = min((W - 2 * pad) / (x1 - x0), (H - 2 * pad - bottom) / (y1 - y0))
    yc_scr = (pad + H - bottom - pad) / 2
    return (1 + (sk - 1) / k, 960 + ((x0 + x1) / 2 - 960) / k, 540 + ((y0 + y1) / 2 - 540 - (yc_scr - 540) / sk) / k)

# ------------------------------------------------------------------ places through the camera
def view(c, t, pl, path, lives=None, top=None, fb=False):
    """Draw place pl through the camera path at time t. lives = {layer: fn(c)} drawn in that layer's space (and tinted in a
    flashback); top = {layer: fn(c)} drawn after, untinted (live screens / counters in a flashback). Returns (z, fx, fy)."""
    wd = max(v[2] for v in pl.layers.values()); z, fx, fy = cam(path, t, wd)
    if fb: flashback(c, lambda k: draw_place(k, pl, z, fx, fy, lives=lives))
    else: draw_place(c, pl, z, fx, fy, lives=lives)
    for nm, fn in (top or {}).items(): in_world(c, z, fx, fy, pl.layers[nm][0], fn)
    return z, fx, fy
def screen_in(c, r_, fn, *a, **k):
    """A live screen clipped to its glass rect."""
    c.save(); c.clipRect(skia.Rect(*r_)); fn(c, r_, *a, **k); c.restore()

# ------------------------------------------------------------------ HUD (screen space): date tags, tags, typed + chapter cards
def dtag(c, t, t0, s, t1=1e9): fading(c, t, t0, t1, lambda k: date_tag(c, s, k), .3)
def stag(c, t, t0, s, x, y, size=36, col=CYAN, t1=1e9):
    """A tag that pops in at t0 (screen space; world tags are drawn inside lives)."""
    if t < t0 or t >= t1 + .3: return
    a = pop(t, t0); al = clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * al)); c.save(); c.translate(x, y); c.scale(a, a)
    tag(c, s, 0, 0, size, col); c.restore(); c.restore()
def wtag(c, t, t0, s, x, y, size=34, col=CYAN, t1=1e9):
    """World-space tag (inside a lives fn): pops in at t0, fades out over .3 s after t1."""
    if t < t0 or t >= t1 + .3: return
    a = pop(t, t0); al = clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * al)); c.save(); c.translate(x, y); c.scale(a, a)
    tag(c, s, 0, 0, size, col); c.restore(); c.restore()
def typed(c, t, t0, lines, behind=None, t1=1e9, hi=()):
    """Typed card (Special Elite): the shot's own place blurred behind, text types on at 26 chars/s; words in `hi` in sun yellow."""
    if t < t0 or t >= t1: return
    # the card cuts in (QA 7 Dec: a fading background let the first letters type over the sharp place); text types from t0 + .1
    a = 1 - ease((t - t1 + .3) / .3); c.saveLayerAlpha(None, int(255 * a)); cine_bg(c, behind, 18.0)
    n = int((t - t0 - .1) * 26); y = 540 - (len(lines) - 1) * 58
    for ln in lines:
        s = ln[:max(0, n)]; n -= len(ln)
        if s:
            fo = font(TY, 92); sz = min(92, 92 * 1700 / max(1, fo.measureText(ln))); col = YEL if ln in hi else WHITE
            neon_text(c, s, 960, y, sz, col, TY) if col == YEL else txt(c, s, 960, y, sz, WHITE, TY)
        y += 116
    c.restore()
def chap(c, t, t0, title, sub, behind, d=2.0):
    """Chapter card over the first d seconds of a chapter (narration keeps going: no pause); pulls focus into the place."""
    if t0 <= t < t0 + d + .4: chapter_card(c, t, t0, title, sub, behind, blur_out=(t0 + d - .2, .5), t_end=t0 + d - .3)

# ------------------------------------------------------------------ the hero receipt in the world
def hero_receipt(c, x, y, w, shown=1.0, rot=0.0, slices=(), cut=0.0, total='$79.99'):
    return receipt(c, x, y, w, shown, rot, total, slices, cut)
SL_STORE = ('STORE', .84, 1.0, LOSS); SL_CONSOLE = ('CONSOLE STORE 30%', .0, .3, VIOLET); SL_T2 = ('TAKE-TWO', .3, .84, YEL)   # .84 = between TOTAL and the barcode

# ------------------------------------------------------------------ transitions
def _blend(c, t, prev, cur, k, kind):
    if kind == 'whip':                                                   # fast pan: out to the left, in from the right, motion blur
        e = ease(k); bl = 40 * math.sin(math.pi * k)
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl + .01, .01)))
        c.save(); c.translate(-W * e, 0); prev['draw'](c, min(t, prev['t1'] - 1e-3)); c.restore()
        c.save(); c.translate(W * (1 - e), 0); cur['draw'](c, t); c.restore(); c.restore()
    elif kind == 'flash':
        (cur if k > .5 else prev)['draw'](c, t if k > .5 else min(t, prev['t1'] - 1e-3))
        c.drawRect(skia.Rect(0, 0, W, H), P('#FFFFFF', a=int(230 * (1 - abs(k - .5) * 2))))
    else:                                                                # dissolve / through: cross-fade
        prev['draw'](c, min(t, prev['t1'] - 1e-3)); c.saveLayerAlpha(None, int(255 * ease(k))); cur['draw'](c, t); c.restore()
TR_LEN = {'dissolve': .35, 'through': .3, 'whip': .3, 'flash': .2}
def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s['t0'] <= t < s['t1']: return i
    return None

# ------------------------------------------------------------------ end screen (LOCKED style A "The Coin", 10 s) + the subscribe line
_ES = {}
def end_screen(c, t):
    if 'a' not in _ES:
        import sys; R = HERE.parents[1]; sys.path.insert(0, str(R / 'branding'))
        from end_screens import draw_a; _ES['a'] = draw_a
    _ES['a'](c, t - T_ES)
    if CTA and t >= T_CTA:                                               # spoken CTA, shown as a caption under the slots
        ws = CTA['text'].split(); dur = len(ws) / 2.6; k = (t - T_CTA) / dur
        if k < 1.4:
            n = min(len(ws), int(k * len(ws)) + 1); fo = font(BC, 54); s = ' '.join(ws); x = 960 - fo.measureText(s) / 2
            st = P('#07020F', stroke=10); st.setStrokeJoin(skia.Paint.kRound_Join)
            for i, w_ in enumerate(ws):
                col = YEL if (i == n - 1 and k < 1) or w_.lower().startswith('subscribe') else WHITE
                c.drawString(w_ + ' ', x, 1040, fo, st); c.drawString(w_ + ' ', x, 1040, fo, P(col)); x += fo.measureText(w_ + ' ')

# ------------------------------------------------------------------ one frame of the whole video
def frame(c, t):
    c.clear(skia.ColorBLACK)
    if t >= T_ES: end_screen(c, t); return
    i = shot_at(t)
    if i is None: return
    s = SHOTS[i]; kind = s['trans']; L = TR_LEN.get(kind, 0)
    if i > 0 and L and t - s['t0'] < L: _blend(c, t, SHOTS[i - 1], s, (t - s['t0']) / L, kind)
    else: s['draw'](c, t)
    if t >= T_VID - .5: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', a=int(255 * clamp((t - T_VID + .5) / .5))))
    captions(c, t)
