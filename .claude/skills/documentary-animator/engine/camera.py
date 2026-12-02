"""Camera that follows the action (engine upgrade 1, Dec 2026). Opt-in: a shot without 'cam' renders exactly as before
(zoom pair + focus pan eased over the whole shot).

A shot's 'cam' is a list of keys (t, zoom, (x, y)) or (t, zoom, (x, y), move_s): at time t the camera ARRIVES at that
framing, having moved there over move_s seconds (default 0.7 s, smooth ease with a small settle). Between moves it holds,
but never freezes: 'drift' (default +3 % zoom over the whole shot) keeps a slow push running under every move.
Build keys by hand or with Cam:
    cam = Cam(1.0, (960, 540)).push(1.2, 1.35, (1400, 600)).pan(3.4, (700, 560)).pull(5.0, 1.0).keys
    add('n012', draw, cam=cam, cam_float=1)          # cam_float = gentle handheld breathing (0 = off)
Helpers: follow_speakers(...) pans to whoever talks, punch_on_beats(...) pushes in on a new prop at its beat time.
Rack focus lives in shots.wide(rack=...) (the set softens while the characters stay sharp)."""
import math

NOW = dict(z=1.0, fx=960.0, fy=540.0, t=0.0)   # camera + shot time of the frame being drawn (set by render; depth.py + live.py read it)
MOVE = 0.7          # default seconds per camera move
DRIFT = 0.03        # slow push under every keyed shot (owner rule: every shot moves)

def _smooth(u):
    """Ease-in-out with a tiny settle at the end (a real operator overshoots by a hair)."""
    u = min(max(u, 0.0), 1.0); s = u * u * u * (u * (u * 6 - 15) + 10)          # smootherstep
    return s + 0.035 * math.sin(math.pi * u) * u * u                              # +3.5 % bump, back to 1 at u=1

class Cam:
    """Fluent builder for camera keys. Times are shot-local seconds."""
    def __init__(self, zoom=1.0, at=(960, 540)): self.keys = [(0.0, zoom, tuple(at))]; self.z, self.at = zoom, tuple(at)
    def _k(self, t, z, at, move): self.z, self.at = z, tuple(at); self.keys.append((t, z, tuple(at), move)); return self
    def push(self, t, zoom, at=None, move=MOVE): return self._k(t, zoom, at or self.at, move)         # move in on something
    def pull(self, t, zoom=1.0, at=(960, 540), move=MOVE): return self._k(t, zoom, at, move)          # back out to the wide
    def pan(self, t, at, move=MOVE): return self._k(t, self.z, at, move)                              # same zoom, new subject
    def hold(self, t): return self._k(t, self.z, self.at, 0.01)

def _norm(keys):
    out = []
    for k in keys:
        t, z, at = k[0], k[1], k[2]; mv = k[3] if len(k) > 3 else MOVE; out.append((float(t), float(z), (float(at[0]), float(at[1])), max(float(mv), 1e-3)))
    out.sort(key=lambda k: k[0]); return out

def keyed(keys, t, dur, drift=DRIFT):
    """(zoom, (x, y)) at shot time t. Each key is reached AT its time; the move starts move_s earlier (never before the
    previous key), so a push timed to a beat lands on the beat."""
    ks = _norm(keys); z, (x, y) = ks[0][1], ks[0][2]
    for i in range(1, len(ks)):
        t1, z1, (x1, y1), mv = ks[i]; t0 = max(t1 - mv, ks[i - 1][0])
        if t >= t1: z, x, y = z1, x1, y1; continue
        if t > t0: u = _smooth((t - t0) / max(t1 - t0, 1e-3)); z, x, y = z + (z1 - z) * u, x + (x1 - x) * u, y + (y1 - y) * u
        break
    z *= 1 + drift * min(max(t / max(dur, 1e-3), 0), 1); return z, (x, y)

def handheld(t, amount=1.0, seed=0.0):
    """Gentle 'operator breathing': a few px of slow drift + a hair of roll. Deterministic (same frame = same offset)."""
    if not amount: return 0.0, 0.0, 0.0
    a = seed * 1.7
    dx = 3.2 * math.sin(t * .61 + a) + 1.6 * math.sin(t * 1.37 + a * 2.1)
    dy = 2.4 * math.sin(t * .47 + a * 1.3) + 1.1 * math.sin(t * 1.91 + a)
    r = .16 * math.sin(t * .33 + a * .7)
    return dx * amount, dy * amount, r * amount

def follow_speakers(turns, base_zoom=1.0, zoom=1.18, move=0.55, start=(960, 540)):
    """Camera that pans to whoever is talking. turns = [(t, (x, y)), ...] = when each speaker starts and where their
    head is (world px). Returns cam keys; the camera lands on the speaker just as they start."""
    keys = [(0.0, base_zoom, start)]
    for t, at in turns: keys.append((max(t, move), zoom, at, move))
    return keys

def punch_on_beats(beats, base=(1.0, (960, 540)), zoom_step=0.12, move=0.45, back=None):
    """Push in on each new prop as it appears. beats = [(t, (x, y)), ...]. back = time to pull out to the base framing."""
    z0, at0 = base; keys = [(0.0, z0, at0)]
    for i, (t, at) in enumerate(beats): keys.append((t + move * .5, z0 + zoom_step * (i + 1), at, move))
    if back is not None: keys.append((back, z0, at0, move * 1.6))
    return keys
