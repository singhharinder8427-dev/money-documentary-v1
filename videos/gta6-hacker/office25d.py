"""THE DETECTIVE'S OFFICE - 2.5D set (owner, 8 Dec 2026: "try a 3D office ... or 2.5D with shading, it will look like 3D").
The money detective's home base for THE DIRTY DOLLAR FILES (CLAUDE.md 4f): every video opens on this desk (case file slides in) and
returns to the evidence board at each chapter end.

Look: flat-vector places (CLAUDE.md 3d) - no ink outlines, soft vertical gradients, soft shadows, real light sources that spill light
(green banker's lamp, moonlit window through blinds), night palette (navy walls, gold lights) + the brand vignette.
2.5D: the room is cut into depth layers drawn once and cached; a camera (x, y, zoom) moves each layer by its own depth factor, so
pushes and slides show real parallax. Characters (locked kit) go between the MID and FRONT layers, so the desk hides the legs.

Checklist of a detective's office (research first, CLAUDE.md 3f): a heavy wooden desk with a green banker's lamp, case files,
a typewriter and a rotary phone; a cork evidence board with pinned photos, notes and red string; venetian blinds on a night city
window throwing light stripes; a metal filing cabinet; a framed licence and a wall clock; a coffee mug with steam;
dust floating in the lamp light; wooden floor + wainscot.

Use:
    import office25d as OF
    OF.frame(c, t, cam=dict(x=0, y=0, zoom=1.0), actors=lambda c: kit.draw_char(...), desk_items=True)
    python3 videos/gta6-hacker/office25d.py   -> videos/gta6-hacker/previews/office_preview.png (3 camera positions)
"""
import sys, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import kit, brandvig
from engine.core import GOLD, NAVY, F_TITLE, F_LABEL
from engine.kit import fp, sp, col, linear, radial

W, H = 1920, 1080
LW, LH, OX, OY = 2400, 1260, 240, 90          # layers are bigger than the frame so the camera can move; frame (0,0) = layer (OX, OY)
DEPTH = dict(back=.35, mid=.6, actors=.85, front=1.0, fg=1.45)
RED = '#C8102E'; PAPER = '#F6EFE2'; CORK = ('#C4955F', '#9C6E40'); WOOD = ('#6A4126', '#3E2414'); LAMP_G = ('#1F6B4A', '#0F3F2B')
FLOOR_Y, DESK_TOP, DESK_BOT = 880, 790, 1080   # frame coordinates

def g(c, x0, y0, x1, y1, top, bot, r=0):
    """Flat shape with a soft vertical gradient (light top, darker bottom) - the place style."""
    p = sp(linear(0, y0, 0, y1, [col(top), col(bot)]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r), p) if r else c.drawRect(skia.Rect(x0, y0, x1, y1), p)
def shadow(c, x0, y0, x1, y1, a=110, blur=14, r=8):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r), fp('#000000', a, blur=blur))
def path(pts):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); return p
def glow(c, x, y, r, v, a): c.drawCircle(x, y, r, sp(radial(x, y, r, [col(v, a), col(v, 0)])))

# ------------------------------------------------------------------ BACK layer: walls, window, floor, wall details
def _back(c):
    X = lambda x: x + OX; Y = lambda y: y + OY
    g(c, 0, 0, LW, Y(FLOOR_Y), '#34407A', '#222A5A')                                         # navy wallpaper
    for i in range(0, LW, 46): c.drawRect(skia.Rect(i, 0, i + 2, Y(640)), fp('#3D4A88', 90))  # faint wallpaper stripes
    g(c, 0, Y(640), LW, Y(FLOOR_Y), '#5E3A22', '#3A2214')                                     # wainscot
    c.drawRect(skia.Rect(0, Y(632), LW, Y(646)), fp('#7A4E30'))
    for i in range(-1, 14):                                                                     # wainscot panels
        x0 = X(-120 + i * 180); g(c, x0 + 14, Y(666), x0 + 166, Y(858), '#553420', '#40261A', r=4)
    g(c, 0, Y(FLOOR_Y), LW, LH, '#5A3822', '#2A180E')                                         # wooden floor
    vx, vy = X(960), Y(470)
    for k in range(-14, 15):                                                                    # planks converge to the vanishing point
        x = X(960 + k * 150); t = (Y(FLOOR_Y) - vy) / (LH - vy)
        c.drawLine(vx + (x - vx) * t, Y(FLOOR_Y), x + (x - vx) * .9, LH, kit.ink(2, '#24140A', 150))
    for yy in (Y(930), Y(1010), Y(1120)): c.drawLine(0, yy, LW, yy, kit.ink(1.5, '#24140A', 90))
    # window with a night city behind venetian blinds
    wx0, wy0, wx1, wy1 = X(1180), Y(120), X(1700), Y(600)
    shadow(c, wx0 - 6, wy0 - 6, wx1 + 26, wy1 + 30, 120, 18)
    g(c, wx0 - 22, wy0 - 22, wx1 + 22, wy1 + 34, '#6E4428', '#4A2C18', r=6)                  # frame + sill
    c.save(); c.clipRect(skia.Rect(wx0, wy0, wx1, wy1))
    g(c, wx0, wy0, wx1, wy1, '#0B1230', '#3A2E6E')
    glow(c, wx1 - 110, wy0 + 90, 120, '#FFF2C8', 60); c.drawCircle(wx1 - 110, wy0 + 90, 34, fp('#FFF4D6'))
    rnd = random.Random(7)
    for layer, (base, colr, lit) in enumerate(((wy1 - 250, '#2A2F63', 70), (wy1 - 170, '#1C2148', 120))):
        x = wx0 - 20
        while x < wx1 + 20:
            bw = rnd.uniform(40, 90); bh = rnd.uniform(80, 230) - layer * 40
            g(c, x, base + 160 - bh, x + bw, wy1, colr, '#12163A')
            for yy in range(int(base + 175 - bh), int(wy1 - 10), 18):
                for xx in range(int(x + 8), int(x + bw - 8), 14):
                    if rnd.random() < .33: c.drawRect(skia.Rect(xx, yy, xx + 6, yy + 8), fp(rnd.choice(['#FCA311', '#FFC060', '#FFD58A']), lit + 60))
            x += bw + rnd.uniform(2, 10)
    for k in range(9):                                                                          # blinds: top half down, slats tilted
        yy = wy0 + 8 + k * 26; c.drawRect(skia.Rect(wx0, yy, wx1, yy + 15), sp(linear(0, yy, 0, yy + 15, [col('#D9CFB8'), col('#A89C82')])))
    c.drawLine(wx0 + 60, wy0, wx0 + 60, wy0 + 245, kit.ink(2, '#8A7F68')); c.drawLine(wx1 - 60, wy0, wx1 - 60, wy0 + 245, kit.ink(2, '#8A7F68'))
    c.drawRect(skia.Rect(wx0, wy0 + 238, wx1, wy0 + 252), fp('#B8AD94'))
    c.drawPath(path([(wx0 + 40, wy1), (wx0 + 160, wy0 + 260), (wx0 + 200, wy0 + 260), (wx0 + 80, wy1)]), fp('#FFFFFF', 22))   # glass reflection
    c.restore()
    c.drawRect(skia.Rect((wx0 + wx1) / 2 - 5, wy0, (wx0 + wx1) / 2 + 5, wy1), fp('#5A361E'))     # mullions
    c.drawRect(skia.Rect(wx0, (wy0 + wy1) / 2 + 60, wx1, (wy0 + wy1) / 2 + 68), fp('#5A361E'))
    # moonlight through the blinds: soft stripes on the floor
    for k in range(6):
        y0 = Y(FLOOR_Y + 22 + k * 30); c.drawPath(path([(wx0 - 60 - k * 40, y0), (wx1 - 40 - k * 40, y0), (wx1 - 70 - k * 44, y0 + 14), (wx0 - 90 - k * 44, y0 + 14)]), fp('#AFC4FF', 26, blur=4))
    # framed licence + wall clock + a framed old newspaper
    lx, ly = X(1810), Y(250); shadow(c, lx + 6, ly + 8, lx + 196, ly + 156, 110, 10)
    g(c, lx, ly, lx + 190, ly + 148, '#C9A462', '#8C6A36', r=3); g(c, lx + 12, ly + 12, lx + 178, ly + 136, '#F6EFE2', '#E3D7BF')
    f = skia.Font(F_LABEL, 15); c.drawString('PRIVATE INVESTIGATOR', lx + 22, ly + 44, f, fp(NAVY)); c.drawString('LICENSE  No. 001', lx + 46, ly + 70, f, fp('#6A5A40'))
    c.drawCircle(lx + 95, ly + 104, 18, fp(GOLD)); c.drawCircle(lx + 95, ly + 104, 10, fp('#C98A12'))
    cx_, cy_ = X(1000), Y(170); shadow(c, cx_ - 58, cy_ - 52, cx_ + 66, cy_ + 72, 110, 10, r=60)
    c.drawCircle(cx_, cy_, 62, sp(linear(0, cy_ - 62, 0, cy_ + 62, [col('#7A4E30'), col('#4A2C18')]))); c.drawCircle(cx_, cy_, 52, fp('#F6EFE2'))
    for k in range(12):
        a = k / 12 * 2 * math.pi; c.drawLine(cx_ + math.cos(a) * 42, cy_ + math.sin(a) * 42, cx_ + math.cos(a) * 49, cy_ + math.sin(a) * 49, kit.ink(3 if k % 3 == 0 else 1.5, NAVY))
    c.drawLine(cx_, cy_, cx_ + 22, cy_ - 18, kit.ink(4, NAVY)); c.drawLine(cx_, cy_, cx_ - 4, cy_ - 38, kit.ink(3, NAVY)); c.drawCircle(cx_, cy_, 4, fp(GOLD))

# ------------------------------------------------------------------ MID layer: evidence board, filing cabinet, coat rack, case boxes
BOARD = (110, 150, 860, 600)    # frame coords of the cork board (exhibits get pinned here per video)
EXHIBITS = True   # False = a clean board (a video pins its own exhibits live)
def _mid(c, exhibits=None):
    exhibits = EXHIBITS if exhibits is None else exhibits
    X = lambda x: x + OX; Y = lambda y: y + OY
    bx0, by0, bx1, by1 = [v + o for v, o in zip(BOARD, (OX, OY, OX, OY))]
    shadow(c, bx0 + 10, by0 + 14, bx1 + 22, by1 + 26, 140, 20)
    g(c, bx0 - 18, by0 - 18, bx1 + 18, by1 + 18, '#7A4E30', '#4A2C18', r=6)
    g(c, bx0, by0, bx1, by1, *CORK)
    rnd = random.Random(3)
    for _ in range(420): x, y = rnd.uniform(bx0, bx1), rnd.uniform(by0, by1); c.drawCircle(x, y, rnd.uniform(1, 2.4), fp('#7E5530', 90))
    if exhibits: pin_board(c, OX, OY)
    # filing cabinet
    fx0, fy0, fx1, fy1 = X(1730), Y(470), X(1930), Y(FLOOR_Y + 10)
    shadow(c, fx0 + 10, fy1 - 20, fx1 + 30, fy1 + 12, 140, 12)
    g(c, fx0, fy0, fx1, fy1, '#6B7684', '#3F4752', r=4); c.drawRect(skia.Rect(fx0, fy0, fx1, fy0 + 10), fp('#8994A3'))
    for k in range(4):
        y0 = fy0 + 18 + k * 104; g(c, fx0 + 12, y0, fx1 - 12, y0 + 92, '#7A8695', '#55606D', r=3)
        g(c, fx0 + 70, y0 + 20, fx1 - 70, y0 + 40, PAPER, '#DCD0B6', r=2); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(fx0 + 76, y0 + 52, fx1 - 76, y0 + 64), 5, 5), fp('#C9CED6'))
    f = skia.Font(F_LABEL, 13)
    for k, t in enumerate(('A - F', 'G - M', 'N - S', 'T - Z')): c.drawString(t, fx0 + 82, fy0 + 52 + k * 104, f, fp(NAVY))
    # stack of archive boxes
    for k in range(2):
        y1 = Y(FLOOR_Y) - k * 96; x0 = X(1480) + (k % 2) * 14
        shadow(c, x0 + 6, y1 - 90, x0 + 236, y1 + 6, 90, 8, r=3); g(c, x0, y1 - 94, x0 + 230, y1, '#D2B07A', '#A9864E', r=3)
        g(c, x0 + 80, y1 - 70, x0 + 150, y1 - 46, PAPER, '#DCD0B6', r=2); c.drawString(f'CASE 00{2 - k}', x0 + 84, y1 - 53, skia.Font(F_LABEL, 13), fp(NAVY))

def pin(c, x, y): c.drawCircle(x + 2, y + 3, 9, fp('#000000', 90, blur=3)); c.drawCircle(x, y, 9, fp(RED)); c.drawCircle(x - 3, y - 3, 3, fp('#FFB3BE'))
def pin_board(c, ox=0, oy=0, items=None):
    """Exhibits on the cork board (frame coords + offset). Default = the series' standing look: case photos, notes, red string."""
    items = items or [('photo', 250, 280, -5), ('note', 470, 250, 4), ('note', 680, 300, -3), ('photo', 360, 470, 3), ('map', 620, 480, -2)]
    pts = []
    for kind, x, y, rot in items:
        x += ox; y += oy; c.save(); c.translate(x, y); c.rotate(rot)
        c.drawRect(skia.Rect(-62, -52, 70, 66), fp('#000000', 90, blur=6))
        if kind == 'photo':
            c.drawRect(skia.Rect(-66, -58, 66, 60), fp(PAPER)); g(c, -56, -48, 56, 36, '#4A5A86', '#2A3460')
            c.drawCircle(0, -10, 16, fp('#9FB0D8')); c.drawRect(skia.Rect(-26, 10, 26, 36), fp('#9FB0D8'))
        elif kind == 'map':
            c.drawRect(skia.Rect(-70, -56, 70, 60), fp('#E9DFC6')); [c.drawLine(-70, -40 + k * 22, 70, -30 + k * 20, kit.ink(2, '#BFB08A')) for k in range(5)]
            c.drawCircle(18, 6, 12, kit.ink(4, RED))
        else:
            c.drawRect(skia.Rect(-60, -56, 60, 56), fp('#FFF6C9')); [c.drawLine(-46, -34 + k * 18, 46 - (k % 2) * 26, -34 + k * 18, kit.ink(3, '#6A7280')) for k in range(5)]
        c.restore(); pts.append((x, y - 48))
    for a, b in zip(pts, pts[1:]):
        p = skia.Path(); p.moveTo(*a); p.quadTo((a[0] + b[0]) / 2, max(a[1], b[1]) + 30, *b); c.drawPath(p, kit.ink(4, RED))
    for q in pts: pin(c, *q)

# ------------------------------------------------------------------ FRONT layer: the desk (hides the detective's legs) + desk items
def _front(c, items=True):
    X = lambda x: x + OX; Y = lambda y: y + OY
    x0, x1 = X(430), X(1490)
    c.drawRect(skia.Rect(x0 - 30, Y(DESK_TOP) - 4, x1 + 30, Y(DESK_TOP) + 40), fp('#000000', 120, blur=18))
    c.drawPath(path([(x0 + 30, Y(DESK_TOP) - 40), (x1 - 30, Y(DESK_TOP) - 40), (x1 + 20, Y(DESK_TOP)), (x0 - 20, Y(DESK_TOP))]),
               sp(linear(0, Y(DESK_TOP) - 40, 0, Y(DESK_TOP), [col('#7E5233'), col('#6A4126')])))                           # desk top (seen from above)
    g(c, x0 - 20, Y(DESK_TOP), x1 + 20, Y(DESK_TOP) + 22, '#8A5E3A', '#5E3A22')                                           # edge
    g(c, x0, Y(DESK_TOP) + 22, x1, LH, *WOOD)                                                                              # front panel
    for k, (a, b) in enumerate(((x0 + 30, x0 + 330), (x1 - 330, x1 - 30))):
        for j in range(3):
            y0 = Y(DESK_TOP) + 48 + j * 92; g(c, a, y0, b, y0 + 78, '#5A361E', '#43281A', r=4)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect((a + b) / 2 - 34, y0 + 32, (a + b) / 2 + 34, y0 + 44), 6, 6), fp(GOLD, 220))
    g(c, x0 + 360, Y(DESK_TOP) + 48, x1 - 360, LH, '#4A2C18', '#2E1A0E', r=6)                                               # knee hole panel
    if not items: return
    T = Y(DESK_TOP) - 18
    # green banker's lamp (right) - the light source
    lx = X(1330); g(c, lx - 50, T - 8, lx + 50, T + 6, '#C9A462', '#8C6A36', r=6); c.drawRect(skia.Rect(lx - 5, T - 120, lx + 5, T - 6), fp('#C9A462'))
    c.drawPath(path([(lx - 120, T - 112), (lx + 120, T - 112), (lx + 90, T - 160), (lx - 90, T - 160)]), sp(linear(0, T - 160, 0, T - 112, [col(LAMP_G[0]), col(LAMP_G[1])])))
    c.drawRect(skia.Rect(lx - 118, T - 116, lx + 118, T - 108), fp('#C9A462'))
    # typewriter (left)
    tx = X(700); shadow(c, tx - 120, T - 20, tx + 130, T + 10, 120, 8)
    g(c, tx - 120, T - 70, tx + 120, T + 4, '#3A3F4A', '#1F232B', r=12); g(c, tx - 90, T - 110, tx + 90, T - 66, '#4A505C', '#2A2F38', r=8)
    c.drawRect(skia.Rect(tx - 70, T - 160, tx + 70, T - 100), fp(PAPER)); [c.drawLine(tx - 56, T - 148 + k * 12, tx + 40 - k * 12, T - 148 + k * 12, kit.ink(2, '#8A8A8A')) for k in range(3)]
    for k in range(3):
        for j in range(9): c.drawCircle(tx - 84 + j * 21 + k * 6, T - 52 + k * 16, 6, fp('#D9D3C4'))
    # rotary phone, mug, case-file stack
    px = X(1120); shadow(c, px - 70, T - 10, px + 70, T + 8, 110, 6)
    c.drawPath(path([(px - 64, T + 2), (px + 64, T + 2), (px + 46, T - 50), (px - 46, T - 50)]), sp(linear(0, T - 50, 0, T, [col('#2C2C34'), col('#141418')])))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px - 72, T - 76, px + 72, T - 52), 12, 12), fp('#22222A')); c.drawCircle(px, T - 22, 18, fp('#D9D3C4')); c.drawCircle(px, T - 22, 7, fp('#22222A'))
    mx = X(1460); g(c, mx - 26, T - 56, mx + 26, T + 2, '#F6EFE2', '#CFC3A8', r=6); c.drawArc(skia.Rect(mx + 14, T - 46, mx + 46, T - 16), -90, 180, False, kit.ink(7, '#CFC3A8'))
    c.drawRect(skia.Rect(mx - 26, T - 40, mx + 26, T - 30), fp(NAVY))
    for k in range(4): y1 = T - k * 10; g(c, X(448), y1 - 12, X(448) + 120, y1, '#E2C285', '#C9A462', r=2)

def mug_steam(c, t, ox=0, oy=0):
    x, y = 1460 + ox, DESK_TOP - 18 - 60 + oy
    for k in range(3):
        u = (t * .35 + k / 3) % 1; p = skia.Path(); p.moveTo(x - 8 + k * 8, y)
        p.cubicTo(x - 20 + k * 8, y - 30 * u - 10, x + 10 + k * 8, y - 60 * u - 20, x - 6 + k * 8, y - 90 * u - 20); c.drawPath(p, kit.ink(4, '#FFFFFF', int(110 * (1 - u))))
def lamp_light(c, t, ox=0, oy=0):
    """The lamp's light: a warm pool on the desk + a cone + dust motes floating in it (drawn on top of the desk, under props)."""
    lx, T = 1330 + ox, DESK_TOP - 18 + oy
    c.drawPath(path([(lx - 110, T - 110), (lx + 110, T - 110), (lx + 260, T + 10), (lx - 260, T + 10)]), sp(linear(0, T - 110, 0, T + 10, [col('#FFD58A', 70), col('#FFD58A', 10)])))
    c.drawOval(skia.Rect(lx - 300, T - 30, lx + 300, T + 30), fp('#FFD58A', 70, blur=24)); glow(c, lx, T - 108, 60, '#FFE6A8', 150)
    rnd = random.Random(11)
    for _ in range(24):
        x0, y0, sp_ = rnd.uniform(-200, 200), rnd.uniform(-100, 0), rnd.uniform(.2, .6)
        c.drawCircle(lx + x0 + 10 * math.sin(t * sp_ + x0), T + y0 - (t * 8 * sp_) % 60, rnd.uniform(1.2, 2.6), fp('#FFF2C8', 150))
def window_twinkle(c, t, ox=0, oy=0):
    """A few city windows switch on/off behind the blinds (inside the window glass, frame coords)."""
    c.save(); c.clipRect(skia.Rect(1180 + ox, 380 + oy, 1700 + ox, 600 + oy)); rnd = random.Random(5)
    for k in range(10):
        x, y = rnd.uniform(1190, 1680), rnd.uniform(420, 590)
        if math.sin(t * rnd.uniform(.4, 1.1) + k * 1.7) > .3: c.drawRect(skia.Rect(x + ox, y + oy, x + 6 + ox, y + 8 + oy), fp('#FFD58A', 220))
    c.restore()

# ------------------------------------------------------------------ FG layer: out-of-focus foreground (depth cue)
def _fg(c):
    X = lambda x: x + OX; Y = lambda y: y + OY
    for k in range(5):                                                                                                         # blurred plant leaves, bottom-right
        a = -1.9 + k * .32; x, y = X(1900), Y(1120)
        p = skia.Path(); p.moveTo(x, y); p.quadTo(x + math.cos(a) * 160 - 40, y + math.sin(a) * 160, x + math.cos(a) * 300, y + math.sin(a) * 300)
        p.quadTo(x + math.cos(a) * 160 + 40, y + math.sin(a) * 160 + 30, x, y); c.drawPath(p, fp('#123A2A', 235, blur=12))

# ------------------------------------------------------------------ cache + compose
_LAY = {}
def layer(name):
    if name not in _LAY:
        s = skia.Surface(LW, LH); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        dict(back=_back, mid=_mid, front=_front, fg=_fg)[name](c); _LAY[name] = s.makeImageSnapshot()
    return _LAY[name]

def _cam(c, cam, k):
    z = 1 + (cam.get('zoom', 1.0) - 1) * k / DEPTH['front']
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2 - cam.get('x', 0) * k, -H / 2 - cam.get('y', 0) * k)

def frame(c, t, cam=None, actors=None, subject=(960, 520), mid_live=None):
    """Draw the office at time t with a camera {x, y, zoom}. actors(c) draws characters in frame coords (behind the desk)."""
    cam = cam or {}
    c.saveLayer(None, None)                                         # background group (gets the brand vignette)
    for name in ('back', 'mid'):
        c.save(); _cam(c, cam, DEPTH[name]); c.drawImage(layer(name), -OX, -OY)
        if name == 'back': window_twinkle(c, t)
        if name == 'mid' and mid_live: mid_live(c, t)
        c.restore()
    brandvig.paint(c, *subject) if brandvig.ON else None
    c.restore()
    if actors: c.save(); _cam(c, cam, DEPTH['actors']); actors(c); c.restore()
    c.save(); _cam(c, cam, DEPTH['front']); c.drawImage(layer('front'), -OX, -OY); lamp_light(c, t); mug_steam(c, t); c.restore()
    c.save(); _cam(c, cam, DEPTH['fg']); c.drawImage(layer('fg'), -OX, -OY); c.restore()

# ------------------------------------------------------------------ preview for the owner
def preview(out=HERE / 'previews' / 'office_preview.png'):
    from engine.cast import CAST
    det = CAST['detective']; out.parent.mkdir(parents=True, exist_ok=True)
    def actors_fn(emo):
        def f(c):
            c.drawOval(skia.Rect(960 - 90, 1005, 960 + 90, 1030), fp('#000000', 120, blur=8))
            kit.draw_char(c, 960, 1015, 1.0, det, hat=True, light=-1, rim='#FFD58A', **emo)
        return f
    shots = [(dict(x=-160, y=0, zoom=1.0), dict(eyes='dot', mouth='smirk', brow=.3, brow_tilt=.2, face=-.2, arms=('down', 'down'))),
             (dict(x=0, y=-20, zoom=1.18), dict(eyes='dot', mouth='flat', brow=.4, brow_tilt=.2, face=.25, pupil=.8, arms=('down', 'chin'))),
             (dict(x=200, y=10, zoom=1.06), dict(eyes='dot', mouth='smile', brow=.35, brow_tilt=.15, face=.3, pupil=.6, arms=('hold', 'point')))]
    sheet = skia.Surface(W, H + H // 3); k = sheet.getCanvas(); k.clear(col('#0B1230'))
    big = skia.Surface(W, H); frame(big.getCanvas(), 1.0, shots[0][0], actors_fn(shots[0][1])); k.drawImage(big.makeImageSnapshot(), 0, 0)
    for i, (cam, emo) in enumerate(shots[1:] + shots[:1]):
        s = skia.Surface(W, H); frame(s.getCanvas(), 2.0 + i, cam, actors_fn(emo)); img = s.makeImageSnapshot()
        k.save(); k.translate(i * W / 3, H); k.scale(1 / 3, 1 / 3 * 1.0); k.drawImage(img, 0, 0); k.restore()
    sheet.makeImageSnapshot().save(str(out), skia.kPNG); print(out)

if __name__ == '__main__': preview()
