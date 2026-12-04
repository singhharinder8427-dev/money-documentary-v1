"""Foreground frame pieces (engine upgrade 3, Dec 2026): soft, out-of-focus objects right in front of the lens at the edge of
the picture, so a flat set reads like a real camera looking INTO a place. Dark night-navy silhouettes with a thin rim of
light, blurred - they fit both the night look and the flat-vector look and never steal attention.

Use: shots.wide(..., fore=[('plant', dict(side=-1)), ('rope', {})]) - drawn last (before overlay), at the 'fore' depth.
Keep to the edges: one or two pieces per shot, never over a face or a key prop. Effects run on the ABSOLUTE video clock.
Place presets (FORE_PRESETS) suggest pieces per kind of place."""
import math, skia
from engine.core import W, H, GOLD
from engine.kit import hx as _hx

INK, RIM = '#0A1126', '#3B5A92'

def _p(v, a=255, stroke=0):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(int('FF' + v.lstrip('#'), 16))); p.setAlphaf(a / 255)
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def _shape(c, path, rim_dx=0):
    if rim_dx: q = skia.Path(path); q.offset(rim_dx, 0); c.drawPath(q, _p(RIM, 200))
    c.drawPath(path, _p(INK))

def plant(c, t, side=-1, s=1.0):
    """Big leaves rising from a bottom corner, swaying a little."""
    x0 = 0 if side < 0 else W; d = 1 if side < 0 else -1
    for i in range(7):
        a = math.radians(8 + i * 10) + .03 * math.sin(t * .9 + i); L = (420 + 70 * (i % 3)) * s        # angle from vertical, leaning inward
        bx, by = x0 + d * (40 + i * 30) * s, H + 30; tx, ty = bx + d * math.sin(a) * L, by - math.cos(a) * L
        p = skia.Path(); p.moveTo(bx, by); p.quadTo(bx + d * 120 * s, (by + ty) / 2, tx, ty); p.quadTo(bx + d * 20 * s, (by + ty) / 2 + 40, bx + d * 34 * s, by); p.close()
        _shape(c, p, -d * 5)

def railing(c, t, y=1000, s=1.0):
    """A metal railing along the bottom of the picture (balconies, galleries, press pens)."""
    c.drawRect(skia.Rect(-20, y, W + 20, y + 26 * s), _p(INK)); c.drawLine(-20, y + 2, W + 20, y + 2, _p(RIM, 180, 4))
    for x in range(40, W, 260): c.drawRect(skia.Rect(x, y, x + 22 * s, H + 20), _p(INK))

def lamp(c, t, x=140, s=1.0):
    """A street-lamp pole very close to the lens, cutting the frame top to bottom; its head glows in brand gold."""
    c.drawRect(skia.Rect(x - 26 * s, -20, x + 26 * s, H + 20), _p(INK)); c.drawLine(x + 22 * s, -20, x + 22 * s, H + 20, _p(RIM, 160, 5))
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial((x, 40), 260 * s, [_hx(GOLD, 90), _hx(GOLD, 0)]))
    c.drawCircle(x, 40, 260 * s, g)

def monitor(c, t, side=1, s=1.0, glow=GOLD):
    """The back of a computer monitor in a bottom corner, its screen light spilling on the edge (offices, trading floors)."""
    w, h = 520 * s, 330 * s; x = W - w * .7 if side > 0 else -w * .3; y = H - h * .75
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), 18, 18)); _shape(c, p)
    e = x if side > 0 else x + w; c.drawLine(e, y + 14, e, y + h, _p(glow, 120 + 40 * math.sin(t * 3), 6))

def passerby(c, t, period=11.0, y=H + 140, s=1.7, offset=0.0, cross=1.3, d=1):
    """A person walking past right in front of the camera every `period` s: dark, soft, a little see-through, crossing in
    `cross` s (a quick pass, never a wall over the subject). d = 1 left-to-right, -1 right-to-left."""
    u = ((t + offset) % period) / cross
    if u > 1: return
    x = -320 + (W + 640) * u if d > 0 else W + 320 - (W + 640) * u; b = 10 * abs(math.sin(u * math.pi * 3))
    c.save(); c.translate(x, y - b); c.scale(s, s); c.saveLayer(None, _p(INK, 225))
    body = skia.Path(); body.moveTo(-150, 60); body.cubicTo(-150, -330, -110, -360, 0, -362); body.cubicTo(110, -360, 150, -330, 150, 60); body.close()
    _shape(c, body, 6); c.drawRect(skia.Rect(-34, -400, 34, -350), _p(INK))
    head = skia.Path(); head.addOval(skia.Rect(-78, -560, 78, -380)); _shape(c, head, 6); c.restore(); c.restore()

def rope(c, t, y=1010, s=1.0):
    """Gold stanchions with a sagging rope across the bottom (press areas, banks, museums, lines)."""
    xs = [-60, 640, 1280, 1980]
    for a, b in zip(xs, xs[1:]):
        p = skia.Path(); p.moveTo(a, y - 40 * s); p.quadTo((a + b) / 2, y + 40 * s, b, y - 40 * s); c.drawPath(p, _p('#5A1E24', 255, 18 * s))
    for x in xs: c.drawRect(skia.Rect(x - 14 * s, y - 70 * s, x + 14 * s, H + 20), _p(INK)); c.drawCircle(x, y - 74 * s, 22 * s, _p(GOLD, 230))

def mics(c, t, x=960, y=H + 40, n=4, s=1.0):
    """Press microphones rising from the bottom toward a speaker (press conferences, doorsteps)."""
    for i in range(n):
        a = math.radians(-90 + (i - (n - 1) / 2) * 9); L = (300 + 40 * (i % 2)) * s; bx = x + (i - (n - 1) / 2) * 90 * s
        tx, ty = bx + math.cos(a) * L, y + math.sin(a) * L
        c.drawLine(bx, y, tx, ty, _p(INK, 255, 16 * s)); c.drawOval(skia.Rect(tx - 30 * s, ty - 44 * s, tx + 30 * s, ty + 20 * s), _p(INK))
        c.drawRect(skia.Rect(tx - 30 * s, ty + 2 * s, tx + 30 * s, ty + 26 * s), _p(['#2B4A7A', '#7E1C24', GOLD, '#E9E9EE'][i % 4], 230))

def mullion(c, t, x=1820, s=1.0):
    """A window frame bar right at the lens (looking out through glass / into an office)."""
    c.drawRect(skia.Rect(x - 34 * s, -20, x + 34 * s, H + 20), _p(INK)); c.drawLine(x - 30 * s, -20, x - 30 * s, H + 20, _p(RIM, 150, 4))

FX = {f.__name__: f for f in (plant, railing, lamp, monitor, passerby, rope, mics, mullion)}
FORE_PRESETS = {   # suggestions per kind of place (pick one or two)
    'street': [('lamp', dict(x=120)), ('passerby', {})], 'office': [('plant', dict(side=-1)), ('monitor', dict(side=1))],
    'trading': [('monitor', dict(side=1)), ('monitor', dict(side=-1, s=.8))], 'press': [('mics', {}), ('rope', {})],
    'government': [('rope', {}), ('lamp', dict(x=1800))], 'window': [('mullion', {}), ('plant', dict(side=-1, s=.8))],
    'balcony': [('railing', {})]}
BLUR = 7.0

def draw(c, t, pieces, blur=BLUR):
    """Draw foreground pieces softly out of focus."""
    if not pieces: return
    p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kDecal)); c.saveLayer(None, p)
    for name, kw in pieces: FX[name](c, t, **kw)
    c.restore()
