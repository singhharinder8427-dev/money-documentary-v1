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
auto(shots) picks a kind for every join (a shots.py sets TRANSITIONS = 'auto'); an explicit shot['trans'] always wins."""
import math, skia
from engine.core import W, H, GOLD, NAVY

FRAMES = {'match': 8, 'dissolve': 12, 'push': 10, 'wipe': 12, 'zoom': 10, 'cut': 0}

def spec(tr):
    """'push' | ('push', -1) | None -> (kind, direction)."""
    if not tr: return 'cut', 1
    if isinstance(tr, (tuple, list)): return tr[0], (tr[1] if len(tr) > 1 else 1)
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
    else:
        c.drawImage(b, 0, 0)

def _place(x):
    a = getattr(x['draw'], 'amb_sound', None); return a[0] if a else None

def _is_card(x):
    st = getattr(x['draw'], 'stage', None); return bool(st) or x.get('name', '').startswith(('chapter', 'title', 'outro', 'endscreen'))

def auto(shots, min_len=1.0):
    """Pick a transition for every join that has none yet. Rules:
    hard cut kept when either shot is very short, B opens on a whip / stamp shake, or A ends on a whip;
    into or out of a card / text stage -> gold wipe; after a chapter / title card -> dissolve; into the outro / end screen ->
    dissolve; same place (new angle) -> match; new place -> push (left / right alternate so it never feels mechanical)."""
    side = 1
    for i in range(1, len(shots)):
        a, b = shots[i - 1], shots[i]
        if 'trans' in b: continue
        nm_a, nm_b = a.get('name', ''), b.get('name', '')
        if a['dur'] < min_len or b['dur'] < min_len or b.get('whip_in') or a.get('whip_out') or b.get('no_trans'):
            b['trans'] = None
        elif b.get('shake') and b['shake'](0.15) != (0, 0):
            b['trans'] = None
        elif nm_a.startswith(('chapter', 'title')) or nm_b.startswith(('outro', 'endscreen')):
            b['trans'] = 'dissolve'
        elif _is_card(a) or _is_card(b):
            b['trans'] = ('wipe', side); side = -side
        elif _place(a) and _place(a) == _place(b):
            b['trans'] = 'match'
        else:
            b['trans'] = ('push', side); side = -side
    return shots
