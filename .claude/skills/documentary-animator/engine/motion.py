"""Character motion curves (engine upgrade 2, Dec 2026). Used by engine/actor.py when motion is on
(actor.MOTION = True in a video's shots.py, or Actor(..., motion=True)). Off = characters move exactly as before."""
import math, re, zlib

BIG = ('point', 'cheer', 'wave', 'gesture', 'present', 'hat', 'push', 'phone', 'facepalm', 'shrug')
def pose_time(a, b):
    """Seconds for an arm move: big moves take longer, small ones are quick."""
    return .42 if (b in BIG or a in BIG) else .26

def antic(u):
    """Arm move progress with a wind-up (dips back first) and a settle (small overshoot) - raw k for kit._arm."""
    u = min(max(u, 0.0), 1.0)
    if u < .2: return -.11 * math.sin(math.pi * u / .2)
    v = (u - .2) / .8 - 1; k = 1.35; return 1 + (k + 1) * v ** 3 + k * v ** 2

def smooth(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)

def seed(who):
    """Stable per-character number 0..1 (same in every render process), so groups never bob in sync."""
    return (zlib.crc32(str(who).encode()) % 1000) / 1000

def idle(t, sd):
    """(bob px, breathe squash, sway x px, sway lean deg) - breathing + a slow weight shift every few seconds."""
    sp = 1.9 + .7 * sd; bob = 1.5 * math.sin(t * sp + sd * 6.3)
    breathe = .006 * math.sin(t * 1.5 + sd * 4.1)
    per = 3.6 + 1.8 * sd; ph = (t + sd * per) / per; w = smooth((ph % 1) * 2.2) if int(ph) % 2 == 0 else 1 - smooth((ph % 1) * 2.2)
    return bob, breathe, (w - .5) * 5.0, (w - .5) * .9

def walk_k(u):
    """Walk progress with a speed-up at the start and a slow-down at the end (not a constant slide)."""
    u = min(max(u, 0.0), 1.0); a = .22
    if u < a: return .5 * u * u / a / (1 - a)
    if u > 1 - a: v = 1 - u; return 1 - .5 * v * v / a / (1 - a)
    return (u - a / 2) / (1 - a)

def word_time(text, word, voiced, nth=0):
    """Time (s, from the clip start) when `word` is spoken: its letter position in the line mapped onto the voiced part of
    the clip (voiced = (first, last) seconds with sound). Good to a few frames on normal narration speed."""
    tx = text.lower(); w = word.lower(); i = -1
    for _ in range(nth + 1):
        i = tx.find(w, i + 1)
        if i < 0: raise ValueError(f'"{word}" not in line: {text}')
    letters = lambda s: len(re.sub(r'[^a-z0-9]', '', s))
    frac = letters(tx[:i]) / max(letters(tx), 1); a, b = voiced
    return a + (b - a) * frac

def voiced_span(mouth, fps=30):
    """(first, last) seconds where the mouth track has sound."""
    on = [i for i, m in enumerate(mouth) if m != 'closed']
    return (on[0] / fps, on[-1] / fps) if on else (0.0, len(mouth) / fps)

def stress_times(mouth, fps=30, gap=.22, every=1.1):
    """Stressed-word onsets for automatic talking hands: loud ('open') starts after a short pause, at least `every` s apart."""
    out, quiet, last = [], 99, -9.0
    for i, m in enumerate(mouth):
        t = i / fps
        if m == 'open' and quiet >= gap * fps and t - last >= every: out.append(t); last = t
        quiet = quiet + 1 if m == 'closed' else 0
    return out
