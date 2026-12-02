"""End-screen variants (10 s, owner 1 Dec 2026) in the flat-vector look. Slots stay EMPTY: YouTube Studio places the real
'watch next' video (ONE 16:9 frame, left) and the subscribe button (right) on top - owner's format, 1 Dec 2026. Run: python end_screens.py -> previews/end_<n>.png"""
import sys, math, pathlib, random
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import W, H, R, P, hx, poly, rr, rect, text, font, label, grad, vignette, shadow, sp, act, CAST, ROLES, revolving_door, water_tower, receipt
from assets_preview2 import cloud, bird
import bglife as B
OUT = HERE / 'previews'
SLOTS = ((130, 300, 1090, 840),)   # ONE 16:9 'watch next' frame (960 x 540), left
SUB = (1490, 570, 150)              # subscribe circle, right
def save(s, n): s.makeImageSnapshot().save(str(OUT / f'end_{n}.png'), skia.kPNG); print('saved end', n)
def slots(c, r, style='glow', t=2.0):
    for i, (x0, y0, x1, y1) in enumerate(SLOTS):
        if style == 'glow': r.glow((x0 + x1) / 2, (y0 + y1) / 2, 420, '#FFC060', 50)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 18, 18), P('#0B1230', a=150))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 18, 18), P('#FCA311' if style != 'tv' else '#2B2E3A', stroke=8))
        text(c, 'WATCH NEXT', (x0 + x1) / 2, y0 - 24, font('BarlowCondensed-Bold.ttf', 44), '#FFFFFF', 'center')
    x, y, rad = SUB; c.drawCircle(x, y, rad + 12, P('#FCA311', stroke=10)); text(c, 'SUBSCRIBE', x, y + rad + 70, font('AlfaSlabOne-Regular.ttf', 44), '#FCA311', 'center')
def e1(): s = skia.Surface(W, H); draw_a(s.getCanvas(), 2.0); label(s.getCanvas(), 'END A  -  TREASURY NIGHT (door keeps turning)'); save(s, 1)
def draw_a(c, t):   # A: Treasury at night continues, door still turning (LOCKED end screen, owner 1 Dec 2026)
    r = R(c, 'vector'); rnd = random.Random(1)
    grad(c, skia.Rect(0, 0, W, H), ['#0B1230', '#2A2860', '#4A3A78'], [0, .6, 1])
    for _ in range(90): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 280), rnd.uniform(.8, 2.2), P('#FFFFFF', a=rnd.randint(80, 220)))
    r.fill(rect(0, 760, W, H), '#262A44', depth=0); revolving_door(r, 1490, 1060, .55, t * .8); water_tower(r, 1830, 1060, .42, .9, '$40T')
    B.lamp_post(r, 120, 1060, .8, t, style='classic'); B.lamp_post(r, 1200, 1060, .8, t, style='classic')
    c.drawRect(skia.Rect(0, 0, W, H), P('#0B1230', a=90)); slots(c, r, 'glow', t)
    text(c, "WHO'S STILL LENDING?", 960, 150, font('AlfaSlabOne-Regular.ttf', 64), '#F3EEE2', 'center')
def e2():   # B: sunny street, saver and official point at the slots
    t = 2.0; s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, H), ['#5FB0F0', '#CFE8FA']); r.glow(1760, 110, 180, '#FFF2C8', 140); c.drawCircle(1760, 110, 46, P('#FFF8E0'))
    for (x, y, sc) in ((300, 110, .7), (1250, 80, .55)): cloud(r, x + 10 * t, y, sc)
    for i in range(5): bird(c, 820 + i * 30, 120 + abs(i - 2) * 10, .7, .6)
    grad(c, skia.Rect(0, 980, W, H), ['#C9C4BC', '#A8A39A'])
    slots(c, r, 'clean', t)
    act(ROLES['SAVER'][0], 1800, 1060, .5, ('point', 'down'), face=-.3, rim='#FFFFFF', mouth='smile').draw(c, 1.0)
    act(ROLES['OFFICIAL'][0], 1180, 1060, .5, ('down', 'point'), face=.3, rim='#FFFFFF', mouth='smile').draw(c, 1.0)
    B.balloons(r, 1880, 760, .8, t, n=4)
    text(c, 'THANKS FOR WATCHING', 960, 150, font('AlfaSlabOne-Regular.ttf', 60), '#14213D', 'center')
    label(c, 'END B  -  SUNNY DAY (characters point at subscribe)'); save(s, 2)
def e3():   # C: two TVs in the living room + grocery receipt payoff
    t = 2.0; s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 880), ['#4A3E6E', '#2E2A52'])
    for x in range(0, W, 60): c.drawLine(x, 0, x, 880, P('#3E3462', stroke=2, a=120))
    grad(c, skia.Rect(0, 880, W, H), ['#8A5E3A', '#5A3A24'])
    for (x0, y0, x1, y1) in SLOTS: r.fill(rr(x0 - 22, y0 - 22, x1 + 22, y1 + 22, 14), '#121218', depth=1.2); r.glow((x0 + x1) / 2, (y0 + y1) / 2, 380, '#4FA3FF', 50)
    slots(c, r, 'tv', t); B.cat(r, 1300, 1010, .9, t); B.plant(r, 1800, 1060, 1.0, t); B.ceiling_fan(r, 960, 40, .8, t)
    receipt(r, 1760, 300, 260, .5)
    text(c, 'KEEP WATCHING', 960, 150, font('AlfaSlabOne-Regular.ttf', 60), '#F3EEE2', 'center')
    label(c, 'END C  -  LIVING ROOM (the TV = the next video)'); save(s, 3)
if __name__ == '__main__': e1(); e2(); e3()
