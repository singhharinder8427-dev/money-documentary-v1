"""Depth that follows the camera (engine upgrade 3, Dec 2026). Replaces the old sideways drift (which doubled the picture at
scene joins): layers only move when the CAMERA moves (engine/camera.py keys), so a still camera = a still picture and joins
stay clean. When the camera pans or pushes, the far room moves and zooms a little less than the characters, near props move
a little more, and foreground pieces close to the lens move most - a real 3D feel from flat layers.

Use: shots.wide(..., depth=True) (default depths below) or depth=dict(far=.06, near=-.12, fore=-.35)."""
import contextlib
from engine import camera as CM

DEPTHS = dict(far=.06, near=-.12, fore=-.35)     # far kept small: the set picture includes the ground under the feet (no sliding); >0 = farther than the characters (moves less), <0 = nearer (moves more)
OVERSCAN = .02                                   # the far layer is drawn 2 % larger so its edges never show

@contextlib.contextmanager
def layer(c, k, over=0.0):
    """Draw inside this with-block at depth k (0 = character plane, no change)."""
    if not k: yield; return
    z, fx, fy = CM.NOW['z'], CM.NOW['fx'], CM.NOW['fy']; dx, dy = fx - 960, fy - 540
    sc = z ** (-k) * (1 + over * min(1.0, max(z - 1, 0) / .3))   # overscan only while zoomed in: at zoom 1 the set sits exactly as drawn
    c.save(); c.translate(fx, fy); c.scale(sc, sc); c.translate(-fx, -fy); c.translate(dx * k, dy * k)
    try: yield
    finally: c.restore()

def depths(spec):
    if not spec: return None
    d = dict(DEPTHS)
    if isinstance(spec, dict): d.update(spec)
    return d
