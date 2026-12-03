"""Showcase v8 (owner, 3 Dec 2026): the still6 scenes with a BRAND vignette - the edges fall into our deep navy (not black),
centred on the subject so the eye goes there, plus a soft touch of brand gold light behind the subject.
Writes still8_1..5.png (with) next to still6_1..5.png (old weak black vignette not applied there)."""
import sys, pathlib, skia
OUT = pathlib.Path(__file__).parent; sys.path.insert(0, str(OUT))
import showcase6 as S6
from engine.sets import get_set
W, H = 1920, 1080

def hx(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def brand_vignette(c, fx, fy, strength=.78, inner=.30, gold=.18, navy='#0B1230', glow='#FCA311', blend=skia.BlendMode.kSrcOver):
    """Edges fade into brand navy around the subject (fx, fy); a faint brand-gold light sits behind the subject.
    BACKGROUND ONLY (owner, 3 Dec 2026): drawn on the set's own layers, never over characters, cards, counters or labels."""
    r = W * .78
    p = skia.Paint(Shader=skia.GradientShader.MakeRadial((fx, fy), r, [hx(navy, 0), hx(navy, 0), hx(navy, int(255 * strength))], [0, inner, 1]))
    p.setBlendMode(blend); c.drawRect(skia.Rect(0, 0, W, H), p)
    g = skia.Paint(Shader=skia.GradientShader.MakeRadial((fx, fy), W * .34, [hx(glow, int(255 * gold)), hx(glow, 0)]))
    g.setBlendMode(skia.BlendMode.kScreen if blend == skia.BlendMode.kSrcOver else blend); c.drawRect(skia.Rect(0, 0, W, H), g)

def bg_layer(c, img, fx, fy):
    """One set layer (base or foreground) with the brand vignette applied to its own pixels only."""
    c.saveLayer(); c.drawImage(img, 0, 0); brand_vignette(c, fx, fy, blend=skia.BlendMode.kSrcATop); c.restore()

FOCUS = {1: (880, 560), 2: (900, 600), 3: (820, 580), 4: (860, 580), 5: (860, 560)}   # between the character and their paper prop
def scene(set_name, actors, props, n, hud=(), back=()):
    s = skia.Surface(W, H); c = s.getCanvas(); st = get_set(set_name); fx, fy = FOCUS[n]
    bg_layer(c, st.base, fx, fy)                                   # background: vignette + gold touch
    for a in back: a.draw(c, 1.0)
    if st.fg is not None: bg_layer(c, st.fg, fx, fy)               # desks / tables in front: also background
    for a in actors: a.draw(c, 1.0)                                # characters, cards, counters, labels: untouched
    for f in props: f(c)
    for f in hud: f(c)
    s.makeImageSnapshot().save(str(OUT / f'still8_{n}.png'), skia.kPNG); print('still8', n)
S6.scene = scene
S6.w.icon = lambda *a, **k: None   # no 3D icons where they aren't needed (owner, 3 Dec 2026)
_tag = S6.w.tag; S6.w.tag = lambda c, s, *a, **k: None if s in ('RECORD', 'TAXPAYERS') else _tag(c, s, *a, **k)   # these labelled the icons

if __name__ == '__main__':
    S6.s1(); S6.s2(); S6.s3(); S6.s4(); S6.s5()
