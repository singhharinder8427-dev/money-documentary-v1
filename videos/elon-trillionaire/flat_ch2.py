"""Chapter 2 "One-Way Ticket" (n021-n034) in the LOCKED flat 2.5D style (owner, flat_trial_bank30_v4.mp4, 5 Dec 2026).
Starts at 90.6 s on the "ONE-WAY TICKET" page where Chapter 1 ends; ends at 157.1 s on the "ALL IN" page.
Every picture sits on the REAL spoken word (flat_words_all.json). Rules from FIXES 66-70 kept: everything seen through a window is
clipped to the glass (window_view / oval_view), chapter pages = the next place out of focus (no stars), stamps red, characters grounded,
furniture that hides a character is drawn AFTER the character (depth order), no name tags on generic roles.

Research checklists (CLAUDE.md 3f), what makes each place readable at a glance:
 plane     1989 cabin: oval windows with a pull-down shade, overhead bins with latches, reading lights, 3-3 seats with white headrest
           covers, armrests, drop-down ceiling CRT showing the flight map; night sky + moonlit cloud tops outside.
 farm      Canadian prairie farm: wide sky, golden wheat, red barn with white trim + hay loft door, grey silo, wooden rail fence,
           round hay bales, a tractor working the field.
 sawmill   timber shed: big circular saw on a carriage, logs rolling in, sawdust, stacked planks, hard hats on pegs, light shafts.
 dorm      small dorm room: single bed + pillow + blanket, desk + lamp + books, science poster, college pennants, window at night.
 stanford  Main Quad: sandstone arcade with round arches, red-tile roofs, Memorial Church gable with a gold mosaic, palms, paving.
 zip2      tiny 1995 office in Palo Alto: glass door with the name painted on, two desks with beige CRT computers, whiteboard,
           newspapers, ceiling tubes, a couch under the window (he slept there), a gym bag + towel (he showered at the Y).
 bank      the hero First City Bank lobby from the opening (same layers): tellers behind brass-framed glass, TV, vault, rope queue.
 vault     inside the vault: round steel door with locking bolts, safe-deposit box wall, shelves of cash bricks, gold bars, steel carts.
 nursery   night: empty crib with a folded blanket, a mobile, a night light, moonlit window. Nothing else is shown.

Brand colours of real companies (rule 3b; listed in sources.md): Compaq red #E2231A, PayPal navy #003087 + light blue #009CDE,
eBay letters #E53238 / #0064D2 / #F5AF02 / #86B817, Queen's University red #B90E31 gold #FABD0F blue #11335D, Penn red #990000 blue #011F5B.
   cd .claude/skills/documentary-animator && python ../../../videos/elon-trillionaire/flat_ch2.py [still SECONDS ...]"""
import sys, math, random, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import skia
from flat25 import *                                           # noqa: F401,F403
from flat25 import _rgb, _rgba
from engine.actor import Actor
from engine import widgets, paper as PP, kit
import props_elon as PE
import flat_trial_bank30 as B                                  # the approved bank lobby (layers + screen look)

CH2, CH3 = TIM['chapters'][1], TIM['chapters'][2]
T_START, T_END = 90.6, round(CH3['t1'] - .1, 2)
LIDS = ['n%03d' % i for i in range(21, 35)]
CAPS = make_caps(LIDS)
L = {lid: TIM['lines'][lid]['t0'] for lid in LIDS + ['n035']}
w, we = wt, wend
C = dict(june=w('n021', 'June'), seventeen=w('n021', 'seventeen,'), plane=w('n021', 'plane'), canada=w('n021', 'Canada,'), mostly=w('n021', 'mostly'), own=w('n021', 'own.'),
         farm=w('n022', 'farm.'), he2=w('n022', 'He', 2), lumber=w('n022', 'lumber'),
         then=w('n023', 'Then'), college=w('n023', 'college.'), canada2=w('n023', 'Canada,'), penn=w('n023', 'Pennsylvania.'),
         y1995=w('n024', '1995.'), phd=w('n024', 'Ph.D.'), stanford=w('n024', 'Stanford.'), quits=w('n024', 'quits'), two=w('n024', 'two'), days_end=we('n024', 'days.'),
         brother=w('n025', 'brother'), zip2=w('n025', 'Zip2.'), maps=w('n025', 'maps'), listings=w('n025', 'business'), papers=w('n025', 'newspapers.'),
         afford=w('n026', 'afford'), apartment=w('n026', 'apartment.'),
         sleeps=w('n027', 'sleeps'), couch=w('n027', 'couch'), showers=w('n027', 'showers'), y=w('n027', 'Y.'),
         y1999=w('n028', '1999.'), compaq=w('n028', 'Compaq'), three=w('n028', 'three'), dollars28=we('n028', 'dollars.'), seven=w('n028', 'seven'),
         share=w('n029', 'share'), twentytwo=w('n029', 'twenty-two'), age=w('n029', 'twenty-eight.'),
         xcom=w('n032', 'X.com,'), turns=w('n032', 'turns'), paypal=w('n032', 'PayPal.'),
         y2002=w('n033', '2002,'), ebay=w('n033', 'eBay'), one=w('n033', 'one'), dollars33=we('n033', 'dollars.'), half=we('n033', 'half'), musk=w('n033', 'Musk'), hundred=w('n033', 'hundred'), million_end=we('n033', 'million.'),
         year34=w('n034', 'year,'), son=w('n034', 'son'), ten=w('n034', 'ten'))

def oval_view(c, cx, cy, rx, ry, draw):
    """Window view clipped to an oval pane (FIXES 68: nothing outside the glass)."""
    c.save(); p = skia.Path(); p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry)); c.clipPath(p, doAntiAlias=True); draw(c); c.restore()
def hand_at(a, t, side):
    """Approximate screen position (layer coords) of an actor's hand: side -1 = image-left arm, +1 = image-right arm."""
    arms = a._arms(t); arm = arms[0 if side < 0 else 1]; arm = arm if isinstance(arm, str) else arm[1]
    hx, hy = kit.ARM[arm][1]; x, y = a._pos(t)[:2]; return x + side * abs(hx) * a.s * (1 if hx <= 0 else -1) * -1 * -1, y + hy * a.s
def night_sky(c, x0, y0, x1, y1, t, moon=None, stars=40, seed=4):
    grad(c, skia.Rect(x0, y0, x1, y1), '#0B1230', '#3A2E6E'); rnd = random.Random(seed)
    for k in range(stars): c.drawCircle(rnd.uniform(x0, x1), rnd.uniform(y0, y0 + (y1 - y0) * .7), rnd.uniform(.8, 2.2), P(WHITE, a=int(110 + 90 * math.sin(t * 2 + k))))
    if moon: glow(c, *moon, 90, '#FFF3D0', 90); c.drawCircle(*moon, 26, P('#FFF3D0'))
def whip(c, t, tc, fa, fb, d=.16):
    """Whip pan: A streaks off to the left, B streaks in from the right (horizontal motion blur)."""
    u = (t - tc) / d
    f, sh = (fa, -900 * ease(u + 1) ** 2) if t < tc else (fb, 900 * (1 - ease(u)) ** 2)
    bl = 60 * (1 - abs(clamp(abs(u))) if abs(u) < 1 else 0) + 60 * max(0, 1 - abs(u))
    c.save(); c.translate(sh, 0); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(max(bl, .1), .1))); f(c, t); c.restore(); c.restore()

# ================================================================== PLACE 1: the plane (n021), night flight
WIN_O = (430, 430, 118, 158)                                    # oval window (cx, cy, rx, ry)
MONI = (1480, 250, 1760, 410)                                   # drop-down ceiling monitor (screen, drawn live)
def pl_main(c):
    grad(c, skia.Rect(0, 0, W, H), '#E7E2D6', '#C9C1AF')                                    # cabin wall
    c.drawPath(skia.Path().moveTo(0, 0).lineTo(W, 0).lineTo(W, 120).quadTo(960, 40, 0, 120).close(), P('#B7B0A0'))   # curved ceiling
    for x in range(-40, W, 380):                                                             # overhead bins with latches + reading lights
        box(c, x + 6, 70, x + 370, 236, '#EFEBE2', '#D3CCBC', 14); c.drawRect(skia.Rect(x + 6, 226, x + 370, 236), P('#A69F90'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 160, 196, x + 216, 214), 6, 6), P('#8E8778'))
        c.drawCircle(x + 90, 256, 9, P('#FFF3D0')); glow(c, x + 90, 262, 60, '#FFD58A', 70)
    for cx in (WIN_O[0] - 560, WIN_O[0], WIN_O[0] + 560 + 1000):                             # window surrounds (the left + right ones out of shot)
        c.drawOval(skia.Rect(cx - 150, WIN_O[1] - 196, cx + 150, WIN_O[1] + 196), P('#F4F1EA')); c.drawOval(skia.Rect(cx - 150, WIN_O[1] - 196, cx + 150, WIN_O[1] + 196), P('#B9B2A2', stroke=4))
        c.drawOval(skia.Rect(cx - WIN_O[2] - 10, WIN_O[1] - WIN_O[3] - 10, cx + WIN_O[2] + 10, WIN_O[1] + WIN_O[3] + 10), P('#8E8778'))
    grad(c, skia.Rect(0, 700, W, H), '#3A4268', '#232A48')                                  # lower wall + floor carpet
    c.drawRect(skia.Rect(0, 698, W, 706), P('#A69F90'))
    for x0 in (760, 1060, 1360):                                                             # the three seats of his row: backs + white headrest covers
        box(c, x0, 470, x0 + 290, 940, '#2B4C8C', '#1D3566', 36); box(c, x0 + 40, 486, x0 + 250, 600, '#F4F6FA', '#DCE2EC', 18)
        c.drawRect(skia.Rect(x0 + 30, 640, x0 + 260, 646), P('#24407A'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(MONI[0] - 14, MONI[1] - 14, MONI[2] + 14, MONI[3] + 14), 10, 10), P('#2A2D36'))   # drop-down CRT housing
    c.drawRect(skia.Rect((MONI[0] + MONI[2]) / 2 - 10, 236, (MONI[0] + MONI[2]) / 2 + 10, MONI[1] - 14), P('#2A2D36'))
def pl_front(c):                                                 # cushions + armrests in FRONT of him (he sits: hides below the waist)
    for x0 in (760, 1060, 1360):
        box(c, x0 + 20, 940, x0 + 270, H + 20, '#1A2C55', '#101C38', 10)                     # seat base down to the floor
        box(c, x0 - 10, 846, x0 + 300, 960, '#30549A', '#1F3A70', 26); c.drawRect(skia.Rect(x0 - 10, 950, x0 + 300, 990), P('#000000', blur=12, a=80))
    for x in (745, 1050, 1350, 1655):
        box(c, x - 18, 800, x + 18, 900, '#5E6678', '#3E4556', 10); box(c, x - 26, 790, x + 26, 812, '#8C93A4', '#6E7588', 8)
    box(c, 1110, 790, 1290, 850, '#C9D3EA', '#A9B5D0', 18)                                  # a folded blanket on the empty middle seat
    c.drawRect(skia.Rect(1110, 812, 1290, 818), P('#8E9CBC'))
def pl_fore(c):                                                  # the next row's seat back, close to the lens (right edge)
    box(c, 1760, 380, 2140, 1100, '#22407A', '#152A55', 48); box(c, 1800, 400, 2100, 520, '#E8ECF4', '#C9D1E0', 22)
PLANE = Place('plane', {'main': (1.0, pl_main, W), 'front': (1.0, pl_front, W), 'fore': (1.3, pl_fore, W + 400)})
def plane_window(c, t):
    cx, cy, rx, ry = WIN_O
    def view(k):
        night_sky(k, cx - rx, cy - ry, cx + rx, cy + ry, t, moon=(cx + 50, cy - 80), stars=24)
        rnd = random.Random(7); off = (t * 60) % 400                                        # moonlit cloud tops drifting past
        for i in range(14):
            x = cx - rx - 200 + ((rnd.uniform(0, 800) - off) % 800); y = cy + 40 + rnd.uniform(0, 110)
            k.drawOval(skia.Rect(x - 80, y - 26, x + 80, y + 26), P('#9AA6CC', a=200)); k.drawOval(skia.Rect(x - 60, y - 36, x + 40, y + 6), P('#C9D3EA', a=210))
        k.drawRect(skia.Rect(cx - rx, cy - ry, cx + rx, cy - ry + 40), P('#E7E2D6'))           # the shade, pulled up
    oval_view(c, cx, cy, rx, ry, view)
    c.drawOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry), P('#FFFFFF', a=30, stroke=6))
def flight_map(c, t):                                            # the ceiling monitor: route South Africa -> Canada, the plane icon moves
    grad(c, skia.Rect(0, 0, W, H), '#16305E', '#0B1230'); rnd = random.Random(2)
    land = '#3E5A8C'
    for (x, y, rx_, ry_) in ((1300, 760, 220, 260), (1180, 380, 200, 180), (560, 300, 300, 200), (700, 700, 140, 230)):   # rough continents (Africa, Europe, N + S America)
        c.drawOval(skia.Rect(x - rx_, y - ry_, x + rx_, y + ry_), P(land))
    a, b = (1330, 900), (520, 300)                                                          # Pretoria -> Toronto
    u = ease((t - C['canada'] + .1) / .8)
    p = skia.Path(); p.moveTo(*a); mx, my = (a[0] + b[0]) / 2, min(a[1], b[1]) - 260
    for k in range(int(40 * u) + 1):
        s = k / 40; x = (1 - s) ** 2 * a[0] + 2 * (1 - s) * s * mx + s * s * b[0]; y = (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * my + s * s * b[1]
        if k % 2 == 0: c.drawCircle(x, y, 9, P(GOLD))
    s = max(u, .01); px = (1 - s) ** 2 * a[0] + 2 * (1 - s) * s * mx + s * s * b[0]; py = (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * my + s * s * b[1]
    c.drawCircle(*a, 18, P(WHITE)); c.drawCircle(*b, 18 * clamp(u * 3 - 2) + .1, P(GOLD))
    c.save(); c.translate(px, py); c.rotate(-60); c.drawPath(poly([(0, -40), (12, 0), (40, 14), (12, 14), (8, 36), (-8, 36), (-12, 14), (-40, 14), (-12, 0)]), P(WHITE)); c.restore()
    txt(c, 'SOUTH AFRICA', 1330, 990, 64, WHITE, BC); txt(c, 'CANADA', 520, 230, 80, GOLD if u > .9 else WHITE, BC)
TEEN_P = Actor('musk_teen', 905, 1060, .78, face=-.55, light=1, motion=True, mouth='flat', brow=.2)
TEEN_P.pose(0, ('down', 'down')); TEEN_P.expression(C['plane'], face=0); TEEN_P.look_at(C['seventeen'] - .3, 1500, .3); TEEN_P.look_at(C['mostly'], 1200, .4)
TEEN_P.expression(C['mostly'], eyes='half', brow=.45, brow_tilt=.4)
P_PL = [(T_START + .25, 3.4, WIN_O[0] - 40, WIN_O[1]), (C['june'] + .3, 3.0, WIN_O[0] - 80, WIN_O[1]), (C['seventeen'] - .15, 1.45, 850, 560),
        (C['plane'] + .1, 1.12, 960, 560), (C['canada'] + .1, 3.0, 1620, 330), (C['mostly'] - .1, 2.9, 1620, 335), (C['mostly'] + .45, 1.35, 1180, 640), (L['n022'] + .1, 1.5, 1180, 640)]
def s_plane(c, t, path=None):
    z, fx, fy = cam(path or P_PL, t, W)
    PLANE.layer(c, 'main', z, fx, fy, live=lambda k: (plane_window(k, t), inset(k, MONI, flight_map, t)))
    vignette(c, *to_screen(900, 560, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: TEEN_P.draw(k, t))
    PLANE.layer(c, 'front', z, fx, fy); PLANE.layer(c, 'fore', z, fx, fy)
def inset(c, rect, fn, t, vw=1920, vh=1080):
    c.save(); c.clipRect(skia.Rect(*rect)); c.translate(rect[0], rect[1]); c.scale((rect[2] - rect[0]) / vw, (rect[3] - rect[1]) / vh); fn(c, t); c.restore()

# ================================================================== PLACE 2: the farm (n022a, day)
FW = 2400
def farm_sky(c):
    grad(c, skia.Rect(0, 0, FW, 700), '#7FB6E8', '#DDEFFB')
    for x, y, s in ((300, 160, 1), (1100, 110, 1.3), (1900, 190, .9)):
        for dx, dy, r in ((0, 0, 60), (60, -20, 70), (130, 0, 55), (60, 20, 60)): c.drawCircle(x + dx * s, y + dy * s, r * s, P(WHITE, a=230))
    c.drawPath(skia.Path().moveTo(0, 640).cubicTo(600, 560, 1300, 620, FW, 570).lineTo(FW, 700).lineTo(0, 700).close(), P('#9FB7A0'))   # far hills
def farm_main(c):
    gpath(c, skia.Path().addRect(skia.Rect(0, 640, FW, H)), '#E9C46A', '#C9962E')          # wheat field
    for k in range(260):
        rnd = random.Random(k); x = rnd.uniform(0, FW); y = rnd.uniform(660, H); c.drawLine(x, y, x + 6, y - 18 - (y - 640) * .04, P('#B98424', stroke=2))
    bx = 1500                                                                               # red barn, white trim, hay-loft door
    box(c, bx, 430, bx + 420, 700, '#B23A2E', '#8E2A22'); c.drawPath(poly([(bx - 30, 440), (bx + 210, 300), (bx + 450, 440)]), P('#5A2A24'))
    for x in range(bx + 20, bx + 420, 40): c.drawLine(x, 450, x, 700, P('#9A3026', stroke=2))
    box(c, bx + 150, 560, bx + 270, 700, '#7A2620'); c.drawLine(bx + 150, 560, bx + 270, 700, P(WHITE, stroke=8)); c.drawLine(bx + 270, 560, bx + 150, 700, P(WHITE, stroke=8))
    c.drawRect(skia.Rect(bx + 150, 560, bx + 270, 700), P(WHITE, stroke=8)); box(c, bx + 175, 360, bx + 245, 430, '#3A1A16'); c.drawRect(skia.Rect(bx + 175, 360, bx + 245, 430), P(WHITE, stroke=6))
    box(c, bx + 470, 300, bx + 590, 700, '#B9C2CC', '#8A94A0'); c.drawOval(skia.Rect(bx + 470, 270, bx + 590, 330), P('#9AA3AE'))   # silo
    for x in range(0, FW, 220):                                                             # wooden rail fence
        c.drawRect(skia.Rect(x, 720, x + 14, 820), P('#7A5A3A'))
    for y in (740, 780): c.drawRect(skia.Rect(0, y, FW, y + 10), P('#8A6A48'))
    for x, y, r in ((520, 840, 70), (700, 880, 80), (2150, 860, 74)):                       # round hay bales + shadows
        shadow(c, x, y + r * .9, r, 90); c.drawCircle(x, y, r, P('#D9B25A')); c.drawCircle(x, y, r * .6, P('#C9A048', stroke=6)); c.drawCircle(x, y, r * .25, P('#C9A048', stroke=5))
FARM = Place('farm', {'sky': (.6, farm_sky, FW), 'main': (1.0, farm_main, FW)})
def tractor(c, t):
    x = 2100 - 380 * clamp((t - L['n022'] + .3) / 2.0); y = 690
    shadow(c, x, y + 4, 70, 80); box(c, x - 60, y - 70, x + 50, y - 20, '#C8312B', '#A02620', 8); box(c, x - 40, y - 120, x + 10, y - 70, '#2A2D36')
    c.drawRect(skia.Rect(x + 30, y - 100, x + 38, y - 70), P('#2A2D36')); c.drawCircle(x - 40, y - 18, 30, P('#22252C')); c.drawCircle(x + 36, y - 10, 18, P('#22252C'))
    for k in range(4): u = (t * 1.5 + k * .25) % 1; c.drawCircle(x + 34 - 10 * u, y - 108 - 60 * u, 6 + 10 * u, P('#C9C1AF', a=int(160 * (1 - u))))
TEEN_F = Actor('musk_teen', 640, 960, .62, face=.45, light=1, motion=True, mouth='flat', brow=.25)
TEEN_F.pose(0, ('hold', 'hold')); TEEN_F.walk_to(L['n022'] - .3, C['lumber'] + .2, 980)
def bale(c, t):                                                    # the small square bale he carries
    x, y = TEEN_F._pos(t)[:2]; s = TEEN_F.s; c.save(); c.translate(x, y - 230 * s)
    box(c, -70 * s, -50 * s, 70 * s, 40 * s, '#E3BE62', '#C9A048', 6); c.drawLine(-30 * s, -50 * s, -30 * s, 40 * s, P('#8A6A30', stroke=3)); c.drawLine(30 * s, -50 * s, 30 * s, 40 * s, P('#8A6A30', stroke=3)); c.restore()
P_FARM = [(L['n022'] - .35, 1.7, 900, 260), (L['n022'] + .25, 1.25, 900, 600), (C['lumber'], 1.32, 1060, 620)]
def s_farm(c, t):
    z, fx, fy = cam(P_FARM, t, FW)
    FARM.layer(c, 'sky', z, fx, fy); FARM.layer(c, 'main', z, fx, fy, live=lambda k: tractor(k, t)); vignette(c, *to_screen(800, 720, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (TEEN_F.draw(k, t), bale(k, t)))

# ================================================================== PLACE 3: the sawmill (n022b)
SAW = (1040, 660, 150)                                             # saw blade centre + radius
def mill_main(c):
    grad(c, skia.Rect(0, 0, W, H), '#5E4128', '#3A2616')                                   # timber walls
    for x in range(0, W, 120): c.drawLine(x, 0, x, 760, P('#4E331E', stroke=3))
    for x in (300, 960, 1620):                                                              # high windows + light shafts
        box(c, x - 120, 90, x + 120, 250, '#FFF3D0', '#FFE3A0'); c.drawLine(x, 90, x, 250, P('#4E331E', stroke=8)); c.drawLine(x - 120, 170, x + 120, 170, P('#4E331E', stroke=8))
        c.drawPath(poly([(x - 120, 250), (x + 120, 250), (x + 320, 900), (x - 40, 900)]), P('#FFE3A0', a=40))
    for x in (0, 640, 1280, 1920): c.drawRect(skia.Rect(x - 26, 0, x + 26, 760), P('#3E2816'))
    c.drawRect(skia.Rect(0, 300, W, 330), P('#3E2816'))
    for i, x in enumerate((1500, 1580, 1660)):                                              # hard hats on pegs
        c.drawRect(skia.Rect(x - 4, 420, x + 4, 440), P('#2A1A0E')); c.drawPath(skia.Path().addArc(skia.Rect(x - 34, 420, x + 34, 480), 180, 180), P(('#F4C430', '#F4C430', '#FFFFFF')[i])); c.drawRect(skia.Rect(x - 42, 448, x + 42, 456), P(('#E0B020', '#E0B020', '#DDDDDD')[i]))
    grad(c, skia.Rect(0, 760, W, H), '#9A7A52', '#6E5234')                                  # floor + sawdust
    for k in range(300): rnd = random.Random(k); c.drawCircle(rnd.uniform(0, W), rnd.uniform(770, H), rnd.uniform(1, 3), P('#D9B98A', a=150))
    for k in range(5):                                                                      # log pile (left)
        for j in range(4 - k // 2):
            x, y = 120 + j * 120 + (k % 2) * 60, 900 - k * 70; c.drawCircle(x, y, 58, P('#8A5A32')); c.drawCircle(x, y, 44, P('#D9A86A')); c.drawCircle(x, y, 20, P('#B9874A', stroke=4))
    for k in range(8): box(c, 1450, 900 - k * 22, 1880, 918 - k * 22, '#E3BE8A', '#C9A06A', 3)   # plank stack (right)
    box(c, 640, 700, 1460, 760, '#5E6678', '#3E4556')                                       # saw carriage + table
    for x in (680, 1420): c.drawRect(skia.Rect(x - 16, 760, x + 16, 900), P('#3E4556'))
MILL = Place('mill', {'main': (1.0, mill_main, W)})
def saw(c, t):
    x, y, r = SAW; lx = 640 + 260 * clamp((t - C['lumber'] + .2) / 1.8)                     # a log rides into the blade
    c.save(); c.translate(x, y); c.rotate(t * 900)
    p = skia.Path()
    for i in range(48): a = i * math.pi / 24; rr_ = r if i % 2 == 0 else r - 14; (p.moveTo if i == 0 else p.lineTo)(rr_ * math.cos(a), rr_ * math.sin(a))
    p.close(); c.drawPath(p, P('#C9CFDA')); c.drawCircle(0, 0, r * .7, P('#AEB6C4')); c.drawCircle(0, 0, 18, P('#5E6678')); c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(lx - 360, 640, lx, 700), 30, 30), P('#8A5A32')); c.drawOval(skia.Rect(lx - 26, 640, lx + 26, 700), P('#D9A86A'))
    for k in range(18): rnd = random.Random(k); u = (t * 2 + rnd.random()) % 1; c.drawCircle(x - 20 - 300 * u * rnd.uniform(.4, 1), y + 30 - 140 * u + 260 * u * u, 3, P('#E3C59A', a=int(220 * (1 - u))))
TEEN_M = Actor('musk_teen', 1500, 985, .66, face=-.45, light=1, motion=True, mouth='flat', brow=.3)
TEEN_M.pose(0, ('hold', 'hold')); TEEN_M.walk_to(C['lumber'] - .3, L['n023'] + .2, 1320)
def plank(c, t):
    x, y = TEEN_M._pos(t)[:2]; s = TEEN_M.s; c.save(); c.translate(x, y - 222 * s); c.rotate(-4)
    box(c, -220 * s, -16 * s, 220 * s, 16 * s, '#E3BE8A', '#C9A06A', 4); c.restore()
P_MILL = [(C['lumber'] - .35, 1.35, 1200, 600), (L['n023'] + .2, 1.15, 1100, 560)]
def s_mill(c, t):
    z, fx, fy = cam(P_MILL, t, W)
    MILL.layer(c, 'main', z, fx, fy, live=lambda k: saw(k, t)); vignette(c, *to_screen(1100, 640, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (TEEN_M.draw(k, t), plank(k, t)))
def log_wipe(c, t, tc):                                           # a huge log sweeps across the lens (object wipe farm -> mill)
    u = (t - tc + .25) / .5
    if 0 < u < 1:
        x = -2300 + 4600 * u; c.save(); c.translate(x, 540); c.rotate(-6)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-1150, -700, 1150, 700), 300, 300), P('#6E4426')); c.drawRect(skia.Rect(-1150, -700, 1150, 700), P('#8A5A32', a=120))
        for k in range(10): c.drawLine(-1100, -600 + k * 130, 1100, -560 + k * 130, P('#5A361E', stroke=10))
        c.restore()

# ================================================================== PLACE 4: the dorm (n023)
DWIN = (1320, 210, 1640, 520)
def dorm_main(c):
    grad(c, skia.Rect(0, 0, W, H), '#2E3770', '#1C2452')                                   # night walls
    grad(c, skia.Rect(0, 820, W, H), '#5A4636', '#3A2C22')                                  # floor
    c.drawRect(skia.Rect(0, 812, W, 822), P('#24203A'))
    box(c, DWIN[0] - 18, DWIN[1] - 18, DWIN[2] + 18, DWIN[3] + 18, '#D9D2C2', '#B9B2A2', 4)  # window frame (glass drawn live)
    box(c, 180, 220, 480, 620, '#F4F1EA', '#DCD6C8', 4); txt(c, 'PHYSICS', 330, 300, 48, NAVY)   # science poster: an atom
    for a in (0, 60, 120): c.save(); c.translate(330, 460); c.rotate(a); c.drawOval(skia.Rect(-110, -40, 110, 40), P('#2F80C8', stroke=6)); c.restore()
    c.drawCircle(330, 460, 18, P(PEN))
    shadow(c, 470, 830, 300, 90)                                                            # bed: frame, mattress, blanket, pillow
    box(c, 150, 690, 820, 820, '#6E4426', '#4E2E18', 8); box(c, 170, 640, 800, 720, '#E8ECF4', '#C9D1E0', 16)
    box(c, 330, 640, 800, 730, '#8E2A3A', '#6A1E2A', 14); box(c, 180, 600, 330, 668, '#FFFFFF', '#E3E7EE', 26)
    shadow(c, 1180, 830, 230, 90)                                                           # desk + chair
    box(c, 960, 640, 1400, 668, '#8A5A32', '#6E4426'); c.drawRect(skia.Rect(980, 668, 1004, 820), P('#5A361E')); c.drawRect(skia.Rect(1356, 668, 1380, 820), P('#5A361E'))
    for k, col in enumerate(('#2F80C8', PEN, '#E59A2E', '#F4F1EA')): box(c, 1000 + k * 26, 560, 1022 + k * 26, 640, col)
    c.drawLine(1300, 640, 1260, 560, P('#3A4252', stroke=8)); c.drawPath(poly([(1220, 560), (1300, 560), (1280, 520), (1240, 520)]), P('#3A4252'))   # desk lamp
    glow(c, 1260, 600, 220, '#FFD58A', 110); c.drawOval(skia.Rect(1100, 630, 1340, 652), P('#FFE3A8', a=120))
DORM = Place('dorm', {'main': (1.0, dorm_main, W)})
def dorm_window(c, t):
    def view(k):
        night_sky(k, *DWIN, t, moon=(1560, 270), stars=18)
        for x, h in ((1340, 120), (1420, 170), (1520, 140), (1600, 190)):                    # lit campus buildings
            box(k, x, DWIN[3] - h, x + 70, DWIN[3], '#222A55', '#1A1F3F')
            for wy in range(DWIN[3] - h + 20, DWIN[3] - 10, 34): k.drawRect(skia.Rect(x + 14, wy, x + 28, wy + 14), P('#FFC060', a=200)); k.drawRect(skia.Rect(x + 42, wy, x + 56, wy + 14), P('#FFC060', a=120))
    window_view(c, DWIN, view)
    c.drawLine((DWIN[0] + DWIN[2]) / 2, DWIN[1], (DWIN[0] + DWIN[2]) / 2, DWIN[3], P('#D9D2C2', stroke=12)); c.drawLine(DWIN[0], (DWIN[1] + DWIN[3]) / 2, DWIN[2], (DWIN[1] + DWIN[3]) / 2, P('#D9D2C2', stroke=12))
def pennant(c, x, y, k, label, cols, rot=-8):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    c.drawPath(poly([(6, 8), (330, 70), (6, 132)]), P('#000000', blur=6, a=90)); c.drawPath(poly([(0, 0), (320, 60), (0, 120)]), P(cols[0]))
    c.drawRect(skia.Rect(0, 0, 26, 120), P(cols[1])); c.drawCircle(13, 14, 7, P('#C9CFDA'))
    txt(c, label, 130, 76, 34 if len(label) > 5 else 44, cols[2], AL); c.restore()
def dorm_live(c, t):
    dorm_window(c, t)
    pennant(c, 560, 250, pop(t, C['canada2'] - .1), "QUEEN'S", ('#B90E31', '#11335D', '#FABD0F'), -6)
    pennant(c, 600, 420, pop(t, C['penn'] - .1), 'PENN', ('#011F5B', '#990000', WHITE), 5)
    u = clamp((t - C['college'] + .35) / .35)                                              # the duffel bag lands on the bed
    if u > 0:
        y = lerp(300, 610, u * u); s = 1 + .08 * math.sin(clamp((t - C['college']) / .3) * math.pi) * (u >= 1)
        c.save(); c.translate(610, y); c.scale(1, s); box(c, -120, -60, 120, 30, '#2F4A7A', '#1F335A', 36); c.drawLine(-80, -60, 80, -60, P('#14213D', stroke=8)); c.restore()
TEEN_D = Actor('musk_teen', 860, 900, .62, face=-.35, light=1, motion=True, mouth='smile', brow=0)
TEEN_D.pose(0, ('down', 'hold')); TEEN_D.gesture_at(C['canada2'] - .2, 'point', -1, 1.2); TEEN_D.gesture_at(C['penn'] - .2, 'point', -1, 1.2)
P_DORM = [(L['n023'] - .2, 1.45, 1100, 520), (C['college'] + .2, 1.15, 820, 560), (C['canada2'], 1.5, 700, 420), (C['penn'] + .2, 1.55, 720, 440), (L['n024'] - .1, 1.25, 800, 520)]
def s_dorm(c, t):
    z, fx, fy = cam(P_DORM, t, W)
    DORM.layer(c, 'main', z, fx, fy, live=lambda k: dorm_live(k, t)); vignette(c, *to_screen(820, 540, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: TEEN_D.draw(k, t))

# ================================================================== PLACE 5: Stanford Main Quad (n024, day)
SW2 = 2400
def st_sky(c):
    grad(c, skia.Rect(0, 0, SW2, 640), '#7FB6E8', '#E3F1FB')
    gx = 1200                                                                               # Memorial Church gable with the gold mosaic
    box(c, gx - 300, 230, gx + 300, 600, '#D9B98A', '#C2A06E'); c.drawPath(poly([(gx - 320, 240), (gx, 90), (gx + 320, 240)]), P('#C9A46E'))
    box(c, gx - 220, 150, gx + 220, 236, '#D8A93A', '#B8862E'); c.drawPath(poly([(gx - 230, 236), (gx, 110), (gx + 230, 236)]), P('#D8A93A', a=0))
    for k in range(9): c.drawCircle(gx - 180 + k * 45, 192, 9, P('#F4D27A'))
    c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(gx - 90, 330, gx + 90, 600), 90, 90)), P('#8A6E4A'))
    for x in (380, 560, 1840, 2020):                                                        # palms
        c.drawPath(skia.Path().moveTo(x, 640).quadTo(x + 20, 400, x + 10, 250), P('#8A6E4A', stroke=18))
        for a in range(0, 360, 40): c.drawPath(skia.Path().moveTo(x + 10, 250).quadTo(x + 10 + 90 * math.cos(math.radians(a)), 220 + 40 * math.sin(math.radians(a)), x + 10 + 150 * math.cos(math.radians(a)), 270 + 70 * math.sin(math.radians(a))), P('#4E8A4C', stroke=14))
def st_main2(c):
    box(c, 0, 380, SW2, 720, '#D9B98A', '#B9946A')                                         # the sandstone arcade
    c.drawRect(skia.Rect(0, 340, SW2, 390), P('#B5523B')); c.drawRect(skia.Rect(0, 384, SW2, 392), P('#8E3E2C'))   # red-tile roof
    for x in range(-40, SW2, 200):
        c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x + 40, 460, x + 170, 720), 65, 65)), P('#5A4632'))
        c.drawRect(skia.Rect(x + 40, 600, x + 170, 720), P('#4A3826'))
    grad(c, skia.Rect(0, 720, SW2, H), '#D9C8A8', '#B9A688')                                # paving
    for x in range(0, SW2, 160): c.drawLine(x, 720, x - 300, H, P('#C2B090', stroke=2))
    shadow(c, 1720, 912, 50, 90); box(c, 1680, 790, 1760, 910, '#4A5568', '#2E3646', 6); box(c, 1672, 780, 1768, 800, '#3A4252')   # trash can
STAN = Place('stanford', {'sky': (.7, st_sky, SW2), 'main': (1.0, st_main2, SW2)})
M95 = Actor('musk_1995', 900, 940, .66, face=.4, light=1, motion=True, mouth='smile', brow=0)
M95.pose(0, ('down', 'hold')); M95.walk_to(L['n024'] - .2, C['phd'] - .2, 1360)
M95.pose(C['quits'] - .25, ('down', 'push')); M95.pose(C['quits'] + .45, ('down', 'down')); M95.expression(C['quits'] - .3, mouth='smirk', brow=-.2)
def student_card(c, t):                                           # the ID: in his hand, then flicked into the can on "quits"
    x, y = M95._pos(t)[:2]; s = M95.s
    if t < C['quits'] - .05: hx, hy, rot, sc = x + 44 * s, y - 214 * s, -8, .14
    else:
        u = clamp((t - C['quits'] + .05) / .55); x0, y0 = x + 190 * s, y - 262 * s; x1, y1 = 1720, 800
        hx, hy = lerp(x0, x1, u), lerp(y0, y1, u) - 160 * math.sin(u * math.pi); rot, sc = -8 + 300 * u, .14
        if u >= 1: hx, hy, rot, sc = 1720, 794, -12, .11
    c.save(); c.translate(hx, hy); c.scale(sc, sc); PE.student_id(c, 0, 0, rot); c.restore()
def id_insert(c, t):                                               # "Ph.D." - the ID up close over the blurred quad
    u = ease((t - C['phd'] + .1) / .3) * (1 - ease((t - C['quits'] + .3) / .25))
    if u <= 0: return
    c.save(); c.translate(960, 500 + 30 * (1 - u)); c.scale(1.3 * u, 1.3 * u); PE.student_id(c, 0, 0, -3); c.restore()
P_STAN = [(L['n024'] - .3, 1.15, 1000, 520), (C['phd'] - .2, 1.45, 1340, 560), (C['quits'] - .1, 1.3, 1500, 600), (C['two'] + .05, 2.4, 1720, 740), (L['n025'], 4.2, 1720, 800)]
def s_stan(c, t):
    z, fx, fy = cam(P_STAN, t, SW2)
    b = ease((t - C['phd'] + .1) / .3) * (1 - ease((t - C['quits'] + .3) / .25))
    def scene(k):
        STAN.layer(k, 'sky', z, fx, fy); STAN.layer(k, 'main', z, fx, fy); vignette(k, *to_screen(1300, 640, z, fx, fy))
        in_world(k, z, fx, fy, 1.0, lambda q: (M95.draw(q, t), student_card(q, t)))
        in_world(k, z, fx, fy, 1.0, lambda q: (box(q, 1676, 778, 1764, 800, '#3A4252')) if t > C['quits'] + .45 else None)   # the can's rim in front of the ID once it's in
    if b > 0: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(14 * b, 14 * b))); scene(c); c.drawRect(skia.Rect(0, 0, W, H), P(NAVY_D, a=int(110 * b))); c.restore()
    else: scene(c)
    id_insert(c, t)

# ================================================================== PLACE 6: the Zip2 office (n025-n028), one camera
ZW = 2600
DOOR = (200, 260, 500, 900); ZWIN = (1980, 200, 2460, 560); CRT = (884, 520, 1004, 610)
def z_main(c):
    grad(c, skia.Rect(0, 0, ZW, H), '#2E3770', '#1C2452')
    grad(c, skia.Rect(0, 880, ZW, H), '#5E5A66', '#3E3A46'); c.drawRect(skia.Rect(0, 872, ZW, 882), P('#24203A'))   # carpet tiles
    for x in range(0, ZW, 160): c.drawLine(x, 882, x - 200, H, P('#56525E', stroke=2))
    for x in (500, 1200, 1900): box(c, x - 160, 40, x + 160, 62, '#E8ECF4', '#C9D1E0', 6)   # ceiling tubes
    box(c, DOOR[0] - 20, DOOR[1] - 20, DOOR[2] + 20, DOOR[3], '#8A6E4A', '#6E5234')         # door frame + door (glass drawn live)
    box(c, DOOR[0], DOOR[1], DOOR[2], DOOR[3], '#5A4632', '#3E3022'); c.drawCircle(DOOR[2] - 30, 600, 12, P('#C9A45C'))
    box(c, 560, 300, 820, 500, '#F4F6FA', '#DCE2EC', 4); c.drawRect(skia.Rect(560, 300, 820, 500), P('#9AA3B8', stroke=6))   # whiteboard: a map sketch
    for (x, y) in ((610, 360), (700, 420), (770, 350)): c.drawCircle(x, y, 10, P(PEN))
    c.drawPath(skia.Path().moveTo(600, 460).quadTo(690, 330, 790, 440), P('#2F80C8', stroke=5)); c.drawLine(580, 400, 800, 400, P('#2F80C8', stroke=3))
    for x0, x1 in ((860, 1280), (1420, 1840)):                                              # two desks (fronts drawn in 'front')
        box(c, x0, 640, x1, 668, '#8A6A48', '#6E5234')
    box(c, 1460, 520, 1600, 640, '#D8D2C2', '#B9B2A2', 8); box(c, 1476, 534, 1584, 616, '#14213D')   # Kimbal's CRT (off for the night)
    box(c, 870, 506, 1018, 640, '#D8D2C2', '#B9B2A2', 8)                                    # his CRT housing (screen live)
    box(c, 1500, 640, 1600, 652, '#C9C1AF'); box(c, 1020, 640, 1110, 652, '#C9C1AF')          # keyboards
    for k in range(5): box(c, 1180, 600 - k * 10, 1260, 610 - k * 10, '#F4F1EA', '#DCD6C8', 2)   # newspaper stack (more land on "newspapers")
    box(c, 1680, 560, 1800, 640, '#2A2D36', '#1A1C22', 30)                                  # Kimbal's jacket over the chair back
    for x in (180, 2560): box(c, x - 60, 800, x + 60, 880, '#B9946A', '#8A6E4A', 4)         # cardboard boxes
    box(c, ZWIN[0] - 18, ZWIN[1] - 18, ZWIN[2] + 18, ZWIN[3] + 18, '#D9D2C2', '#B9B2A2', 4)
    shadow(c, 2220, 980, 280, 100); box(c, 1990, 770, 2460, 900, '#7A4E6E', '#5A3650', 30)  # the couch
    box(c, 1960, 720, 2010, 940, '#6A3E5E', '#4E2A44', 22); box(c, 2440, 720, 2490, 940, '#6A3E5E', '#4E2A44', 22); box(c, 1990, 680, 2460, 790, '#8A5A7E', '#6A3E5E', 30)
def z_front(c):                                                   # desk fronts: in front of him (he stands behind his desk)
    for x0, x1 in ((860, 1280), (1420, 1840)):
        box(c, x0 + 10, 668, x1 - 10, 880, '#7A5A3A', '#5A4028'); box(c, x1 - 150, 690, x1 - 30, 860, '#6E5234', '#4E3A24', 4)
        c.drawCircle(x1 - 90, 740, 7, P('#C9A45C')); c.drawCircle(x1 - 90, 810, 7, P('#C9A45C'))
    box(c, 1500, 676, 1660, 712, '#C9A45C', '#9A7A3A', 4); txt(c, 'KIMBAL', 1580, 704, 30, NAVY, BC)   # nameplate on his brother's desk
    box(c, 940, 676, 1080, 712, '#C9A45C', '#9A7A3A', 4); txt(c, 'ELON', 1010, 704, 30, NAVY, BC)
ZIP = Place('zip2', {'main': (1.0, z_main, ZW), 'front': (1.0, z_front, ZW)})
def dawn(t): return ease((t - C['y1999'] + .2) / .8)            # "1999": the night ends - morning in the window
def z_window(c, t):
    d = dawn(t)
    def view(k):
        night_sky(k, *ZWIN, t, moon=(2380, 270), stars=20)
        if d > 0: k.saveLayerAlpha(None, int(255 * d)); grad(k, skia.Rect(*ZWIN), '#8EC5F0', '#FFE3B0'); k.restore()
        for x, h in ((1990, 110), (2080, 170), (2200, 130), (2320, 190), (2400, 120)):     # Palo Alto rooftops + palms
            box(k, x, ZWIN[3] - h, x + 90, ZWIN[3], '#2A3160', '#1C2452')
            for wy in range(ZWIN[3] - h + 20, ZWIN[3] - 10, 36): k.drawRect(skia.Rect(x + 20, wy, x + 36, wy + 14), P('#FFC060', a=int(200 * (1 - d))))
    window_view(c, ZWIN, view)
    c.drawLine((ZWIN[0] + ZWIN[2]) / 2, ZWIN[1], (ZWIN[0] + ZWIN[2]) / 2, ZWIN[3], P('#D9D2C2', stroke=12))
def z_door(c, t):                                                 # glass panel with the painted name; COMPAQ sign; the deal sheet
    gx0, gy0, gx1, gy1 = DOOR[0] + 40, DOOR[1] + 40, DOOR[2] - 40, DOOR[1] + 360
    box(c, gx0, gy0, gx1, gy1, '#4E6A96', '#2E4470'); c.drawPath(poly([(gx0 + 20, gy0), (gx0 + 70, gy0), (gx0 + 30, gy1), (gx0 + 10, gy1)]), P(WHITE, a=50))
    lit = .8 + .2 * clamp((t - C['zip2'] + .1) / .3)
    txt(c, 'ZIP2', (gx0 + gx1) / 2, gy0 + 150, 84, WHITE, AL, a=int(255 * lit)); txt(c, 'CORPORATION', (gx0 + gx1) / 2, gy0 + 200, 30, WHITE, BC, a=int(255 * lit))
    u = clamp((t - C['compaq'] + .1) / .45)                                                # COMPAQ sign drops over it on two chains and swings
    if u > 0:
        sw = 6 * math.sin((t - C['compaq']) * 9) * math.exp(-(t - C['compaq']) * 2.2) if u >= 1 else 0
        y = lerp(-200, gy0 + 120, ease(u)); c.save(); c.translate((gx0 + gx1) / 2, y); c.rotate(sw)
        for dx in (-110, 110): c.drawLine(dx, -400, dx, -50, P('#8E96A8', stroke=4))
        drop(c, -140, -60, 140, 60, 8, 120, 10, 6, 10); box(c, -140, -60, 140, 60, WHITE, '#F0F0F0', 8)
        txt(c, 'COMPAQ', 0, 22, 62, '#E2231A', AL); c.restore()
    v = clamp((t - C['three'] + .5) / .35)                                                  # the deal sheet taped on the glass; the price counts ON it
    if v > 0:
        c.save(); c.translate((gx0 + gx1) / 2, gy1 + 110); c.scale(pop(t, C['three'] - .5, .3) * .32, pop(t, C['three'] - .5, .3) * .32)
        PP.card(c, 0, 0, 640, 420, 2); PP.T(c, 'ACQUISITION AGREEMENT', 320, 66, 34, PP.INK, PP.F_TITLE, 'center')
        PP.T(c, 'BUYER:  COMPAQ', 40, 140, 32, PP.INK, PP.F_TYPE); PP.T(c, 'SELLER:  ZIP2 CORP.', 40, 190, 32, PP.INK, PP.F_TYPE)
        PP.T(c, 'PRICE', 40, 290, 30, PP.GREY); val = 3.07e8 * ease((t - C['three'] + .2) / (C['seven'] - C['three'] + .5))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(150, 236, 610, 316), 10, 10), P('#FFF6D8')); PP.T(c, money(val), 380, 296, 52, PP.INK, PP.F_TITLE, 'center')
        PP.squiggle(c, 60, 380, 180); c.restore(); c.restore()
        for dx in (-90, 90): c.drawRect(skia.Rect((gx0 + gx1) / 2 + dx - 20, gy1 + 110 - 72, (gx0 + gx1) / 2 + dx + 20, gy1 + 110 - 60), P('#E8E2C8', a=220))   # tape
def zip_screen(c, t):                                             # his CRT: green-free 90s web page - a city map with pins, then listings
    grad(c, skia.Rect(0, 0, W, H), '#F4F6FA', '#DCE2EC'); c.drawRect(skia.Rect(0, 0, W, 120), P('#14213D')); txt(c, 'ZIP2  ·  CITY GUIDE', 60, 84, 64, WHITE, BC, 'left')
    for x in range(0, W, 160): c.drawLine(x, 120, x + 200, H, P('#C9D1E0', stroke=10))
    for y in range(200, H, 180): c.drawLine(0, y, W, y - 80, P('#C9D1E0', stroke=10))
    c.drawPath(skia.Path().moveTo(0, 700).cubicTo(500, 600, 900, 900, W, 640), P('#9FC4FF', stroke=60))
    for i, (x, y) in enumerate(((420, 420), (820, 640), (1160, 380), (1500, 760))):
        k = pop(t, C['maps'] + i * .12)
        if k > 0: c.save(); c.translate(x, y); c.scale(k, k); c.drawPath(skia.Path().addCircle(0, -60, 40), P(PEN)); c.drawPath(poly([(-28, -40), (28, -40), (0, 10)]), P(PEN)); c.drawCircle(0, -60, 14, P(WHITE)); c.restore()
    for i, (nm, ln) in enumerate((('JOE\'S PIZZA', '120 MAIN ST'), ('CITY HARDWARE', '48 OAK AVE'), ('BAY DENTAL', '9 PARK RD'))):
        k = pop(t, C['listings'] + .2 + i * .15)
        if k > 0:
            c.save(); c.translate(1380, 330 + i * 230); c.scale(k, k); drop(c, -330, -90, 330, 90, 10, 90); box(c, -330, -90, 330, 90, WHITE, '#F4F6FA', 10)
            c.drawRect(skia.Rect(-330, -90, -300, 90), P(GOLD)); txt(c, nm, -270, -10, 54, NAVY, BC, 'left'); txt(c, ln, -270, 54, 40, '#6A7488', BC, 'left'); c.restore()
def papers_land(c, t):                                            # "newspapers": three papers drop onto the stack
    for i in range(3):
        u = clamp((t - C['papers'] - i * .12) / .25)
        if u > 0: y = lerp(360, 560 - i * 10, u * u); box(c, 1176, y, 1264, y + 12, '#F4F1EA', '#DCD6C8', 2); c.drawRect(skia.Rect(1186, y + 3, 1230, y + 7), P('#9AA6B8'))
def gym_bag(c, t):                                                # "showers at the Y": gym bag + towel by the couch, membership tag
    shadow(c, 1880, 902, 90, 90); box(c, 1790, 820, 1970, 900, '#C8312B', '#9A2420', 30); c.drawPath(skia.Path().moveTo(1830, 820).quadTo(1880, 760, 1930, 820), P('#9A2420', stroke=10))
    box(c, 1810, 800, 1890, 836, WHITE, '#E3E7EE', 8)                                        # rolled towel
    k = pop(t, C['showers'] + .1)
    if k > 0: widgets.tag(c, 'Y MEMBER', 1800, 700, clamp((t - C['showers'] - .1) / .6), rot=8, hang=(1880, 790), size=30)
def lights(t):                                                     # office lights go out on "sleeps"; morning on "1999"
    return max(1 - ease((t - C['sleeps'] + .5) / .5), dawn(t))
def z_live(c, t):
    z_window(c, t); papers_land(c, t)
    inset(c, CRT, zip_screen if t < C['sleeps'] else (lambda k, tt: k.drawRect(skia.Rect(0, 0, W, H), P('#14213D'))), t)
    gym_bag(c, t)
LIE = Actor('musk_1995', 0, 0, .64, face=0, light=1, eyes='closed', mouth='flat', brow=.2)
M_Z = Actor('musk_1995', 1150, 870, .74, face=.15, light=1, motion=True, mouth='smile', brow=0)
M_Z.pose(0, ('down', 'down')); M_Z.gesture_at(C['maps'] - .3, 'point', -1, 1.6); M_Z.look_at(C['brother'] - .2, 1580, .45); M_Z.look_at(C['zip2'] - .2, 350, .5); M_Z.look_at(C['maps'] - .2, 940, .5)
M_Z.expression(C['afford'] - .3, mouth='flat', brow=.5, brow_tilt=.4)
def lying(c, t):                                                   # asleep on the couch under a blanket (head on a pillow, image-left)
    box(c, 2070, 690, 2230, 770, WHITE, '#E3E7EE', 30)
    c.save(); c.translate(2470, 735); c.rotate(-90); LIE.draw(c, t); c.restore()
    box(c, 2120, 700, 2470, 790, '#C9D3EA', '#9AA6CC', 30); c.drawLine(2140, 720, 2450, 720, P('#B0BCD8', stroke=4))
    for k in range(3):                                                                      # z z z
        u = (t * .6 + k / 3) % 1; txt(c, 'z', 2080 + 40 * u + k * 6, 690 - 120 * u, 34 + 20 * u, WHITE, AL, a=int(200 * math.sin(u * math.pi)))
P_ZIP = [(L['n025'] - .2, 3.6, 1720, 800), (L['n025'] + .5, 1.55, 1060, 560), (C['brother'] + .1, 1.7, 1500, 600), (C['zip2'] - .05, 1.75, 350, 470),
         (C['maps'] - .1, 1.6, 1000, 560), (C['maps'] + .6, 5.2, 944, 565), (C['papers'] - .15, 4.0, 944, 568), (C['papers'] + .3, 1.6, 1100, 580),
         (C['sleeps'] - .2, 1.3, 1500, 560), (C['couch'] + .1, 1.55, 2200, 680), (C['showers'], 2.0, 1960, 760), (L['n028'] - .1, 1.45, 1700, 600),
         (C['compaq'] - .2, 1.6, 350, 480), (C['three'] - .1, 2.6, 350, 700), (L['n029'] - .25, 2.8, 350, 690)]
def s_zip(c, t):
    z, fx, fy = cam(P_ZIP, t, ZW)
    ZIP.layer(c, 'main', z, fx, fy, live=lambda k: z_live(k, t))
    li = lights(t)
    vignette(c, *to_screen(1200, 560, z, fx, fy)); in_world(c, z, fx, fy, 1.0, lambda k: z_door(k, t))   # door + signs: props, above the vignette
    if t < C['couch'] + .4: in_world(c, z, fx, fy, 1.0, lambda k: M_Z.draw(k, t))
    if t > C['sleeps'] + .2: in_world(c, z, fx, fy, 1.0, lambda k: lying(k, t))
    ZIP.layer(c, 'front', z, fx, fy)
    if li < 1: c.drawRect(skia.Rect(0, 0, W, H), P('#05081A', a=int(120 * (1 - li))))      # lights off: the room goes dark (the window + CRT stay)
    rent_insert(c, t)
def rent_insert(c, t):                                             # n026: the classifieds - an apartment he can't afford, crossed out
    u = ease((t - C['afford'] + .3) / .3) * (1 - ease((t - C['sleeps'] + .2) / .25))
    if u <= 0: return
    c.drawRect(skia.Rect(0, 0, W, H), P(NAVY_D, a=int(150 * u)))
    c.save(); c.translate(960, 500 + 30 * (1 - u)); c.scale(u, u)
    PP.card(c, 0, 0, 820, 560, -2, '#F4F1EA', '#E8E2D2', r=2); PP.T(c, 'CLASSIFIEDS', 40, 70, 54, PP.INK, PP.F_TITLE); c.drawRect(skia.Rect(40, 86, 780, 92), P(PP.INK))
    PP.T(c, 'APARTMENTS FOR RENT', 40, 140, 30, PP.INK, PP.F_LABEL)
    for i, s in enumerate(('1 BR  ·  PALO ALTO  ·  NEAR TRAIN', '2 BR  ·  MOUNTAIN VIEW  ·  POOL', 'STUDIO  ·  MENLO PARK  ·  QUIET')):
        PP.T(c, s, 50, 210 + i * 110, 34, PP.INK, PP.F_TYPE); PP.bars(c, 50, 232 + i * 110, 720, 2, 8, gap=20, seed=i)
    k = clamp((t - C['apartment']) / .35)
    if k > 0:
        c.drawLine(40, 180, 40 + 740 * k, 500, P(PP.STAMP_RED, stroke=12)); c.drawLine(780, 180, 780 - 740 * clamp(k * 1.2 - .2), 500, P(PP.STAMP_RED, stroke=12))
    c.restore(); c.restore()

# ================================================================== PLACE 7: the bank (n029-n031) - the hero lobby from the opening
BANK = Place('bank', {'far': (.75, B.far, W), 'near': (1.12, B.near, W), 'fore': (1.6, B.fore, W)})
TELLER = Actor('clerk', 850, 812, .72, face=-.3, light=1, motion=True, mouth='flat', brow=0)
BANKER = Actor('banker', 1140, 806, .68, face=-.3, light=1, motion=True, mouth='flat')
M_B = Actor('musk_1995', 540, 1000, .76, face=.55, light=1, motion=True, mouth='smile', brow=0)
TELLER.pose(0, ('down', 'down')); TELLER.pose(L['n031'] - .3, ('present', 'down')); TELLER.look_at(L['n031'] - .3, 1140, .4)
BANKER.pose(0, ('down', 'down')); BANKER.pose(L['n030'] - .4, ('count', 'down')); BANKER.pose(L['n030'] + .5, ('count', 'point')); BANKER.look_at(L['n030'] - .4, 560, .45)
M_B.pose(0, ('down', 'push')); M_B.pose(C['twentytwo'] + .6, ('down', 'down')); M_B.pose(L['n031'] - .6, ('down', 'push')); M_B.pose(L['n031'] + .3, ('down', 'down'))
M_B.expression(C['age'], mouth='smirk', brow=-.15)
talk(TELLER, 'n031'); talk(BANKER, 'n030', 'smile')
def tv_1999(c, t):                                                 # the hero TV in 1999: the bank's own welcome screen (no market figures)
    grad(c, skia.Rect(0, 0, W, H), '#1A2A56', NAVY_D); txt(c, 'FIRST CITY BANK', 960, 470, 130, GOLD); txt(c, 'WELCOME', 960, 620, 90, WHITE, BC)
    txt(c, '1999', 960, 780, 70, SOFT, BC)
def bank_check(c, t):                                              # the $22M check: slides across the counter, counts ON the check, then the banker holds it up
    if t < C['share'] - .2: return
    if t < L['n030'] - .4:
        u = ease((t - C['share'] + .2) / .5); x, y, sc, rot = lerp(640, 820, u), 598, .26, -4
    else:
        hx, hy = BANKER._pos(t)[:2]; x, y, sc, rot = lerp(820, hx - 120 * BANKER.s, ease((t - L['n030'] + .4) / .35)), lerp(598, hy - 372 * BANKER.s - 30, ease((t - L['n030'] + .4) / .35)), .2, 6
    val = 2.2e7 * ease((t - C['twentytwo']) / (C['age'] - C['twentytwo'] - .1))
    c.save(); c.translate(x, y); c.scale(sc, sc); PE.check(c, 0, 0, 'COMPAQ COMPUTER', 'NO. 5530', 'JUNE 1999', 'Elon Musk', money(val), 'Twenty-two million', 'Zip2 sale', rot); c.restore()
def biz_card(c, t):                                               # X.com card: slid across on n031, in the teller's raised hand
    if t < L['n031'] - .5: return
    u = ease((t - L['n031'] + .5) / .4); tx, ty = 850 - 208 * .72, 812 - 338 * .72 - 20
    x, y = lerp(660, tx + 10, u), lerp(600, ty, u)
    c.save(); c.translate(x, y); c.scale(.16, .16); PE.business_card(c, 0, 0, -6); c.restore()
P_BANK = [(L['n029'] - .3, 1.5, 700, 600), (C['twentytwo'] - .1, 2.6, 760, 590), (C['age'] - .1, 1.5, 720, 580), (L['n030'] - .2, 1.6, 1060, 520),
          (L['n031'] - .2, 1.7, 800, 520), (L['n032'] - .25, 2.0, 780, 500)]
def s_bank(c, t):
    z, fx, fy = cam(P_BANK, t, W)
    BANK.layer(c, 'far', z, fx, fy, live=lambda k: inset(k, B.TV, tv_1999, t)); vignette(c, *to_screen(*B.SUBJECT, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (TELLER.draw(k, t), BANKER.draw(k, t)))
    BANK.layer(c, 'near', z, fx, fy, live=lambda k: (bank_check(k, t), biz_card(k, t)))
    in_world(c, z, fx, fy, 1.12, lambda k: M_B.draw(k, t))
    BANK.layer(c, 'fore', z, fx, fy)

# ================================================================== PLACE 8: the card on the counter (n032), close-up
def counter_top(c):
    grad(c, skia.Rect(0, 0, W, H), '#7A4E2C', '#4E2E18')
    for k in range(40): rnd = random.Random(k); y = rnd.uniform(0, H); c.drawLine(0, y, W, y + rnd.uniform(-30, 30), P('#6A3E22', stroke=rnd.uniform(1, 4)))
    c.drawRect(skia.Rect(0, 0, W, 90), P('#C9A45C')); c.drawRect(skia.Rect(0, 90, W, 120), P('#000000', blur=14, a=90))
    c.save(); c.translate(1540, 760); c.rotate(-20); box(c, -200, -10, 200, 10, '#14213D', r=8); box(c, 170, -12, 210, 12, '#C9A45C', r=6); c.restore()   # a pen
COUNTER = Place('counter', {'main': (1.0, counter_top, W)})
def paypal_card(c, x, y, rot=0):                                   # the same card size, now PayPal (rough mark drawn fresh, rule 3b)
    PP.card(c, x, y, 560, 320, rot, '#FFFFFF', '#F4F4F2')
    c.drawRect(skia.Rect(0, 0, 18, 320), P('#003087'))
    for dx, col in ((0, '#003087'), (22, '#009CDE')):                                      # two overlapping slanted P's
        c.save(); c.translate(440 + dx, 50 + dx * .4); c.skew(-.25, 0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, 26, 120), 6, 6), P(col)); c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, 80, 70), 35, 35)), P(col, stroke=22)); c.restore()
    fo = font(AL, 70); c.drawString('Pay', 56, 130, fo, P('#003087')); c.drawString('Pal', 56 + fo.measureText('Pay'), 130, fo, P('#009CDE'))
    PP.T(c, 'PAY ONLINE, SEND MONEY', 58, 176, 26, PP.GREY, PP.F_LABEL); c.drawLine(58, 206, 500, 206, P(PP.LINE, stroke=2))
    PP.T(c, 'Elon Musk', 58, 260, 40, PP.INK, kit.FONT_HAND); PP.T(c, 'Founder', 58, 296, 26, PP.GREY, PP.F_TYPE); c.restore()
def s_card(c, t):
    k = clamp((t - L['n032'] + .2) / 4.4); z = 1.0 + .12 * k
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
    COUNTER.layer(c, 'main', 1, 960, 540); glow(c, 960, 520, 700, '#FFD58A', 40)
    f = clamp((t - C['turns'] - .1) / .5); sx = abs(math.cos(f * math.pi))                 # the card flips on "turns into PayPal"
    c.save(); c.translate(960, 540); c.scale(max(sx, .02) * 1.55, 1.55)
    (PE.business_card if f < .5 else paypal_card)(c, 0, 0, -4); c.restore()
    if C['xcom'] - .05 < t < C['xcom'] + .7:                                               # a glint across the card on "X.com"
        u = (t - C['xcom'] + .05) / .75; sx_ = lerp(400, 1520, u); glow(c, sx_, 500, 140, WHITE, int(140 * math.sin(u * math.pi)))
    c.restore()

# ================================================================== PLACE 9: the vault (n033)
VW = 2400
def v_main(c):
    grad(c, skia.Rect(0, 0, VW, H), '#3A4270', '#20264A')
    for i in range(14):                                                                     # safe-deposit box wall
        for j in range(6):
            x, y = 600 + i * 120, 120 + j * 90; box(c, x, y, x + 112, y + 82, '#9AA3B8', '#7A8398', 4); c.drawCircle(x + 90, y + 41, 6, P('#3A4252')); txt(c, str(100 + i * 6 + j), x + 30, y + 52, 24, '#3A4252', BC)
    for sy in (700, 820):                                                                   # shelves with cash bricks + gold bars
        c.drawRect(skia.Rect(600, sy, 2300, sy + 14), P('#5E6678'))
        for k in range(34):
            x = 620 + k * 50
            if (k + sy // 10) % 5 != 0: box(c, x, sy - 46, x + 44, sy, '#6FAF6A', '#4E8A4C', 3); c.drawRect(skia.Rect(x, sy - 30, x + 44, sy - 22), P('#E8E2C8'))
            else: box(c, x, sy - 26, x + 44, sy, '#E0B04A', '#B8862E', 3)
    grad(c, skia.Rect(0, 880, VW, H), '#5E6678', '#3E4556')                                 # polished floor
    for x in (900, 1600): c.drawOval(skia.Rect(x - 200, 900, x + 200, 960), P('#C9D3EA', blur=30, a=60))
    c.drawCircle(260, 520, 330, P('#FFE3A8', a=40)); c.drawCircle(260, 520, 300, P('#0E1230'))   # the open round door (lobby light beyond)
    grad(c, skia.Rect(80, 300, 440, 880), '#B9A27C', '#8A7350'); glow(c, 260, 600, 300, '#FFD58A', 70)
    c.drawCircle(260, 520, 300, P('#9AA3B8', stroke=26))
    box(c, 470, 220, 560, 820, '#C9CFDA', '#8E96A8', 40)                                    # the door slab, swung open
    for k in range(6): c.drawCircle(515, 280 + k * 100, 16, P('#6E768A'))
    for x in (120, 1400, 2200): c.drawLine(x, 0, x, 40, P('#14213D', stroke=4)); c.drawOval(skia.Rect(x - 40, 40, x + 40, 60), P('#FFF3D0')); glow(c, x, 80, 240, '#FFD58A', 70)
VAULT = Place('vault', {'main': (1.0, v_main, VW)})
def ebay_plate(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); drop(c, -120, -46, 120, 46, 8, 100); box(c, -120, -46, 120, 46, WHITE, '#F4F4F2', 8)
    fo = font(AL, 64); xs = -fo.measureText('ebay') / 2
    for ch, col in zip('ebay', ('#E53238', '#0064D2', '#F5AF02', '#86B817')): c.drawString(ch, xs, 22, fo, P(col)); xs += fo.measureText(ch)
    c.restore()
def cart(c, x, y, s, full=1.0):                                    # steel cash cart: frame, wheels, bricks of cash
    shadow(c, x, y, 150 * s, 100)
    for dx in (-110, 110): c.drawCircle(x + dx * s, y - 16 * s, 16 * s, P('#22252C'))
    box(c, x - 150 * s, y - 60 * s, x + 150 * s, y - 34 * s, '#AEB6C4', '#8E96A8', 4); c.drawLine(x + 150 * s, y - 60 * s, x + 190 * s, y - 200 * s, P('#8E96A8', stroke=10 * s))
    n = int(18 * full)
    for k in range(n): bx = x - 140 * s + (k % 6) * 47 * s; by = y - 60 * s - (k // 6 + 1) * 32 * s; box(c, bx, by, bx + 44 * s, by + 30 * s, '#6FAF6A', '#4E8A4C', 3); c.drawRect(skia.Rect(bx, by + 12 * s, bx + 44 * s, by + 18 * s), P('#E8E2C8'))
def tag_card(c, x, y, s, lines, val=None):                       # paper tag clipped to a cart: what the money IS + the count
    c.save(); c.translate(x, y); c.scale(s, s); PP.card(c, 0, 0, 460, 200, -3, '#FFFFFF', '#F4F4F2')
    for i, ln in enumerate(lines): PP.T(c, ln, 230, 56 + i * 40, 30, PP.GREY, PP.F_LABEL, 'center')
    if val is not None: PP.T(c, val, 230, 168, 52, PP.INK, PP.F_TITLE, 'center')
    c.restore(); c.restore()
M_V = Actor('musk', 2200, 930, .72, face=-.4, light=1, motion=True, mouth='smirk', brow=-.1)
M_V.pose(0, ('down', 'down')); M_V.pose(C['musk'] - .2, ('push', 'push')); M_V.walk_to(C['musk'], L['n034'] - .2, 1750)
def vault_live(c, t):
    k = pop(t, C['ebay'] - .1)
    cart(c, 760, 900, 1.2)
    if k > 0: ebay_plate(c, 760, 810, 1.0 * k)
    if t > C['one'] - .4:
        v = 1.5e9 * ease((t - C['one'] + .1) / (C['half'] - C['one'] + .3)); tag_card(c, 760, 640, .55 * pop(t, C['one'] - .4), ('PAYPAL SALE', 'PAID BY EBAY'), money(v))
def vault_front(c, t):                                             # his cart, pushed ahead of him toward the door
    if t < C['musk'] - .3: return
    x = M_V._pos(t)[0] - 240; cart(c, x, 900, 1.0)
    v = 1.6e8 * ease((t - C['hundred'] + .1) / (C['million_end'] - C['hundred'])); tag_card(c, x, 720, .45 * pop(t, C['musk'] - .3), ('HIS SHARE',), money(v) + ('+' if v >= 1.599e8 else ''))
P_VAULT = [(L['n033'] - .3, 3.0, 2000, 560), (C['y2002'] + .2, 1.2, 1300, 600), (C['ebay'], 1.4, 800, 650), (C['one'] - .1, 1.6, 780, 650),
           (C['musk'] - .1, 1.25, 1400, 650), (C['hundred'], 1.3, 1450, 650), (L['n034'] - .1, 1.35, 1300, 650)]
def s_vault(c, t):
    z, fx, fy = cam(P_VAULT, t, VW)
    VAULT.layer(c, 'main', z, fx, fy, live=lambda k: vault_live(k, t)); vignette(c, *to_screen(1200, 640, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (M_V.draw(k, t), vault_front(k, t)) if t > C['musk'] - .5 else None)

# ================================================================== PLACE 10: the nursery (n034), quiet
NWIN = (1240, 200, 1560, 560)
def n_main(c):
    grad(c, skia.Rect(0, 0, W, H), '#1E2452', '#141A3A'); grad(c, skia.Rect(0, 820, W, H), '#3A3048', '#241E30')
    for x in range(0, W, 90): c.drawLine(x, 0, x, 820, P('#232A5A', stroke=3))
    box(c, NWIN[0] - 18, NWIN[1] - 18, NWIN[2] + 18, NWIN[3] + 18, '#C9C1D8', '#9A92AE', 4)
    c.drawPath(poly([(1240, 420), (1560, 420), (1700, 900), (1100, 900)]), P('#C9D3EA', a=26))    # moonlight on the floor
    shadow(c, 760, 900, 300, 110)                                                            # the crib: rails, mattress, folded blanket
    box(c, 470, 600, 1050, 640, '#E8E2D8', '#C9C1B4', 8); box(c, 470, 820, 1050, 860, '#E8E2D8', '#C9C1B4', 8)
    for x in range(490, 1040, 44): c.drawRect(skia.Rect(x, 640, x + 14, 820), P('#DCD6CA'))
    for x in (470, 1036): c.drawRect(skia.Rect(x, 560, x + 14, 900), P('#C9C1B4'))
    box(c, 500, 760, 1020, 820, '#F4F6FA', '#DCE2EC', 8); box(c, 820, 740, 980, 776, '#BFD6EA', '#9FB8D8', 12)
    c.drawLine(760, 0, 760, 330, P('#C9C1D8', stroke=3))                                   # the mobile (hangs from the ceiling)
    shadow(c, 1290, 870, 60, 90); box(c, 1250, 760, 1330, 870, '#8A6E4A', '#6E5234', 6)     # bedside table + night light
    c.drawCircle(1290, 740, 22, P('#FFE3A8')); glow(c, 1290, 740, 200, '#FFC060', 120)
NURSE = Place('nursery', {'main': (1.0, n_main, W)})
def n_live(c, t):
    window_view(c, NWIN, lambda k: night_sky(k, *NWIN, t, moon=(1470, 290), stars=26))
    c.drawLine((NWIN[0] + NWIN[2]) / 2, NWIN[1], (NWIN[0] + NWIN[2]) / 2, NWIN[3], P('#C9C1D8', stroke=12)); c.drawLine(NWIN[0], 380, NWIN[2], 380, P('#C9C1D8', stroke=12))
    a = 6 * math.sin(t * .7)                                                                # the mobile turns very slowly
    c.save(); c.translate(760, 330); c.rotate(a); c.drawLine(-120, 0, 120, 0, P('#C9C1D8', stroke=4))
    for x, col in ((-120, '#FFE48A'), (0, '#BFD6EA'), (120, '#F2B8C6')):
        c.drawLine(x, 0, x, 60, P('#C9C1D8', stroke=2)); star(c, x, 80, 22, col)
    c.restore()
P_NURSE = [(L['n034'] - .3, 1.05, 960, 540), (C['son'], 1.15, 900, 600), (CH3['t0'] + .3, 1.3, 800, 640)]
def s_nurse(c, t):
    z, fx, fy = cam(P_NURSE, t, W)
    NURSE.layer(c, 'main', z, fx, fy, live=lambda k: n_live(k, t)); vignette(c, *to_screen(760, 620, z, fx, fy))
    dip = 1 - ease((t - L['n034'] + .25) / .5)                                              # dip from black (the vault ends in black)
    if dip > 0: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', a=int(255 * dip)))

# ================================================================== the timeline
_CH3 = []
def _ch3():
    if not _CH3: import flat_ch3; _CH3.append(flat_ch3)
    return _CH3[0]
def card_open(c, t):                                                    # "One-Way Ticket": the map (Chapter 1) -> the plane window, focus pull
    import flat_ch1 as C1
    def behind(k):
        C1.s_bed2(k, min(t, CH2['t0'] + .3))
        a = ease((t - T_START) / .25)
        if a > 0: k.saveLayerAlpha(None, int(255 * a)); s_plane(k, t); k.restore()
    chapter_page(c, t, CH2, 'SOUTH AFRICA TO CANADA', behind, blur_out=(T_START + .05, .5), t_end=T_START + .1)
def card_ch3(c, t):
    def behind(k):
        try: _ch3().s_vault1(k, min(t, CH3['t0'] + .3))
        except Exception: s_nurse(k, min(t, CH3['t0']))
    chapter_page(c, t, CH3, 'ROCKETS · CARS · SOLAR', behind)
def s_farm_mill(c, t):
    tc = C['he2'] + .02
    (s_farm if t < tc else s_mill)(c, t); log_wipe(c, t, tc)
def s_mill_dorm(c, t): whip(c, t, L['n023'] + .05, s_mill, s_dorm)
SEQ = [(T_START, CH2['t1'] + .35, card_open),
       (CH2['t1'] - .05, L['n022'] + .05, s_plane),
       (L['n022'] - .3, L['n023'] - .16, s_farm_mill),
       (L['n023'] - .16, L['n023'] + .22, s_mill_dorm),
       (L['n023'] + .21, L['n024'] + .05, s_dorm),
       (L['n024'] - .3, L['n025'] + .1, s_stan),
       (L['n025'] - .2, L['n029'] + .05, s_zip),
       (L['n029'] - .3, L['n032'] + .05, s_bank),
       (L['n032'] - .25, L['n033'] + .05, s_card),
       (L['n033'] - .3, L['n034'] - .2, s_vault),
       (L['n034'] - .25, CH3['t0'] + .3, s_nurse),
       (CH3['t0'] - .1, T_END + 1, card_ch3)]
PLACES = {s_plane: PLANE, s_farm_mill: FARM, s_mill_dorm: MILL, s_dorm: DORM, s_stan: STAN, s_zip: ZIP, s_bank: BANK, s_card: COUNTER, s_vault: VAULT, s_nurse: NURSE}

def frame(c, t):
    c.clear(skia.ColorBLACK); n0 = c.save()
    run_seq(c, t, SEQ); c.restoreToCount(n0)
    letterbox(c, 1 - ease((t - CH2['t1'] + .1) / .45) if t < CH3['t0'] else ease((t - CH3['t0']) / .5))
    f = lambda t0, t1, fn: fading(c, t, t0, t1, fn)
    f(C['june'], C['seventeen'] - .1, lambda u: widgets.date_tag(c, 'June 1989', u))
    f(C['seventeen'], C['canada'] - .1, lambda u: widgets.lower_third(c, 'Elon Musk', 'Age 17', u))
    f(C['farm'] - .4, C['he2'] - .05, lambda u: widgets.place_tag(c, 'Canada', u, 'Farm work'))
    f(C['canada2'], C['penn'] - .1, lambda u: widgets.place_tag(c, 'Kingston, Ontario', u, "Queen's University"))
    f(C['penn'], L['n024'] - .1, lambda u: widgets.place_tag(c, 'Philadelphia', u, 'University of Pennsylvania'))
    f(C['y1995'], C['phd'] - .15, lambda u: widgets.date_tag(c, '1995', u))
    f(C['stanford'] - .1, C['quits'] - .2, lambda u: widgets.place_tag(c, 'Stanford', u, 'California'))
    f(L['n025'] + .3, C['zip2'] - .2, lambda u: widgets.lower_third(c, 'Elon Musk', 'Zip2 founder', u))
    f(C['y1999'], C['compaq'] - .2, lambda u: widgets.date_tag(c, '1999', u))
    f(C['age'], L['n030'] - .2, lambda u: widgets.date_tag(c, 'Age 28', u))
    f(C['y2002'], C['ebay'] + 1.0, lambda u: widgets.date_tag(c, '2002', u))
    if CH2['t1'] + .2 < t < CH3['t0']: captions(c, t, CAPS)

if __name__ == '__main__': render_segment(sys.modules[__name__], 'ch2')
