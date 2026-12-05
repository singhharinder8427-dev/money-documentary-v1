"""Chapter 1 "The Kid From Pretoria" (n008-n020) in the flat 2.5D style the owner LOCKED on flat_trial_bank30_v4.mp4 (5 Dec 2026).
Starts at 32.5 s, exactly where the approved opening ends (on the chapter page), and ends on the "One-Way Ticket" page (~90.6 s).
Every picture sits on the REAL spoken word (flat_words_all.json). One continuous camera per place; places hand over THROUGH an object
(nursery window, bedroom door, front door, father's door, the door into school light, the bag, the heart monitor, the map).

Research checklists (CLAUDE.md 3f; the childhood places were approved by the owner in the 3D build, ElonChildhood.tsx):
 street   Pretoria = "Jacaranda City": purple jacarandas over the street, petals on the road, single-storey face-brick houses, red
          corrugated-iron hip roofs, white windows with burglar bars, a stoep, low brick garden walls + iron gates, street lamps; far away
          on the hill the sandstone Union Buildings (two domed towers), floodlit at night.
 bedroom  early-80s kid's room: bed with headboard + pillow, bookshelf with a matching encyclopedia set, sci-fi paperbacks + comics,
          rocket poster, desk with a beige home computer + small TV screen (generic, no brand), desk lamp, world map with a pin,
          window with curtains, door, rug.
 hall     front door with a glass panel, window beside it (headlights sweep past), hall table + lamp, a child's crayon drawing of the
          family (stick figures - no real faces), two suitcases by the door, coat rack, parquet floor.
 father   a colder, darker hallway: heavy closed wooden door, brass handle, moonlight through a window, dim wall sconce.
 school   80s South African school: cream walls + green dado, wooden classroom doors with small windows, notice board, crest, wall
          bell, high windows; concrete stairs with a metal rail up to a bright landing window; older boys = faceless silhouettes.
 hospital bed with rails + white sheet + blue blanket + pillow, heart monitor on a stand, IV pole, window with blinds + moon,
          visitor chair (the school bag on it), bedside cabinet with flowers + a get-well card. No violence is shown anywhere.

Audio: the full mix from bridge3d.py (engine3d/public/elon-trillionaire/full/mix.wav), cut at this segment's start.
   cd .claude/skills/documentary-animator && py -3.12 ../../../videos/elon-trillionaire/flat_ch1.py [still SECONDS ...]"""
import sys, math, time, random, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1] / 'videos' / 'jho-low'))
import skia
from flat25 import *                                           # noqa: F401,F403  (shared flat 2.5D kit)
from flat25 import _rgb
from engine.actor import Actor
from engine.core import W, H, GOLD, F_TYPE as TYPE_TF, F_HAND as HAND_TF
from engine import widgets, paper as PP
FONT_HAND = 'CaveatBrush-Regular.ttf'   # the hand font, by file name (txt() asks by name)
import jl_props as JL                                          # the locked Jho Low world map (continents + pins)

T_START, T_END = 32.5, 90.6
LIDS = ['n%03d' % i for i in range(8, 21)]
CAPS = make_caps(LIDS)
T_TITLE = TIM['title'][0]; CH1 = TIM['chapters'][0]; CH2 = TIM['chapters'][1]
L = {lid: TIM['lines'][lid]['t0'] for lid in LIDS + ['n021']}
def cam(path, t, wd, top=True):
    """The camera of a place, kept inside its picture: never shows past the left / right edge (or the top / bottom, unless a sky layer is behind)."""
    z, fx, fy = cam_path(path, t); hw, hh = 960 / z, 540 / z
    fx = min(max(fx, hw), wd - hw)
    if top: fy = min(max(fy, hh), H - hh)
    return z, fx, fy
def w(lid, word, n=1): return wt(lid, word, n)
def we(lid, word, n=1): return wend(lid, word, n)

# ------------------------------------------------------------------ word cues (real voice)
C = dict(
    pretoria=w('n008', 'Pretoria'), born=w('n008', 'born'), y1971=w('n008', '1971'),
    reads=w('n009', 'reads'), science=w('n009', 'Science'), comic=w('n009', 'Comic'), ency=w('n009', 'encyclopedia'), ency_end=we('n009', 'encyclopedia'),
    nine=w('n010', 'nine'), split=w('n010', 'split'), up=we('n010', 'up'),
    chooses=w('n011', 'chooses'), father11=w('n011', 'father'), errol=w('n011', 'Errol'),
    years=w('n012', 'Years'), call=w('n012', 'call'), terrible=w('n012', 'terrible'), being_end=we('n012', 'being."'), tells=w('n012', 'tells'), diff_end=we('n012', 'differently.'),
    school=w('n013', 'School'), any=w('n013', 'any'),
    group=w('n014', 'group'), throws=w('n014', 'throws'), concrete=w('n014', 'concrete'), beats=w('n014', 'beats'), blacks=w('n014', 'blacks'), out_end=we('n014', 'out.'),
    ends=w('n015', 'ends'), hospital=w('n015', 'hospital'),
    biographer=w('n016', 'biographer,'), took=w('n016', 'took'), called=w('n016', 'called'), worthless=w('n016', 'worthless.'), errol16=w('n016', 'Errol'), denies_end=we('n016', 'it.'),
    hides=w('n017', 'hides'), code=w('n017', 'code.'),
    twelve=w('n018', 'At'), space=w('n018', 'space'), blastar=w('n018', 'Blastar.'), magazine=w('n018', 'magazine'), buys=w('n018', 'buys'), five=w('n018', 'five'), dollars_end=we('n018', 'dollars.'),
    paycheck=w('n019', 'paycheck'), blowing=w('n019', 'blowing'), ships=w('n019', 'spaceships.'),
    knows=w('n020', 'knows'), isnt=w('n020', "isn't"), staying_end=we('n020', 'staying.'))

# ================================================================== PLACE 1: Pretoria street at night (wide panorama)
SW = 3600
NURSERY = (1236, 628, 1344, 732)                                # house A window that lights up on "born" (drawn live)
GATE_A, GATE_B, PLATE = (1480, 1610), (2440, 2580), (2366, 772)
DOOR_B = (2470, 640, 2560, 800)

def jacaranda(c, x, base, h, seed, night=True, trunk=True):
    rnd = random.Random(seed)
    if trunk:
        c.drawPath(poly([(x - h * .035, base), (x + h * .035, base), (x + h * .02, base - h * .55), (x - h * .02, base - h * .55)]), P('#2A1E1A'))
        for k in range(4):                                       # main branches
            a = -1.2 + k * .8 + rnd.uniform(-.2, .2); L_ = h * rnd.uniform(.28, .4)
            c.drawLine(x, base - h * .5, x + math.cos(a - 1.57) * L_ * .9 + (k - 1.5) * h * .08, base - h * .5 - L_, P('#2A1E1A', stroke=h * .018))
    cols = ('#4A3678', '#5E4690', '#7A5CB0', '#9A80D0') if night else ('#7E5CB8', '#9B7FD4', '#B79BE6', '#D2C0F0')
    for layer, col in enumerate(cols):                          # blossom clusters: dark underside -> lit top
        for k in range(14 - layer * 2):
            cx = x + rnd.uniform(-.48, .48) * h * .9; cy = base - h * (.62 + rnd.uniform(-.1, .25)) - layer * h * .03
            r = h * rnd.uniform(.07, .13) * (1 - layer * .12)
            c.drawCircle(cx, cy, r, P(col))
    for k in range(60):                                          # single blossoms (detail)
        c.drawCircle(x + rnd.uniform(-.5, .5) * h, base - h * rnd.uniform(.5, .95), rnd.uniform(2, 5), P(cols[3], a=200))

def house(c, x0, x1, base, wall_h, roof_h, windows, door, chimney=None, lit=True):
    top = base - wall_h; ov = 30
    if chimney: box(c, chimney - 22, top - roof_h - 30, chimney + 22, top, '#6A3428', '#4E241C')
    roof = poly([(x0 - ov, top + 6), (x1 + ov, top + 6), (x1 - roof_h * 1.1, top - roof_h), (x0 + roof_h * 1.1, top - roof_h)])
    gpath(c, roof, '#8C3A30', '#5E2420')
    for xx in range(int(x0), int(x1), 16):                         # corrugated iron ribs
        a = (xx - x0) / (x1 - x0); xt = lerp(x0 + roof_h * 1.1, x1 - roof_h * 1.1, a)
        c.drawLine(xt, top - roof_h + 2, lerp(x0 - ov, x1 + ov, a), top + 4, P('#4A1C18', stroke=1.6, a=140))
    c.drawRect(skia.Rect(x0 - ov, top + 2, x1 + ov, top + 12), P('#D8D2C4'))     # white fascia / gutter
    box(c, x0, top + 12, x1, base, '#7A4234', '#562C24')                         # red face brick
    for yy in range(int(top + 20), int(base), 9):
        c.drawLine(x0, yy, x1, yy, P('#4A241C', stroke=1, a=120))
        off = 0 if (yy // 9) % 2 else 14
        for xx in range(int(x0 + off), int(x1), 28): c.drawLine(xx, yy, xx, yy + 9, P('#4A241C', stroke=1, a=70))
    for (wx0, wy0, wx1, wy1) in windows:                        # lit windows: white frames + burglar bars, warm light spills out
        if lit: glow(c, (wx0 + wx1) / 2, (wy0 + wy1) / 2, (wx1 - wx0) * 1.1, '#FFC060', 70)
        c.drawRect(skia.Rect(wx0 - 7, wy0 - 7, wx1 + 7, wy1 + 9), P('#E8E4DA'))
        grad(c, skia.Rect(wx0, wy0, wx1, wy1), '#FFE2A0' if lit else '#2A3366', '#E8A84A' if lit else '#1A2250')
        c.drawLine((wx0 + wx1) / 2, wy0, (wx0 + wx1) / 2, wy1, P('#E8E4DA', stroke=5)); c.drawLine(wx0, (wy0 + wy1) / 2, wx1, (wy0 + wy1) / 2, P('#E8E4DA', stroke=4))
        for xx in range(int(wx0 + 10), int(wx1), 14): c.drawLine(xx, wy0, xx, wy1, P('#2A2420', stroke=2, a=160))
        c.drawRect(skia.Rect(wx0 - 10, wy1 + 6, wx1 + 10, wy1 + 14), P('#D8D2C4'))
    dx0, dy0, dx1, dy1 = door
    c.drawRect(skia.Rect(dx0 - 6, dy0 - 6, dx1 + 6, dy1), P('#E8E4DA')); box(c, dx0, dy0, dx1, dy1, '#5A3420', '#3E2214')
    c.drawCircle(dx1 - 14, (dy0 + dy1) / 2, 5, P(GOLD)); glow(c, dx1 + 26, dy0 + 10, 60, '#FFD58A', 150); c.drawCircle(dx1 + 26, dy0 + 10, 7, P('#FFF3D0'))  # porch light
    box(c, x0 - 10, base - 14, x1 + 10, base + 4, '#8A8070', '#6A6050')          # stoep

def garden_wall(c, x0, x1, base, hgt, gates):
    xs = [x0] + [g for ga in gates for g in ga] + [x1]
    for a, b in zip(xs[0::2], xs[1::2]):
        box(c, a, base - hgt, b, base, '#8A4636', '#663024')
        for yy in range(int(base - hgt + 10), int(base), 8): c.drawLine(a, yy, b, yy, P('#4A2018', stroke=1, a=110))
        c.drawRect(skia.Rect(a - 4, base - hgt - 10, b + 4, base - hgt), P('#B8A890'))   # coping
    for g0, g1 in gates:                                        # iron gates + brick pillars
        for xx in range(int(g0 + 8), int(g1), 12): c.drawLine(xx, base - hgt + 8, xx, base, P('#14161E', stroke=3))
        c.drawLine(g0, base - hgt + 14, g1, base - hgt + 14, P('#14161E', stroke=4)); c.drawLine(g0, base - 20, g1, base - 20, P('#14161E', stroke=4))
        for px in (g0 - 16, g1 + 16): box(c, px - 16, base - hgt - 24, px + 16, base, '#7A3E30', '#5A2C22'); c.drawRect(skia.Rect(px - 20, base - hgt - 32, px + 20, base - hgt - 22), P('#B8A890'))

def street_lamp(c, x, base, top):
    c.drawRect(skia.Rect(x - 5, top, x + 5, base), P('#232736')); c.drawLine(x, top + 4, x + 46, top - 6, P('#232736', stroke=7))
    glow(c, x + 50, top + 4, 230, '#FFC060', 90); glow(c, x + 50, top + 4, 60, '#FFE7B0', 220)
    c.drawPath(poly([(x + 30, top - 10), (x + 72, top - 10), (x + 64, top + 6), (x + 38, top + 6)]), P('#2E3344'))
    c.drawOval(skia.Rect(x + 40, top + 2, x + 62, top + 10), P('#FFF3D0'))
    c.drawOval(skia.Rect(x - 140, base - 6, x + 240, base + 34), P('#FFC060', blur=30, a=60))     # light pool on the pavement

def st_sky(c):
    grad(c, skia.Rect(0, 0, SW, 760), '#0B1230', '#3A2E6E')
    rnd = random.Random(4)
    for k in range(220): c.drawCircle(rnd.uniform(0, SW), rnd.uniform(0, 560), rnd.uniform(1, 2.6), P('#FFFFFF', a=int(rnd.uniform(60, 200))))
    glow(c, 1900, 170, 160, '#DCE4FF', 60); c.drawCircle(1900, 170, 44, P('#F4EBD0')); c.drawCircle(1912, 160, 9, P('#E2D6B8')); c.drawCircle(1888, 184, 6, P('#E2D6B8'))
    hill = skia.Path(); hill.moveTo(0, 700); hill.cubicTo(500, 600, 900, 640, 1300, 610); hill.cubicTo(1700, 585, 2100, 640, 2600, 620); hill.cubicTo(3000, 605, 3300, 650, SW, 640)
    hill.lineTo(SW, 760); hill.lineTo(0, 760); hill.close(); gpath(c, hill, '#1E2350', '#141838')
    ux = 1500                                                    # the Union Buildings on the hill, floodlit sandstone
    glow(c, ux, 590, 220, '#FFC060', 45)
    box(c, ux - 170, 588, ux + 170, 610, '#D9B47A', '#A8844E'); box(c, ux - 120, 572, ux + 120, 590, '#E2C08A', '#B8935C')
    for tx in (ux - 70, ux + 70):
        box(c, tx - 12, 528, tx + 12, 574, '#E8C894', '#B8935C'); c.drawCircle(tx, 526, 13, P('#E8C894'))
    for k in range(-6, 7): c.drawRect(skia.Rect(ux + k * 24 - 4, 594, ux + k * 24 + 4, 604), P('#FFE7B0', a=200))
    rnd = random.Random(8)
    for k in range(90): c.drawCircle(rnd.uniform(0, SW), rnd.uniform(625, 700), rnd.uniform(1.5, 3), P('#FFD58A', a=int(rnd.uniform(90, 220))))   # far city lights
    for k in range(9): jacaranda(c, 150 + k * 400 + rnd.uniform(-60, 60), 760, 260, 50 + k, trunk=False)

def st_main(c):
    rnd = random.Random(11)
    house(c, 560, 1520, 800, 205, 120, [(700, 628, 830, 732), (920, 628, 1050, 732), NURSERY], (1130, 618, 1200, 800), chimney=760)
    house(c, 2120, 3260, 800, 215, 130, [(2240, 620, 2380, 730), (2660, 620, 2800, 730), (2900, 620, 3040, 730), (3100, 620, 3200, 730)], DOOR_B, chimney=3050)
    for x in (300, 1780, 3400): jacaranda(c, x, 800, 330, 20 + x, trunk=True)              # garden trees behind the walls
    box(c, 0, 800, SW, 905, '#2C3A2E', '#22301F')                                          # lawns / verge (night)
    garden_wall(c, 0, SW, 838, 112, [GATE_A, GATE_B])
    box(c, PLATE[0] - 32, PLATE[1] - 18, PLATE[0] + 32, PLATE[1] + 18, '#E2C27A', '#A8843E', r=3); drop(c, PLATE[0] - 32, PLATE[1] - 18, PLATE[0] + 32, PLATE[1] + 18, 3, 70, 4, 2, 3)   # brass name plate (text drawn live)
    box(c, 0, 838, SW, 905, '#5C5A62', '#4A4850')                                          # pavement
    for xx in range(0, SW, 120): c.drawLine(xx, 838, xx - 40, 905, P('#3E3C44', stroke=2))
    c.drawRect(skia.Rect(0, 900, SW, 912), P('#7A7884'))                                     # kerb
    grad(c, skia.Rect(0, 912, SW, H), '#2A2D3E', '#1A1C2A')                                 # road
    for k in range(420):                                                                     # fallen jacaranda petals
        x, y = rnd.uniform(0, SW), rnd.uniform(846, H); r = rnd.uniform(2.5, 6) * (1 + (y - 846) / 400)
        c.drawOval(skia.Rect(x - r, y - r * .55, x + r, y + r * .55), P(rnd.choice(('#6E54A8', '#8E6CC8', '#5E4690')), a=int(rnd.uniform(120, 230))))
    for x in (120, 1350, 2900): street_lamp(c, x, 905, 260)
    for x in (875, 1700, 3500): jacaranda(c, x, 905, 900, 70 + x)   # big street trees on the kerb (never where he walks: he would pass behind the trunk)

def st_fore(c):                                                                              # overhanging blossoms close to the lens
    rnd = random.Random(21)
    for k in range(16):
        x = k * 290 + rnd.uniform(-80, 80); y = rnd.uniform(-60, 90)
        for j, col in enumerate(('#3A2A60', '#4A3678', '#6A4E9E', '#8A6EC4')):
            for i in range(5): c.drawCircle(x + rnd.uniform(-120, 120), y + rnd.uniform(-50, 60) - j * 8, rnd.uniform(40, 80) * (1 - j * .1), P(col))

STREET = Place('street', {'sky': (.55, st_sky, SW), 'main': (1.0, st_main, SW), 'fore': (1.5, st_fore, SW + 1400)})

def nursery(c, t):                                               # house A window: dark until "born", then the lamp + crib + mobile
    x0, y0, x1, y1 = NURSERY; on = ease((t - C['born'] + .1) / .35)
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    grad(c, skia.Rect(x0, y0, x1, y1), '#2A3366', '#1A2250')
    if on > 0:
        c.saveLayerAlpha(None, int(255 * on)); grad(c, skia.Rect(x0, y0, x1, y1), '#FFE6A8', '#F0B456')
        cx = (x0 + x1) / 2
        for k in range(7): c.drawLine(cx - 40 + k * 13, y1 - 40, cx - 40 + k * 13, y1, P('#7A5232', stroke=2.5))    # crib bars
        c.drawLine(cx - 46, y1 - 40, cx + 46, y1 - 40, P('#7A5232', stroke=4))
        c.drawLine(cx, y0, cx, y0 + 18, P('#7A5232', stroke=1.5)); ang = t * 1.2                                    # turning mobile
        for k in range(4):
            a = ang + k * math.pi / 2; mx, my = cx + 34 * math.cos(a), y0 + 30 + 4 * math.sin(a)
            c.drawLine(cx, y0 + 18, mx, my - 6, P('#7A5232', stroke=1)); c.drawCircle(mx, my, 5, P(['#2E5A8A', GOLD, '#E8505B', '#FFFFFF'][k]))
        c.restore()
    c.restore()
    c.drawLine((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, P('#E8E4DA', stroke=5)); c.drawLine(x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, P('#E8E4DA', stroke=4))
    for xx in range(int(x0 + 10), int(x1), 14): c.drawLine(xx, y0, xx, y1, P('#2A2420', stroke=2, a=160))
    if on > 0: glow(c, (x0 + x1) / 2, (y0 + y1) / 2, 160, '#FFC060', int(70 * on))

def plate_text(c, t):
    k = .5 + .5 * ease((t - C['errol'] + .2) / .3)
    txt(c, 'ERROL', PLATE[0], PLATE[1] - 1, 15, '#3E2A10', BC); txt(c, 'MUSK', PLATE[0], PLATE[1] + 14, 15, '#3E2A10', BC)
    if t > C['errol'] - .2: glow(c, PLATE[0] - 22 + 54 * clamp((t - C['errol']) / .5), PLATE[1] - 6, 28, '#FFF3D0', int(160 * k))

def petals(c, t, n=40, seed=5):                                    # petals drifting down in front of everything (screen space)
    rnd = random.Random(seed)
    for k in range(n):
        x0, sp, ph = rnd.uniform(0, W), rnd.uniform(40, 90), rnd.uniform(0, 30)
        y = (ph * 60 + t * sp) % (H + 80) - 40; x = (x0 + 30 * math.sin(t * 1.3 + k)) % W; r = rnd.uniform(4, 8)
        c.save(); c.translate(x, y); c.rotate((t * 90 + k * 40) % 360); c.drawOval(skia.Rect(-r, -r * .5, r, r * .5), P(rnd.choice(('#8E6CC8', '#B79BE6', '#7A5CB0')), a=200)); c.restore()

KID_ST = Actor('musk_kid', 1820, 884, .27, face=.5, light=1, motion=True, mouth='flat', brow=.35)   # ~1.3 m next to a ~1.25 m garden wall
KID_ST.pose(0, ('down', 'down')); KID_ST.walk_to(L['n011'] + .15, C['errol'] - .1, 2290); KID_ST.expression(0, mouth='flat', brow=.4, brow_tilt=.3)

def suitcase(c, x, y, s=1.0, col='#7A4E2C'):                       # small case, handle at (x, y)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 9 * s, y - 2 * s, x + 9 * s, y + 6 * s), 3, 3), P('#2A1A10', stroke=3 * s))
    drop(c, x - 34 * s, y + 6 * s, x + 34 * s, y + 66 * s, 6, 80, 6, 4, 6)
    box(c, x - 34 * s, y + 6 * s, x + 34 * s, y + 66 * s, col, '#5A361E', r=6 * s); c.drawRect(skia.Rect(x - 34 * s, y + 30 * s, x + 34 * s, y + 34 * s), P('#4A2A16'))

def street_frame(c, t, path, actors=(), extra=None):
    z, fx, fy = cam(path, t, SW)
    STREET.layer(c, 'sky', z, fx, fy)
    STREET.layer(c, 'main', z, fx, fy, live=lambda k: (nursery(k, t), plate_text(k, t), extra and extra(k, t)))
    vignette(c, 960, 500)
    c.save(); cam_scene(c, z, fx, fy, 1.0)
    for a in actors:
        a.draw(c, t)
        if a is KID_ST:
            x = a._pos(t)[0]; suitcase(c, x + 96 * a.s, a.y - 168 * a.s, a.s * 2.2)    # handle in his screen-right hand ('down' hand = 96, -168)
    c.restore()
    STREET.layer(c, 'fore', z, fx, fy); petals(c, t)

P_ST1 = [(T_START, 3.2, 1080, 280), (C['pretoria'] + .3, 1.55, 1080, 430), (C['born'] - .4, 1.12, 1050, 560),
         (C['y1971'], 2.2, 1290, 690), (L['n009'] - .05, 5.4, 1290, 680)]                                     # canopy -> street -> nursery window
P_ST2 = [(L['n011'] - .4, 1.6, 1760, 720), (L['n011'] + .4, 1.9, 1880, 760), (C['father11'], 2.0, 2060, 770), (C['errol'] - .3, 2.2, 2200, 770),
         (C['errol'] + .35, 3.0, 2325, 790), (L['n012'] - .5, 3.15, 2350, 785), (L['n012'], 4.6, 2515, 700)]                  # walk -> kid + plate -> father's door   # walk -> plate -> father's door

# ================================================================== PLACE 2: his bedroom at night
BW = 2700
SCREEN = (1964, 548, 2108, 656)                                   # small TV on the computer (4:3), drawn live so the camera can dive in
MAP = (1880, 150, 2480, 487)                                      # world map on the wall above the desk (drawn live)

def bed_back(c):
    box(c, 290, 560, 352, 900, '#6A4A2E', '#4E3420', r=10)                      # headboard
    box(c, 330, 690, 520, 770, '#F4F4F2', '#DCDCD8', r=26)                       # pillow
def bed_front(c):
    gpath(c, rr(330, 742, 1010, 840, 16), '#C9A24A', '#A8842E')                  # patterned bedspread over his legs
    for k in range(9): c.drawCircle(380 + k * 72, 790, 10, P('#E8C86A'))
    box(c, 330, 836, 1010, 900, '#5A6A8A', '#46546E', r=8)                       # bed base
    for x in (350, 990): box(c, x - 12, 890, x + 12, 940, '#3E2A1A')
    drop(c, 330, 900, 1010, 940, 4, 90, 14, 0, 10)
def shelf(c):
    box(c, 1180, 250, 1530, 860, '#6A4A2E', '#4E3420', r=6)
    for k, y in enumerate((380, 520, 660, 800)): c.drawRect(skia.Rect(1192, y, 1518, y + 12), P('#7A5636'))
    rnd = random.Random(3); x = 1200
    while x < 1500:                                                              # top: sci-fi paperbacks (thin, colourful)
        wd = rnd.uniform(14, 24); hh = rnd.uniform(70, 110); box(c, x, 380 - hh, x + wd, 380, rnd.choice(('#2E5A8A', '#C0392B', '#E59A2E', '#5A4A7A', '#2E9C8C', '#1F2E55'))); x += wd + 2
    for row, y in enumerate((520, 660)):                                         # the matching encyclopedia set (maroon + gold)
        for i in range(12):
            x0 = 1202 + i * 26; box(c, x0, y - 118, x0 + 23, y, '#7A1E24', '#5A1418', r=2)
            c.drawRect(skia.Rect(x0, y - 104, x0 + 23, y - 98), P(GOLD)); c.drawRect(skia.Rect(x0, y - 22, x0 + 23, y - 16), P(GOLD))
            txt(c, chr(65 + row * 12 + i) if row * 12 + i < 26 else '', x0 + 11.5, y - 52, 18, '#F4E6C0', BC)
    for k in range(5): box(c, 1210 + k * 4, 790 - k * 12, 1380 + k * 4, 800 - k * 12, ['#E8505B', '#2F80C8', '#E59A2E', '#C0392B', '#2E5A8A'][k])   # comics pile
    box(c, 1420, 730, 1500, 800, '#C0392B', '#8A2A20', r=4)                     # toy box
    box(c, 1340, 190, 1360, 250, '#E8E8EC'); c.drawPath(poly([(1334, 196), (1366, 196), (1350, 160)]), P('#C0392B'))   # model rocket on top
def desk_back(c):
    box(c, 1840, 760, 2520, 780, '#8A6040', '#6A4428')                          # desk top
    box(c, 1910, 712, 2170, 760, '#D9CDB0', '#B8AC8E', r=8)                     # beige home computer (wedge)
    for r_ in range(3):
        for k in range(14): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1926 + k * 16, 720 + r_ * 11, 1938 + k * 16, 729 + r_ * 11), 2, 2), P('#5A4A3A'))
    box(c, 1940, 520, 2132, 708, '#3A3A42', '#26262C', r=14)                    # small TV used as the monitor
    c.drawRect(skia.Rect(2020, 708, 2054, 716), P('#26262C'))
    box(c, 2310, 730, 2370, 760, '#1E1E22', r=4); c.drawLine(2340, 730, 2340, 694, P('#1E1E22', stroke=6)); c.drawCircle(2340, 690, 9, P('#C0392B'))   # joystick
    c.drawPath(skia.Path().moveTo(2310, 750).cubicTo(2260, 770, 2210, 730, 2170, 748), P('#1E1E22', stroke=3))                                        # its cable
    box(c, 2390, 740, 2480, 760, '#2A2A2E', r=3)                                # cassette deck
    c.drawLine(2500, 760, 2500, 640, P('#2A2A2E', stroke=6)); c.drawLine(2500, 640, 2450, 600, P('#2A2A2E', stroke=6))
    c.drawPath(poly([(2410, 590), (2480, 590), (2466, 622), (2424, 622)]), P('#2E5A8A'))   # desk lamp
def desk_front(c):
    box(c, 1840, 778, 2520, 800, '#7A5236', '#5E3C24')
    for x in (1858, 2500): box(c, x - 12, 800, x + 12, 960, '#6A4428', '#4E3020')
    box(c, 2260, 800, 2500, 930, '#7A5236', '#5E3C24', r=4); c.drawRect(skia.Rect(2340, 850, 2420, 858), P(GOLD))   # drawers
    drop(c, 1840, 950, 2520, 970, 4, 80, 12, 0, 6)
def bd_main(c):
    grad(c, skia.Rect(0, 0, BW, 820), '#B8A47E', '#8E7A58')                     # warm wallpaper under lamp light
    for x in range(0, BW, 60): c.drawLine(x, 0, x, 820, P('#A8946E', stroke=10, a=60))
    box(c, 0, 806, BW, 822, '#E8E0CC'); grad(c, skia.Rect(0, 822, BW, H), '#7A5636', '#4E3420')   # skirting + wooden floor
    for y in (860, 920, 1000): c.drawLine(0, y, BW, y, P('#5E4028', stroke=2))
    c.drawOval(skia.Rect(400, 940, 1300, 1060), P('#8E2F3A')); c.drawOval(skia.Rect(450, 955, 1250, 1045), P('#B5464F'))   # rug
    def bd_view(k):                                                             # window: night sky + jacaranda, only inside the glass
        grad(k, skia.Rect(120, 230, 470, 570), '#0B1230', '#2A2E66')
        for i in range(30): k.drawCircle(130 + (i * 97) % 330, 240 + (i * 53) % 200, 1.8, P('#FFFFFF', a=170))
        k.drawCircle(380, 300, 24, P('#F4EBD0')); jacaranda(k, 230, 640, 300, 5, trunk=True)
    window_view(c, (120, 230, 470, 570), bd_view)
    c.drawRect(skia.Rect(108, 218, 482, 230), P('#E8E4DA')); c.drawRect(skia.Rect(108, 566, 482, 580), P('#E8E4DA'))
    c.drawLine(295, 230, 295, 566, P('#E8E4DA', stroke=8)); c.drawLine(120, 398, 470, 398, P('#E8E4DA', stroke=6))
    for x0 in (70, 440): box(c, x0, 200, x0 + 70, 640, '#2E5A8A', '#1F3E64', r=8)          # curtains
    box(c, 620, 230, 820, 500, '#0B1230', '#1F2E55', r=4)                      # rocket poster
    for k in range(25): c.drawCircle(630 + (k * 37) % 180, 240 + (k * 61) % 250, 2, P('#FFFFFF', a=180))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(705, 300, 735, 420), 14, 14), P('#F4F6FA')); c.drawPath(poly([(705, 320), (735, 320), (720, 280)]), P('#F4F6FA'))
    c.drawPath(poly([(712, 420), (728, 420), (720, 460)]), P('#FFB040')); txt(c, 'SPACE', 720, 488, 22, GOLD, BC)
    bed_back(c)
    box(c, 1030, 740, 1160, 900, '#7A5636', '#5A3E28', r=4); glow(c, 1095, 640, 260, '#FFC060', 110)   # nightstand + lamp
    c.drawLine(1095, 740, 1095, 670, P('#3E2A1A', stroke=6)); c.drawPath(poly([(1050, 670), (1140, 670), (1124, 620), (1066, 620)]), P('#F2D9A0'))
    box(c, 1050, 718, 1080, 740, '#C0392B', r=4)                               # alarm clock
    shelf(c)
    box(c, 1560, 300, 1770, 822, '#3A2A1E', '#2A1E14')                         # bedroom door, open onto the dark hall
    c.drawRect(skia.Rect(1550, 290, 1780, 300), P('#E8E0CC')); c.drawRect(skia.Rect(1550, 300, 1560, 822), P('#E8E0CC')); c.drawRect(skia.Rect(1770, 300, 1780, 822), P('#E8E0CC'))
    c.drawPath(poly([(1770, 300), (1820, 330), (1820, 800), (1770, 822)]), P('#7A5636'))   # the door leaf, open
    c.drawRect(skia.Rect(MAP[0] - 10, MAP[1] - 10, MAP[2] + 10, MAP[3] + 10), P('#6A4A2E'))   # map frame (map drawn live)
    desk_back(c); desk_front(c)                                                # he stands IN FRONT of the desk, so the front is behind him
    glow(c, 2440, 660, 300, '#FFC060', 90)                                      # desk-lamp light on the wall + desk
def bd_near(c):
    bed_front(c)

BEDROOM = Place('bedroom', {'main': (1.0, bd_main, BW), 'near': (1.08, bd_near, BW)})

def basic_screen(c, t):                                             # the home computer's screen (generic 80s BASIC look, 1920x1440)
    grad(c, skia.Rect(0, 0, 1920, 1440), '#3A3AA8', '#2E2E90')
    c.drawRect(skia.Rect(150, 150, 1770, 1290), P('#6A6AD8'))
    fo = font(TY, 78); lines = ['READY.']
    if t >= C['hides'] - .1:
        code = ['10 REM *** BLASTAR ***', '20 PRINT "SCORE";S', '30 FOR X=1 TO 22', '40 POKE 7680+X,42', '50 NEXT X', '60 GOSUB 500', '70 GOTO 30', 'RUN']
        n = int((t - C['hides'] + .1) / .03); acc = 0
        for ln in code:
            if n <= acc: break
            lines.append(ln[:n - acc]); acc += len(ln)
    for i, s in enumerate(lines): c.drawString(s, 230, 330 + i * 104, fo, P('#E6E6FF'))
    if int(t * 2.5) % 2 == 0:
        last = lines[-1]; cx = 230 + fo.measureText(last if len(lines) > 1 else '') if len(lines) > 1 else 230; cy = 330 + (len(lines) - (1 if len(lines) > 1 else 0)) * 104
        c.drawRect(skia.Rect(cx, cy - 62, cx + 44, cy + 8), P('#E6E6FF'))

_STARS = [(random.Random(k).uniform(0, 1920), random.Random(k + 99).uniform(0, 1440), random.Random(k + 7).uniform(2, 5)) for k in range(120)]
def blastar_screen(c, t):                                           # the game: starfield, the player's ship, alien ships, laser shots
    c.drawRect(skia.Rect(0, 0, 1920, 1440), P('#05060E'))
    for x, y, r in _STARS: c.drawRect(skia.Rect(x, (y + t * 120 * r) % 1440, x + r, (y + t * 120 * r) % 1440 + r), P('#FFFFFF', a=200))
    fo = font(AL, 150); s = 'BLASTAR'; c.drawString(s, 960 - fo.measureText(s) / 2, 390, fo, P('#FFD24A'))
    px = 960 + 420 * math.sin(t * 1.6)
    c.drawPath(poly([(px - 70, 1030), (px + 70, 1030), (px, 900)]), P('#9FC4FF')); c.drawRect(skia.Rect(px - 90, 1020, px + 90, 1050), P('#5A7AC8'))
    boom = C['blowing']
    for i in range(5):                                           # alien ships drifting down
        ax, ay = 360 + i * 300 + 60 * math.sin(t * 2 + i), 520 + ((t * 40 + i * 70) % 200)
        hit = i == 2 and t > boom
        if hit and t > boom + .7 and i == 2: continue
        if hit:                                                  # the explosion on "blowing up"
            u = (t - boom) / .7
            for k in range(18):
                a = k * 2 * math.pi / 18; r = 40 + 260 * u
                c.drawCircle(ax + r * math.cos(a), ay + r * math.sin(a), 18 * (1 - u) + 4, P(['#FFD24A', '#FF8A3A', '#FFFFFF'][k % 3], a=int(255 * (1 - u))))
            glow(c, ax, ay, 260, '#FFD24A', int(220 * (1 - u))); continue
        c.drawOval(skia.Rect(ax - 70, ay - 22, ax + 70, ay + 22), P('#E8505B')); c.drawOval(skia.Rect(ax - 30, ay - 46, ax + 30, ay), P('#FFB0B8'))
    if C['blowing'] - .45 < t < C['blowing']:                     # the shot that hits
        u = (t - C['blowing'] + .45) / .45; c.drawRect(skia.Rect(px - 6, 900 - 360 * u, px + 6, 900 - 360 * u + 70), P('#FFFFFF'))
    elif int(t * 3) % 2 == 0: c.drawRect(skia.Rect(px - 6, 900 - (t * 900) % 340, px + 6, 900 - (t * 900) % 340 + 60), P('#FFFFFF'))

def screen_content(c, t):
    if C['space'] - .1 <= t < C['magazine'] - .2 or t >= C['blowing'] - .8: blastar_screen(c, t)
    else: basic_screen(c, t)
def inset(c, rect, fn, t, vw=1920, vh=1440):
    c.save(); c.clipRect(skia.Rect(*rect)); c.translate(rect[0], rect[1]); c.scale((rect[2] - rect[0]) / vw, (rect[3] - rect[1]) / vh); fn(c, t); c.restore()

PRETORIA, CANADA = (1010, 735), (455, 285)
def wall_map(c, t):                                                 # the world map on the wall: pin in Pretoria flies to Canada on "isn't staying"
    x0, y0, x1, y1 = MAP; c.save(); c.translate(x0, y0); c.scale((x1 - x0) / 1920, (y1 - y0) / 1080)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), P('#BFD9EE'))
    JL.world_map(c, bg=False)
    u = ease((t - C['isnt']) / (C['staying_end'] - C['isnt']))
    if u > 0:
        p = skia.Path(); p.moveTo(*PRETORIA); p.quadTo(800, 300, *CANADA)
        meas = skia.PathMeasure(p, False); Ln = meas.getLength(); seg = skia.Path(); meas.getSegment(0, Ln * u, seg, True)
        pd = P(PEN, stroke=12); pd.setPathEffect(skia.DashPathEffect.Make([30, 22], 0)); c.drawPath(seg, pd)
        pos, _ = meas.getPosTan(Ln * u); px, py = pos.x(), pos.y()
    else: px, py = PRETORIA
    lift = 30 * math.sin(math.pi * u) if 0 < u < 1 else 0
    c.drawCircle(px + 6, py + 8, 26, P('#000000', blur=8, a=90)); c.drawLine(px, py, px, py - 70 - lift, P('#3A3A42', stroke=8))
    c.drawCircle(px, py - 80 - lift, 30, P(PEN)); c.drawCircle(px - 9, py - 89 - lift, 9, P('#FFFFFF', a=170))
    c.restore()

def magazine(c, t):                                                  # "A magazine buys it": the issue lands on the desk, leaning on the wall
    u = ease((t - C['magazine'] + .1) / .3)
    if u <= 0: return
    bounce = 10 * math.sin(math.pi * clamp((t - C['magazine'] - .2) / .2))
    c.save(); c.translate(2240, 760 - 140 * (1 - u) - bounce); c.rotate(-5)                   # pivot = bottom centre on the desk top
    drop(c, -46, -118, 46, 0, 3, 90, 7, 5, 5); box(c, -46, -118, 46, 0, '#F6F1E4', '#E8E0CC', r=2)
    box(c, -46, -118, 46, -96, '#C0392B')                                                      # masthead band (no real title)
    for k, wd in enumerate((52, 30)): c.drawRect(skia.Rect(-38, -112 + k * 8, -38 + wd, -108 + k * 8), P('#FFFFFF', a=220))
    txt(c, 'BLASTAR', 0, -78, 15, NAVY, AL)
    box(c, -36, -72, 36, -30, '#0B1230')                                                       # cover art: the ship among the stars
    for k in range(9): c.drawCircle(-30 + (k * 23) % 62, -68 + (k * 13) % 34, 1.2, P('#FFFFFF', a=200))
    c.drawPath(poly([(-6, -36), (6, -36), (0, -52)]), P('#9FC4FF')); c.drawOval(skia.Rect(14, -64, 30, -58), P('#E8505B'))
    for k in range(3): c.drawRect(skia.Rect(-36, -24 + k * 7, -36 + (64 - 14 * k), -20 + k * 7), P('#B8B0A0'))   # program-listing lines
    c.restore()

CHECK_W, CHECK_H = 132, 60                                            # held check: ~2.5x real size, both hands on it (SCALE_REFERENCE)
def check(c, x, y, t, sc=1.0, rot=0):                                # his first paycheck; the amount counts up ON the check
    PP.card(c, x, y, CHECK_W * sc, CHECK_H * sc, rot, '#EAF4FC', '#D9EBF8', r=3 * sc); c.scale(sc, sc)
    PP.T(c, 'PAY TO THE ORDER OF', 6, 15, 7, PP.GREY); PP.T(c, 'Elon Musk', 8, 31, 13, PP.INK, HAND_TF)
    c.drawLine(6, 34, 80, 34, P(PP.INK, stroke=1))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(84, 18, 126, 36), 3, 3), P('#FFFFFF')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(84, 18, 126, 36), 3, 3), P(PP.INK, stroke=1))
    v = int(round(500 * ease((t - C['five'] + .05) / max(.4, C['dollars_end'] - C['five'] - .1))))
    PP.T(c, f'${v}', 105, 33, 15, PP.INK, TYPE_TF, 'center')
    c.drawLine(70, 52, 124, 52, P(PP.INK, stroke=1)); sg = skia.Path(); sg.moveTo(78, 49)              # small signature
    for k in range(1, 6): sg.cubicTo(78 + k * 7 - 5, 42, 78 + k * 7 - 2, 53, 78 + k * 7, 47)
    c.drawPath(sg, P(PP.INK, stroke=1.4))
    c.restore()

def desk_live(c, t):
    inset(c, SCREEN, screen_content, t); glow(c, (SCREEN[0] + SCREEN[2]) / 2, (SCREEN[1] + SCREEN[3]) / 2, 230, '#8C8CF0', 70)
    wall_map(c, t); magazine(c, t)

KID_BED = Actor('musk_kid', 560, 905, .6, face=.15, light=1, eyes='half', mouth='smile', brow=.1)
KID_BED.pose(0, ('chin', 'chin'))
KID_DESK = Actor('musk_kid', 1790, 962, .6, face=.55, light=1, eyes='half', mouth='flat', brow=.2)     # in front of the desk corner, hand on the keys
KID_DESK.pose(0, ('down', 'point')); KID_DESK.expression(0, eyes='half', mouth='flat', brow=.2)
KID_DESK.expression(C['blastar'], eyes='dot', mouth='smile', brow=0)
KID_DESK.pose(C['magazine'] - .1, ('down', 'down'))
KID_DESK.pose(C['five'] - .3, ('hold', 'hold')); KID_DESK.expression(C['five'] - .3, eyes='wide', mouth='o', brow=-.3)
KID_DESK.pose(C['paycheck'] - .2, ('cheer', 'down')); KID_DESK.expression(C['paycheck'] - .2, eyes='wide', mouth='open', brow=-.2)
KID_DESK.pose(L['n020'] - .2, ('down', 'down')); KID_DESK.expression(L['n020'], eyes='dot', mouth='flat', brow=.35, brow_tilt=.2)
def desk_check(c, t):                                                 # the check in his hands: both hands -> raised -> hanging at his side
    a = KID_DESK; s_ = a.s
    if t < C['five'] - .3: return
    held = (a.x, a.y - 214 * s_ - 4); up = (a.x - 120 * s_, a.y - 548 * s_ - 26); side = (a.x - 96 * s_, a.y - 168 * s_ + 14)
    if t < C['paycheck'] - .2: (x, y), sc, rot = held, pop(t, C['five'] - .3, .25), -3
    elif t < L['n020'] - .2:
        u = ease((t - C['paycheck'] + .2) / .25); x, y = lerp(held[0], up[0], u), lerp(held[1], up[1], u); sc, rot = 1.0, lerp(-3, 8, u)
    else:
        u = ease((t - L['n020'] + .2) / .25); x, y = lerp(up[0], side[0], u), lerp(up[1], side[1], u); sc, rot = lerp(1.0, .7, u), lerp(8, 80, u)
    check(c, x, y, t, sc, rot)

def held_book(c, t, a):                                             # the book he holds up (we see its cover)
    x, y = a.x, a.y - 318 * a.s; kind = 0 if t < C['comic'] else (1 if t < C['ency'] else 2)
    cols = (('#E59A2E', '#C0392B'), ('#E8505B', '#FFE48A'), ('#7A1E24', GOLD))[kind]          # sci-fi orange (navy vanished on his blazer)
    drop(c, x - 62, y - 50, x + 62, y + 70, 4, 100, 8, 5, 7); box(c, x - 62, y - 50, x + 62, y + 70, cols[0], r=4)
    if kind == 0: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 8, y - 26, x + 8, y + 26), 8, 8), P('#F4F6FA')); c.drawPath(poly([(x - 6, y + 26), (x + 6, y + 26), (x, y + 46)]), P(cols[1]))
    elif kind == 1: txt(c, 'POW!', x, y + 18, 40, cols[1], AL)
    else: c.drawRect(skia.Rect(x - 62, y - 30, x + 62, y - 24), P(GOLD)); c.drawRect(skia.Rect(x - 62, y + 48, x + 62, y + 54), P(GOLD)); txt(c, 'E', x, y + 26, 54, '#F4E6C0', AL)

def book_stack(c, t):                                               # books land on the bed on "science fiction" / "comic books"
    for i, (t0, cols, lab) in enumerate(((C['science'], '#2E5A8A', 'SCI-FI'), (C['science'] + .25, '#C0392B', 'SCI-FI'), (C['comic'], '#E59A2E', 'COMICS'), (C['comic'] + .2, '#E8505B', 'COMICS'))):
        k = ease((t - t0) / .3)
        if k <= 0: continue
        y = 736 - i * 22 - 120 * (1 - k); x = 860 + (i % 2) * 8
        drop(c, x - 70, y - 20, x + 70, y, 3, 70, 5, 3, 5); box(c, x - 70, y - 20, x + 70, y, cols, r=3)
        c.drawRect(skia.Rect(x - 70, y - 20, x - 56, y), P('#FFFFFF', a=90)); txt(c, lab, x + 6, y - 4, 16, '#FFFFFF', BC)
    u = ease((t - C['ency']) / .4)                                   # encyclopedia volume slides out of the shelf, glowing
    if u > 0:
        x0 = 1202 + 4 * 26; y = 520; c.save(); c.translate(0, -22 * u); glow(c, x0 + 11, y - 60, 120, GOLD, int(120 * u))
        box(c, x0 - 40 * u, y - 118, x0 + 23 - 40 * u, y, '#9A2A30', '#7A1E24', r=2); txt(c, 'E', x0 + 11.5 - 40 * u, y - 52, 18, '#FFE7B0', BC); c.restore()

def bedroom_frame(c, t, path, actors, blank_screen=False):
    z, fx, fy = cam(path, t, BW)
    BEDROOM.layer(c, 'main', z, fx, fy, live=lambda k: (desk_live(k, t), book_stack(k, t)))
    vignette(c, 960, 500)
    c.save(); cam_scene(c, z, fx, fy, 1.0)
    for a in actors:
        a.draw(c, t)
        if a is KID_BED: held_book(c, t, a)
        if a is KID_DESK: desk_check(c, t)
    c.restore()
    BEDROOM.layer(c, 'near', z, fx, fy)
    if blank_screen: return z, fx, fy
    return z, fx, fy

SZ = 1 + (W / (SCREEN[2] - SCREEN[0]) - 1)                          # zoom at which the TV screen fills the frame (main layer, k = 1)
SF = ((SCREEN[0] + SCREEN[2]) / 2, (SCREEN[1] + SCREEN[3]) / 2)
P_BD1 = [(L['n009'] - .4, 2.4, 300, 400), (C['reads'] + .2, 1.35, 560, 640), (C['science'] - .2, 1.22, 700, 620), (C['ency'] - .25, 1.3, 960, 600),
         (C['ency'] + .45, 1.55, 1300, 470), (C['ency_end'] + .1, 1.6, 1380, 480), (L['n010'] - .1, 3.6, 1650, 560)]     # window -> kid -> shelf -> doorway
P_BD2 = [(L['n017'], SZ, *SF), (C['code'] + .55, SZ, *SF), (C['twelve'] + .1, 1.75, 1990, 640), (C['space'] - .4, 1.8, 2010, 630),
         (C['space'] + .35, SZ, *SF), (C['magazine'] - .25, SZ, *SF), (C['magazine'] + .45, 2.0, 2120, 690), (C['five'] - .1, 2.3, 1930, 700),
         (C['dollars_end'], 2.4, 1880, 720), (C['paycheck'] + .15, 1.75, 1900, 640), (C['blowing'] - .15, SZ, *SF), (C['ships'] + .5, SZ, *SF), (L['n020'] + .3, 1.3, 2060, 560), (C['knows'] + .2, 1.38, 2090, 530),
         (C['isnt'] - .1, 2.6, 2180, 318), (C['staying_end'], 2.9, 2140, 300), (CH2['t0'], 9.0, 2080, 250)]            # screen <-> desk, then the map

# ================================================================== PLACE 3: the hall of the family house (night)
def hall_main(c):
    grad(c, skia.Rect(0, 0, W, 820), '#B49E78', '#7E6C4C'); glow(c, 760, 80, 520, '#FFD58A', 70)
    c.drawLine(760, 0, 760, 60, P('#2A2420', stroke=4)); c.drawOval(skia.Rect(720, 56, 800, 84), P('#F2D9A0'))
    box(c, 0, 806, W, 822, '#E8E0CC'); grad(c, skia.Rect(0, 822, W, H), '#6E4A2E', '#4A2E1C')
    for k in range(-20, 30):                                                         # parquet
        x = k * 90; c.drawLine(x, 822, x + 160, H, P('#5A3A22', stroke=2)); c.drawLine(x + 90, 822, x - 70, H, P('#5A3A22', stroke=2))
    window_view(c, (820, 330, 1050, 650), lambda k: (grad(k, skia.Rect(820, 330, 1050, 650), '#0B1230', '#2A2E66'),   # window beside the door
                                                      jacaranda(k, 930, 760, 260, 9, trunk=True)))
    c.drawRect(skia.Rect(808, 318, 1062, 330), P('#E8E4DA')); c.drawRect(skia.Rect(808, 646, 1062, 660), P('#E8E4DA')); c.drawLine(935, 330, 935, 646, P('#E8E4DA', stroke=7))
    c.drawRect(skia.Rect(1138, 286, 1462, 822), P('#E8E0CC')); box(c, 1150, 298, 1450, 822, '#5A3420', '#3E2214')   # front door
    grad(c, skia.Rect(1210, 340, 1390, 520), '#1A2250', '#2A3366'); c.drawCircle(1420, 590, 9, P(GOLD))
    box(c, 260, 610, 720, 640, '#7A5636', '#5A3E28')                                 # hall table + lamp
    for x in (280, 700): box(c, x - 10, 640, x + 10, 822, '#5A3E28')
    drop(c, 260, 816, 720, 830, 4, 80, 10, 0, 4)
    c.drawLine(640, 610, 640, 520, P('#3E2A1A', stroke=6)); c.drawPath(poly([(596, 520), (684, 520), (668, 470), (612, 470)]), P('#F2D9A0')); glow(c, 640, 500, 200, '#FFC060', 120)
    c.drawPath(skia.Path().moveTo(352, 610).cubicTo(330, 590, 334, 566, 360, 560).lineTo(392, 560).cubicTo(418, 566, 422, 590, 400, 610).close(), P('#2E5A8A'))   # a vase + flowers
    for k, col in enumerate(('#F4C860', '#E8A0C0', '#FFFFFF', '#E8A0C0')): c.drawLine(376, 562, 352 + k * 16, 520 - 8 * (k % 2), P('#4E6A3A', stroke=3)); c.drawCircle(352 + k * 16, 518 - 8 * (k % 2), 11, P(col))
    for x, col in ((1500, '#7A4E2C'), (1610, '#5E3C22')):                             # two suitcases by the door
        drop(c, x, 640, x + 96, 822, 8, 90, 10, 6, 6); box(c, x, 640, x + 96, 822, col, '#4A2A16', r=10)
        c.drawRect(skia.Rect(x, 720, x + 96, 728), P('#3A2010')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 30, 618, x + 66, 640), 6, 6), P('#2A1A10', stroke=6))
    c.drawLine(1820, 260, 1820, 822, P('#3E2A1A', stroke=10)); c.drawPath(rr(1770, 300, 1870, 560, 30), P('#2E3A5A'))   # coat rack + coat
HALL = Place('hall', {'main': (1.0, hall_main, W)})
DRAW = (340, 250, 640, 460)                                          # the child's crayon drawing taped on the wall (drawn live, it tears)
def crayon_family(c, t):
    x0, y0, x1, y1 = DRAW; u = ease((t - C['split']) / .35); gap = 70 * u; mid = (x0 + x1) / 2 + 22
    for side in (0, 1):
        c.save(); c.translate((-gap if side == 0 else gap), (8 * u if side else 4 * u)); c.rotate((-4 if side == 0 else 5) * u)
        c.clipRect(skia.Rect(x0 - 10, y0 - 30, mid, y1 + 10) if side == 0 else skia.Rect(mid, y0 - 30, x1 + 10, y1 + 10))
        drop(c, x0, y0, x1, y1, 2, 90, 6, 4, 6); c.drawRect(skia.Rect(x0, y0, x1, y1), P('#FBF8F0'))
        c.drawRect(skia.Rect(x0 + 120, y0 - 12, x0 + 180, y0 + 10), P('#F2E6B8', a=220))   # tape
        def stick(x, h, col):                                     # stick figures (a child's drawing - nobody's real face)
            gy = y1 - 30; hy = gy - h; c.drawCircle(x, hy, h * .16, P(col, stroke=4)); c.drawLine(x, hy + h * .16, x, gy - h * .35, P(col, stroke=4))
            c.drawLine(x, gy - h * .35, x - h * .15, gy, P(col, stroke=4)); c.drawLine(x, gy - h * .35, x + h * .15, gy, P(col, stroke=4)); c.drawLine(x - h * .22, hy + h * .4, x + h * .22, hy + h * .4, P(col, stroke=4))
        for x, h, col in ((x0 + 50, 150, '#2F80C8'), (x0 + 110, 110, '#E59A2E'), (x0 + 160, 95, '#C0392B'), (x0 + 205, 100, '#2E9C8C'), (x0 + 260, 160, '#5A4A7A')): stick(x, h, col)
        c.drawCircle(x1 - 30, y0 + 34, 20, P('#FFC83A')); c.drawLine(x0 + 10, y1 - 30, x1 - 10, y1 - 30, P('#6FAF6A', stroke=5))   # sun + crayon grass (real crayon colours)
        c.restore()
    if 0 < u < 1:                                                    # rip edge
        for k in range(8): c.drawLine(mid - 4, y0 + k * 27, mid + 6, y0 + k * 27 + 14, P('#FBF8F0', stroke=3))
def headlights(c, t):                                                 # a car pulls away outside: light sweeps across the window + wall
    u = clamp((t - C['up'] + .6) / 1.3)
    if 0 < u < 1:
        x = lerp(780, 1600, u); glow(c, x, 470, 300, '#FFF3D0', int(140 * math.sin(math.pi * u)))
P_HALL = [(L['n010'] - .3, 2.6, 1300, 430), (L['n010'] + .35, 1.25, 900, 520), (C['nine'], 1.2, 760, 500), (C['split'] - .3, 1.75, 490, 400),
          (C['up'] + .1, 1.7, 520, 410), (L['n011'] - .05, 2.8, 1300, 430)]

# ================================================================== PLACE 4: the father's house - a closed door (night)
def fh_main(c):
    grad(c, skia.Rect(0, 0, W, 820), '#2E3770', '#1C2452'); grad(c, skia.Rect(0, 560, W, 820), '#3A2A22', '#2A1C16'); c.drawRect(skia.Rect(0, 554, W, 562), P('#6A5030'))
    box(c, 0, 806, W, 822, '#2A1C16'); grad(c, skia.Rect(0, 822, W, H), '#3A2A22', '#22160F')
    grad(c, skia.Rect(140, 200, 420, 560), '#0B1230', '#20286A'); c.drawCircle(330, 270, 26, P('#F4EBD0')); glow(c, 330, 270, 120, '#DCE4FF', 60)   # window + moon
    c.drawRect(skia.Rect(128, 188, 432, 200), P('#4A3A2E')); c.drawRect(skia.Rect(128, 556, 432, 568), P('#4A3A2E')); c.drawLine(280, 200, 280, 556, P('#4A3A2E', stroke=8))
    c.drawPath(poly([(140, 822), (420, 822), (1100, H), (300, H)]), P('#AFC0E2', a=40))   # moonlight across the floor
    c.drawRect(skia.Rect(760, 160, 1180, 822), P('#4A3426')); box(c, 780, 180, 1160, 822, '#4E301E', '#341E12')   # the heavy closed door
    for (a, b, cc, d) in ((820, 220, 950, 480), (990, 220, 1120, 480), (820, 540, 950, 780), (990, 540, 1120, 780)): c.drawRect(skia.Rect(a, b, cc, d), P('#3E2416', stroke=6))
    c.drawCircle(1120, 520, 13, P(GOLD)); c.drawRect(skia.Rect(1112, 530, 1128, 560), P('#B08A3A'))
    glow(c, 1500, 330, 220, '#FFC060', 70); box(c, 1480, 330, 1520, 400, '#B08A3A', r=6)   # dim sconce
    c.drawRect(skia.Rect(1560, 360, 1820, 540), P('#6A5030')); grad(c, skia.Rect(1572, 372, 1808, 528), '#4A5A7A', '#2A3A5A')   # a framed landscape
FATHER = Place('father', {'main': (1.0, fh_main, W)})
def quote_card(c, t):                                                 # typed quote pinned to the door ("call"), then the sticky note ("differently")
    u = ease((t - C['call'] + .15) / .35)
    if u > 0:
        PP.card(c, 970, 420 - 40 * (1 - u), 920, 300, -2); c.saveLayerAlpha(None, int(255 * u))
        s = '"A TERRIBLE HUMAN BEING."'; n = int(clamp((t - C['terrible'] + .25) / (C['being_end'] - C['terrible'] + .1)) * len(s))
        fo = font(TY, 58); c.drawString(s[:n], 50, 140, fo, P(PP.INK))
        if n >= len(s):                                                   # coral underline draws itself (bad thing = coral, paper look)
            v = clamp((t - C['being_end']) / .3); c.drawLine(64, 160, 64 + (fo.measureText(s) - 30) * v, 160, P(PP.CORAL, stroke=6))
        if t > C['being_end'] - .2: c.drawString('ELON MUSK ON HIS FATHER  ·  ROLLING STONE, 2017', 50, 230, font(BC, 34), P(PP.GREY))
        c.restore(); c.restore()
        c.drawCircle(970, 300 - 40 * (1 - u), 14, P('#C0392B')); c.drawCircle(966, 296 - 40 * (1 - u), 5, P('#FFFFFF', a=160))   # pin
    v = pop(t, C['tells'] + .15, .3)
    if v > 0:
        c.save(); c.translate(1260, 650); c.rotate(6); c.scale(v, v)
        drop(c, -170, -110, 170, 110, 4, 110, 10, 6, 8); box(c, -170, -110, 170, 110, '#FFE48A', '#F6D66A', r=4)
        txt(c, 'ERROL MUSK', 0, -20, 52, PP.INK, FONT_HAND); txt(c, 'DISPUTES IT', 0, 50, 52, PP.CORAL, FONT_HAND); c.restore()
P_FH = [(L['n012'] - .4, 2.0, 970, 480), (L['n012'] + .4, 1.12, 960, 520), (C['call'], 1.25, 980, 480), (C['tells'] + .1, 1.3, 1040, 500),
        (C['diff_end'] + .05, 1.3, 1060, 500), (L['n013'] - .05, 2.3, 980, 470)]

# ================================================================== PLACE 5: school corridor + the concrete stairs (day)
KW = 3100
STEP0, NSTEP, RUN, RISE = (1900, 1000), 12, 58, 48                    # stairs: bottom step corner, number, tread, riser
LANDING_Y = STEP0[1] - NSTEP * RISE
def sc_main(c):
    grad(c, skia.Rect(0, 0, KW, 600), '#F2EAD2', '#E2D6B2'); grad(c, skia.Rect(0, 600, KW, 830), '#6E8A6A', '#5A7458'); c.drawRect(skia.Rect(0, 596, KW, 604), P('#4E644C'))
    for x in range(140, 1800, 420):                                                  # high windows + light shafts
        grad(c, skia.Rect(x, 80, x + 260, 230), '#DCEBFA', '#BFD8EE'); c.drawRect(skia.Rect(x - 8, 72, x + 268, 80), P('#FFFFFF')); c.drawLine(x + 130, 80, x + 130, 230, P('#FFFFFF', stroke=6))
        c.drawPath(poly([(x, 230), (x + 260, 230), (x + 420, 830), (x + 120, 830)]), P('#FFF6DA', a=50))
    for x in (260, 1060):                                                             # classroom doors with small windows
        c.drawRect(skia.Rect(x - 10, 360, x + 190, 830), P('#E8E0CC')); box(c, x, 370, x + 180, 830, '#8A5E3A', '#6A4428')
        c.drawRect(skia.Rect(x + 50, 420, x + 130, 520), P('#CFE3F0')); c.drawCircle(x + 160, 610, 8, P('#C9A45C'))
    box(c, 560, 320, 900, 540, '#7A5A3A', '#5E4228', r=4); box(c, 576, 336, 884, 524, '#C9A06A', '#B48A56')   # notice board
    for k, (x, y, col) in enumerate(((600, 360, '#FFFFFF'), (700, 390, '#FFE48A'), (790, 350, '#DCE8F4'), (640, 450, '#FFFFFF'), (760, 460, '#F2C4C4'))):
        c.save(); c.translate(x, y); c.rotate(-4 + k * 3); c.drawRect(skia.Rect(0, 0, 80, 60), P(col)); c.drawCircle(40, 4, 5, P('#C0392B')); c.restore()
    c.drawPath(poly([(1420, 300), (1560, 300), (1560, 400), (1490, 450), (1420, 400)]), P(NAVY)); c.drawPath(poly([(1440, 316), (1540, 316), (1540, 392), (1490, 428), (1440, 392)]), P(GOLD, a=230))   # crest
    c.drawCircle(1490, 360, 22, P(NAVY))
    box(c, 0, 826, KW, 834, '#4E644C'); grad(c, skia.Rect(0, 834, KW, H), '#BDB6A6', '#9E978A')   # polished floor
    for x in range(140, 1800, 420): c.drawOval(skia.Rect(x, 860, x + 300, 920), P('#FFFFFF', blur=20, a=60))
    box(c, 1700, 120, 1880, 830, '#E2D6B2', '#C9BD98'); c.drawRect(skia.Rect(1700, 120, 1718, 830), P('#F4EDD6')); c.drawRect(skia.Rect(1858, 120, 1880, 830), P('#B4A884'))   # pillar
    box(c, 1688, 112, 1892, 140, '#EDE4C8', '#CFC3A0'); box(c, 1688, 796, 1892, 830, '#5E7A5A', '#4E644C')
    grad(c, skia.Rect(2560, 40, 3000, LANDING_Y - 30), '#FFF8E6', '#E8F0FA'); glow(c, 2780, 260, 520, '#FFF3D0', 160)   # bright landing window
    c.drawRect(skia.Rect(2548, 30, 3012, 40), P('#FFFFFF')); c.drawLine(2780, 40, 2780, LANDING_Y - 30, P('#FFFFFF', stroke=8))
    pts = [(STEP0[0], H)]                                                              # the concrete staircase (side view)
    for i in range(NSTEP):
        x, y = STEP0[0] + i * RUN, STEP0[1] - i * RISE; pts += [(x, y), (x, y - RISE)]
        pts[-1] = (x, y - RISE); pts.append((x + RUN, y - RISE))
    pts += [(KW, LANDING_Y), (KW, H)]; gpath(c, poly(pts), '#B4B0A8', '#8A867E')
    for i in range(NSTEP):
        x, y = STEP0[0] + i * RUN, STEP0[1] - i * RISE; c.drawRect(skia.Rect(x, y - RISE, x + RUN, y - RISE + 6), P('#CFCBC2')); c.drawLine(x, y - RISE, x, y, P('#7E7A72', stroke=2))
    c.drawRect(skia.Rect(STEP0[0] + NSTEP * RUN, LANDING_Y, KW, LANDING_Y + 8), P('#CFCBC2'))
    for i in range(0, NSTEP + 1, 2):                                                   # metal railing
        x, y = STEP0[0] + i * RUN + 20, STEP0[1] - i * RISE - RISE; c.drawLine(x, y, x, y - 180, P('#3A4A3A', stroke=6))
    c.drawLine(STEP0[0] + 20, STEP0[1] - RISE - 180, STEP0[0] + NSTEP * RUN + 20, LANDING_Y - 180, P('#3A4A3A', stroke=9))
    BELL = (1150, 282)
    box(c, BELL[0] - 26, BELL[1] - 78, BELL[0] + 26, BELL[1] - 56, '#5A5A62', r=4)                                   # school bell above the door (rings live)
    c.drawCircle(BELL[0], BELL[1], 54, P('#C0392B')); c.drawCircle(BELL[0] - 14, BELL[1] - 16, 16, P('#E8606B')); c.drawCircle(BELL[0], BELL[1], 14, P('#7A2A30'))
    c.drawLine(BELL[0], BELL[1] - 56, BELL[0], BELL[1] - 40, P('#5A5A62', stroke=8)); c.drawLine(BELL[0] + 30, BELL[1] + 40, BELL[0] + 8, BELL[1] + 10, P('#3A3A42', stroke=7))
SCHOOL = Place('school', {'main': (1.0, sc_main, KW)})
BOYS = ((2760, 345), (2870, 355), (2975, 340))                         # faceless older boys on the landing (x, height: taller than him)
def boys(c, t):
    a = ease((t - C['group'] + .25) / .4)
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a))
    for i, (x, h) in enumerate(BOYS): sil(c, x + 40 * (1 - a), LANDING_Y + 2, h, push=.45 * ease((t - C['throws'] + .3) / .3) if i == 0 else 0, a=190)
    c.restore()
def bell_ring(c, t):
    u = t - C['school'] + .05
    if 0 < u < 1.4:
        for k in range(3):
            bx, by = 1150, 282; r = 76 + k * 26 + 10 * math.sin(u * 30)
            c.drawArc(skia.Rect(bx - r, by - r, bx + r, by + r), -60, 120, False, P('#4A4A52', stroke=5, a=int(200 * (1 - u / 1.4))))
            c.drawArc(skia.Rect(bx - r, by - r, bx + r, by + r), 120, 120, False, P('#4A4A52', stroke=5, a=int(200 * (1 - u / 1.4))))
def school_bag(c, x, y, rot=0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -46, -36, 46, 36, '#5A3A22', '#3E2716', r=10); c.drawRect(skia.Rect(-46, -10, 46, -4), P('#2A1A10')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-18, -50, 18, -36), 6, 6), P('#2A1A10', stroke=6))
    c.drawRect(skia.Rect(-10, -14, 10, 0), P(GOLD)); c.restore()
def falling_bag(c, t):                                                 # the school bag tumbles down the concrete steps on "throws"
    u = clamp((t - C['throws'] - .05) / 1.9)
    if t < C['throws'] - .05: return
    i = u * NSTEP; k = int(min(i, NSTEP - 1)); f = i - k
    x = STEP0[0] + (NSTEP - i) * RUN - 10; y_step = STEP0[1] - (NSTEP - k - 1) * RISE - RISE
    y = lerp(y_step, y_step + RISE, f) - 70 * math.sin(math.pi * f) * (1 - u * .6) - 36
    if u >= 1: x, y = STEP0[0] - 70, STEP0[1] - 36
    shadow(c, x, (y_step + RISE if u < 1 else STEP0[1]), 40, 80); school_bag(c, x, y, -u * 720 if u < 1 else -12)
def wall_shadows(c, t):                                                # on "beats": the boys' shadows grow on the stairwell wall (nothing else shown)
    u = ease((t - C['beats'] + .1) / .9)
    if u <= 0: return
    for i, (x, h) in enumerate(BOYS):
        sil(c, 1560 + i * 170 - 120 * u, 832, h * (1.2 + 1.1 * u), arm_up=.6 * math.sin(t * 9 + i) ** 2 if u > .3 else 0, a=int(110 * u))
KID_SC = Actor('musk_kid', 520, 975, .6, face=.45, light=1, motion=True, eyes='half', mouth='flat', brow=.5, brow_tilt=.5)
KID_SC.pose(0, ('down', 'down')); KID_SC.walk_to(L['n013'], C['any'] + .4, 1260)
P_SC = [(L['n013'] - .45, 2.2, 600, 560), (L['n013'] + .5, 1.12, 760, 560), (C['any'] + .1, 1.08, 1300, 560), (L['n014'] + .1, 1.1, 1480, 540)]   # corridor
KID_LAND = Actor('musk_kid', 2630, LANDING_Y, .6, face=.5, light=1, eyes='half', mouth='flat', brow=.5, brow_tilt=.5)                        # "One day": the landing
KID_LAND.pose(0, ('down', 'down')); KID_LAND.expression(C['group'] + .2, eyes='dot', mouth='flat', brow=.7, brow_tilt=.6)
KID_LAND.pose(C['throws'] - .25, ('shrug', 'shrug')); KID_LAND.expression(C['throws'] - .25, eyes='wide', mouth='o', brow=-.3)
KID_LAND.pose(C['beats'], ('facepalm', 'down')); KID_LAND.expression(C['beats'], eyes='closed', mouth='flat', brow=.8, brow_tilt=.8)
P_SC2 = [(L['n014'] - .25, 1.5, 2420, 400), (C['group'] + .3, 1.4, 2420, 405), (C['throws'], 1.35, 2400, 420), (C['concrete'] + .3, 1.05, 2185, 540),
         (C['beats'] + .2, 1.05, 2185, 540), (C['out_end'], 1.35, 2440, 420)]                                      # landing -> whole stairwell -> back on him

# ================================================================== PLACE 6: hospital room (night)
MON = (372, 400, 560, 532)                                             # heart monitor screen (drawn live; the camera dives into it)
def hs_main(c):
    grad(c, skia.Rect(0, 0, W, 880), '#6E8C96', '#4A6470'); box(c, 0, 868, W, 884, '#8A9AA0'); grad(c, skia.Rect(0, 884, W, H), '#7A8088', '#5A6068')
    for x in range(-200, W, 160): c.drawLine(x, 884, x + 120, H, P('#6A7078', stroke=2))
    grad(c, skia.Rect(1150, 170, 1550, 520), '#0B1230', '#22306A'); c.drawCircle(1460, 240, 26, P('#F4EBD0')); glow(c, 1460, 240, 110, '#DCE4FF', 70)   # window + moon
    for k in range(12): c.drawRect(skia.Rect(1150, 175 + k * 26, 1550, 185 + k * 26), P('#C9D3DA', a=210))      # blinds, half open
    c.drawRect(skia.Rect(1138, 160, 1562, 172), P('#E8ECEE')); c.drawRect(skia.Rect(1138, 518, 1562, 532), P('#E8ECEE'))
    c.drawLine(470, 880, 470, 560, P('#9AA4B0', stroke=10)); box(c, 400, 860, 540, 884, '#7A8490', r=6)    # monitor stand
    box(c, 352, 384, 580, 552, '#2A2E36', '#1E2228', r=14)                                                     # monitor body (screen live)
    c.drawLine(280, 880, 280, 300, P('#C9CED8', stroke=6)); c.drawLine(250, 300, 310, 300, P('#C9CED8', stroke=5)); box(c, 290, 310, 330, 380, '#DDEFF8', r=10)   # IV pole + bag
    c.drawPath(skia.Path().moveTo(310, 380).cubicTo(330, 500, 520, 560, 640, 720), P('#DDEFF8', stroke=3))
    box(c, 600, 560, 650, 900, '#C9CED8', '#9AA4B0', r=10)                                                     # bed head rail
    box(c, 640, 690, 800, 770, '#FFFFFF', '#E6E6E2', r=26)                                                     # pillow
    box(c, 1390, 640, 1580, 676, '#3E5A6E', '#2E4656', r=8); box(c, 1390, 780, 1580, 810, '#3E5A6E', '#2E4656', r=6)   # visitor chair
    for x in (1400, 1570): c.drawLine(x, 676, x, 900, P('#2A3A46', stroke=8))
    box(c, 1600, 760, 1770, 900, '#E8E2D2', '#C9C2B0', r=6); drop(c, 1600, 890, 1770, 906, 4, 70, 8, 0, 4)     # bedside cabinet
    c.drawRect(skia.Rect(1640, 690, 1680, 760), P('#CFE3F0', a=200))                                          # vase + flowers
    for k, col in enumerate(('#F4C860', '#E8A0C0', '#FFFFFF', '#E8A0C0', '#F4C860')): c.drawCircle(1630 + k * 13, 672 - 10 * math.sin(k), 13, P(col))
def hs_near(c):
    gpath(c, rr(640, 746, 1330, 850, 18), '#9FC0D8', '#7FA2BE')                                               # blue blanket over his legs
    for k in range(5): c.drawLine(700 + k * 120, 760, 760 + k * 120, 840, P('#8AAECA', stroke=4))
    box(c, 640, 846, 1330, 892, '#C9CED8', '#9AA4B0', r=8); c.drawRect(skia.Rect(700, 700, 1270, 712), P('#C9CED8'))   # bed frame + side rail
    for x in (712, 1258): box(c, x - 7, 706, x + 7, 848, '#B4BAC6', '#9AA4B0', r=3)                                   # rail posts down to the frame
    for x in (680, 1290): box(c, x - 12, 892, x + 12, 950, '#7A8490'); c.drawCircle(x, 954, 14, P('#2A2E36'))
    drop(c, 640, 950, 1330, 970, 4, 80, 12, 0, 6)
HOSP = Place('hospital', {'main': (1.0, hs_main, W), 'near': (1.06, hs_near, W)})
def ecg(c, t, vw=1920, vh=1440):                                        # heart monitor: navy screen, white trace scrolling, beep blip
    c.drawRect(skia.Rect(0, 0, vw, vh), P('#0B1230'))
    for g in range(0, vw, 120): c.drawLine(g, 0, g, vh, P('#1A2A56', stroke=3))
    for g in range(0, vh, 120): c.drawLine(0, g, vw, g, P('#1A2A56', stroke=3))
    p = skia.Path(); first = True; head = (t * 600) % vw
    for x in range(0, vw, 12):
        ph = ((x - head) % 600) / 600; y = vh / 2
        if .40 < ph < .44: y -= 360 * math.sin((ph - .40) / .04 * math.pi)
        elif .44 < ph < .47: y += 140 * math.sin((ph - .44) / .03 * math.pi)
        if C['twelve'] - 2.6 > t > C['hides'] - .6: y = vh / 2                     # the line goes flat right before it becomes the cursor line
        (p.moveTo if first else p.lineTo)(x, y); first = False
    c.drawPath(p, P('#E6F0FF', stroke=14)); txt(c, '72', vw - 220, 260, 160, '#E6F0FF', BC)
def hospital_live(c, t):
    inset(c, MON, ecg, t); glow(c, (MON[0] + MON[2]) / 2, (MON[1] + MON[3]) / 2, 200, '#8CA8F0', 60)
    school_bag(c, 1485, 744, 0, 1.0)                                    # the same school bag, on the visitor chair
    k = pop(t, C['hospital'], .3)
    if k > 0: c.save(); c.translate(1726, 712); c.rotate(8); c.scale(k, k); drop(c, -36, -50, 36, 50, 3, 80, 6, 3, 4); box(c, -36, -50, 36, 50, '#FFE48A', r=3); txt(c, 'GET', 0, -6, 22, PP.INK, BC); txt(c, 'WELL', 0, 20, 22, PP.INK, BC); c.restore()
KID_H = Actor('musk_kid', 760, 905, .6, face=.2, light=1, eyes='closed', mouth='o', brow=.7, brow_tilt=.7)
KID_H.pose(0, ('down', 'down')); KID_H.expression(C['hospital'] + .3, eyes='half', mouth='flat', brow=.55, brow_tilt=.6)
def bandage(c, a):                                                       # a white band round the forehead (over the hair), gauze pad at the temple
    s_, x = a.s, a.x; top, bot = a.y - 541 * s_, a.y - 513 * s_
    band = skia.Path(); band.moveTo(x - 106 * s_, top + 4 * s_); band.quadTo(x, top - 6 * s_, x + 106 * s_, top + 4 * s_)
    band.lineTo(x + 106 * s_, bot + 4 * s_); band.quadTo(x, bot - 6 * s_, x - 106 * s_, bot + 4 * s_); band.close()
    c.drawPath(band, P('#FFFFFF')); c.drawPath(band, P('#1E1E28', stroke=3.2 * s_ * 2))
    c.drawLine(x - 80 * s_, bot - 6 * s_, x + 80 * s_, bot - 6 * s_, P('#DCDCD8', stroke=4 * s_))
    box(c, x + 44 * s_, top - 4 * s_, x + 82 * s_, bot + 6 * s_, '#F2F2EE', '#DCDCD6', r=4 * s_)
MZ = 1 + (W / (MON[2] - MON[0]) - 1); MF = ((MON[0] + MON[2]) / 2, (MON[1] + MON[3]) / 2)
P_HS = [(L['n015'], 3.0, 1485, 730), (L['n015'] + .35, 2.6, 1440, 720), (C['hospital'] - .1, 1.15, 1000, 600), (L['n016'] + .3, 1.2, 960, 590),
        (C['denies_end'] - .1, 1.25, 900, 580), (C['denies_end'] + .2, 1.5, 700, 520), (L['n017'] - .02, MZ, *MF)]
def bio_page(c, t):                                                     # n016: a page from the 2023 biography, over the blurred room
    u = ease((t - C['biographer'] + .5) / .4) * (1 - ease((t - C['denies_end'] - .05) / .3))
    if u <= 0: return
    c.saveLayerAlpha(None, int(255 * u)); c.save(); c.translate(0, 40 * (1 - u))
    PP.card(c, 960, 470, 1180, 560, -1, '#FBF6E8', '#F2EAD4')
    c.drawString('FROM HIS 2023 BIOGRAPHY', 60, 80, font(BC, 38), P(PP.GREY)); c.drawLine(60, 100, 1120, 100, P(PP.LINE, stroke=3))
    lines = [('His father took the other', C['took']), ("boy's side and called him", C['took'] + .9), ('worthless.', C['called'] + .2)]
    fo = font(TY, 64)
    for i, (s, t0) in enumerate(lines):
        n = int(clamp((t - t0) / max(.5, len(s) * .03)) * len(s)); c.drawString(s[:n], 70, 200 + i * 100, fo, P(PP.INK))
    v = clamp((t - C['worthless']) / .35)
    if v > 0: c.drawLine(70, 420, 70 + fo.measureText('worthless') * v, 420, P(PP.CORAL, stroke=8))
    c.restore(); c.restore()
    k = pop(t, C['errol16'], .25)
    if k > 0: c.save(); c.translate(1390, 612 + 40 * (1 - u)); c.scale(k, k); PP.round_stamp(c, 'ERROL MUSK', 'DENIES IT', 0, 0, r=112, rot=-12); c.restore()   # round red stamp ON the page
    c.restore()

def hospital_frame(c, t, blur=0.0):
    z, fx, fy = cam(P_HS, t, W)
    def scene(k):
        HOSP.layer(k, 'main', z, fx, fy, live=lambda q: hospital_live(q, t)); vignette(k, 960, 520)
        k.save(); cam_scene(k, z, fx, fy, 1.0); k.clipRect(skia.Rect(0, 0, W, 768)); KID_H.draw(k, t); bandage(k, KID_H); k.restore()   # sits up in bed: nothing below the mattress
        HOSP.layer(k, 'near', z, fx, fy)
    if blur > 0:
        p = skia.Paint(ImageFilter=skia.ImageFilters.Blur(14 * blur, 14 * blur)); c.saveLayer(None, p); scene(c)
        c.drawRect(skia.Rect(0, 0, W, H), P(NAVY_D, a=int(110 * blur))); c.restore()
    else: scene(c)

# ================================================================== the timeline: one camera per place, hand-overs through objects
def card_open(c, t):                                                    # the chapter page exactly as the opening leaves it: Pretoria out of focus behind
    cine_bg(c, t, T_TITLE, lambda k: s_street1(k, t), 24 * (1 - ease((t - T_START - .05) / .45)));    cine_text(c, t, CH1['t0'], T_START + .1, [(CH1['title'].upper(), 540, 120, WHITE, AL), ('PRETORIA, SOUTH AFRICA', 640, 46, SOFT, BC)])
    u = ease((t - CH1['t0'] - .3) / .6) * (1 - ease((t - T_START - .1) / .35)); c.drawRect(skia.Rect(960 - 260 * u, 576, 960 + 260 * u, 580), P(GOLD))
def card_ch2(c, t):                                                     # behind: the map he is leaving, out of focus
    cine_bg(c, t, CH2['t0'], lambda k: s_bed2(k, min(t, CH2['t0'] + .3))); cine_text(c, t, CH2['t0'], 999, [(CH2['title'].upper(), 540, 120, WHITE, AL), ('SOUTH AFRICA TO CANADA', 640, 46, SOFT, BC)])
    u = ease((t - CH2['t0'] - .3) / .6); c.drawRect(skia.Rect(960 - 260 * u, 576, 960 + 260 * u, 580), P(GOLD))

def s_street1(c, t): street_frame(c, t, P_ST1)
def s_bed1(c, t): bedroom_frame(c, t, P_BD1, [KID_BED])
def s_hall(c, t):
    z, fx, fy = cam(P_HALL, t, W)
    HALL.layer(c, 'main', z, fx, fy, live=lambda k: (crayon_family(k, t), headlights(k, t))); vignette(c, 960, 500)
def s_street2(c, t): street_frame(c, t, P_ST2, [KID_ST])
def s_father(c, t):
    z, fx, fy = cam(P_FH, t, W)
    FATHER.layer(c, 'main', z, fx, fy); vignette(c, 960, 480)
    c.save(); cam_scene(c, z, fx, fy, 1.0); quote_card(c, t); c.restore()
def s_school(c, t):                                                   # the corridor: he walks in with his bag
    z, fx, fy = cam(P_SC, t, KW)
    SCHOOL.layer(c, 'main', z, fx, fy, live=lambda k: bell_ring(k, t)); vignette(c, 960, 500)
    c.save(); cam_scene(c, z, fx, fy, 1.0); KID_SC.draw(c, t); x = KID_SC._pos(t)[0]; school_bag(c, x + 56, KID_SC.y - 76, 0, .8); c.restore()
def s_stairs(c, t):                                                   # "One day": the landing, the boys, the bag down the stairs, blackout on him
    z, fx, fy = cam(P_SC2, t, KW)
    SCHOOL.layer(c, 'main', z, fx, fy, live=lambda k: (wall_shadows(k, t), boys(k, t), falling_bag(k, t))); vignette(c, *to_screen(2700, 300, z, fx, fy))
    c.save(); cam_scene(c, z, fx, fy, 1.0); KID_LAND.draw(c, t)
    if t < C['throws'] - .05: school_bag(c, KID_LAND.x - 56, KID_LAND.y - 76, 0, .8)
    c.restore()
    iris = ease((t - C['blacks']) / (C['out_end'] - C['blacks'] + .1))
    if iris > 0:                                                         # "blacks out": the picture closes to black on his face
        hx, hy = to_screen(KID_LAND.x, KID_LAND.y - 290 * KID_LAND.s, z, fx, fy)
        r = lerp(1500, 0, iris); p = skia.Path(); p.addRect(skia.Rect(0, 0, W, H)); p.addCircle(hx, hy, max(r, .1)); p.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(p, P('#000000')); c.drawRect(skia.Rect(0, 0, W, H), P('#000000', a=int(255 * ease((iris - .7) / .3))))
def s_hospital(c, t):
    b = ease((t - C['biographer'] + .5) / .4) * (1 - ease((t - C['denies_end'] - .05) / .3))
    hospital_frame(c, t, b); bio_page(c, t)
    fade = 1 - ease((t - L['n015']) / .5)
    if fade > 0: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', a=int(255 * fade)))
def s_bed2(c, t): bedroom_frame(c, t, P_BD2, [KID_DESK])

SEQ = [  # (start, end, draw) - each hand-over is a short dissolve while the camera pushes THROUGH an object
    (T_START, CH1['t1'] + .35, card_open),
    (CH1['t1'] - .05, L['n009'] + .05, s_street1),
    (L['n009'] - .3, L['n010'] + .05, s_bed1),
    (L['n010'] - .3, L['n011'] + .05, s_hall),
    (L['n011'] - .3, L['n012'] + .05, s_street2),
    (L['n012'] - .3, L['n013'] + .1, s_father),
    (L['n013'] - .35, L['n014'] + .05, s_school),
    (L['n014'] - .25, C['out_end'] + .45, s_stairs),
    (C['out_end'] + .4, L['n017'] + .05, s_hospital),
    (L['n017'] - .2, CH2['t0'] + .3, s_bed2),
    (CH2['t0'] - .1, T_END + 1, card_ch2)]
PLACES = {s_street1: STREET, s_street2: STREET, s_bed1: BEDROOM, s_bed2: BEDROOM, s_hall: HALL, s_father: FATHER, s_school: SCHOOL, s_stairs: SCHOOL, s_hospital: HOSP}

def frame(c, t):
    c.clear(skia.ColorBLACK)
    live = [(a, b, f) for a, b, f in SEQ if a <= t < b]
    for i, (a, b, f) in enumerate(live):
        if i == 0: f(c, t); continue
        al = ease((t - a) / (live[i - 1][1] - a))                     # dissolve over the overlap
        c.saveLayerAlpha(None, int(255 * al)); f(c, t); c.restore()
    letterbox(c, 1 - ease((t - CH1['t1'] + .1) / .45) if t < CH2['t0'] else ease((t - CH2['t0']) / .5))
    # ---- hud: place / date / name tags (outside the camera, never cropped)
    def fading(t0, t1, fn):
        a = clamp((t1 - t) / .3)
        if t0 <= t < t1 and a > 0: c.saveLayerAlpha(None, int(255 * a)); fn(clamp((t - t0) / .6)); c.restore()
    fading(C['pretoria'] - .1, C['born'] - .2, lambda u: widgets.place_tag(c, 'Pretoria', u, 'South Africa'))
    fading(C['y1971'], L['n009'] - .1, lambda u: widgets.date_tag(c, '1971', u))
    fading(C['reads'] - .1, C['comic'] + .4, lambda u: widgets.lower_third(c, 'Elon Musk', 'Pretoria, South Africa', u))
    fading(C['nine'] - .1, L['n011'] - .1, lambda u: widgets.date_tag(c, '1979', u))
    fading(C['years'], C['diff_end'], lambda u: widgets.date_tag(c, '2017', u))
    fading(C['twelve'], C['magazine'] - .2, lambda u: widgets.date_tag(c, 'Age 12', u))
    if CH1['t1'] + .2 < t < CH2['t0']: captions(c, t, CAPS)

def main():
    t0 = time.time(); s = skia.Surface(W, H); c = s.getCanvas(); out = HERE / 'previews'; out.mkdir(exist_ok=True)
    if sys.argv[1:2] == ['still']:
        for a in sys.argv[2:]:
            t = float(a); frame(c, t); p = out / f'ch1_{t:06.2f}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
        return
    path = out / 'flat_ch1_v1.mp4'; n = int(round((T_END - T_START) * FPS))
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-ss', str(T_START), '-i', str(FULL / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-t', str(T_END - T_START),
                           '-c:v', 'libx264', '-preset', 'medium', '-b:v', '24M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', str(path)], stdin=subprocess.PIPE)
    last = None
    for f in range(n):
        t = T_START + f / FPS; cur = [PLACES.get(fn) for a, b, fn in SEQ if a <= t < b]
        for pl in set(PLACES.values()):                                   # free the baked layers of places that are done
            if pl.img is not None and pl not in cur and pl is not last: pl.drop()
        frame(c, t); ff.stdin.write(s.toarray(colorType=skia.kBGRA_8888_ColorType).data)
    ff.stdin.close(); ff.wait(); print(path, f'{n} frames in {time.time() - t0:.1f} s')

if __name__ == '__main__': main()
