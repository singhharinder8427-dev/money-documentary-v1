"""Chapters 3-4 "All In" + "Christmas 2008" (n035-n054) in the LOCKED flat 2.5D style. 157.1 s ("ALL IN" page) -> 236.0 s ("PAID IN STOCK" page).
Same rules as flat_ch1/flat_ch2 (FIXES 66-70): window views clipped to the glass, chapter pages = next place blurred, round red stamps,
camera kept inside each picture (cam), grounded characters, furniture that hides a character drawn AFTER the character, no tags on
generic roles, nothing violent shown.

Research checklists (CLAUDE.md 3f):
 vault     steel round door + deposit-box wall + cash shelves + carts (flat_ch2.VAULT); EMPTY version = bare shelves, one bill left.
 corridor  office corridor, three doors with painted signs (SPACEX / TESLA / SOLARCITY); behind each, a lit room with its product
           (rocket, roadster, solar panels). Rough 2D company marks only (rule 3b).
 pad       Omelek Island (Kwajalein Atoll, Marshall Islands): sea, low island with palms, concrete pad, launch mount + small white
           rocket (white body, black band), control hut, scoreboard 0 FOR 1/2/3. Three flights, three different camera angles.
 shop      Tesla's 2008 workshop: brick walls, garage windows, half-built roadster (front painted, rear bare frame), tool bench with
           unpaid bills + CANCELLED orders, wall TV (chart), cash register counter, blueprints, desk corner (phone, fax, checkbook).
 nasa      Washington office: US flag, NASA wall logo, window on the monument at dusk, big desk, space-station model, wall clock 5 pm.
 kitchen   ordinary family kitchen: fridge with the tax form under a magnet, mug + calculator, window onto a launch pad far away.
Brand colours: Tesla red #E82127, SpaceX black/white, SolarCity red #D5242B (rough mark), NASA blue #0B3D91 + red #FC3D21 (sources.md).
   cd .claude/skills/documentary-animator && python ../../../videos/elon-trillionaire/flat_ch3.py [still SECONDS ...]"""
import sys, math, random, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import skia
from flat25 import *                                           # noqa: F401,F403
from flat25 import _rgb, _rgba
from engine.actor import Actor
from engine import widgets, paper as PP, kit
import props_elon as PE
import flat_ch2 as C2                                          # vault, bank, carts, tag cards, whip, window helpers
from flat_ch2 import inset, oval_view, cart, tag_card, VAULT, BANK, money

CH3, CH4, CH5 = TIM['chapters'][2], TIM['chapters'][3], TIM['chapters'][4]
T_START, T_END = round(CH3['t1'] - .1, 2), round(CH5['t1'] - .1, 2)
LIDS = ['n%03d' % i for i in range(35, 55)]
CAPS = make_caps(LIDS)
L = {lid: TIM['lines'][lid]['t0'] for lid in LIDS + ['n055']}
w, we = wt, wend
C = dict(hundred=w('n035', 'hundred'), million35=we('n035', 'million'), stop=w('n035', 'stop'),
         musk=w('n036', 'Musk'), all=w('n036', 'all'), inn=we('n036', 'in.'),
         rockets=w('n037', 'Rockets.'), electric=w('n037', 'Electric'), cars=w('n037', 'cars.'), solar=w('n037', 'Solar'), panels=w('n037', 'panels.'),
         how=w('n038', 'How'), keeping=w('n038', 'keeping?'), almost=w('n039', 'Almost'), none=w('n039', 'none.'),
         y2006=w('n040', '2006.'), launches=w('n040', 'launches'), rocket=w('n040', 'rocket.'), blows=w('n040', 'blows'),
         y2007=w('n041', '2007.'), another=w('n041', 'Another'), failure=w('n041', 'failure.'),
         aug=w('n042', 'August'), number=w('n042', 'Number'), three=w('n042', 'three'), fails=w('n042', 'fails'),
         tesla=w('n043', 'Tesla'), burning=w('n043', 'burning'), economy=w('n043', 'economy'), apart=w('n043', 'apart.'),
         marriage=w('n044', 'marriage'), ends=w('n044', 'ends.'),
         christmas=w('n045', 'Christmas'), both=w('n045', 'both'), weeks=w('n045', 'weeks'), money45=w('n045', 'money.'),
         again=w('n046', 'again,'), last=w('n046', 'last'), has=w('n046', 'has.'),
         another47=w('n047', 'Another'), loan=w('n047', 'loan?'), notin=w('n048', 'Not'), economy48=w('n048', 'economy.'),
         dec=w('n049', 'December'), phone=w('n049', 'phone'), rings=w('n049', 'rings.'),
         got=w('n050', 'got'), contract=w('n050', 'contract.'),
         nasa=w('n051', 'NASA'), hires=w('n051', 'hires'), iss=w('n051', 'International'), one=w('n051', 'One'), billion51=w('n051', 'billion'), dollars51=we('n051', 'dollars.'),
         money52=w('n052', 'money'), saved=w('n052', 'saved'), taxpayers=w('n052', 'taxpayers.'),
         nextday=w('n053', 'next'), eve=w('n053', 'Eve,'), rescue=w('n053', 'rescue'), moment=w('n053', 'moment.'),
         days=w('n054', 'days'), instead=w('n054', 'Instead,'), keepgoing=w('n054', 'keep'))

def lerpc(a, b, u):                                               # blend two hex colours
    a, b = a.lstrip('#'), b.lstrip('#'); return '#%02X%02X%02X' % tuple(int(int(a[i:i + 2], 16) * (1 - u) + int(b[i:i + 2], 16) * u) for i in (0, 2, 4))
def rocket(c, x, y, h, tilt=0.0, flame=0.0, t=0.0):
    """Small white rocket standing on (x, y): white body + black band + nose + 4 fins, flame below when flame > 0."""
    c.save(); c.translate(x, y); c.rotate(tilt); bw = h * .1
    if flame > 0:
        glow(c, 0, 20, h * .5, '#FFB040', int(150 * flame)); fl = h * (.18 + .1 * math.sin(t * 50)) * flame
        c.drawPath(poly([(-bw * .7, 0), (bw * .7, 0), (0, fl * 2.2)]), P('#FFB040')); c.drawPath(poly([(-bw * .4, 0), (bw * .4, 0), (0, fl * 1.4)]), P('#FFF3D0'))
    c.drawPath(poly([(-bw, -h * .05), (-bw * 2, 0), (-bw, -h * .25)]), P('#3A4252')); c.drawPath(poly([(bw, -h * .05), (bw * 2, 0), (bw, -h * .25)]), P('#3A4252'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-bw, -h * .82, bw, 0), bw * .3, bw * .3), P('#F4F6FA')); c.drawRect(skia.Rect(-bw, -h * .56, bw, -h * .5), P('#14213D'))
    c.drawPath(poly([(-bw, -h * .82), (bw, -h * .82), (0, -h)]), P('#F4F6FA')); c.drawRect(skia.Rect(-bw, -h * .82, -bw * .55, -h * .02), P('#000000', a=26)); c.restore()

# ================================================================== VAULT part 1 (n035-n036): cash carts lined up, then wheeled out of the door
DOORX = 260
BK3 = Actor('banker', 1010, 868, .6, face=-.3, light=1, motion=True, mouth='flat'); TL3 = Actor('clerk', 1110, 868, .6, face=-.3, light=1, motion=True, mouth='flat', brow=.1)
MV = Actor('musk', 2150, 930, .72, face=-.4, light=1, motion=True, mouth='flat', brow=.25)
MV.pose(0, ('cross', 'cross')); MV.expression(C['musk'] - .2, mouth='smirk', brow=-.1); MV.pose(C['musk'] - .1, ('push', 'push')); MV.walk_to(C['musk'], L['n037'] - .06, 900)
BK3.pose(0, ('down', 'down')); TL3.pose(0, ('hold', 'down'))
VCART = [(-240, 'HIS MONEY'), (-520, None), (-800, None)]
def vault_carts(c, t):
    x0 = MV._pos(t)[0]
    for i, (dx, lab) in enumerate(VCART):
        x = x0 + dx
        if x > DOORX + 170: cart(c, x, 900, 1.0)
    x = x0 + VCART[0][0]
    k = pop(t, C['hundred'] - .3)
    if k > 0 and x > DOORX + 200: tag_card(c, x, 690, .46 * k, ('PAYPAL MONEY',), money(1.6e8 * ease((t - C['hundred'] + .1) / (C['million35'] - C['hundred'] + .1))))
def all_in_plate(c, t):                                              # "all in": the gold plate hangs over the vault door
    k = pop(t, C['all'] - .05, .3)
    if k <= 0: return
    c.save(); c.translate(DOORX + 20, 120); c.scale(k, k); c.drawLine(-150, -120, -150, -20, P('#8E96A8', stroke=4)); c.drawLine(150, -120, 150, -20, P('#8E96A8', stroke=4))
    drop(c, -200, -50, 200, 60, 10, 120, 12, 6, 12); box(c, -200, -50, 200, 60, '#14213D', '#0B1230', 10); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-200, -50, 200, 60), 10, 10), P(GOLD, stroke=5))
    txt(c, 'ALL IN', 0, 30, 84, GOLD, AL); c.restore()
P_V1 = [(T_START, 1.5, 1700, 600), (C['hundred'] - .2, 1.3, 1600, 620), (C['stop'], 1.6, 1500, 640), (L['n036'] - .1, 1.25, 1450, 640)]
for k in range(12):                                                  # n036: the camera follows him toward the door
    tk = C['musk'] + k * (L['n037'] - .06 - C['musk']) / 11; P_V1.append((tk, 1.25, max(MV._pos(tk)[0] - 330, 640), 640))
def s_vault1(c, t):
    z, fx, fy = cam(P_V1, t, C2.VW)
    VAULT.layer(c, 'main', z, fx, fy, live=lambda k: all_in_plate(k, t)); vignette(c, *to_screen(1500, 640, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (BK3.draw(k, t), TL3.draw(k, t), MV.draw(k, t), vault_carts(k, t)))

# ================================================================== CORRIDOR (n037): three doors
CW = 2900
DOORS = [(700, 'SPACEX', 'rocket'), (1500, 'TESLA', 'car'), (2300, 'SOLARCITY', 'sun')]
OPEN = {0: C['rockets'] - .05, 1: C['electric'] - .05, 2: C['solar'] - .05}
def co_main(c):
    grad(c, skia.Rect(0, 0, CW, H), '#2E3770', '#1C2452'); grad(c, skia.Rect(0, 640, CW, 880), '#3A2A22', '#2A1C16'); c.drawRect(skia.Rect(0, 632, CW, 642), P('#C9A45C'))
    grad(c, skia.Rect(0, 880, CW, H), '#5E5A66', '#3E3A46'); c.drawRect(skia.Rect(0, 872, CW, 882), P('#24203A'))
    c.drawRect(skia.Rect(0, 0, CW, 80), P('#141B3F'))
    for x in range(200, CW, 400): box(c, x - 120, 70, x + 120, 90, '#E8ECF4', '#C9D1E0', 6); glow(c, x, 160, 200, '#FFD58A', 60)
    box(c, 40, 280, 300, 880, '#3A4270', '#20264A', 6)                                    # the vault doorway on the far left (carts come out of it)
    c.drawPath(skia.Path().addOval(skia.Rect(60, 300, 280, 760)), P('#0E1230')); c.drawPath(skia.Path().addOval(skia.Rect(60, 300, 280, 760)), P('#9AA3B8', stroke=16)); glow(c, 170, 560, 200, '#FFD58A', 60)
    for x in range(0, CW, 150): c.drawLine(x, 880, x - 160, H, P('#56525E', stroke=2))
CORR = Place('corridor', {'main': (1.0, co_main, CW)})
def door_leaf(c, x, label, kind, u, t):
    """A painted door: frame, lit room behind it, a leaf that swings open (u 0..1) and the product inside."""
    x0, x1, y0, y1 = x - 130, x + 130, 300, 880
    box(c, x0 - 16, y0 - 16, x1 + 16, y1, '#8A6E4A', '#6E5234', 6)
    grad(c, skia.Rect(x0, y0, x1, y1), '#FFE3A8', '#C9A06A') if u > 0 else box(c, x0, y0, x1, y1, '#5A4632', '#3E3022')
    if u > 0:
        glow(c, x, 560, 260, '#FFD58A', int(110 * u)); c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
        if kind == 'rocket':
            rocket(c, x, 850, 460, flame=0)
        elif kind == 'car':
            shadow(c, x, 850, 120, 100); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 120, 760, x + 120, 830), 30, 30), P('#E82127')); c.drawPath(poly([(x - 60, 760), (x - 30, 710), (x + 50, 710), (x + 85, 760)]), P('#E82127'))
            c.drawPath(poly([(x - 48, 760), (x - 24, 722), (x + 8, 722), (x + 8, 760)]), P('#BFD6EA')); c.drawPath(poly([(x + 16, 760), (x + 16, 722), (x + 46, 722), (x + 72, 760)]), P('#BFD6EA'))
            for dx in (-70, 70): c.drawCircle(x + dx, 830, 26, P('#22252C')); c.drawCircle(x + dx, 830, 12, P('#AEB6C4'))
        else:
            for i in range(3):
                c.save(); c.translate(x - 90 + i * 90, 800); c.skew(-.3, 0); box(c, -38, -150, 38, 0, '#2F4A9A', '#1F3270', 4)
                for g in (-24, 0, 24): c.drawLine(g, -150, g, 0, P('#7FA0E0', stroke=2))
                for g in (-100, -50): c.drawLine(-38, g, 38, g, P('#7FA0E0', stroke=2))
                c.restore()
            glow(c, x + 60, 420, 120, '#FFE48A', 150); c.drawCircle(x + 60, 420, 40, P('#FFD040'))
        c.restore()
    sw = 1 - .88 * ease(u)                                                              # the leaf: its width shrinks as it swings open
    c.save(); c.clipRect(skia.Rect(x0 - 140, y0, x1 + 140, y1)); c.translate(x0, 0); c.scale(sw, 1)
    box(c, 0, y0, 260, y1, '#5A4632', '#3E3022', 4); c.drawCircle(228, 600, 12, P('#C9A45C')); c.restore()
    box(c, x - 150, 330, x + 150, 410, '#0B1230', '#14213D', 6); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 150, 330, x + 150, 410), 6, 6), P('#C9A45C', stroke=3))   # the sign over each door
    if kind == 'rocket': txt(c, 'SPACEX', x + 14, 388, 54, WHITE, AL); c.drawPath(skia.Path().moveTo(x - 128, 392).lineTo(x - 70, 352).lineTo(x - 90, 392).close(), P(WHITE))
    elif kind == 'car': c.drawPath(skia.Path().moveTo(x - 118, 356).lineTo(x - 70, 356).lineTo(x - 70, 372).lineTo(x - 82, 372).lineTo(x - 82, 400).lineTo(x - 106, 400).lineTo(x - 106, 372).lineTo(x - 118, 372).close(), P('#E82127')); txt(c, 'TESLA', x + 28, 388, 54, '#E82127', AL)
    else: c.drawCircle(x - 112, 370, 16, P('#D5242B')); [c.drawLine(x - 112 + 22 * math.cos(a * .785), 370 + 22 * math.sin(a * .785), x - 112 + 30 * math.cos(a * .785), 370 + 30 * math.sin(a * .785), P('#D5242B', stroke=4)) for a in range(8)]; txt(c, 'SOLARCITY', x + 38, 382, 30, '#D5242B', AL)
def co_live(c, t):
    for i, (x, lab, kind) in enumerate(DOORS): door_leaf(c, x, lab, kind, ease((t - OPEN[i]) / .45), t)
CARTS3 = [(0, 300, 700 - 150, C['rockets'] + .1), (1, 380, 1500 - 150, C['electric'] + .2), (2, 460, 2300 - 150, C['solar'] + .3)]
def co_carts(c, t):
    for i, x0, x1, tarr in CARTS3:
        t0 = L['n037'] - .3 + i * .35; u = ease((t - t0) / max(tarr - t0 + .3, .3)); x = lerp(x0, x1, u)
        if u < 1 or t < OPEN[i] + .5: cart(c, x, 900, .95)
        else:
            e = clamp((t - OPEN[i] - .5) / .5)
            if e < 1: c.save(); c.clipRect(skia.Rect(DOORS[i][0] - 130, 300, DOORS[i][0] + 130, 880)); cart(c, x + e * 150, 900, .95 * (1 - .25 * e)); c.restore()
P_CO = [(L['n037'] - .3, 1.15, 560, 600), (C['rockets'] - .1, 1.45, 760, 640), (C['electric'] - .1, 1.45, 1260, 640), (C['cars'] + .2, 1.45, 1560, 640),
        (C['solar'] - .1, 1.45, 1960, 640), (C['panels'] + .1, 1.5, 2300, 630), (L['n038'] - .1, 1.2, 2300, 600)]
def s_corr(c, t):
    z, fx, fy = cam(P_CO, t, CW)
    CORR.layer(c, 'main', z, fx, fy, live=lambda k: co_live(k, t)); vignette(c, *to_screen(1300, 620, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: co_carts(k, t))

# ================================================================== EMPTY VAULT (n038-n039): "How much is he keeping?" / "Almost none."
def v_empty(c):
    C2.v_main(c)
    for sy in (700, 820): grad(c, skia.Rect(600, sy - 60, 2300, sy), '#3A4270', '#2A3160')      # wipe the cash + gold off the shelves
    for sy in (700, 820): c.drawRect(skia.Rect(600, sy, 2300, sy + 14), P('#5E6678'))
EMPTY = Place('vault_empty', {'main': (1.0, v_empty, C2.VW)})
BK38 = Actor('banker', 1300, 930, .85, face=-.3, light=1, motion=True, mouth='flat'); TL38 = Actor('clerk', 1640, 930, .85, face=-.4, light=1, motion=True, mouth='flat', brow=.1)
BK38.pose(0, ('hold', 'down')); BK38.pose(C['how'] - .2, ('hold', 'gesture')); BK38.pose(C['keeping'] + .5, ('hold', 'down')); BK38.look_at(L['n038'], 1640, .4)
TL38.pose(0, ('down', 'push')); TL38.pose(C['almost'] - .1, ('down', 'shrug')); TL38.look_at(L['n038'], 1300, .4); TL38.expression(C['almost'], brow=.4, brow_tilt=.4)
talk(BK38, 'n038', 'flat'); talk(TL38, 'n039', 'flat')
def last_cart(c, t):
    x = 2050 - 220 * clamp((t - L['n039'] + .2) / 1.4); cart(c, x, 905, 1.0, full=0.0)
    if t > L['n038']:                                                                         # one lonely bill on the cart bed
        box(c, x - 18, 840, x + 26, 870, '#6FAF6A', '#4E8A4C', 3); c.drawRect(skia.Rect(x - 18, 852, x + 26, 858), P('#E8E2C8'))
def falling_bill(c, t):
    u = clamp((t - C['none'] + .25) / 1.0)
    if u > 0: c.save(); c.translate(1480 + 40 * math.sin(u * 7), lerp(620, 880, u)); c.rotate(30 * math.sin(u * 7)); box(c, -22, -12, 22, 12, '#6FAF6A', '#4E8A4C', 2); c.restore()
P_EV = [(L['n038'] - .3, 1.35, 1500, 640), (C['keeping'], 1.5, 1400, 650), (C['almost'] - .1, 1.6, 1700, 650), (C['none'] + .3, 1.5, 1600, 660)]
def s_empty(c, t):
    z, fx, fy = cam(P_EV, t, C2.VW)
    EMPTY.layer(c, 'main', z, fx, fy, live=lambda k: None); vignette(c, *to_screen(1500, 640, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (BK38.draw(k, t), TL38.draw(k, t), last_cart(k, t), falling_bill(k, t)))

# ================================================================== LAUNCH PAD (n040-n042): three flights, three angles
PW = 2800; PX = 1500
def pad_sky(c):
    grad(c, skia.Rect(0, 0, PW, 620), '#6FB0EA', '#DDEFFB'); c.drawRect(skia.Rect(0, 619, PW, H), P('#DDEFFB'))
    for x, y, s in ((300, 150, 1.0), (1000, 100, 1.3), (1900, 170, .9), (2500, 120, 1.1)):
        for dx, dy, r in ((0, 0, 60), (70, -20, 72), (140, 0, 58), (70, 24, 62)): c.drawCircle(x + dx * s, y + dy * s, r * s, P(WHITE, a=235))
def pad_main(c):
    grad(c, skia.Rect(0, 600, PW, H), '#2F8FC8', '#165C96')                                   # sea
    for y in range(640, 880, 36): c.drawLine(0, y, PW, y, P(WHITE, stroke=2, a=40))
    c.drawPath(skia.Path().moveTo(0, 740).cubicTo(500, 690, 900, 700, 1200, 730).lineTo(2000, 730).cubicTo(2300, 700, 2600, 690, PW, 740).lineTo(PW, 1080).lineTo(0, 1080).close(), P('#D9C8A0'))   # the island
    gpath(c, skia.Path().addRect(skia.Rect(1160, 800, 1960, H)), '#9AA0AC', '#6A707E')       # concrete pad
    c.drawRect(skia.Rect(1160, 796, 1960, 806), P('#7A808E'))
    for x in (260, 420, 2500, 2680):                                                           # palms
        c.drawPath(skia.Path().moveTo(x, 760).quadTo(x + 24, 600, x + 10, 470), P('#8A6E4A', stroke=18))
        for a in range(0, 360, 45): c.drawPath(skia.Path().moveTo(x + 10, 470).quadTo(x + 10 + 80 * math.cos(math.radians(a)), 440 + 36 * math.sin(math.radians(a)), x + 10 + 140 * math.cos(math.radians(a)), 490 + 66 * math.sin(math.radians(a))), P('#4E8A4C', stroke=13))
    box(c, 560, 700, 860, 820, '#E8ECF4', '#B9C2D2', 6); c.drawRect(skia.Rect(540, 690, 880, 706), P('#7A808E')); box(c, 620, 740, 700, 820, '#3A4252')   # control hut
    c.drawLine(800, 700, 800, 560, P('#7A808E', stroke=6)); c.drawLine(780, 590, 820, 590, P('#7A808E', stroke=5)); c.drawLine(770, 620, 830, 620, P('#7A808E', stroke=5))
    shadow(c, PX, 812, 150, 90)                                                                # launch mount + gantry tower
    c.drawRect(skia.Rect(PX - 90, 780, PX + 90, 812), P('#4A5568'))
    for gx in (PX + 150, PX + 230): c.drawLine(gx, 812, gx, 360, P('#8E3E2C', stroke=10))
    for gy in range(380, 812, 56): c.drawLine(PX + 150, gy, PX + 230, gy + 56, P('#8E3E2C', stroke=4)); c.drawLine(PX + 230, gy, PX + 150, gy + 56, P('#8E3E2C', stroke=4))
    c.drawLine(PX + 150, 600, PX + 40, 600, P('#8E3E2C', stroke=8))
PAD = Place('pad', {'sky': (.6, pad_sky, PW), 'main': (1.0, pad_main, PW)})
def board(c, t, n, t_flip):                                                               # scoreboard post: 0 FOR n
    c.drawRect(skia.Rect(1000, 700, 1016, 800), P('#4A5568')); c.drawRect(skia.Rect(1150, 700, 1166, 800), P('#4A5568'))
    drop(c, 960, 560, 1210, 700, 8, 110, 10, 6, 10); box(c, 960, 560, 1210, 700, '#0B1230', '#14213D', 8); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(960, 560, 1210, 700), 8, 8), P(GOLD, stroke=4))
    txt(c, 'SCORE', 1085, 600, 30, SOFT, BC); k = n if t >= t_flip else n - 1
    txt(c, f'{max(k, 0)} FOR {n if t >= t_flip else n - 1}' if False else f'0 FOR {max(k, 0)}', 1085, 668, 56, GOLD if k == n else WHITE, AL)
def smoke(c, x, y, t0, t, n=14, r0=40, col='#C9D3EA'):
    for k in range(n):
        u = clamp((t - t0 - k * .04) / 1.8)
        if 0 < u < 1: rnd = random.Random(k); c.drawCircle(x + rnd.uniform(-90, 90) * u, y - 90 * u * rnd.uniform(.5, 1.2) + 40, r0 + 80 * u, P(col, a=int(200 * (1 - u))))
def debris(c, x, y, t0, t, n=16):
    for k in range(n):
        rnd = random.Random(k + 3); u = t - t0
        if 0 < u < 1.6: c.save(); c.translate(x + rnd.uniform(-420, 420) * u, y + rnd.uniform(-420, -60) * u + 520 * u * u); c.rotate(rnd.uniform(-400, 400) * u); c.drawRect(skia.Rect(-10, -4, 12, 6), P(rnd.choice(['#F4F6FA', '#3A4252', '#FFB040']))); c.restore()
def flash(c, x, y, t0, t, col='#FFF3D0'):
    u = (t - t0) / .8
    if 0 < u < 1:
        glow(c, x, y, 200 + 520 * u, col, int(230 * (1 - u))); c.drawCircle(x, y, 50 + 190 * ease(u), P('#FF8A3D', a=int(235 * (1 - u)))); c.drawCircle(x, y, 30 + 120 * ease(u), P('#FFE48A', a=int(245 * (1 - u))))
def pad_live(c, t):                                                                       # which flight is on screen
    if t < L['n041'] - .2: n, tl, tf = 1, C['launches'], C['blows']
    elif t < L['n042'] - .2: n, tl, tf = 2, C['another'] - .8, C['failure'] + .1
    else: n, tl, tf = 3, C['number'] - .55, C['fails'] + .05
    board(c, t, n, tf)
    ry = 800; u = t - tl
    if t < tf:
        if u > 0: ry -= 700 * (u / (tf - tl)) ** 1.7
        wob = 0 if n == 1 else (6 * math.sin(u * 14) * clamp(u / (tf - tl)) if u > 0 else 0) * (1 if n == 2 else .7)
        smoke(c, PX, 800, tl, t, 10); rocket(c, PX + (6 * math.sin(u * 20) if u > 0 else 0), ry, 330, tilt=wob + (10 * clamp((t - tf + .5) / .5) if n == 2 else 0), flame=1 if u > 0 else 0, t=t)
    else:
        if n == 2 and t < tf + 1.0: rocket(c, PX - 80 * (t - tf), ry + 520 * (t - tf) ** 2 - 700 * .9, 330, tilt=40 + 120 * (t - tf), flame=0)
        smoke(c, PX, ry - 700 * .9 + 40, tf + .35, t, 12, 50, '#8E96A8'); flash(c, PX, ry - 700 * .9, tf, t, '#FFF3D0' if n != 3 else '#FF5040'); debris(c, PX, ry - 700 * .9, tf, t)
    if t < tf and n == 1 and u < 0: rocket(c, PX, 800, 330)
    if n == 1 and t < tl: smoke(c, PX, 800, tl, t, 0)
P_PAD = [(L['n040'] - .2, 1.1, 1500, 560), (C['launches'], 1.25, 1500, 520), (C['blows'] - .3, 1.45, 1500, 340), (C['blows'] + .4, 1.3, 1500, 420),
         (L['n041'] - .25, 1.9, 1350, 700), (C['another'] - .6, 1.7, 1420, 600), (C['failure'] - .3, 1.45, 1480, 330), (C['failure'] + .5, 1.4, 1450, 440), (L['n042'] - .25, 1.45, 1980, 690),
         (C['number'] - .4, 1.7, 1700, 620), (C['fails'] - .2, 1.5, 1600, 360), (C['fails'] + .8, 1.4, 1600, 420)]
def s_pad(c, t):
    z, fx, fy = cam(P_PAD, t, PW)
    PAD.layer(c, 'sky', z, fx, fy); PAD.layer(c, 'main', z, fx, fy, live=lambda k: pad_live(k, t)); vignette(c, *to_screen(PX, 560, z, fx, fy))
    if C['blows'] - .02 < t < C['blows'] + .1 or C['fails'] - .02 < t < C['fails'] + .08: c.drawRect(skia.Rect(0, 0, W, H), P('#FFFFFF', a=90))

# ================================================================== TESLA SHOP (n043-n046, n049, n053-n054)
SHW = 3000; SFLOOR = 880
SWIN = [(1200, 170, 1420, 430), (1480, 170, 1700, 430)]
SCAL = (1010, 215, 1130, 385); SBP = [(620, 200, 780, 420), (830, 200, 990, 420)]
TVR = (2150, 240, 2500, 440)
DESKP = dict(phone=(500, 650), fax=(270, 650), book=(400, 650), clock=(330, 260))
def shop_main(c):
    grad(c, skia.Rect(0, 0, SHW, SFLOOR), '#7A4A3C', '#4E2E26')
    for y in range(110, SFLOOR, 34):                                                         # brick courses
        c.drawLine(0, y, SHW, y, P('#5E3A30', stroke=2))
        for x in range((y // 34 % 2) * 40, SHW, 80): c.drawLine(x, y, x, y + 34, P('#5E3A30', stroke=2))
    c.drawRect(skia.Rect(0, 0, SHW, 100), P('#2A2420')); [c.drawRect(skia.Rect(x, 0, x + 26, 110), P('#3A302A')) for x in range(0, SHW, 500)]
    grad(c, skia.Rect(0, SFLOOR, SHW, H), '#8A8E9A', '#5E6270'); c.drawRect(skia.Rect(0, SFLOOR - 8, SHW, SFLOOR + 4), P('#3A3A46'))
    for x in range(0, SHW, 220): c.drawLine(x, SFLOOR, x - 260, H, P('#767A86', stroke=2))
    for x0, y0, x1, y1 in SWIN: box(c, x0 - 14, y0 - 14, x1 + 14, y1 + 14, '#2A2D36', '#1A1C22', 4)   # garage windows (glass drawn live)
    for (x0, y0, x1, y1), kind in zip(SBP, ('rocket', 'car')):                                  # blueprints pinned up
        box(c, x0, y0, x1, y1, '#2F5FA8', '#1F4A8A', 3)
        for g in range(y0 + 30, y1, 40): c.drawLine(x0 + 8, g, x1 - 8, g, P('#7FA0E0', stroke=1, a=120))
        mx = (x0 + x1) / 2
        if kind == 'rocket': c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(mx - 14, y0 + 40, mx + 14, y1 - 40), 10, 10), P(WHITE, stroke=3)); c.drawPath(poly([(mx - 14, y0 + 60), (mx, y0 + 22), (mx + 14, y0 + 60)]), P(WHITE, stroke=3))
        else: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 16, y0 + 110, x1 - 16, y0 + 170), 24, 24), P(WHITE, stroke=3)); [c.drawCircle(x0 + 44 + dx, y0 + 172, 16, P(WHITE, stroke=3)) for dx in (0, 70)]
        for dx in (6, x1 - x0 - 6): c.drawCircle(x0 + dx, y0 + 6, 5, P('#E0B04A'))
    shadow(c, 850, SFLOOR + 6, 190, 90); box(c, 700, 660, 1000, 880, '#7A4E2C', '#5A361E', 6); box(c, 690, 640, 1010, 668, '#A06A3E', '#7A4E2A', 4)   # register counter
    box(c, 770, 556, 930, 640, '#D8D2C2', '#B9B2A2', 8); box(c, 790, 570, 900, 600, '#14213D'); [box(c, 794 + k * 26, 608, 814 + k * 26, 626, '#8E96A8', r=3) for k in range(4)]
    shadow(c, 1620, SFLOOR + 8, 330, 100)                                                       # the half-built roadster: front painted, rear bare frame
    c.drawPath(poly([(1260, 780), (1300, 700), (1540, 690), (1640, 740)]), P('#C8312B')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1260, 740, 1660, 810), 30, 30), P('#C8312B'))
    c.drawPath(poly([(1330, 740), (1370, 704), (1500, 702), (1520, 740)]), P('#BFD6EA', a=210))
    for x in range(1660, 1960, 60): c.drawLine(x, 740, x + 30, 810, P('#8E96A8', stroke=8))     # bare tube frame behind
    c.drawLine(1660, 740, 1960, 744, P('#8E96A8', stroke=10)); c.drawLine(1660, 810, 1960, 810, P('#8E96A8', stroke=10)); c.drawLine(1960, 744, 1960, 810, P('#8E96A8', stroke=10))
    for dx in (1350, 1570): c.drawCircle(dx, 832, 50, P('#22252C')); c.drawCircle(dx, 832, 24, P('#AEB6C4'))   # front wheels on
    c.drawCircle(1900, 840, 40, P('#22252C', stroke=14)); c.drawCircle(2030, 850, 44, P('#22252C')); c.drawCircle(2030, 850, 18, P('#8E96A8'))             # tyre leaning, one stacked
    for x0, x1 in ((100, 560),): shadow(c, 330, SFLOOR + 8, 260, 100); box(c, x0, 650, x1, 682, '#8A5A32', '#6E4426'); c.drawRect(skia.Rect(x0 + 16, 682, x0 + 40, 880), P('#5A361E')); c.drawRect(skia.Rect(x1 - 40, 682, x1 - 16, 880), P('#5A361E'))
    box(c, 400, 700, 540, 800, '#6E4426', '#4E2E18', 4)                                         # desk drawer block
    box(c, 560, 770, 640, 880, '#2A2D36', '#1A1C22', 8); c.drawRect(skia.Rect(570, 780, 630, 790), P('#C9A45C'))   # waste bin
    shadow(c, 2920, SFLOOR + 6, 70, 80); c.drawRect(skia.Rect(2910, 760, 2930, 880), P('#6E4426'))    # a small Christmas tree in the corner (real green)
    for i, wd in enumerate((150, 120, 90, 60)): c.drawPath(poly([(2920 - wd, 780 - i * 60 + 60), (2920 + wd, 780 - i * 60 + 60), (2920, 780 - i * 60 - 40)]), P('#2F7A3A'))
def shop_front(c):
    shadow(c, 2450, SFLOOR + 8, 400, 100); box(c, 2100, 690, 2800, 718, '#A06A3E', '#7A4E2A', 4)  # the tool bench top (front panel is in 'front')
    for x in (2150, 2740): c.drawRect(skia.Rect(x - 12, 718, x + 12, 880), P('#5A361E'))
    for k in range(7): box(c, 2220 + (k % 3) * 8, 690 - 14 - k * 10, 2330 + (k % 3) * 8, 690 - k * 10, '#FFFFFF', '#E3E7EE', 2); c.drawRect(skia.Rect(2220 + (k % 3) * 8, 690 - 14 - k * 10, 2330 + (k % 3) * 8, 690 - 8 - k * 10), P(PP.STAMP_RED))   # unpaid bills
    for k in range(6): box(c, 2420 - (k % 2) * 10, 690 - 12 - k * 11, 2540 - (k % 2) * 10, 690 - k * 11, '#F4F1EA', '#E3DECF', 2); txt(c, 'CANCELLED', 2480 - (k % 2) * 10, 688 - k * 11 - 2, 10, PP.STAMP_RED, BC)
    box(c, 2330, 640, 2400, 690, '#C9A45C', '#9A7A3A', 3)                                        # spare parts crate
    box(c, 2100, 718, 2800, 880, '#7A4E2C', '#5A361E', 4)                                       # bench front: hides his legs when he stands behind it
    for k in range(4): c.drawRect(skia.Rect(2120 + k * 170, 740, 2260 + k * 170, 860), P('#6A4426')); c.drawCircle(2190 + k * 170, 780, 6, P('#C9A45C'))
SHOP = Place('shop', {'main': (1.0, shop_main, SHW), 'front': (1.0, shop_front, SHW)})
def night_k(t): return ease((t - CH4['t0'] + .5) / .8) if t > CH4['t0'] - 1 and t < CH4['t0'] + 30 else (1.0 if t > CH4['t0'] + 30 else 0.0)
def shop_windows(c, t):
    nk = night_k(t)
    for x0, y0, x1, y1 in SWIN:
        def view(k, x0=x0, y0=y0, x1=x1, y1=y1):
            grad(k, skia.Rect(x0, y0, x1, y1), lerpc('#8EC5F0', '#0B1230', nk), lerpc('#E3F1FB', '#3A2E6E', nk))
            if nk > .3: [k.drawCircle(x0 + random.Random(i + int(x0)).uniform(0, 220), y0 + random.Random(i + 9).uniform(0, 160), 1.6, P(WHITE, a=int(200 * nk))) for i in range(10)]
            for bx, bh in ((x0 + 20, 90), (x0 + 90, 130), (x0 + 160, 70)): box(k, bx, y1 - bh, bx + 56, y1, lerpc('#9AA6B8', '#222A55', nk), lerpc('#7A8398', '#1A1F3F', nk))
        window_view(c, (x0, y0, x1, y1), view)
        c.drawLine((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, P('#2A2D36', stroke=10)); c.drawLine(x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, P('#2A2D36', stroke=10))
def tv_chart(c, t):
    grad(c, skia.Rect(0, 0, W, H), '#16244A', NAVY_D); c.drawRect(skia.Rect(0, 0, W, 130), P(NAVY_D)); txt(c, 'THE ECONOMY', 70, 92, 80, WHITE, BC, 'left')
    u = clamp((t - C['economy'] + .1) / 1.2); pts = [(160 + k * 52, 250 + 520 * ease(k / 30) * u + 30 * math.sin(k * .8) * (1 - u * .4) - 30) for k in range(33)]
    n = max(2, int(33 * clamp((t - C['economy'] + .3) / 1.0))) if t > C['economy'] - .3 else 2
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:n]]; c.drawPath(p, P(PP.CORAL, stroke=14)); c.drawCircle(*pts[n - 1], 18, P(PP.CORAL))
    if u > .1: txt(c, '-' + str(int(38 * u)) + '%', 1560, 560, 220, PP.CORAL, AL)
def shop_calendar(c, t):
    x0, y0, x1, y1 = SCAL; flip = ease((t - C['christmas'] - .1) / .3); cx = (x0 + x1) / 2
    drop(c, x0, y0, x1, y1, 6, 100, 8, 5, 8); box(c, x0, y0, x1, y1, WHITE, '#F4F4F2', 6); c.drawRect(skia.Rect(x0, y0, x1, y0 + 50), P(PP.STAMP_RED))
    txt(c, 'DEC' if flip > .5 else 'NOV', cx, y0 + 38, 36, WHITE, AL); txt(c, '2008', cx, y1 - 14, 28, '#4A5568', BC); txt(c, ('24' if t > L['n053'] - .5 else '1') if flip > .5 else '3', cx, y0 + 124, 78, NAVY, AL)
def shop_register(c, t):
    o = ease((t - C['weeks'] + .1) / .25); y = 620 + 22 * o
    box(c, 780, y, 920, y + 18, '#8E96A8', '#6E768A', 3)
    if o < .2: box(c, 800, 610, 900, 624, '#6FAF6A', '#4E8A4C', 2)
    if o > .8:
        k = pop(t, C['weeks'] + .1); c.save(); c.translate(850, 624); c.scale(k, k); txt(c, 'EMPTY', 0, -6, 24, PP.CORAL, BC); c.restore()
def shop_lights(c, t, lit):
    """Ceiling tubes: `lit(i)` 0..1 per fixture (row order). Warm light spills onto the wall + floor."""
    for i, x in enumerate(range(300, SHW, 420)):
        a = lit(i); box(c, x - 120, 96, x + 120, 112, lerpc('#5E6270', '#FFF3D0', a), lerpc('#3A3A46', '#FFE3A8', a), 5)
        if a > .05: glow(c, x, 200, 260, '#FFE3A8', int(70 * a))
def desk_lamp(c, t):                                              # the desk lamp: a warm pool of light on the desk corner at night
    n = night_k(t)
    c.drawLine(150, 650, 120, 570, P('#3A4252', stroke=8)); c.drawLine(120, 570, 180, 540, P('#3A4252', stroke=8)); c.drawPath(poly([(160, 536), (220, 548), (200, 590), (150, 580)]), P('#3A4252'))
    if n > 0:
        glow(c, 190, 600, 420, '#FFD58A', int(120 * n)); glow(c, 400, 640, 520, '#FFD58A', int(90 * n)); c.drawPath(poly([(170, 584), (230, 590), (330, 660), (120, 660)]), P('#FFE3A8', a=int(46 * n)))
def xmas_lights(c, t):
    n = night_k(t)
    if n < .5: return
    p = skia.Path(); p.moveTo(0, 130)
    for k in range(7): p.quadTo(k * 440 + 220, 190, (k + 1) * 440, 130)
    c.drawPath(p, P('#2A2420', stroke=3))
    for i in range(70):
        x = i * 44 + 10; k = i % 7; y = 130 + 40 * math.sin((x % 440) / 440 * math.pi) * 1.05; on = (int(t * 2.2) + i) % 3 != 0
        col = ('#FFD040', '#E82127', '#3F8CFF', '#FFFFFF')[i % 4]; c.drawCircle(x, y + 6, 6, P(col, a=255 if on else 90))
        if on: glow(c, x, y + 6, 40, col, 70)
    for x, y in ((2840, 760), (2960, 800), (2900, 700), (2880, 850)): c.drawCircle(x, y, 6, P('#FFD040')); glow(c, x, y, 30, '#FFD040', 90)
def photo_ring(c, t):                                                                             # n044: the wedding photo on the bench is turned face down on "marriage ends"
    u = ease((t - C['marriage'] - .15) / .5); x, y = 2600, 690
    if u < .5:
        sh = 1 - u * 2; c.save(); c.translate(x, y); c.scale(1, max(sh, .05)); c.translate(-x, -y)
        drop(c, x - 56, y - 110, x + 56, y, 4, 90, 6, 4, 6); box(c, x - 56, y - 110, x + 56, y, '#C9A45C', '#9A7A3A', 4); box(c, x - 46, y - 100, x + 46, y - 10, '#E8DCC4', '#C9B48E', 2)
        c.drawCircle(x - 14, y - 62, 14, P('#8E98A8')); c.drawCircle(x + 16, y - 62, 14, P('#8E98A8')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 30, y - 44, x + 0, y - 14), 8, 8), P('#14213D')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 2, y - 44, x + 34, y - 14), 8, 8), P('#FFFFFF')); c.restore()
    else:
        c.save(); c.translate(x, y); c.scale(1, max(.06, (u - .5) * 2) * .24 + .05); c.translate(-x, -y); box(c, x - 56, y - 110, x + 56, y, '#8A6A3A', '#6E5230', 4); c.restore()
    c.save(); c.translate(2690, 688); c.drawCircle(0, -10, 14, P('#E0B04A', stroke=5)); c.drawPath(poly([(-6, -26), (6, -26), (10, -34), (-10, -34)]), P('#BFE8FF')); c.restore()
def clock(c, t, x, y, r, sec_off=0):
    c.drawCircle(x, y, r, P('#FFFFFF')); c.drawCircle(x, y, r, P('#2A2D36', stroke=r * .1))
    for k in range(12): a = k * math.pi / 6; c.drawLine(x + r * .8 * math.sin(a), y - r * .8 * math.cos(a), x + r * .92 * math.sin(a), y - r * .92 * math.cos(a), P('#2A2D36', stroke=r * .05))
    return x, y
def phone(c, t, x, y):
    ring = clamp((t - C['phone'] + .1) / .1) * (t < C['got'] + .5); j = 10 * abs(math.sin(t * 28)) * ring
    shadow(c, x, y + 4, 80, 90)
    if night_k(t) > 0: glow(c, x, y - 40, 300, '#FFE3A8', int(150 * night_k(t)))
    c.drawPath(poly([(x - 66, y), (x + 66, y), (x + 50, y - 40), (x - 50, y - 40)]), P('#3A3F4C')); c.drawRect(skia.Rect(x - 66, y - 4, x + 66, y), P('#22252C'))
    for r_ in range(3):
        for k in range(3): c.drawCircle(x - 18 + k * 18, y - 32 + r_ * 9, 3.2, P('#E8ECF4'))
    p_ = skia.Path().moveTo(x + 60, y - 14)                                                      # coiled cord
    for k in range(6): p_.quadTo(x + 74 + k * 10, y + 10, x + 82 + k * 10, y - 6)
    c.drawPath(p_, P('#22252C', stroke=3))
    c.save(); c.translate(0, -j - 2)                                                              # the handset rests on top (jumps while it rings)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 74, y - 62, x + 74, y - 40), 11, 11), P('#2E323C'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 80, y - 70, x - 38, y - 38), 10, 10), P('#22252C')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 38, y - 70, x + 80, y - 38), 10, 10), P('#22252C'))
    c.restore()
    c.drawCircle(x + 56, y - 52, 5, P('#E82127' if ring and int(t * 8) % 2 == 0 else '#5E2024'))
    if ring > 0:
        for k in range(3): u = (t * 3 + k * .33) % 1; c.drawArc(skia.Rect(x - 100 - 60 * u, y - 150 - 60 * u, x + 100 + 60 * u, y - 30 + 60 * u), 200, 140, False, P(GOLD, a=int(230 * (1 - u)), stroke=5))
def checkbook(c, t, x, y):
    c.save(); c.translate(x, y); box(c, -64, -14, 64, 0, '#14213D', '#0B1230', 3); box(c, -58, -26, 58, -10, '#EAF4FC', '#D9EBF8', 2); c.restore()
    u = clamp((t - C['last'] + .1) / .5)
    if u > 0: c.save(); c.translate(x - 20 + 140 * u, y - 24 - 150 * ease(u) + 60 * u * u); c.rotate(-20 + 50 * u); c.scale(.2, .2); c.saveLayerAlpha(None, int(255 * (1 - clamp((u - .6) / .4)))); PE.check_allin(c, 0, 0, 0); c.restore(); c.restore()
def fax_machine(c, t, x, y):
    box(c, x - 90, y - 70, x + 90, y, '#D8D2C2', '#B9B2A2', 8); box(c, x - 70, y - 100, x + 70, y - 66, '#C9C1AF', '#A69F90', 6); c.drawRect(skia.Rect(x - 52, y - 70, x + 52, y - 62), P('#3A3A46'))
    box(c, x + 30, y - 60, x + 76, y - 40, '#14213D', r=3); txt(c, 'FAX', x - 40, y - 28, 20, '#6E6A60', BC)
    u = clamp((t - C['rescue'] + .3) / 2.2)
    if u > 0:
        c.save(); c.clipRect(skia.Rect(x - 110, y - 480, x + 110, y - 100)); c.translate(x, y - 100 + 76 - 152 * ease(u)); c.scale(.36, .36); PE.fax(c, 0, 0, 0); c.restore()
def shop_live(c, t):
    shop_windows(c, t)
    inset(c, TVR, tv_chart, t)
    clock(c, t, *DESKP['clock'], 56)
    lit_state = (lambda i: 0.0) if t < C['keepgoing'] - 2.0 and t > CH4['t0'] else ((lambda i: clamp((t - C['keepgoing'] - i * .22) / .25)) if t >= C['keepgoing'] - 2.0 else (lambda i: 1.0))
    if C['keepgoing'] - 2.0 > t > CH4['t0']: lit_state = lambda i: 0.0
    if t >= C['keepgoing'] - .2: lit_state = lambda i: clamp((t - C['keepgoing'] - i * .25 + .2) / .3)
    elif t < CH4['t0']: lit_state = lambda i: 1.0
    shop_lights(c, t, lit_state); xmas_lights(c, t); desk_lamp(c, t); shop_calendar(c, t); shop_register(c, t)
    phone(c, t, *DESKP['phone']); checkbook(c, t, *DESKP['book']); fax_machine(c, t, *DESKP['fax'])
    c.save(); c.translate(DESKP['clock'][0], DESKP['clock'][1]); u = clamp((t - C['rescue']) / 6.0)
    mins = 59 if t > CH4['t0'] else 20; hr = 11.6 if t > CH4['t0'] else 5
    c.drawLine(0, 0, 36 * math.sin((hr % 12) / 12 * 2 * math.pi), -36 * math.cos((hr % 12) / 12 * 2 * math.pi), P('#2A2D36', stroke=6)); c.drawLine(0, 0, 48 * math.sin((mins + u * .9) / 60 * 2 * math.pi), -48 * math.cos((mins + u * .9) / 60 * 2 * math.pi), P('#2A2D36', stroke=4)); c.restore()
MS = Actor('musk', 2450, 940, .78, face=-.45, light=1, motion=True, mouth='flat', brow=.55, brow_tilt=.55, sweat=0.0)
MS.pose(0, ('hold', 'down')); MS.expression(C['marriage'] - .3, eyes='half', mouth='flat', brow=.6, brow_tilt=.7)
MD = Actor('musk', 400, 940, .8, face=.5, light=1, motion=True, mouth='flat', brow=.5, brow_tilt=.5, sweat=0.0)
MD.pose(0, ('down', 'hold')); MD.pose(C['last'] - .3, ('down', 'push')); MD.pose(C['last'] + .6, ('down', 'down'))
MR = Actor('musk', 1900, 940, .78, face=0, light=1, motion=True, eyes='closed', mouth='smile', brow=-.1)
MR.pose(0, ('down', 'down')); MR.pose(C['instead'] + .4, ('hold', 'hold'))
def breath(c, t, x, y):
    for k in range(3):
        u = ((t - C['instead'] - .3) * .8 + k * .3) % 1
        if t > C['instead'] - .2: c.drawCircle(x + 40 * u, y - 60 * u, 18 + 26 * u, P(WHITE, a=int(130 * (1 - u))))
P_SH1 = [(L['n043'] - .2, 1.15, 1500, 600), (C['tesla'] + .2, 1.4, 1600, 640), (C['burning'] - .1, 1.5, 2300, 600), (C['economy'] - .3, 1.8, 2330, 360), (C['apart'] - .4, 1.7, 2320, 540),
         (L['n044'] - .2, 1.9, 2430, 640), (C['marriage'], 2.3, 2570, 620), (C['ends'], 2.2, 2540, 630)]
P_SH2 = [(L['n045'] - .2, 1.15, 1250, 560), (C['christmas'], 1.7, 1200, 320), (C['both'] - .2, 1.55, 810, 420), (C['weeks'] - .2, 2.0, 850, 640), (C['money45'], 1.4, 700, 620),
         (L['n046'] - .1, 1.6, 420, 640), (C['again'], 1.85, 420, 650), (C['last'] - .2, 2.7, 400, 700), (C['has'], 1.9, 430, 640), (L['n047'], 1.6, 440, 640)]
P_SH3 = [(C['dec'] - .2, 1.7, 700, 600), (C['phone'] - .2, 2.4, 520, 640), (C['rings'] - .3, 3.4, 500, 610), (L['n050'] - .05, 4.2, 505, 612)]
P_SH4 = [(L['n053'] - .2, 1.5, 440, 520), (C['eve'], 1.7, 350, 440), (C['rescue'] - .1, 3.0, 270, 540), (C['moment'] - .2, 3.2, 270, 470), (L['n054'] - .1, 1.5, 700, 540)]
P_SH5 = [(L['n054'] - .3, 1.55, 1100, 560), (C['instead'] - .3, 1.3, 1500, 560), (C['keepgoing'], 1.15, 1500, 540), (T_END - .6, 1.0, 1500, 540)]
def shop_frame(c, t, path, actors):
    z, fx, fy = cam(path, t, SHW)
    SHOP.layer(c, 'main', z, fx, fy, live=lambda k: shop_live(k, t)); vignette(c, 960, 540)       # centred on the camera: the subject is whatever it looks at
    in_world(c, z, fx, fy, 1.0, lambda k: [a.draw(k, t) for a in actors])
    SHOP.layer(c, 'front', z, fx, fy, live=lambda k: photo_ring(k, t))
    nk = night_k(t)
    if nk > 0: c.drawRect(skia.Rect(0, 0, W, H), P('#05081A', a=int(26 * nk)))                  # night grade (lamps + lights stay warm, drawn above in live)
def s_shop1(c, t): shop_frame(c, t, P_SH1, [MS])
def s_shop2(c, t): shop_frame(c, t, P_SH2, [MD])
def s_shop3(c, t): shop_frame(c, t, P_SH3, [])
def s_shop4(c, t): shop_frame(c, t, P_SH4, [])
def s_shop5(c, t):
    shop_frame(c, t, P_SH5, [MR])
    z, fx, fy = cam(P_SH5, t, SHW); in_world(c, z, fx, fy, 1.0, lambda k: breath(k, t, MR._pos(t)[0] + 10, 940 - 520 * .78))

# ================================================================== BANK: the loan desk (n047-n048)
BKL = Actor('banker', 1140, 806, .68, face=-.3, light=1, motion=True, mouth='flat'); TLL = Actor('clerk', 850, 812, .72, face=-.2, light=1, motion=True, mouth='flat')
ML = Actor('musk', 560, 1010, .8, face=.5, light=1, motion=True, mouth='flat', brow=.5, brow_tilt=.4, sweat=0.0)
BKL.pose(0, ('down', 'down')); BKL.pose(C['another47'] - .2, ('present', 'down')); BKL.pose(C['another47'] + 1.2, ('down', 'down')); BKL.look_at(L['n047'], 560, .4); BKL.expression(C['another47'] + .6, brow=.45)
TLL.pose(0, ('down', 'down')); TLL.pose(C['notin'] - .15, ('down', 'push')); TLL.pose(C['notin'] + .55, ('down', 'down')); TLL.look_at(L['n048'], 560, .4)
ML.pose(0, ('down', 'cross')); ML.look_at(L['n047'], 1000, .4)
talk(BKL, 'n047', 'flat'); talk(TLL, 'n048', 'flat')
def loan_desk(c, t):
    x, y = 780, 520
    k = pop(t, L['n047'] - .35, .3)
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(.3 * k, .3 * k); PE.loan_form(c, 0, 0, 3, denied=False)
    u = clamp((t - C['notin'] - .05) / .22)
    if u > 0:
        s = 1.8 - .8 * ease(u)                                                              # the stamp comes down: round red DENIED, thump on "economy"
        c.translate(40, 90); c.scale(s, s); c.saveLayerAlpha(None, int(255 * min(1, u * 3))); PP.round_stamp(c, 'LOAN REQUEST', 'DENIED', 0, 0, r=122, rot=-14); c.restore()
    c.restore()
P_LN = [(L['n047'] - .3, 1.45, 800, 580), (C['loan'], 1.8, 800, 560), (C['notin'] - .2, 1.7, 940, 540), (C['economy48'], 2.3, 780, 540), (L['n049'] - .1, 2.1, 780, 540)]
def s_loan(c, t):
    z, fx, fy = cam(P_LN, t, W)
    BANK.layer(c, 'far', z, fx, fy, live=lambda k: inset(k, C2.B.TV, C2.tv_1999, t)); vignette(c, *to_screen(*C2.B.SUBJECT, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (TLL.draw(k, t), BKL.draw(k, t)))
    BANK.layer(c, 'near', z, fx, fy, live=lambda k: loan_desk(k, t)); in_world(c, z, fx, fy, 1.12, lambda k: ML.draw(k, t)); BANK.layer(c, 'fore', z, fx, fy)

# ================================================================== NASA office (n050-n051)
NW = 1920
def nasa_main(c):
    grad(c, skia.Rect(0, 0, NW, H), '#D9DEE8', '#B9C2D2'); grad(c, skia.Rect(0, 640, NW, 880), '#6E4A32', '#4E3222'); c.drawRect(skia.Rect(0, 632, NW, 644), P('#A57A52'))
    for x in range(0, NW, 160): c.drawRect(skia.Rect(x, 650, x + 6, 880), P('#5A3C28', a=120))
    grad(c, skia.Rect(0, 880, NW, H), '#5E6678', '#3E4556'); c.drawRect(skia.Rect(0, 872, NW, 882), P('#24203A'))
    box(c, 730, 150, 1170, 500, '#F4F1EA', '#DCD6C8', 4)                                         # window (glass drawn live)
    c.drawLine(300, 160, 300, 880, P('#B9B2A2', stroke=10)); c.drawCircle(300, 150, 16, P('#E0B04A'))   # the flag pole + flag
    c.drawPath(skia.Path().moveTo(300, 190).quadTo(420, 170, 560, 200).lineTo(560, 380).quadTo(420, 350, 300, 380).close(), P(WHITE))
    for k in range(7): c.drawPath(skia.Path().moveTo(300, 190 + k * 27).quadTo(420, 170 + k * 27, 560, 200 + k * 27).lineTo(560, 215 + k * 27).quadTo(420, 185 + k * 27, 300, 205 + k * 27).close(), P('#C8102E') if k % 2 == 0 else P(WHITE))
    c.drawPath(skia.Path().moveTo(300, 190).quadTo(350, 182, 400, 190).lineTo(400, 290).quadTo(350, 282, 300, 290).close(), P('#1B3A8C'))
    for i in range(3):
        for j in range(4): c.drawCircle(318 + i * 36, 212 + j * 22, 3, P(WHITE))
    c.drawCircle(1520, 300, 112, P('#0B3D91')); c.drawCircle(1520, 300, 112, P('#FFFFFF', stroke=6))   # NASA wall logo (rough): blue disc, stars, red swoosh, letters
    for k in range(9): rnd = random.Random(k + 40); c.drawCircle(1520 + rnd.uniform(-90, 90), 300 + rnd.uniform(-90, 0), 2.4, P(WHITE))
    c.drawPath(skia.Path().moveTo(1420, 340).quadTo(1520, 250, 1620, 300).quadTo(1530, 280, 1420, 340).close(), P('#FC3D21')); txt(c, 'NASA', 1520, 320, 62, WHITE, AL)
    c.drawRect(skia.Rect(1360, 560, 1840, 576), P('#6E4426')); [c.drawRect(skia.Rect(x, 576, x + 10, 616), P('#5A361E')) for x in (1390, 1810)]    # shelf + the station model
    c.drawLine(1440, 540, 1760, 540, P('#C9CFDA', stroke=8))
    for x in (1460, 1520, 1680, 1740): box(c, x - 16, 480, x + 16, 600, '#E0B04A', '#B8862E', 2); c.drawLine(x, 480, x, 600, P('#8A6420', stroke=1))
    box(c, 1580, 520, 1640, 560, '#E8ECF4', '#B9C2D2', 6)
    c.drawCircle(1250, 220, 60, P('#FFFFFF')); c.drawCircle(1250, 220, 60, P('#2A2D36', stroke=8))   # wall clock
    c.drawLine(1250, 220, 1250 + 34 * math.sin(math.radians(150)), 220 - 34 * math.cos(math.radians(150)), P('#2A2D36', stroke=7)); c.drawLine(1250, 220, 1250, 220 - 48, P('#2A2D36', stroke=5))
def nasa_front(c):
    shadow(c, 980, 1074, 560, 100); box(c, 440, 800, 1520, 840, '#8A5A32', '#6E4426', 6); box(c, 470, 840, 1490, 1090, '#6E4426', '#4E2E18', 6)
    for k in range(3): box(c, 520 + k * 300, 870, 780 + k * 300, 1010, '#7A4E2C', '#5A361E', 6); c.drawRect(skia.Rect(630 + k * 300, 930, 670 + k * 300, 946), P('#C9A45C'))
    for x, h in ((520, 70), (580, 54)): box(c, x, 800 - h, x + 40, 800, '#2A2D36', '#14213D', 6)
    box(c, 1380, 776, 1470, 804, '#14213D', r=4); txt(c, 'NASA', 1425, 798, 18, WHITE, BC)
NASAP = Place('nasa', {'main': (1.0, nasa_main, NW), 'front': (1.0, nasa_front, NW)})
def nasa_window(c, t):
    def view(k):
        grad(k, skia.Rect(730, 150, 1170, 500), '#2A3A7A', '#E8A060'); [k.drawCircle(730 + random.Random(i).uniform(0, 440), 150 + random.Random(i + 5).uniform(0, 160), 1.6, P(WHITE, a=170)) for i in range(14)]
        k.drawPath(poly([(930, 500), (930, 270), (950, 190), (970, 270), (970, 500)]), P('#1B1F3F')); k.drawCircle(1070, 400, 50, P('#1B1F3F')); k.drawRect(skia.Rect(1000, 400, 1140, 500), P('#1B1F3F'))   # monument + dome
        for x in range(740, 1160, 36): box(k, x, 440 + random.Random(x).uniform(0, 30), x + 28, 500, '#1B1F3F', r=2); k.drawRect(skia.Rect(x + 8, 460, x + 14, 468), P('#FFC060', a=200))
    window_view(c, (730, 150, 1170, 500), view); c.drawLine(950, 150, 950, 500, P('#F4F1EA', stroke=10)); c.drawLine(730, 325, 1170, 325, P('#F4F1EA', stroke=10))
NO = Actor('nasa', 1000, 1070, .98, face=.1, light=1, motion=True, mouth='flat', brow=.1)
NO.pose(0, ('phone', 'down')); NO.pose(C['got'] - .2, ('phone', 'hold')); NO.pose(C['nasa'] - .1, ('down', 'push')); NO.pose(C['nasa'] + .5, ('down', 'down')); talk(NO, 'n050', 'smile')
NO.expression(C['got'] - .2, mouth='smile', brow=-.15)
def folder_insert(c, t):
    u = ease((t - C['nasa'] + .1) / .4) * (1 - ease((t - L['n052'] + .25) / .3))
    if u <= 0: return
    c.drawRect(skia.Rect(0, 0, W, H), P(NAVY_D, a=int(140 * u)))
    c.save(); c.translate(960, 560 + 140 * (1 - u)); c.scale(1.45 * u, 1.45 * u); PE.nasa_folder(c, 0, 0, -3)
    val = 1.6e9 * ease((t - C['one']) / (C['billion51'] - C['one'] + .35)) if t >= C['one'] else 0.0
    c.save(); c.rotate(-3); c.translate(-330, -250); c.drawRect(skia.Rect(40, 330, 620, 420), P('#FFFFFF')); PP.T(c, '12 FLIGHTS', 60, 384, 38, PP.INK, PP.F_TITLE)
    PP.T(c, ('$%.1f BILLION' % (val / 1e9)) if val else '$ ____', 600, 384, 38, PP.BLUE, PP.F_TITLE, 'right'); c.restore()
    k = pop(t, C['iss'] - .1)
    if k > 0: widgets.tag(c, 'SPACE STATION CARGO', 250, -300, clamp((t - C['iss']) / .6), rot=-4, size=30)
    c.restore()
P_NA = [(L['n050'] - .3, 1.45, 1000, 640), (C['got'], 1.6, 1000, 660), (C['contract'] + .3, 1.2, 1000, 600), (C['nasa'], 1.2, 1100, 560), (L['n052'] - .2, 1.1, 1000, 540)]
def s_nasa(c, t):
    z, fx, fy = cam(P_NA, t, NW)
    b = ease((t - C['nasa'] + .1) / .4) * (1 - ease((t - L['n052'] + .25) / .3))
    def scene(k):
        NASAP.layer(k, 'main', z, fx, fy, live=lambda q: nasa_window(q, t)); vignette(k, *to_screen(1000, 560, z, fx, fy))
        in_world(k, z, fx, fy, 1.0, lambda q: NO.draw(q, t)); NASAP.layer(k, 'front', z, fx, fy)
    if b > 0: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(14 * b, 14 * b))); scene(c); c.restore()
    else: scene(c)
    folder_insert(c, t)

# ================================================================== KITCHEN (n052): taxpayers' money flies to the rocket
KW = 1920
KFORM = (440, 430); KROCK = (1470, 520)
def kit_main(c):
    grad(c, skia.Rect(0, 0, KW, H), '#EBDDB0', '#D9C88E')
    for x in range(0, KW, 90): c.drawRect(skia.Rect(x, 0, x + 40, 760), P('#E3D3A0', a=120))
    grad(c, skia.Rect(0, 760, KW, H), '#B98A5E', '#8A5E3A'); c.drawRect(skia.Rect(0, 752, KW, 764), P('#7A5230'))
    for x in range(0, KW, 200): c.drawLine(x, 764, x - 120, H, P('#8A5E3A', stroke=3))
    shadow(c, 230, 770, 150, 90); box(c, 110, 250, 350, 770, '#E8ECF4', '#C9D1E0', 14); c.drawLine(110, 470, 350, 470, P('#9AA6B8', stroke=5)); box(c, 318, 300, 330, 400, '#9AA6B8', r=5); box(c, 318, 520, 330, 620, '#9AA6B8', r=5)   # fridge
    box(c, 1200, 130, 1720, 540, '#F4F1EA', '#DCD6C8', 4)                                          # window (glass drawn live) + curtains
    c.drawPath(skia.Path().moveTo(1190, 120).lineTo(1280, 120).quadTo(1250, 330, 1200, 540).lineTo(1190, 540).close(), P('#E59A2E')); c.drawPath(skia.Path().moveTo(1730, 120).lineTo(1640, 120).quadTo(1670, 330, 1720, 540).lineTo(1730, 540).close(), P('#E59A2E'))
    for k in range(3): box(c, 480 + k * 220, 100, 680 + k * 220, 230, '#B9946A', '#8A6E4A', 6); c.drawCircle(660 + k * 220, 190, 8, P('#5A361E'))   # upper cabinets
    shadow(c, 960, 960, 480, 100); box(c, 480, 790, 1440, 830, '#9A6A3E', '#7A4E2A', 6)               # the counter / table top
    for x in (520, 1380): c.drawRect(skia.Rect(x, 830, x + 24, 1040), P('#6A4426'))
    box(c, 640, 740, 700, 790, '#E8ECF4', '#C9D1E0', 8); c.drawArc(skia.Rect(690, 750, 722, 780), -90, 180, False, P('#C9D1E0', stroke=6))   # mug
    box(c, 1000, 756, 1090, 790, '#14213D', '#0B1230', 5); box(c, 1010, 760, 1080, 770, '#9FB8D8', r=2)   # calculator
    for k in range(5): box(c, 800 + (k % 2) * 6, 780 - k * 5, 900 + (k % 2) * 6, 790 - k * 5, '#FFFFFF', '#E3E7EE', 1)   # a stack of receipts
KIT = Place('kitchen', {'main': (1.0, kit_main, KW)})
def kit_window(c, t):
    def view(k):
        grad(k, skia.Rect(1200, 130, 1720, 540), '#7FB6E8', '#E3F1FB'); k.drawRect(skia.Rect(1200, 450, 1720, 540), P('#4E8A4C')); k.drawRect(skia.Rect(1200, 500, 1720, 540), P('#9AA0AC'))
        rocket(k, KROCK[0], 505, 250); k.drawRect(skia.Rect(KROCK[0] - 50, 500, KROCK[0] + 50, 510), P('#4A5568')); k.drawLine(KROCK[0] + 90, 505, KROCK[0] + 90, 330, P('#8E3E2C', stroke=6))
    window_view(c, (1200, 130, 1720, 540), view); c.drawLine(1460, 130, 1460, 540, P('#F4F1EA', stroke=10)); c.drawLine(1200, 335, 1720, 335, P('#F4F1EA', stroke=10))
def fridge_form(c, t):
    k = pop(t, L['n052'] - .2, .3)
    if k <= 0: return
    c.save(); c.translate(*KFORM); c.scale(.5 * k, .5 * k); PE.tax_form(c, 0, 0, -2); c.restore(); c.drawCircle(KFORM[0], KFORM[1] - 150, 12, P(PP.STAMP_RED))
def tax_coins(c, t):
    for i in range(16):
        s = clamp((t - C['saved'] + .3 - i * .09) / 1.0)
        if 0 < s < 1:
            x = (1 - s) ** 2 * KFORM[0] + 2 * (1 - s) * s * 960 + s * s * KROCK[0]; y = (1 - s) ** 2 * KFORM[1] + 2 * (1 - s) * s * 80 + s * s * (KROCK[1] - 40)
            c.drawCircle(x, y, 22, P(GOLD)); c.drawCircle(x, y, 22, P('#B8862E', stroke=3)); txt(c, '$', x, y + 9, 24, '#7A5A18', AL)
def tax_card(c, t):                                                                                # typed card (Special Elite) on a paper strip
    s1, s2 = 'THE MONEY THAT SAVED SPACEX', 'CAME FROM AMERICAN TAXPAYERS'; u = clamp((t - C['money52']) / (C['taxpayers'] - C['money52'] + .4)); n = int((len(s1) + len(s2)) * u)
    if u <= 0: return
    c.save(); c.translate(960, 250); drop(c, -520, -90, 520, 90, 8, 100, 12, 6, 10); box(c, -520, -90, 520, 90, '#F4F1EA', '#E8E2D2', 6)
    PP.T(c, s1[:n], -490, -10, 48, PP.INK, PP.F_TYPE); PP.T(c, s2[:max(n - len(s1), 0)], -490, 60, 48, PP.INK, PP.F_TYPE); c.restore()
P_KI = [(L['n052'] - .3, 1.1, 960, 520), (C['saved'] - .3, 1.2, 900, 500), (C['taxpayers'] - .5, 1.25, 1000, 500), (L['n053'] - .1, 1.15, 1000, 520)]
def s_kitchen(c, t):
    z, fx, fy = cam(P_KI, t, KW)
    KIT.layer(c, 'main', z, fx, fy, live=lambda k: (kit_window(k, t), fridge_form(k, t), tax_coins(k, t))); vignette(c, *to_screen(960, 520, z, fx, fy))
    tax_card(c, t)

# ================================================================== the timeline
def card_ch4(c, t):
    C2.chapter_page(c, t, CH4, 'ONE BANK LOAN AWAY', lambda k: s_shop2(k, min(t, CH4['t0'] + .3)), blur_out=None)
def card_ch5(c, t):
    def behind(k):
        try: import flat_ch4; flat_ch4.s_pay_behind(k, min(t, CH5['t0'] + .3))
        except Exception: s_shop5(k, min(t, T_END))
    C2.chapter_page(c, t, CH5, 'NO SALARY, ONLY STOCK', behind)
def card_open(c, t):
    chapter_page(c, t, CH3, 'ROCKETS · CARS · SOLAR', lambda k: s_vault1(k, T_START + .3), blur_out=(T_START + .05, .55), t_end=T_START + .35)
def s_pad_shop(c, t): s_pad(c, t)
SEQ = [(T_START, CH3['t1'] + .45, card_open),
       (CH3['t1'] + .05, L['n037'] + .05, s_vault1),
       (L['n037'] - .3, L['n038'] + .05, s_corr),
       (L['n038'] - .3, L['n040'] + .05, s_empty),
       (L['n040'] - .25, L['n043'] + .05, s_pad),
       (L['n043'] - .3, CH4['t0'] + .3, s_shop1),
       (CH4['t0'] - .1, CH4['t1'] + .3, card_ch4),
       (CH4['t1'] + .0, L['n047'] + .05, s_shop2),
       (L['n047'] - .3, L['n049'] + .05, s_loan),
       (L['n049'] - .3, L['n050'] + .05, s_shop3),
       (L['n050'] - .3, L['n052'] + .05, s_nasa),
       (L['n052'] - .3, L['n053'] + .05, s_kitchen),
       (L['n053'] - .3, L['n054'] + .05, s_shop4),
       (L['n054'] - .3, CH5['t0'] + .3, s_shop5),
       (CH5['t0'] - .1, T_END + 1, card_ch5)]
PLACES = {s_vault1: VAULT, s_corr: CORR, s_empty: EMPTY, s_pad: PAD, s_shop1: SHOP, s_loan: BANK, s_nasa: NASAP, s_kitchen: KIT}

def frame(c, t):
    c.clear(skia.ColorBLACK); n0 = c.save()
    run_seq(c, t, SEQ); c.restoreToCount(n0)
    letterbox(c, 1 - ease((t - CH3['t1'] + .1) / .45) if t < CH5['t0'] else ease((t - CH5['t0']) / .5))
    f = lambda t0, t1, fn: fading(c, t, t0, t1, fn)
    f(C['hundred'] - .2, C['stop'] - .2, lambda u: widgets.tag(c, 'PAYPAL MONEY', 1500, 210, u, rot=-3, size=0) if False else None)
    f(C['y2006'], C['launches'] - .1, lambda u: widgets.date_tag(c, '2006', u))
    f(C['y2006'], C['rocket'] + .3, lambda u: widgets.place_tag(c, 'Omelek Island', u, 'Marshall Islands'))
    f(C['y2007'], C['another'] - .1, lambda u: widgets.date_tag(c, '2007', u))
    f(C['aug'], C['number'] - .1, lambda u: widgets.date_tag(c, 'August 2008', u))
    f(C['dec'] - .1, L['n051'] - .2, lambda u: widgets.date_tag(c, 'Dec 23, 2008', u))
    f(C['christmas'], C['both'] - .1, lambda u: widgets.date_tag(c, 'Dec 2008', u))
    f(L['n046'] - .05, C['last'] + .6, lambda u: widgets.lower_third(c, 'Elon Musk', 'Christmas 2008', u))
    f(C['nextday'], C['rescue'] - .1, lambda u: widgets.date_tag(c, 'Dec 24', u))
    if CH3['t1'] + .2 < t < CH5['t0']: captions(c, t, CAPS)

if __name__ == '__main__': render_segment(sys.modules[__name__], 'ch3')
