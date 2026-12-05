"""Rough 2D company marks in each company's real brand colours (CLAUDE.md 3b): simplified shapes drawn fresh in code,
never a traced copy. Used on signs, screens, props and as chest badges on characters (kit spec chest='<company>').
Colours checked 24 Nov 2026 (videos/trillion-morning/sources.md):
  Anthropic  #141413 dark, #FAF9F5 ivory, #D97757 orange (Anthropic brand-guidelines file)
  OpenAI     black / white only (openai.com/brand: no added colours on the Blossom)
  Nasdaq     #0092BC Nasdaq Blue (PMS 313 C, brand-guideline summary)
  Prince Holding Group  crown: maroon #700E10, gold #B79561, navy #202F50; name grey #3D3E3C (colours sampled from the
             logo file on Wikipedia, 29 Nov 2026 - the company site is offline; videos/bitcoin-seizure/sources.md)
  Tesla      #E82127 Tesla red (the red widely listed for the Tesla 'T'; Tesla publishes no public brand sheet - videos/elon-trillionaire/sources.md)"""
import math, skia
from engine.kit import fp, ink

BRAND = {'anthropic': ('#141413', '#FAF9F5', '#D97757'), 'openai': ('#000000', '#FFFFFF'), 'nasdaq': ('#0092BC', '#FFFFFF'),
         'prince': ('#700E10', '#B79561', '#202F50', '#3D3E3C')}

def anthropic(c, x, y, r):
    """Dark roundel with a rough ivory 'A' + slash mark."""
    dk, iv, _ = BRAND['anthropic']; c.drawCircle(x, y, r, fp(dk)); w = r * .17; p = ink(w, iv)
    p.setStrokeCap(skia.Paint.kButt_Cap)
    c.drawLine(x - r * .55, y + r * .5, x - r * .12, y - r * .5, p); c.drawLine(x - r * .12, y - r * .5, x + r * .3, y + r * .5, p)
    c.drawLine(x + r * .2, y - r * .5, x + r * .62, y + r * .5, p)

def openai(c, x, y, r):
    """Black roundel with a rough white six-loop 'blossom' knot."""
    dk, wt = BRAND['openai']; c.drawCircle(x, y, r, fp(dk)); p = ink(r * .1, wt)
    for k in range(6):
        c.save(); c.translate(x, y); c.rotate(k * 60)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-r * .18, -r * .62, r * .18, r * .05), r * .18, r * .18), p); c.restore()

def nasdaq_n(c, x, y, h, col=None):
    """The rough Nasdaq 'N' mark (ref: MarketSite tower photo): two slanted parallelogram strokes in Nasdaq Blue, h = height."""
    bl = col or BRAND['nasdaq'][0]; w = h * .32
    for dx, a in ((-h * .3, 170), (h * .12, 255)):
        p = skia.Path(); p.moveTo(x + dx, y + h / 2); p.lineTo(x + dx + w, y + h / 2); p.lineTo(x + dx + w + h * .32, y - h / 2); p.lineTo(x + dx + h * .32, y - h / 2); p.close()
        c.drawPath(p, fp(bl, a))

def nasdaq(c, x, y, r):
    """Black roundel with the rough Nasdaq 'N' mark."""
    c.drawCircle(x, y, r, fp('#0B0D12')); nasdaq_n(c, x - r * .05, y, r * 1.1)

def prince_crown(c, x, y, h):
    """Rough Prince Group crown (h = height, centred on x, y): three pointed segments - maroon left, gold centre, navy right."""
    mr, gd, nv, _ = BRAND['prince']; w = h * 1.7; b = y + h * .45
    for pts, col in (([(-.5, .45), (-.5, -.2), (-.17, .1), (-.17, .45)], mr),
                     ([(-.17, .45), (-.17, .1), (0, -.55), (.17, .1), (.17, .45)], gd),
                     ([(.17, .45), (.17, .1), (.5, -.2), (.5, .45)], nv)):
        p = skia.Path(); p.moveTo(x + pts[0][0] * w, y + pts[0][1] * h)
        for px, py in pts[1:]: p.lineTo(x + px * w, y + py * h)
        p.close(); c.drawPath(p, fp(col))
    c.drawRect(skia.Rect(x - w * .5, b - h * .12, x + w * .5, b), fp(gd))   # band under the crown

def prince(c, x, y, r):
    """Ivory roundel with the rough three-colour Prince crown."""
    c.drawCircle(x, y, r, fp('#F4EFE2')); prince_crown(c, x, y + r * .05, r * .95)

def cn_flag(c, x, y, r):
    """China flag patch (national flag = colour exception): red, one big gold star (crew patch on the ship engineers)."""
    c.drawCircle(x, y, r, fp('#DE2910')); pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36); rr = r * (.55 if k % 2 == 0 else .22); pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.drawPath(p, fp('#FFDE00'))
def noaa(c, x, y, r):
    """Rough NOAA mark (drawn fresh, official colours from noaa.gov: dark blue #003087, light blue #0085CA, white):
    a circle, dark blue above / light blue below, split by a white gull-like swoosh."""
    c.drawCircle(x, y, r, fp('#0085CA')); c.save(); p = skia.Path(); p.addCircle(x, y, r); c.clipPath(p, doAntiAlias=True)
    c.drawRect(skia.Rect(x - r, y - r, x + r, y - r * .05), fp('#003087'))
    g = skia.Path(); g.moveTo(x - r, y + r * .1); g.quadTo(x - r * .3, y - r * .45, x + r * .1, y + r * .05); g.quadTo(x + r * .5, y - r * .5, x + r, y - r * .2)
    g.lineTo(x + r, y + r * .05); g.quadTo(x + r * .5, y - r * .2, x + r * .1, y + r * .3); g.quadTo(x - r * .3, y - r * .15, x - r, y + r * .35); g.close()
    c.drawPath(g, fp('#FFFFFF')); c.restore()

def tmc(c, x, y, r):
    """Rough TMC badge (real logo = black lowercase wordmark 'the metals company' with a long drop line from the 'l';
    metals.co, sampled 30 Nov 2026): black disc, white 'tmc' and the drop line."""
    c.drawCircle(x, y, r, fp('#0A0A0A')); f = skia.Font(_tmc_face(), r * .85)
    wt, wm = f.measureText('t'), f.measureText('mc'); gap = r * .16; x0 = x - (wt + gap + wm) / 2
    c.drawString('t', x0, y + r * .2, f, fp('#FFFFFF')); c.drawString('mc', x0 + wt + gap, y + r * .2, f, fp('#FFFFFF'))
    lx = x0 + wt + gap / 2; c.drawLine(lx, y - r * .55, lx, y + r * .7, ink(max(1.5, r * .07), '#FFFFFF'))   # the drop line, in its own gap

def tmc_wordmark(c, x, y, h, col='#0A0A0A'):
    """Rough TMC wordmark for signs / letterheads (x, y = left of the baseline of 'metals company'; h = letter height)."""
    f = skia.Font(_tmc_face(), h); c.drawString('the', x + f.measureText('meta') - f.measureText('th') * .1, y - h * .95, f, fp(col))
    c.drawString('metals company', x, y, f, fp(col)); lx = x + f.measureText('meta') + f.measureText('l') * .45
    c.drawLine(lx, y - h * 1.7, lx, y + h * .9, ink(max(2, h * .09), col))

_TF = []
def _tmc_face():
    if not _TF:
        from engine.core import F_LABEL2
        _TF.append(F_LABEL2)
    return _TF[0]

def isa(c, x, y, r):
    """ISA badge: dark blue disc with the rough emblem (scale + waves) - see sets_src.real_places_ocean.isa_emblem."""
    from engine.sets_src.real_places_ocean import isa_emblem
    c.drawCircle(x, y, r, fp('#1F3F7A')); isa_emblem(c, x, y, r * .8)

MARKS = {'anthropic': anthropic, 'openai': openai, 'nasdaq': nasdaq, 'prince': prince, 'cn_flag': cn_flag, 'noaa': noaa, 'tmc': tmc, 'isa': isa}

def tesla(c, x, y, r):
    """Tesla-red roundel with a rough white 'T': a slightly arched top bar with a gap under it, and a tapered stem (simplified, drawn fresh)."""
    c.drawCircle(x, y, r, fp('#E82127')); wt = fp('#FFFFFF')
    bar = skia.Path(); bar.moveTo(x - r * .72, y - r * .52); bar.quadTo(x, y - r * .78, x + r * .72, y - r * .52)
    bar.lineTo(x + r * .66, y - r * .38); bar.quadTo(x, y - r * .58, x - r * .66, y - r * .38); bar.close(); c.drawPath(bar, wt)
    st = skia.Path(); st.moveTo(x - r * .2, y - r * .42); st.lineTo(x + r * .2, y - r * .42); st.lineTo(x + r * .07, y + r * .72); st.lineTo(x - r * .07, y + r * .72); st.close()
    c.drawPath(st, wt)
MARKS['tesla'] = tesla

def badge(c, name, x, y, r=15):
    """Chest badge: the company mark with a thin white rim (reads on dark jackets)."""
    c.drawCircle(x, y, r + 2.5, fp('#F4EFE2')); MARKS[name](c, x, y, r)

if __name__ == '__main__':
    s = skia.Surface(300, 60); cv = s.getCanvas()
    for i, n in enumerate(MARKS): badge(cv, n, 30 + i * 70, 30, 22)
    assert s.makeImageSnapshot().toarray()[..., 3].sum() > 0; print('logos self-check ok:', ', '.join(MARKS))
