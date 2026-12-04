"""Batch 4 preview - background life (flat-vector, moving). 1 street life  2 people + vehicles  3 rooftops + sky
4 nature + seasons (autumn park, winter snow, summer pond, night fireflies)  5 indoor life  6 motion check (same street at t = 0 / 1.5 / 3 s)
Run: python videos/national-debt/assets_preview4.py [n ...] -> previews/b4_<n>.png"""
import sys, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import W, H, R, P, hx, poly, rr, rect, text, font, label, grad, vignette, shadow, sp, act, CAST, ROLES
from assets_preview2 import cloud, bird
import bglife as B
from engine.core import OBJ_AMBER_9A7A30, OBJ_AMBER_C9A04A, OBJ_AMBER_F39A3A, WARM_YELLOW  # theme colours (owner, 4 Dec 2026)
OUT = HERE / 'previews'
def save(s, n): s.makeImageSnapshot().save(str(OUT / f'b4_{n}.png'), skia.kPNG); print('saved b4', n)
def tag(c, x, y, t): text(c, t, x, y, font('BarlowCondensed-Bold.ttf', 22), '#FFFFFF', 'center')
def pill(c, x, y, t):
    f = font('BarlowCondensed-Bold.ttf', 22); w = f.measureText(t) + 20; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - 22, x + w / 2, y + 6), 8, 8), P('#000000', a=140)); text(c, t, x, y, f, '#FFFFFF', 'center')
def day_sky(c, r, top='#5FB0F0', bot='#CFE8FA', y1=700):
    grad(c, skia.Rect(0, 0, W, y1), [top, bot])
def street_base(c, r, y=860):
    grad(c, skia.Rect(0, y - 40, W, y + 30), ['#C9C4BC', '#A8A39A']); grad(c, skia.Rect(0, y + 30, W, H), ['#5A5E6E', '#3E4250'])
    for x in range(0, W, 240): c.drawRect(skia.Rect(x + 40, y + 120, x + 170, y + 130), P(WARM_YELLOW))

def street(t=2.0, labels=True):
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); day_sky(c, r)
    for (x, y, sc) in ((300, 120, .8), (1200, 90, .6)): cloud(r, x + 20 * t, y, sc)
    for i, (x0, x1, col) in enumerate(((0, 520, '#E9D3B0'), (540, 1100, '#B85C3A'), (1120, 1920, '#D9CFC0'))):
        r.fill(rect(x0, 360, x1, 820), col, col, 1)
        for wx in range(x0 + 30, x1 - 60, 100):
            for wy in (400, 500): r.fill(rect(wx, wy, wx + 60, wy + 60), '#CFE6F6', '#8DB2D2', 0)
    r.fill(rect(560, 620, 1080, 820), '#BFE0F5', '#7FA8CC', 0); text(c, 'BARBER', 820, 600, font('AlfaSlabOne-Regular.ttf', 34), '#F3EEE2', 'center')
    street_base(c, r)
    pts = B.utility_pole(r, 250, 840, 1.0); pts2 = B.utility_pole(r, 1450, 840, 1.0)
    B.wires(c, pts[0], pts2[0], 50, t); w2 = B.wires(c, pts[1], pts2[1], 50, t); B.wires(c, pts[2], pts2[2], 40, t)
    m = skia.PathMeasure(w2, False)
    for k, f in enumerate((.3, .36, .6)): pos, _ = m.getPosTan(m.getLength() * f); B.bird_on_wire(c, pos.x(), pos.y(), 1.0, t, k)
    B.barber_pole(r, 545, 820, 1.0, t); B.lamp_post(r, 470, 860, 1.0, t, lit=False); B.lamp_post(r, 1700, 860, 1.0, t, lit=False, style='classic')
    B.traffic_light(r, 1300, 860, 1.0, t); B.bus_stop(r, 350, 870, 1.0); B.bench(r, 900, 870, 1.0)
    B.hydrant(r, 700, 870); B.mailbox(r, 1520, 870); B.news_box(r, 1600, 870); B.trash_can(r, 1820, 870); B.food_cart(r, 1120, 900, .8, t)
    if labels:
        for (x, y, l) in ((250, 400, 'ELECTRIC POLE + WIRES + BIRDS'), (430, 520, 'LAMP POST'), (560, 660, 'BARBER POLE (spins)'), (1300, 460, 'TRAFFIC LIGHT (cycles)'),
                          (350, 600, 'BUS STOP'), (900, 760, 'BENCH'), (700, 780, 'HYDRANT'), (1560, 740, 'MAILBOX + NEWS BOX'), (1120, 640, 'FOOD CART (steam)'), (1700, 440, 'CLASSIC LAMP')):
            pill(c, x, y, l)
    return s
def b1(): s = street(); label(s.getCanvas(), '1  STREET LIFE  (all pieces move slightly)'); save(s, 1)

def b2():
    t = 2.0; s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); day_sky(c, r, '#8CC8F4', '#FFE8C8')
    for i in range(6): r.fill(rect(i * 330, 380, i * 330 + 320, 760), ['#E9D3B0', '#C9B8A0', '#D9CFC0'][i % 3], '#B4A894', .8)
    street_base(c, r, 780)
    for k, (who, x0, sc, d, arms) in enumerate([('saver', 150, .42, 1, ('down', 'phone')), ('analyst', 860, .44, -1, ('down', 'hold')), ('reporter2', 980, .42, 1, ('down', 'down')),
                                                ('banker', 1650, .44, -1, ('down', 'down'))]):
        spec = ROLES['SAVER'][0] if who == 'saver' else CAST[who]; B.walker(c, who, x0, 770, sc, t, 60, d, spec=spec, arms=arms, phase=k)
    xj = B.walker(c, 'grad', 1500, 790, .44, t, 140, 1, arms=('push', 'push'), phase=1.3)   # jogger
    xd = B.walker(c, 'retiree', 1000, 790, .44, t, 45, -1, arms=('push', 'down')); B.dog(r, xd - 90, 790, .9, t); c.drawLine(xd - 40, 790 - .44 * 300, xd - 70, 790 - 50, P('#C0392B', stroke=2))
    xk = B.walker(c, 'investor', 380, 790, .34, t, 50, 1, arms=('down', 'cheer')); B.balloons(r, xk - 40, 790 - .34 * 548, .8, t)
    B.cyclist(r, 1150 + 50 * t, 870, .9, t)
    B.vehicle(r, 300, 1000, .9, 'taxi', face=1, t=t); B.vehicle(r, 900, 1010, .8, 'bus', face=-1, t=t); B.vehicle(r, 1500, 1010, .8, 'truck', face=1, t=t); B.vehicle(r, 1820, 950, .9, 'scooter', face=-1, t=t)
    for (x, y, l) in ((270, 420, 'WALKERS (both ways)'), (1780, 470, 'JOGGER'), (900, 520, 'DOG WALKER'), (480, 330, 'KID + BALLOONS'), (1250, 690, 'CYCLIST (wheels spin)'),
                      (300, 880, 'TAXI'), (900, 760, 'SCHOOL BUS'), (1500, 760, 'DELIVERY TRUCK'), (1800, 820, 'SCOOTER')):
        pill(c, x, y, l)
    label(c, '2  PEOPLE + VEHICLES  (walk cycles, spinning wheels)'); save(s, 2)

def b3():
    t = 2.0; s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); day_sky(c, r, '#4FA8F0', '#FFE6C0', H)
    for (x, y, sc) in ((300, 160, .8), (1500, 130, .7)): cloud(r, x + 15 * t, y, sc)
    B.hot_air_balloon(r, 1500, 300, .9, t); B.blimp(r, 700, 180, .8, t); B.helicopter(r, 1150, 420, .9, t); B.banner_plane(r, 1000, 340, .9, t, 'SALE! 50% OFF', speed=0)
    B.kite(r, 300, 360, 1.0, t, anchor=(260, 760)); B.kite(r, 420, 300, .8, t, '#4FA3FF', anchor=(260, 760))
    B.balloons(r, 760, 700, 1.0, t, n=5)
    for i in range(6): bird(c, 1000 + i * 34 + 20 * t, 560 + abs(i - 2.5) * 12, .8, .5 + (i % 3) * .3)
    # rooftop strip
    r.fill(rect(0, 760, W, H), '#8A6E5A', '#5A4638', 1); r.fill(rect(0, 750, W, 770), '#6E5646', depth=0)
    B.chimney(r, 160, 760, 1.0, t); B.chimney(r, 620, 760, .9, t); B.roof_tank(r, 980, 760, 1.0); B.antenna(c, 1300, 760, 1.0, t); B.dish(r, 1460, 760, 1.0)
    for k, x in enumerate((1600, 1660, 1740)): B.pigeon(c, x, 760, 1.2, t, k)
    for (x, y, l) in ((1500, 110, 'HOT-AIR BALLOON'), (700, 300, 'BLIMP'), (1150, 520, 'HELICOPTER (rotor)'), (560, 300, 'BANNER PLANE'), (350, 200, 'KITES'),
                      (760, 470, 'PARTY BALLOONS'), (160, 520, 'CHIMNEY SMOKE'), (980, 520, 'WATER TANK'), (1300, 560, 'ANTENNA (blink)'), (1680, 700, 'PIGEONS (peck)')):
        pill(c, x, y, l)
    label(c, '3  ROOFTOPS + SKY'); save(s, 3)

def b4():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); t = 2.0
    panels = [('AUTUMN PARK  (falling leaves)', 'autumn'), ('WINTER  (snowfall)', 'winter'), ('SUMMER POND  (ducks, fountain, butterflies)', 'summer'), ('SUMMER NIGHT  (fireflies)', 'night')]
    for i, (name, kind) in enumerate(panels):
        x0, y0 = (i % 2) * 960, (i // 2) * 540; sub = skia.Surface(960, 540); sc_ = sub.getCanvas(); rr_ = R(sc_, 'vector')
        if kind == 'night': grad(sc_, skia.Rect(0, 0, 960, 540), ['#0B1230', '#2A2860', '#1E3A2E'])
        elif kind == 'winter': grad(sc_, skia.Rect(0, 0, 960, 540), ['#A8B4CC', '#E6ECF6'])
        elif kind == 'autumn': grad(sc_, skia.Rect(0, 0, 960, 540), ['#F7C08A', '#FFE8C8'])
        else: grad(sc_, skia.Rect(0, 0, 960, 540), ['#6FBCF2', '#DDF0FC'])
        gcol = {'autumn': (OBJ_AMBER_C9A04A, OBJ_AMBER_9A7A30), 'winter': ('#F3F6FF', '#D9E0EE'), 'summer': ('#7CC36A', '#4E9A50'), 'night': ('#1E3A2E', '#14281E')}[kind if kind != 'night' else 'night']
        grad(sc_, skia.Rect(0, 360, 960, 540), list(gcol))
        season = {'autumn': 'autumn', 'winter': 'winter', 'summer': 'summer', 'night': 'summer'}[kind]
        for (x, scl) in ((120, .7), (420, .55), (800, .75)): B.sway_tree(rr_, x, 420, scl, t, season)
        if kind == 'autumn':
            B.falling_leaves(sc_, 3, t, (0, 0, 960, 540), 45); B.bench(rr_, 600, 470, .9)
            for k in range(14): sc_.drawOval(skia.Rect(80 + k * 60, 470 + (k % 3) * 14, 98 + k * 60, 478 + (k % 3) * 14), P([OBJ_AMBER_F39A3A, '#E0592B', WARM_YELLOW][k % 3]))
        if kind == 'winter':
            B.snowfall(sc_, 4, t, (0, 0, 960, 540), 220); B.lamp_post(rr_, 600, 470, .8, t, lit=True, style='classic')
            for x in range(0, 960, 120): sc_.drawOval(skia.Rect(x - 70, 440, x + 90, 480), P('#FFFFFF'))
        if kind == 'summer':
            B.pond(rr_, 330, 460, 240, t); B.duck(rr_, 260, 470, .9, t); B.duck(rr_, 420, 455, .8, t, 2); B.fountain(rr_, 760, 470, .8, t)
            B.butterfly(sc_, 560, 300, 1.0, t); B.butterfly(sc_, 180, 260, .8, t + 1, '#C07CFF')
        if kind == 'night':
            for _ in range(40): sc_.drawCircle(random.uniform(0, 960), random.uniform(0, 200), 1.5, P('#FFFFFF', a=180))
            sc_.drawCircle(780, 90, 34, P('#FFEFC8')); B.fireflies(sc_, rr_, 5, t, (0, 260, 960, 540), 34)
        c.drawImage(sub.makeImageSnapshot(), x0, y0); pill(c, x0 + 480, y0 + 520, name)
    c.drawLine(960, 0, 960, H, P('#14183A', stroke=6)); c.drawLine(0, 540, W, 540, P('#14183A', stroke=6))
    label(c, '4  NATURE + SEASONS  (autumn added as the 4th season)'); save(s, 4)

def b5():
    t = 2.0; s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 800), ['#4A3E6E', '#2E2A52'])
    for x in range(0, W, 60): c.drawLine(x, 0, x, 800, P('#3E3462', stroke=2, a=120))
    r.fill(rect(120, 160, 560, 560), '#E9E4D6', '#BDB6A4', 1); grad(c, skia.Rect(136, 176, 544, 544), ['#5A6280', '#8A90A6']); B.window_drops(c, (136, 176, 544, 544), t)
    c.drawRect(skia.Rect(334, 176, 346, 544), P('#E9E4D6')); c.drawRect(skia.Rect(136, 354, 544, 366), P('#E9E4D6'))
    B.ceiling_fan(r, 960, 80, 1.0, t); B.wall_clock(r, 1350, 220, 1.0, t); B.tv(r, 960, 400, 380, 220, t)
    grad(c, skia.Rect(0, 800, W, H), ['#8A5E3A', '#5A3A24'])
    r.fill(rect(760, 560, 1160, 680), '#3A2A22', '#24180F', 1); B.fish_tank(r, 1560, 680, 1.0, t)
    r.fill(rr(560, 760, 1360, 900, 30), '#7A4A8C', '#4E2E5E', 1.2); B.cat(r, 1120, 790, 1.0, t)
    r.fill(poly([(700, 950), (1240, 950), (1290, 1000), (650, 1000)]), '#B8895A', '#8C6038', 1); r.fill(rr(860, 905, 900, 950, 6), '#F3EEE2', depth=.3); B.steam(c, 880, 900, 1.0, t)
    B.phone_blink(r, 1060, 935, 1.0, .2); B.plant(r, 200, 900, 1.2, t)
    for (x, y, l) in ((340, 600, 'RAINDROPS ON GLASS'), (960, 150, 'CEILING FAN (turns)'), (1350, 320, 'CLOCK (hands move)'), (960, 260, 'TV (flicker)'), (1560, 460, 'FISH TANK'),
                      (1120, 700, 'CAT (tail + blink)'), (880, 850, 'COFFEE STEAM'), (1060, 990, 'PHONE BLINK'), (200, 640, 'PLANT (sways)')):
        pill(c, x, y, l)
    label(c, '5  INDOOR LIFE'); save(s, 5)

def b6():
    s = skia.Surface(W, H); c = s.getCanvas(); grad(c, skia.Rect(0, 0, W, H), ['#2A3166', '#1A1F48'])
    for k, t in enumerate((0.0, 1.5, 3.0)):
        img = street(t, labels=False).makeImageSnapshot(); c.drawImageRect(img, skia.Rect(40 + k * 620, 300, 40 + k * 620 + 600, 300 + 338), skia.SamplingOptions())
        tag(c, 340 + k * 620, 680, f't = {t:.1f} s')
    tag(c, 960, 760, 'same street, three moments: traffic light changes, barber pole turns, birds hop, steam rises, clouds drift')
    label(c, '6  MOTION CHECK'); save(s, 6)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 7): globals()[f'b{n}']()
