"""Brand vignette (LOCKED by the owner, 3 Dec 2026) for the flat-vector illustration look.
The BACKGROUND only - the set's base picture, its living background and its foreground pieces (desks, tables) - fades into
brand navy at the edges around the subject, with a soft touch of brand gold light behind the subject. Characters, paper props,
cards, counters, tags, captions and every graphic stay untouched on top (owner: "only give the touch to the background").
It replaces the old black full-frame vignette on flat sets. Wired into shots.wide / shots.closeup for every 'flat/*' set.
Preview: experiments/asset-showcase/still8_1..5.png (showcase8.py)."""
import skia
from engine.core import W, H
from engine.core import GOLD as BRAND_GOLD  # theme colours (owner, 4 Dec 2026)

ON = True                                   # a video may set brandvig.ON = False to get the old look back
STRENGTH, INNER, GOLD = .78, .30, .18       # navy at the far edge, clear zone around the subject, gold glow
NAVY, GLOW = '#0B1230', BRAND_GOLD

def _c(h, a): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(a))

def wants(set_name):
    return ON and str(set_name).startswith('flat/')

def subject_of(actors, default=(960, 560)):
    """Focus point = the middle of the characters' upper bodies (Actor x, y = feet); the screen centre when nobody is there."""
    acts = [a for a in actors if hasattr(a, 'x') and hasattr(a, 'y')]
    if not acts: return default
    return (sum(a.x for a in acts) / len(acts), sum(a.y - 400 * getattr(a, 's', 1.0) for a in acts) / len(acts))

def paint(c, fx, fy, atop=True):
    """Navy edges + gold touch. atop=True: only onto what is already in the current layer (use inside a saveLayer)."""
    mode = skia.BlendMode.kSrcATop if atop else skia.BlendMode.kSrcOver
    p = skia.Paint(Shader=skia.GradientShader.MakeRadial((fx, fy), W * .78, [_c(NAVY, 0), _c(NAVY, 0), _c(NAVY, 255 * STRENGTH)], [0, INNER, 1]))
    p.setBlendMode(mode); c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), p)
    g = skia.Paint(Shader=skia.GradientShader.MakeRadial((fx, fy), W * .34, [_c(GLOW, 255 * GOLD), _c(GLOW, 0)]))
    g.setBlendMode(mode if atop else skia.BlendMode.kScreen); c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), g)

def layer(c, img, fx, fy, extra=None):
    """Draw one background layer (set base or foreground picture, + extra(c) e.g. the living background) with the
    brand vignette on its own pixels only."""
    c.saveLayer(); c.drawImage(img, 0, 0)
    if extra: extra(c)
    paint(c, fx, fy); c.restore()

if __name__ == '__main__':   # self-check: the vignette darkens the background layer but never a sprite drawn after it
    s = skia.Surface(W, H); c = s.getCanvas()
    bg = skia.Surface(W, H); bg.getCanvas().clear(skia.Color(200, 200, 200)); bimg = bg.makeImageSnapshot()
    layer(c, bimg, 960, 540); c.drawRect(skia.Rect(0, 0, 40, 40), skia.Paint(Color=skia.Color(255, 255, 255)))
    a = s.makeImageSnapshot().toarray()
    assert tuple(a[20, 20, :3]) == (255, 255, 255), a[20, 20]          # sprite on top untouched
    assert a[540, 960, :3].mean() - a[1070, 1900, :3].mean() > 50   # edges darker than the clear centre
    print('brandvig self-check ok')
