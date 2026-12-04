"""Props for "The $15 Billion Bitcoin Seizure" (29 Nov 2026) - LOCKED by the owner 29 Nov 2026. Brand style: flat shapes, one ink outline,
gold = money (bitcoin coins are gold, owner 29 Nov), orange = losses only. All draw at (x, y) centre, scale s; u / *_k = 0..1 animation."""
import math
from engine.kit import rect, poly, circ, line, label, fp, ink, skia, ease_out, lerp
from engine.core import NAVY, GOLD, WHITE, ORANGE, F_TITLE, F_TYPE, F_LABEL
from engine.core import GOLD_DEEP  # theme colours (owner, 4 Dec 2026)

STEEL = '#8E96A3'

def btc_coin(c, x, y, r, rot=0.0):
    """Gold coin with a rough bitcoin 'B' (two strokes through it), drawn fresh."""
    c.save(); c.translate(x, y); c.scale(max(.15, abs(math.cos(rot))), 1)
    circ(c, 0, 0, r, GOLD, max(2, r * .09)); circ(c, 0, 0, r * .78, None, max(1.5, r * .05), v=GOLD_DEEP)
    label(c, 'B', 0, r * .36, r * 1.05, NAVY, font=F_TITLE, align='center', skew=0)
    for dx in (-r * .12, r * .14): c.drawLine(dx, -r * .62, dx, r * .62, ink(max(2, r * .09), NAVY))
    c.restore()

def wallet(c, x, y, s=1.0, t=0.0, drain=0.0, lock=0.0, addr='bc1q...lubian', coins=True):
    """Bitcoin wallet widget: a vault card with an address strip; drain 0..1 pours coins out (count falls), lock 0..1 swings a gold padlock shut."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -300, -190, 300, 190, '#1B2A52', 6, r=24); rect(c, -270, -160, 270, -100, '#0D1630', 4, r=10)
    label(c, addr, 0, -118, 34, '#9FB3DE', font=F_TYPE, align='center', skew=0)
    n = int(round(12 * (1 - ease_out(drain))))
    for k in range(n): btc_coin(c, -200 + (k % 6) * 80, -20 + (k // 6) * 90, 34)
    if coins and 0 < drain < 1:                                                    # coins pouring out of the right side
        for k in range(8):
            p = (t * 1.6 + k / 8) % 1; btc_coin(c, 300 + p * 260, -40 + p * p * 300 + (k % 3) * 20, 26, rot=t * 6 + k)
    if lock > 0:
        k = ease_out(lock); c.save(); c.translate(0, lerp(-60, 0, k))
        rect(c, -70, 60, 70, 170, GOLD, 6, r=14); c.drawArc(skia.Rect(-46, -10, 46, 110), 180, 180, False, ink(16, GOLD)); c.drawArc(skia.Rect(-46, -10, 46, 110), 180, 180, False, ink(4))
        circ(c, 0, 110, 14, NAVY, 3); c.restore()
    c.restore()

def address_match(c, x, y, s=1.0, u=1.0, a='bc1q...7x9k', b='bc1q...7x9k', tag='SAME COINS'):
    """Two address strips slide together from left and right; when they meet (u=1) they glow gold and a tag pops."""
    k = ease_out(u); c.save(); c.translate(x, y); c.scale(s, s)
    for sy, txt_, dx in ((-1, a, -1), (1, b, 1)):
        ox = dx * lerp(520, 0, k); rect(c, -330 + ox, sy * 70 - 44, 330 + ox, sy * 70 + 44, GOLD if u >= 1 else '#1B2A52', 5, r=12)
        label(c, txt_, ox, sy * 70 + 14, 42, NAVY if u >= 1 else '#9FB3DE', font=F_TYPE, align='center', skew=0)
    if u >= 1: label(c, tag, 0, 210, 64, GOLD, font=F_TITLE, align='center', skew=0, stroke=10)
    c.restore()

def golden_key(c, x, y, s=1.0, rot=-20, glint=0.0):
    """The running motif: a big gold key; glint 0..1 runs a white shine along it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    circ(c, -150, 0, 70, GOLD, 6); circ(c, -150, 0, 30, '#F4EFE2', 5)
    rect(c, -86, -18, 170, 18, GOLD, 6); rect(c, 110, 18, 134, 62, GOLD, 5); rect(c, 146, 18, 170, 48, GOLD, 5)
    if glint > 0: gx = lerp(-200, 180, glint); c.drawLine(gx, -40, gx + 30, 40, ink(10, WHITE, int(200 * math.sin(math.pi * glint))))
    c.restore()

def watch(c, x, y, s=1.0, t=0.0):
    """Luxury watch: gold case, navy dial, moving second hand, strap."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -44, -170, 44, -80, '#2A2E36', 5, r=10); rect(c, -44, 80, 44, 170, '#2A2E36', 5, r=10)
    circ(c, 0, 0, 100, GOLD, 7); circ(c, 0, 0, 80, NAVY, 5)
    for k in range(12): a = math.radians(k * 30); c.drawLine(68 * math.cos(a), 68 * math.sin(a), 78 * math.cos(a), 78 * math.sin(a), ink(4, GOLD))
    line(c, 0, 0, 0, -50, 6, GOLD); line(c, 0, 0, 36, 10, 6, GOLD); a = math.radians(t * 36 - 90); line(c, 0, 0, 70 * math.cos(a), 70 * math.sin(a), 2, WHITE)
    rect(c, 98, -14, 118, 14, GOLD, 4, r=4); c.restore()

def yacht(c, x, y, s=1.0, t=0.0):
    """White motor yacht on navy water, gentle bob, lit portholes."""
    c.save(); c.translate(x, y + math.sin(t * 2) * 6); c.scale(s, s)
    poly(c, [(-300, 0), (300, 0), (240, 80), (-250, 80)], '#F4F2EC', 6)
    poly(c, [(-180, 0), (-140, -70), (160, -70), (220, 0)], '#E8E6DF', 5); poly(c, [(-80, -70), (-50, -120), (100, -120), (130, -70)], '#DCDAD2', 5)
    rect(c, -130, -55, 150, -20, '#2A3A55', 3, r=6)
    for k in range(6): circ(c, -200 + k * 80, 40, 9, '#FFD27A', 2)
    line(c, -300, 6, 300, 6, 4, GOLD); c.restore()
    for k in range(5): c.drawLine(x - 380 * s + k * 160 * s, y + 92 * s, x - 300 * s + k * 160 * s, y + 92 * s, ink(4, '#9FB3DE'))

def jet(c, x, y, s=1.0, rot=-6):
    """Private jet in flight: slim white fuselage, swept wings, rear engines, gold cheat line, windows."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-200, 70), (-60, 6), (40, 6), (-120, 70)], '#D9DCE2', 5)                                   # far wing hint
    p = skia.Path(); p.moveTo(-320, -10); p.cubicTo(-300, -40, 200, -40, 300, -10); p.cubicTo(320, 0, 320, 10, 300, 16); p.lineTo(-320, 16); p.close()
    c.drawPath(p, fp('#F4F2EC')); c.drawPath(p, ink(6))
    poly(c, [(-290, -18), (-340, -120), (-300, -120), (-230, -24)], '#F4F2EC', 5)                        # tail fin
    rect(c, -250, -36, -170, -8, '#C9CDD4', 4, r=12)                                                       # rear engine
    poly(c, [(-60, 8), (60, 8), (-40, -110), (-80, -110)], '#E8E6DF', 5)                                   # near wing
    line(c, -300, 4, 290, 4, 4, GOLD)
    for k in range(7): rect(c, -120 + k * 44, -22, -100 + k * 44, -10, '#2A3A55', 2, r=4)
    c.restore()

def painting(c, x, y, s=1.0, rot=0.0):
    """Invented cubist-style painting in a gold frame (NOT a copy of any real artwork): angular face planes, one eye, guitar curve."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -230, -290, 230, 290, GOLD, 8); rect(c, -195, -255, 195, 255, '#E9DFC8', 5)
    for pts, cl in (([(-195, -255), (40, -255), (-60, 40), (-195, 0)], '#3D5A80'), ([(40, -255), (195, -255), (195, 60), (-60, 40)], '#C9A66B'),
                    ([(-195, 0), (-60, 40), (-20, 255), (-195, 255)], '#7A3B2E'), ([(-60, 40), (195, 60), (195, 255), (-20, 255)], '#E3C27A')):
        poly(c, pts, cl, 4)
    poly(c, [(-40, -150), (70, -170), (90, -20), (-20, 10)], '#F1D9B5', 5)                                 # face plane
    circ(c, 30, -100, 18, WHITE, 3); circ(c, 32, -98, 7, NAVY, 0); line(c, 60, -60, 40, -10, 4)
    c.drawArc(skia.Rect(-150, 80, 30, 230), 200, 220, False, ink(8))                                       # guitar curve
    c.restore()

def gavel(c, x, y, s=1.0, slam=0.0):
    """Wooden gavel + sound block; slam 0..1 swings it down (hit at 1)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -90, 40, 90, 80, '#7A4E2E', 5, r=10)
    c.save(); c.translate(60, 20); c.rotate(lerp(-55, 0, ease_out(slam)))
    rect(c, -200, -10, 0, 10, '#9A6A3E', 5, r=6); rect(c, -60, -50, 20, 50, '#7A4E2E', 6, r=12); rect(c, -40, -50, -26, 50, GOLD, 0)
    c.restore()
    if slam >= 1:
        for k in range(5): a = math.radians(200 + k * 35); c.drawLine(70 * math.cos(a), 40 + 70 * math.sin(a), 110 * math.cos(a), 40 + 110 * math.sin(a), ink(5, GOLD))
    c.restore()

if __name__ == '__main__':
    surf = skia.Surface(400, 300); cv = surf.getCanvas()
    for f in (lambda: btc_coin(cv, 50, 50, 30), lambda: wallet(cv, 200, 150, .3, t=1, drain=.5, lock=1), lambda: address_match(cv, 200, 150, .3),
              lambda: golden_key(cv, 200, 150, .5, glint=.5), lambda: watch(cv, 200, 150, .5, t=3), lambda: yacht(cv, 200, 150, .4, t=1),
              lambda: jet(cv, 200, 150, .4), lambda: painting(cv, 200, 150, .4), lambda: gavel(cv, 200, 150, .5, slam=1)): f()
    assert surf.makeImageSnapshot().toarray()[..., 3].sum() > 0; print('props_btc self-check ok')
