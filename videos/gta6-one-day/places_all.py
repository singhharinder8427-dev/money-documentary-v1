"""GTA 6 video - every remaining place + prop of visual_plan.md (P3-P22), flat 2.5D, Vice City palette, NO characters.
Checklist per place (CLAUDE.md 3f, written before the code) is the docstring of its builder. Grounding: every object stands on a
floor, sits on a surface or hangs from a visible bracket / cable; furniture nearer the camera goes in `fore` (depth order).
Screens are LIVE functions (state per beat), drawn on a place's layer through `lives`."""
import random, math, skia
from flat_gta import *
from gta_base import _rgb, _rgba, star

# ================================================================== shared furniture + props
def window(c, x0, y0, x1, y1, view, frame='#1A0B30', bars=(2, 1)):
    """A window: the view is clipped to the glass (FIXES 68), then mullions + frame + glare drawn on top."""
    window_view(c, (x0, y0, x1, y1), view)
    c.drawRect(skia.Rect(x0, y0, x1, y1), P('#FFFFFF', a=14))
    c.drawPath(poly([(x0 + (x1 - x0) * .15, y0), (x0 + (x1 - x0) * .3, y0), (x0 + (x1 - x0) * .1, y1), (x0 - (x1 - x0) * .05, y1)]), P('#FFFFFF', a=18))
    nx, ny = bars
    for i in range(1, nx): x = x0 + (x1 - x0) * i / nx; c.drawRect(skia.Rect(x - 5, y0, x + 5, y1), P(frame))
    for i in range(1, ny): y = y0 + (y1 - y0) * i / ny; c.drawRect(skia.Rect(x0, y - 5, x1, y + 5), P(frame))
    for r_ in ((x0 - 12, y0 - 12, x1 + 12, y0), (x0 - 12, y1, x1 + 12, y1 + 16), (x0 - 12, y0, x0, y1), (x1, y0, x1 + 12, y1)):
        c.drawRect(skia.Rect(*r_), P(frame))
def city_view(kind='night', seed=3):
    """Generic Miami-style night / sunset view for windows (towers with lit windows + a palm)."""
    def f(c, r=(0, 0, 3000, 1080)):
        x0, y0, x1, y1 = r; sky(c, x0, y0, x1, y1, kind, sun=((x0 + x1) * .6, y1 - 120, 70) if kind == 'sunset' else ((x0 + x1) * .75, y0 + 120, 34), seed=seed)
        rnd = random.Random(seed); x = x0
        while x < x1:
            bw = rnd.uniform(60, 150); bh = rnd.uniform(.3, .75) * (y1 - y0); col = '#24093F' if kind == 'night' else '#4A1E6E'
            c.drawRect(skia.Rect(x, y1 - bh, x + bw, y1), P(col))
            for wy in range(int(y1 - bh + 14), int(y1 - 6), 20):
                for wx in range(int(x + 8), int(x + bw - 10), 18):
                    if rnd.random() < .33: c.drawRect(skia.Rect(wx, wy, wx + 9, wy + 9), P(rnd.choice(('#FFD58A', '#9EE8FF', '#FF9DC4')), a=210))
            x += bw + rnd.uniform(4, 30)
    return f
def floor(c, x0, y0, x1, a='#3A1E66', b='#160828', planks=False, tiles=False):
    box(c, x0, y0, x1, H, a, b)
    if planks:
        for y in range(int(y0) + 26, H, 34): c.drawLine(x0, y, x1, y, P('#000000', stroke=2, a=45))
    if tiles:
        for i in range(-12, 50): c.drawLine(x0 + i * 120, y0, x0 + i * 120 - 600 + i * 30, H, P('#000000', stroke=2, a=45))
def wall(c, x0, x1, y1, a='#2B1257', b='#1A0B3B', skirting='#120826'):
    box(c, x0, 0, x1, y1, a, b); c.drawRect(skia.Rect(x0, y1 - 18, x1, y1), P(skirting))
def ceiling_lights(c, x0, x1, step=520, col='#C9A8FF'):
    for x in range(int(x0) + 180, int(x1), step): c.drawRect(skia.Rect(x, 26, x + 300, 40), P('#F4EEFF')); glow(c, x + 150, 60, 220, col, 70)
def desk(c, x0, top, x1, col=('#6A4A8E', '#3A2458'), legs=True, front=True):
    """Desk: top slab + front panel / legs down to the floor (floor y = top + 250 at desk scale)."""
    c.drawRect(skia.Rect(x0 - 10, top, x1 + 10, top + 22), P(mix(col[0], '#FFFFFF', .2)))
    if front: box(c, x0, top + 22, x1, top + 250, col[0], col[1])
    elif legs:
        for x in (x0 + 20, x1 - 40): c.drawRect(skia.Rect(x, top + 22, x + 20, top + 250), P(col[1]))
    shadow(c, (x0 + x1) / 2, top + 250, (x1 - x0) * .55, 80)
def chair_back(c, x, seat, w=150, col='#2A1E3E'):
    """Office chair seen from behind / side: back, seat, gas lift, star base with wheels on the floor (seat + 190)."""
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, seat - 190, x + w / 2, seat), 26, 26), P(col))
    c.drawRect(skia.Rect(x - w * .6, seat - 10, x + w * .6, seat + 20), P(mix(col, '#000000', .3)))
    c.drawRect(skia.Rect(x - 8, seat + 20, x + 8, seat + 150), P('#14101E'))
    for dx in (-70, -30, 30, 70): c.drawLine(x, seat + 150, x + dx, seat + 178, P('#14101E', stroke=10)); c.drawCircle(x + dx, seat + 184, 9, P('#0B0712'))
    shadow(c, x, seat + 192, 90, 80)
def monitor(c, x, base, w, screen=None, t=0.0, col='#120A20', crt=False):
    """Monitor standing on a desk at `base` (its stand foot), screen drawn by screen(c, rect, t)."""
    h_ = w * (.78 if crt else .58)
    if crt:
        box(c, x - w / 2, base - h_ - 20, x + w / 2, base - 20, '#D9CFB8', '#B8AC92', 18); c.drawRect(skia.Rect(x - w * .3, base - 22, x + w * .3, base), P('#B8AC92'))
        r_ = (x - w * .4, base - h_ + 8, x + w * .4, base - 60)
    else:
        c.drawRect(skia.Rect(x - 10, base - 60, x + 10, base), P(col)); c.drawRect(skia.Rect(x - 60, base - 8, x + 60, base), P(col))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, base - 60 - h_, x + w / 2, base - 60), 8, 8), P(col))
        r_ = (x - w / 2 + 10, base - 50 - h_, x + w / 2 - 10, base - 70)
    c.save(); c.clipRect(skia.Rect(*r_))
    if screen: screen(c, r_, t)
    else: c.drawRect(skia.Rect(*r_), P(PANEL))
    c.restore(); glow(c, x, base - h_ / 2 - 40, w * .7, CYAN, 26)
    return r_
def cardboard(c, x, base, w, h_, seed=1, open_=False, label=None):
    box(c, x - w / 2, base - h_, x + w / 2, base, '#C99A62', '#A57A48', 3)
    c.drawRect(skia.Rect(x - w * .06, base - h_, x + w * .06, base - h_ * .55), P('#E2C9A0', a=200))
    if open_:
        c.drawPath(poly([(x - w / 2, base - h_), (x - w * .62, base - h_ - h_ * .28), (x - w * .1, base - h_ - h_ * .2), (x, base - h_)]), P('#B88A55'))
        c.drawPath(poly([(x + w / 2, base - h_), (x + w * .64, base - h_ - h_ * .25), (x + w * .1, base - h_ - h_ * .2), (x, base - h_)]), P('#D3A66E'))
    if label: txt(c, label, x, base - h_ * .35, h_ * .18, '#5A3A1E', BC)
    shadow(c, x, base, w * .6, 70)
def lamp(c, x, base, h_=260, col=YEL_G):
    c.drawRect(skia.Rect(x - 5, base - h_, x + 5, base), P('#2A1E3E')); c.drawOval(skia.Rect(x - 50, base - 14, x + 50, base + 4), P('#2A1E3E'))
    c.drawPath(poly([(x - 60, base - h_ + 60), (x + 60, base - h_ + 60), (x + 36, base - h_), (x - 36, base - h_)]), P('#FFE7B0'))
    glow(c, x, base - h_ + 40, 260, col, 90)
def plant(c, x, base, h_=220, seed=3):
    rnd = random.Random(seed); box(c, x - 46, base - 80, x + 46, base, '#E06C9F', '#B04A7A', 8)
    for k in range(9):
        a = -math.pi / 2 + rnd.uniform(-1.1, 1.1); ln = rnd.uniform(.5, 1) * h_
        ex, ey = x + math.cos(a) * ln * .6, base - 80 + math.sin(a) * ln
        p = skia.Path(); p.moveTo(x, base - 80); p.quadTo(x + (ex - x) * .3 - 30, (base - 80 + ey) / 2, ex, ey); p.quadTo(x + (ex - x) * .5 + 30, (base - 80 + ey) / 2, x, base - 80)
        c.drawPath(p, P(LEAF if k % 2 else LEAF_D))
    shadow(c, x, base, 60, 70)
def phone(c, x, y, w, screen=None, t=0.0, rot=0.0):
    """Smartphone held up / lying: dark body, screen by screen(c, rect, t)."""
    h_ = w * 2.05; c.save(); c.translate(x, y); c.rotate(rot)
    drop(c, -w / 2, -h_ / 2, w / 2, h_ / 2, r=w * .14, a=110)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h_ / 2, w / 2, h_ / 2), w * .14, w * .14), P('#14101E'))
    r_ = (-w / 2 + w * .06, -h_ / 2 + w * .1, w / 2 - w * .06, h_ / 2 - w * .1)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(*r_), w * .1, w * .1))
    if screen: screen(c, r_, t)
    else: c.drawRect(skia.Rect(*r_), P(PANEL))
    c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w * .12, -h_ / 2 + w * .04, w * .12, -h_ / 2 + w * .08), 3, 3), P('#2A2235')); c.restore()
def screen_bg(c, r_, top=PANEL_2, bot=PANEL):
    c.drawRect(skia.Rect(*r_), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(r_[0], r_[1]), (r_[0], r_[3])], [_rgb(top), _rgb(bot)])))
    for gx in range(int(r_[0]), int(r_[2]), 40): c.drawLine(gx, r_[1], gx, r_[3], P('#FFFFFF', stroke=1, a=10))
def flashback(c, draw):
    """Faded sunset tint for 2013 / 2008 / 1997-98 (replaces sepia, visual_plan 2): warm pink-orange wash + film grain + soft edge."""
    c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.5, .45, .2, 0, .12, .32, .55, .2, 0, .05, .22, .32, .38, 0, .07, 0, 0, 0, 1, 0])))
    draw(c); c.restore()
    c.drawRect(skia.Rect(0, 0, W, H), P('#FF7A59', a=26))
    rnd = random.Random(int(abs(c.getTotalMatrix().getTranslateX())) % 97)
    for _ in range(260): x, y = rnd.uniform(0, W), rnd.uniform(0, H); c.drawCircle(x, y, rnd.uniform(.6, 1.6), P('#FFFFFF', a=rnd.randint(10, 40)))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 540), 1100, [_rgba('#000000', 0), _rgba('#2A0F1E', 150)])))

# ------------------------------------------------------------------ more logos / boxes (rough 2D, rule 3b)
EDITION = {'VI': None, 'V': ('#FFFFFF', '#3E9B48'), 'IV': ('#FFFFFF', '#111111'), 'III': ('#FFFFFF', '#111111')}
def old_box(c, x, y, w, ed='V', rot=0.0, price=None):
    """Older GTA boxes (rough): dark cover, big Roman numeral in the game's own simple colours, GRAND THEFT AUTO above."""
    if ed == 'VI': return gta_box(c, x, y, w, rot)
    h_ = w * 1.38; fg, bg = EDITION[ed]; c.save(); c.translate(x, y); c.rotate(rot)
    drop(c, -w / 2, -h_ / 2, w / 2, h_ / 2, r=10, a=120, blur=14)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h_ / 2, w / 2, h_ / 2), 10, 10), P('#1C1726'))
    c.drawRect(skia.Rect(-w / 2 + w * .05, -h_ / 2 + h_ * .05, w / 2 - w * .05, h_ / 2 - h_ * .05), P({'V': '#C9C3B0', 'IV': '#E8E2D2', 'III': '#2A2A2A'}[ed]))
    txt(c, 'GRAND THEFT AUTO', 0, -h_ * .18, w * .1, '#111111' if ed != 'III' else '#FFFFFF', BC)
    fo = font(AL, w * .55); tw = fo.measureText(ed)
    c.drawString(ed, -tw / 2, h_ * .2, fo, P(bg)); c.drawString(ed, -tw / 2, h_ * .2, fo, P(fg, stroke=w * .015))
    if price:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(w * .05, h_ * .26, w * .5, h_ * .42), 8, 8), P(YEL)); txt(c, price, w * .275, h_ * .375, w * .12, '#1B1030', AL)
    c.restore()
def console(c, x, base, w, gen=3, col=None):
    """Generic console shapes by generation (no real product art): 1 = 2013 glossy slab, 2 = 2014 flat box, 3 = 2020s tall tower + controller."""
    shadow(c, x, base, w * .6, 90)
    if gen == 1:
        box(c, x - w / 2, base - w * .28, x + w / 2, base, '#2A2433', '#141018', 14); c.drawRect(skia.Rect(x - w / 2, base - w * .16, x + w / 2, base - w * .15), P('#5A5068'))
    elif gen == 2:
        c.drawPath(poly([(x - w / 2, base), (x + w / 2, base), (x + w * .46, base - w * .2), (x - w * .46, base - w * .2)]), P('#1A1622'))
        c.drawLine(x - w * .1, base - w * .2, x - w * .12, base, P(CYAN, stroke=3))
    elif gen == 4:                                                       # 2020s black tower: plain box, vented top, small power light
        box(c, x - w * .17, base - w * .74, x + w * .17, base, '#24202E', '#0E0C14', 8)
        c.drawRect(skia.Rect(x - w * .17, base - w * .74, x + w * .17, base - w * .7), P('#3A3448'))
        for i in range(6): c.drawCircle(x - w * .1 + i * w * .04, base - w * .72, w * .012, P('#0B0910'))
        glow(c, x, base - w * .74, w * .32, col or '#107C10', 60); c.drawCircle(x - w * .12, base - w * .64, w * .014, P('#F4F1FA'))
    else:                                                                # 2020s white-fin console: black core between two white fins
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w * .085, base - w * .8, x + w * .085, base), 6, 6), P('#16101F'))
        for sgn in (-1, 1):
            f = skia.Path(); f.moveTo(x + sgn * w * .085, base); f.lineTo(x + sgn * w * .085, base - w * .84)
            f.quadTo(x + sgn * w * .15, base - w * .95, x + sgn * w * .25, base - w * .97); f.quadTo(x + sgn * w * .2, base - w * .5, x + sgn * w * .15, base - w * .03)
            f.lineTo(x + sgn * w * .12, base); f.close(); c.drawPath(f, P('#F4F1FA'))
            c.drawLine(x + sgn * w * .088, base - w * .78, x + sgn * w * .088, base - w * .04, P(CYAN, stroke=2))
        glow(c, x, base - w * .5, w * .3, CYAN, 60)
def controller(c, x, y, w, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); shadow(c, 0, w * .3, w * .5, 70)
    p = skia.Path(); p.moveTo(-w * .5, 0); p.quadTo(-w * .55, w * .32, -w * .38, w * .32); p.lineTo(-w * .2, w * .12); p.lineTo(w * .2, w * .12)
    p.lineTo(w * .38, w * .32); p.quadTo(w * .55, w * .32, w * .5, 0); p.quadTo(w * .4, -w * .18, 0, -w * .16); p.quadTo(-w * .4, -w * .18, -w * .5, 0); p.close()
    c.drawPath(p, P('#1F1A2B')); c.drawCircle(-w * .26, 0, w * .07, P('#3A3048')); c.drawCircle(w * .26, 0, w * .07, P('#3A3048')); c.drawCircle(0, -w * .05, w * .03, P(CYAN))
    c.restore()

# ================================================================== live screens (state per beat)
def scr_countdown(c, r_, t, n=3):
    screen_bg(c, r_); x0, y0, x1, y1 = r_
    s = f'00:00:0{max(0, n - int(t))}' if t < n + .2 else 'PLAY'
    neon_text(c, s, (x0 + x1) / 2, (y0 + y1) / 2 + (y1 - y0) * .12, (y1 - y0) * .3, YEL if t < n + .2 else PINK, AL)
    if t < n + .2:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 40, y1 - 60, x1 - 40, y1 - 40), 10, 10), P('#3A2458'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 40, y1 - 60, x1 - 40, y1 - 40), 10, 10), P(CYAN))
        txt(c, 'DOWNLOAD 100%', (x0 + x1) / 2, y1 - 74, 28, LILAC, BC)
def scr_code(c, r_, t, state='enter'):
    """Console: ENTER CODE -> DOWNLOADING (state) / CODE ALREADY USED."""
    screen_bg(c, r_); x0, y0, x1, y1 = r_; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    k = (y1 - y0) / 400
    if state == 'enter':
        txt(c, 'ENTER CODE', cx, cy - 40, 56, WHITE, AL); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 300, cy, cx + 300, cy + 80), 12, 12), P('#3A2458'))
        txt(c, 'XK4F-9QZ2-T7VB', cx, cy + 58, 44, CYAN, TY)
    elif state == 'download':
        txt(c, 'DOWNLOADING', cx, cy - 30, 56, WHITE, AL); u = clamp(t / 3)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 320, cy + 10, cx + 320, cy + 44), 12, 12), P('#3A2458'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 320, cy + 10, cx - 320 + 640 * u, cy + 44), 12, 12), P(CYAN))
    else:
        fo = font(AL, 60); sz = min(60, 60 * (x1 - x0 - 60) / fo.measureText('CODE ALREADY USED')); txt(c, 'CODE ALREADY USED', cx, cy + sz * .35, sz, LOSS, AL)
def scr_store_checkout(c, r_, t, cut=False):
    """Console store checkout: GTA VI $79.99, and a 30% slice tag."""
    screen_bg(c, r_); x0, y0, x1, y1 = r_; k = min((x1 - x0) / 900, (y1 - y0) / 500)          # laid out for 900 x 500, scaled to the screen
    c.drawRect(skia.Rect(x0, y0, x1, y0 + 60 * k), P('#120626')); txt(c, 'CONSOLE STORE', x0 + 30 * k, y0 + 42 * k, 34 * k, LILAC, BC, 'left')
    cover_art(c, x0 + 40 * k, y0 + 90 * k, x0 + 300 * k, y0 + 450 * k); lx = x0 + 340 * k; room = x1 - 30 * k - lx
    ts = 48 * k
    while font(AL, ts).measureText('GRAND THEFT AUTO VI') > room and ts > 10: ts *= .95
    txt(c, 'GRAND THEFT AUTO VI', lx, y0 + 150 * k, ts, WHITE, AL, 'left'); txt(c, '$79.99', lx, y0 + 240 * k, 70 * k, YEL, AL, 'left')
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(lx, y0 + 290 * k, lx + 300 * k, y0 + 360 * k), 14 * k, 14 * k), P(PINK)); txt(c, 'BUY', lx + 150 * k, y0 + 340 * k, 44 * k, WHITE, AL)
    if cut: tag(c, 'STORE KEEPS ~30%', lx, y0 + 430 * k, 40 * k, LOSS, 'left')
def scr_online_shop(c, r_, t):
    """Our own online-shop UI (not the game's): fake cash, a car, a yacht, a penthouse, each with an in-game price; real-money card."""
    screen_bg(c, r_); x0, y0, x1, y1 = r_; w_ = x1 - x0
    txt(c, 'ONLINE SHOP', x0 + 30, y0 + 52, 40, LILAC, BC, 'left')
    items = (('CASH PACK', 'GTA$1,000,000', 'cash'), ('SUPERCAR', 'GTA$2,400,000', 'car'), ('YACHT', 'GTA$6,000,000', 'yacht'), ('PENTHOUSE', 'GTA$4,000,000', 'house'))
    for i, (nm, pr, kind) in enumerate(items):
        bx0 = x0 + 30 + i * (w_ - 60) / 4; bx1 = bx0 + (w_ - 60) / 4 - 20
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx0, y0 + 80, bx1, y1 - 30), 14, 14), P('#2A1450')); cx = (bx0 + bx1) / 2; cy = y0 + 80 + (y1 - y0 - 110) * .42
        if kind == 'cash':
            for k in range(4): c.drawRect(skia.Rect(cx - 60, cy + 20 - k * 16, cx + 60, cy + 34 - k * 16), P('#5FBF6F')); c.drawRect(skia.Rect(cx - 10, cy + 20 - k * 16, cx + 10, cy + 34 - k * 16), P('#E8F2D8'))
        elif kind == 'car': car(c, cx, cy + 40, 150, PINK, 'night')
        elif kind == 'yacht':
            c.drawPath(poly([(cx - 80, cy + 20), (cx + 80, cy + 20), (cx + 60, cy + 44), (cx - 70, cy + 44)]), P('#F4F1FA')); c.drawRect(skia.Rect(cx - 40, cy, cx + 30, cy + 20), P('#C9C2D6'))
        else:
            c.drawRect(skia.Rect(cx - 40, cy - 60, cx + 40, cy + 40), P('#C9A8FF'))
            for k in range(4): c.drawRect(skia.Rect(cx - 30, cy - 50 + k * 22, cx + 30, cy - 38 + k * 22), P('#FFD58A'))
        txt(c, nm, cx, y1 - 110, 30, WHITE, BC); txt(c, pr, cx, y1 - 66, min(30, 30 * (bx1 - bx0 - 16) / font(BC, 30).measureText(pr)), YEL, BC)
def scr_trailer(c, r_, t, views=90_000_000, record=False, n=1):
    screen_bg(c, r_, '#2B1257', '#120626'); x0, y0, x1, y1 = r_; cx = (x0 + x1) / 2
    cover_art(c, x0, y0, x1, y0 + (y1 - y0) * .62)
    c.drawCircle(cx, y0 + (y1 - y0) * .31, (y1 - y0) * .08, P('#000000', a=120)); c.drawPath(poly([(cx - 14, y0 + (y1 - y0) * .26), (cx - 14, y0 + (y1 - y0) * .36), (cx + 22, y0 + (y1 - y0) * .31)]), P(WHITE))
    txt(c, f'Grand Theft Auto VI - Trailer {n}', x0 + 20, y0 + (y1 - y0) * .72, (y1 - y0) * .06, WHITE, BC, 'left')
    display(c, x0 + 20, y0 + (y1 - y0) * .76, x1 - 20, y1 - 16, f'{int(views):,} VIEWS', YEL, None, PINK)
    if record: tag(c, 'RECORD', x1 - 200, y0 + 60, 40, PINK)
def scr_stock(c, r_, t, drop=.08):
    """TTWO line: steady, then a red-orange 8% drop at the end."""
    screen_bg(c, r_); x0, y0, x1, y1 = r_; k = min((x1 - x0) / 500, (y1 - y0) / 260)
    txt(c, 'TTWO', x0 + 20 * k, y0 + 50 * k, 44 * k, WHITE, AL, 'left'); txt(c, f'-{int(drop * 100)}%', x1 - 20 * k, y0 + 50 * k, 44 * k, LOSS, AL, 'right')
    pts = []; rnd = random.Random(5)
    for i in range(41):
        x = x0 + 40 + (x1 - x0 - 80) * i / 40; y = y0 + (y1 - y0) * (.45 + rnd.uniform(-.04, .04)) + (0 if i < 34 else (y1 - y0) * .4 * (i - 34) / 6)
        pts.append((x, y))
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(CYAN, stroke=max(2, 6 * k)))
    p2 = skia.Path(); p2.moveTo(*pts[33]); [p2.lineTo(*q) for q in pts[34:]]; c.drawPath(p2, P(LOSS, stroke=max(3, 8 * k)))
def scr_handle(c, r_, t, text='CYBERLEEK', n=None):
    screen_bg(c, r_, '#0B0614', '#05020A'); x0, y0, x1, y1 = r_
    s = text if n is None else text[:n]
    for k in range(8): rr = random.Random(k); txt(c, ''.join(rr.choice('0123456789abcdef  ') for _ in range(40)), x0 + 10, y0 + 24 + k * (y1 - y0) / 8, (y1 - y0) / 12, '#3A2A5A', TY, 'left')
    sz = min((y1 - y0) * .22, (x1 - x0) * .9 / max(1, len(text) * .62)); neon_text(c, s + ('_' if int(t * 2) % 2 else ''), (x0 + x1) / 2, (y0 + y1) / 2 + sz * .35, sz, MINT, TY)
def scr_ransom(c, r_, t):
    screen_bg(c, r_, '#0B0614', '#05020A'); x0, y0, x1, y1 = r_
    k = min((x1 - x0) / 700, (y1 - y0) / 380); m = 20 * k
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + m, y0 + m, x1 - m, y1 - m), 10, 10), P('#F4F1FA'))
    txt(c, 'OUR DEMANDS', (x0 + x1) / 2, y0 + 100 * k, 54 * k, '#1B1030', TY); txt(c, '1. RELEASE A DISC', x0 + 60 * k, y0 + 190 * k, 44 * k, '#1B1030', TY, 'left'); txt(c, '2. PUBLIC APOLOGY', x0 + 60 * k, y0 + 260 * k, 44 * k, '#1B1030', TY, 'left')
def scr_crypto(c, r_, t, crash=0.0, target=30_000_000):
    """Coin chart: target line high above; spike then crash (crash 0..1); the $250,000 cash-out panel when crash > .5."""
    screen_bg(c, r_, '#120626', '#05020A'); x0, y0, x1, y1 = r_
    ty = y0 + (y1 - y0) * .18; c.drawLine(x0 + 20, ty, x1 - 20, ty, P(YEL, stroke=3)); s_ = f'TARGET {money(target)}'
    txt(c, s_, (x0 + x1) / 2, ty - 14, min((y1 - y0) * .05, (x1 - x0 - 36) * (y1 - y0) * .05 / font(BC, (y1 - y0) * .05).measureText(s_)), YEL, BC)
    n = 30; pts = []; w_, h_ = x1 - x0, y1 - y0; yb = y1 - h_ * .3                 # chart above the cash-out panel's space (QA 7 Dec)
    for i in range(n + 1):
        u = i / n; v = .25 + .5 * math.exp(-((u - .55) / .14) ** 2) * (1 if u < .55 else 1 - crash) + (.0 if u < .55 else -.18 * crash * (u - .55) / .45)
        pts.append((x0 + w_ * .1 + w_ * .8 * u, yb - (yb - ty - 30) * max(.04, v) / .78))   # the spike never reaches the target line
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(PINK if crash < .3 else LOSS, stroke=max(3, w_ * .025)))
    if crash > .5:                                                       # cash-out panel: filled, two lines fitted to the narrow phone screen
        a = clamp((crash - .5) / .15); px0, px1 = x0 + w_ * .07, x1 - w_ * .07; py1 = y1 - h_ * .04; py0 = py1 - h_ * .21; cx = (x0 + x1) / 2
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px0, py0, px1, py1), w_ * .05, w_ * .05), P(LOSS, a=int(240 * a)))
        room = (px1 - px0) * .86
        s1 = min(h_ * .05, room * 40 / font(BC, 40).measureText('CASHED OUT')); s2 = min(h_ * .085, room * 40 / font(AL, 40).measureText('$250,000'))
        txt(c, 'CASHED OUT', cx, py0 + h_ * .065, s1, WHITE, BC, a=int(255 * a)); txt(c, '$250,000', cx, py1 - h_ * .035, s2, WHITE, AL, a=int(255 * a))
def scr_download(c, r_, t, state='dl'):
    screen_bg(c, r_, '#0B0614', '#05020A'); x0, y0, x1, y1 = r_; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if state == 'dl':
        txt(c, 'GTA6_XBOX_BUILD', cx, cy - 50, (y1 - y0) * .1, WHITE, TY); txt(c, '209 GB', cx, cy + 10, (y1 - y0) * .1, CYAN, AL)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 60, cy + 40, x1 - 60, cy + 70), 10, 10), P('#3A2458')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 60, cy + 40, x0 + 60 + (x1 - x0 - 120) * clamp(t / 3), cy + 70), 10, 10), P(CYAN))
    elif state == 'norun':                                               # an error window: title bar, a red X, CANNOT RUN + why
        h = y1 - y0; w_ = x1 - x0; bx0, by0, bx1, by1 = cx - w_ * .36, y0 + h * .12, cx + w_ * .36, y1 - h * .1
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx0, by0, bx1, by1), 8, 8), P('#E6E0F0')); c.drawRect(skia.Rect(bx0, by0, bx1, by0 + h * .13), P(LOSS))
        txt(c, 'ERROR', bx0 + 10, by0 + h * .1, h * .08, WHITE, BC, 'left'); xc, yc, r = bx0 + w_ * .14, (by0 + by1) / 2 + h * .05, h * .13
        c.drawCircle(xc, yc, r, P(LOSS)); c.drawLine(xc - r * .45, yc - r * .45, xc + r * .45, yc + r * .45, P(WHITE, stroke=r * .22)); c.drawLine(xc + r * .45, yc - r * .45, xc - r * .45, yc + r * .45, P(WHITE, stroke=r * .22))
        txt(c, 'CANNOT RUN', xc + r + w_ * .03, yc - h * .02, h * .1, '#1B1030', AL, 'left'); txt(c, 'no Xbox Series player for this file', xc + r + w_ * .03, yc + h * .1, h * .055, '#4A3E66', BC, 'left')
    else:   # fake installer leaking passwords: a program file icon with stars (passwords) streaming out of it
        h = y1 - y0; fw, fh = h * .32, h * .42; fx0, fy0 = cx - fw / 2, y0 + h * .14
        f = skia.Path(); f.moveTo(fx0, fy0); f.lineTo(fx0 + fw * .7, fy0); f.lineTo(fx0 + fw, fy0 + fw * .3); f.lineTo(fx0 + fw, fy0 + fh); f.lineTo(fx0, fy0 + fh); f.close()
        c.drawPath(f, P('#E6E0F0')); c.drawPath(poly([(fx0 + fw * .7, fy0), (fx0 + fw * .7, fy0 + fw * .3), (fx0 + fw, fy0 + fw * .3)]), P('#B8AED0'))
        txt(c, 'EXE', cx, fy0 + fh * .72, fh * .22, LOSS, AL); txt(c, 'gta6_installer.exe', cx, fy0 + fh + h * .1, h * .06, WHITE, TY)
        for k in range(5): txt(c, '*' * (5 + k % 3), fx0 + fw + 16 + k * h * .08, fy0 + fh * .3 - k * h * .05, h * .07, LOSS, TY, 'left')
        tag(c, 'MALWARE', cx, y1 - h * .06, h * .065, LOSS)
def scr_bars(c, r_, t, vals=((2024, 5.35), (2025, 5.63), (2026, 6.66), (2027, 8.0)), hi=3):
    """Investor screen: yearly bars, the forecast bar (hi) in sun yellow with $8B ON it."""
    screen_bg(c, r_); x0, y0, x1, y1 = r_; n = len(vals); bw = (x1 - x0 - 120) / n
    txt(c, 'FORECAST', x0 + 30, y0 + 56, 40, LILAC, BC, 'left'); taketwo_logo(c, x1 - 170, y0 + 60, .7)
    for i, (yr, v) in enumerate(vals):
        bx = x0 + 60 + i * bw; bh = (y1 - y0 - 200) * v / 8.5
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx + 20, y1 - 70 - bh, bx + bw - 20, y1 - 70), 8, 8), P(YEL if i == hi else VIOLET))
        txt(c, str(yr), bx + bw / 2, y1 - 30, 32, LILAC, BC)
        if i == hi: txt(c, '$8B', bx + bw / 2, y1 - 70 - bh + 60, 54, PANEL, AL)

# ================================================================== P3 living room with console (night)
def living():
    """Checklist: wall + window to the city (clipped), TV on a low media stand with the console beside it and a soundbar, floor lamp,
    plant, framed print, rug on a wood floor; couch back + coffee table with the controller in `fore`."""
    def far(c):
        wall(c, 0, 2600, 760, '#3A1E66', '#24103F'); window(c, 160, 160, 760, 640, city_view('night', 7), bars=(2, 2))
        c.drawRect(skia.Rect(1700, 200, 2000, 420), P('#14101E')); cover_art(c, 1712, 212, 1988, 408)                 # framed print
        floor(c, 0, 760, 2600, '#6A3E5E', '#3A1E3A', planks=True); c.drawOval(skia.Rect(700, 820, 2100, 1000), P('#5A2E9A', a=180))   # rug
        lamp(c, 2250, 780, 360); plant(c, 520, 790, 240)
    def main(c):
        box(c, 900, 640, 1800, 770, '#2A1E3E', '#1A1028', 8); shadow(c, 1350, 772, 480, 90)                          # media stand
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1000, 250, 1700, 640), 10, 10), P('#0B0614'))                    # TV on the stand (feet)
        for x in (1080, 1620): c.drawRect(skia.Rect(x - 8, 630, x + 8, 646), P('#0B0614'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1120, 600, 1580, 628), 8, 8), P('#1F1A2B'))                      # soundbar
        console(c, 1760, 640, 120, 3)
    def fore(c):
        box(c, 300, 870, 1500, 1080, '#5A2E9A', '#2A1252', 40); box(c, 260, 840, 360, 1080, '#4A2480', '#2A1252', 30)   # couch back + arm
        c.drawRect(skia.Rect(1600, 900, 2300, 930), P('#B98AFF')); box(c, 1620, 930, 2280, 1080, '#3A1E66', '#1A0B3B')   # coffee table
        controller(c, 1900, 880, 140, -.1); phone(c, 2140, 890, 46, rot=1.4)
    return Place('living', {'far': (.8, far, 2600), 'main': (1.0, main, 2600), 'fore': (1.3, fore, 2600)}, subject=(1350, 450))
TV_RECT = (1012, 262, 1688, 628)
LIVING = living()

# ================================================================== P4 pre-order warehouse
def warehouse():
    """Checklist: steel racking (uprights + beams) with pallets of shrink-wrapped GTA VI boxes, concrete floor with yellow lane
    lines, high windows, a roll-up dock door, a parked forklift, a wall shipping display (counter) on a bracket, hanging lights."""
    def far(c):
        wall(c, 0, 3000, 780, '#3A2E5A', '#24183A')
        for x in range(200, 3000, 500): window(c, x, 70, x + 260, 210, city_view('night', x), bars=(3, 1))
        c.drawRect(skia.Rect(2400, 330, 2900, 780), P('#5A4E7A'))
        for y in range(350, 780, 30): c.drawLine(2400, y, 2900, y, P('#3A2E5A', stroke=3))
        floor(c, 0, 780, 3000, '#5A5070', '#2A2238')
        for x in range(0, 3000, 600): c.drawRect(skia.Rect(x, 900, x + 400, 912), P(YEL, a=200))
    def main(c):
        for rx in (60, 1760):
            for x in (rx, rx + 680): c.drawRect(skia.Rect(x, 180, x + 20, 790), P('#3FA0E0'))
            for y in (380, 590, 780):
                c.drawRect(skia.Rect(rx, y - 10, rx + 700, y + 6), P(LOSS))
                for px in (rx + 40, rx + 370):
                    c.drawRect(skia.Rect(px, y - 22, px + 290, y - 10), P('#B88A55'))
                    for bx in range(int(px + 6), int(px + 280), 46):
                        for by in range(3): gta_box(c, bx + 20, y - 22 - 28 - by * 58, 42)
                    c.drawRect(skia.Rect(px, y - 200, px + 290, y - 22), P('#FFFFFF', a=30))
        fx, fy = 2550, 860                                                                     # parked forklift
        box(c, fx - 140, fy - 160, fx + 60, fy - 40, '#FFC23F', '#D99A1E', 12); c.drawRect(skia.Rect(fx + 60, fy - 300, fx + 76, fy - 40), P('#2A2238'))
        c.drawRect(skia.Rect(fx + 76, fy - 60, fx + 200, fy - 48), P('#2A2238')); c.drawRect(skia.Rect(fx - 120, fy - 260, fx - 20, fy - 160), P('#2A2238', a=120))
        for wx in (fx - 100, fx + 20): c.drawCircle(wx, fy - 30, 30, P('#14101E')); shadow(c, fx - 40, fy, 170, 90)
    return Place('warehouse', {'far': (.8, far, 3000), 'main': (1.0, main, 3000)}, subject=(1300, 500))
WAREHOUSE = warehouse()
def wh_display(c, t, value=32_500_000):
    """Wall shipping display on a bracket (world coords of `far`)."""
    c.drawRect(skia.Rect(1290, 240, 1310, 300), P('#2A2238')); display(c, 1000, 300, 1600, 470, f'{int(value):,}', YEL, 'COPIES PRE-ORDERED', CYAN)

# ================================================================== P5 cinema front + box-office board
def cinema():
    """Checklist: deco cinema facade, marquee with chaser bulbs, poster cases, ticket booth with a window, a box-office board
    (comparison) on the wall, a red rope line with silhouettes, palms, sidewalk + curb."""
    def far(c):
        sky(c, 0, 0, 2800, 760, 'night', sun=(2400, 140, 40), seed=21)
        deco_hotel(c, 300, 760, 2200, 600, 'pink', CYAN, None, 'night', 15, lit=.0, rows=1, door=260)
        c.drawRect(skia.Rect(500, 300, 2300, 420), P('#12062A'))
        for k in range(60): x = 500 + k * 30; on = k % 3 == 0; c.drawCircle(x + 15, 296, 6, P(YEL if on else '#5A4E2A')); c.drawCircle(x + 15, 424, 6, P(YEL if not on else '#5A4E2A'))
        neon_text(c, 'NOW SHOWING', 1400, 390, 80, PINK, AL)
        for x in (560,):                                                                   # poster case (the box-office board hangs on the right)
            c.drawRect(skia.Rect(x, 480, x + 240, 760), P('#120626')); c.drawRect(skia.Rect(x + 14, 494, x + 226, 746), P('#3A1E66')); glow(c, x + 120, 600, 160, VIOLET, 60)
        box(c, 1250, 520, 1550, 760, '#5A2E9A', '#2A1252', 16); c.drawRect(skia.Rect(1290, 560, 1510, 660), P('#FFD58A', a=170)); txt(c, 'TICKETS', 1400, 720, 40, WHITE, BC)
        box(c, 0, 760, 2800, 840, '#5A3A7E', '#3A2458'); c.drawRect(skia.Rect(0, 840, 2800, 856), P('#C9A8FF')); box(c, 0, 856, 2800, H, '#2A1238', '#12061F')
    def main(c):
        for x in (240, 2580): c.drawRect(skia.Rect(x - 40, 740, x + 40, 800), P('#6A4E8E')); palm(c, x, 744, 460, .08, 'night', x)
        crowd(c, 820, 1200, 806, 150, 6, seed=33, a=230, col='#0A0316')
    return Place('cinema', {'far': (.85, far, 2800), 'main': (1.0, main, 2800)}, subject=(1400, 520))
CINEMA = cinema()
def boxoffice_board(c, t, x0=880, y0=120, x1=1920, y1=700, u=1.0):
    """The comparison board: ENDGAME (whole theater run) vs GTA VI (one day); the GTA bar grows taller (u)."""
    k = min((x1 - x0) / 1040, (y1 - y0) / 580)
    drop(c, x0, y0, x1, y1, r=14, a=130); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 14, 14), P(PANEL)); neon_rect(c, x0, y0, x1, y1, CYAN, 4, 14)
    txt(c, 'BOX OFFICE', (x0 + x1) / 2, y0 + 64 * k, 50 * k, LILAC, BC); base = y1 - 110 * k; mx = (y1 - y0 - 250 * k)
    for i, (nm, sub, v, col) in enumerate((('ENDGAME', 'WHOLE THEATER RUN', 2.80, VIOLET), ('GTA VI', 'ONE DAY', 3.79 * u, YEL))):
        cx = x0 + (x1 - x0) * (.28 + .44 * i); bw = (x1 - x0) * .26; bh = mx * v / 3.79
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - bw / 2, base - bh, cx + bw / 2, base), 10, 10), P(col))
        txt(c, f'${v:.2f}B', cx, base - bh - 16 * k, 46 * k, WHITE, AL); txt(c, nm, cx, base + 44 * k, 40 * k, WHITE, AL); txt(c, sub, cx, base + 84 * k, 26 * k, CYAN, BC)

# ================================================================== P6 2013 game store (flashback) + P8 console generations + P13 release row
def store2013(ed='V', year='2013', cal=('SEPTEMBER', '17', '2013'), price='$59.99', banner='LAUNCH TONIGHT'):
    """Checklist: 2013 midnight store: GTA V box pyramid on a table with $59.99 stickers, a CRT sales screen on the counter, a wall
    calendar SEP 17 2013, shelves, a printed LAUNCH TONIGHT banner on string, linoleum floor. Drawn normally; shown through `flashback()`."""
    def far(c):
        wall(c, 0, 2600, 760, '#4A3A6E', '#2E2448'); ceiling_lights(c, 0, 2600)
        for sy in (300, 470):
            c.drawRect(skia.Rect(200, sy, 2400, sy + 14), P('#6A5A8E'))
            for x in range(230, 2380, 74): old_box(c, x + 30, sy - 46, 60, ed) if (x // 74) % 2 else box(c, x, sy - 92, x + 60, sy, '#5A8EB0', '#3A6A8A', 4)
        c.drawLine(300, 150, 1500, 150, P('#E6D9FF', stroke=2))
        for k in range(10): c.drawPath(poly([(320 + k * 120, 150), (420 + k * 120, 150), (370 + k * 120, 220)]), P((YEL, PINK, CYAN)[k % 3]))
        txt(c, banner, 900, 120, 60, WHITE, AL)
        paper.calendar_page(c, 2150, 180, rot=3, mon=cal[0], day=cal[1], dow=cal[2])
        floor(c, 0, 760, 2600, '#7A6E8E', '#4A3E5E', tiles=True)
    def main(c):
        desk(c, 300, 690, 1300, ('#5A4A7A', '#3A2E5A')); monitor(c, 800, 690, 330, crt=True, screen=lambda k, r_, t: (screen_bg(k, r_, '#1E3A2A', '#0E1E14'), txt(k, 'SALES', (r_[0] + r_[2]) / 2, r_[1] + 60, 40, '#9EF0B0', TY)))
        c.drawRect(skia.Rect(1500, 860, 2400, 890), P('#9A8AB8')); box(c, 1510, 890, 2390, H, '#5A4A7A', '#3A2E5A')
        bh = 100 * 1.38
        for r_, xs in enumerate(((1600, 1720, 1840, 1960, 2080, 2200, 2320), (1660, 1780, 1900, 2020, 2140, 2260), (1720, 1840, 1960, 2080, 2200), (1780, 1900, 2020, 2140))):
            for bx in xs: old_box(c, bx, 860 - bh / 2 - r_ * (bh + 2), 100, ed, price=price if r_ == 0 and bx == 1960 else None)
    return Place('store' + year, {'far': (.85, far, 2600), 'main': (1.0, main, 2600)}, subject=(1400, 560))
STORE2013 = store2013()
CRT_SALES = (668, 441, 932, 630)   # where the CRT screen is (main layer) for the live $800M counter

def consoles_shelf():
    """Checklist: a wall unit with three shelves (on brackets), one console generation per shelf with its year tag, the same GTA V
    box arriving on each; a lamp + plant on the floor; a TV wall behind. Generic console shapes only (no product art)."""
    def far(c):
        wall(c, 0, 2400, 800, '#2B1257', '#1A0B3B'); floor(c, 0, 800, 2400, '#4A2A6E', '#24103F', planks=True); lamp(c, 2100, 820, 380); plant(c, 300, 830, 260)
        box(c, 700, 120, 1700, 800, '#4A2A7A', '#2E1858', 10)
        for y in (300, 520, 790):
            c.drawRect(skia.Rect(720, y, 1680, y + 16), P('#7A5AAE')); c.drawPath(poly([(760, y + 16), (790, y + 16), (770, y + 46)]), P('#1A0B3B')); c.drawPath(poly([(1610, y + 16), (1640, y + 16), (1630, y + 46)]), P('#1A0B3B'))
        for y, gen, yr in ((300, 1, '2013'), (520, 2, '2014'), (790, 3, '2022')):
            console(c, 980, y, 300 if gen < 3 else 230, gen); old_box(c, 1400, y - 70, 100, 'V'); tag(c, yr, 1550, y - 120, 34, CYAN)
    return Place('consoles', {'far': (.9, far, 2400)}, subject=(1200, 440))
CONSOLES = consoles_shelf()

def release_row():
    """Checklist: a dark gallery: four plinths on the floor, a box on each (III, IV, V, VI) under its own spotlight from a ceiling track,
    a sun-yellow sales bar behind each (taller each time), the last plinth empty until VI drops in, year plates on the plinths."""
    def far(c):
        wall(c, 0, 2600, 820, '#1A0B30', '#0E0620'); c.drawRect(skia.Rect(200, 60, 2400, 80), P('#2A1E3E')); floor(c, 0, 820, 2600, '#2A1450', '#12061F')
        for i, (yr, hb) in enumerate((('2001', 160), ('2008', 260), ('2013', 380), ('2026', 0))):
            x = 500 + i * 520
            c.drawPath(poly([(x - 30, 80), (x + 30, 80), (x + 180, 820), (x - 180, 820)]), P('#FFE7B0', a=26)); c.drawRect(skia.Rect(x - 20, 80, x + 20, 110), P('#3A2E50'))
            if hb: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 60, 560 - hb, x + 60, 630), 8, 8), P(YEL, a=230))   # stands on the plinth, behind the box
            box(c, x - 120, 640, x + 120, 830, '#3A2458', '#24103F'); c.drawRect(skia.Rect(x - 130, 630, x + 130, 646), P('#5A3A8E')); txt(c, yr, x, 760, 50, LILAC, AL); shadow(c, x, 832, 150, 80)
    def main(c):
        for i, ed in enumerate(('III', 'IV', 'V')): old_box(c, 500 + i * 520, 630 - 69, 100, ed)
    return Place('release_row', {'far': (.9, far, 2600), 'main': (1.0, main, 2600)}, subject=(1300, 500))
RELEASE_ROW = release_row()

# ================================================================== P7 studio desk: the $265M ledger + the locked BUDGET cabinet
def budget_office():
    """Checklist: a producer's office at night: desk with a banker's lamp and the cost ledger, a tall steel filing cabinet with a
    padlock + BUDGET label, a window to the night city, shelf of binders, the chair pushed in; nothing floats."""
    def far(c):
        wall(c, 0, 2400, 800, '#2E2058', '#1A1036'); window(c, 1500, 120, 2200, 600, city_view('night', 31), bars=(3, 2))
        c.drawRect(skia.Rect(850, 260, 1450, 276), P('#5A4A7A')); [c.drawPath(poly([(x, 276), (x + 20, 276), (x + 6, 306)]), P('#1A1036')) for x in (880, 1400)]
        for k, x in enumerate(range(870, 1430, 46)): box(c, x, 150, x + 38, 260, ('#9B5CFF', '#FF2E88', '#19E3FF', '#FFD23F')[k % 4], mix(('#9B5CFF', '#FF2E88', '#19E3FF', '#FFD23F')[k % 4], '#000000', .4), 3)
        floor(c, 0, 800, 2400, '#3A2A50', '#1E1430', planks=True)
    def main(c):
        cx = 300; box(c, cx, 260, cx + 300, 810, '#9AA0B8', '#6A7088', 6); shadow(c, cx + 150, 812, 180, 90)
        for k in range(4): y = 290 + k * 128; c.drawRect(skia.Rect(cx + 20, y, cx + 280, y + 110), P('#828AA2')); c.drawRect(skia.Rect(cx + 110, y + 20, cx + 190, y + 34), P('#3A3E50'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx + 60, 200, cx + 240, 250), 8, 8), P('#F4F1FA')); txt(c, 'BUDGET', cx + 150, 238, 40, '#1B1030', AL)
        c.drawArc(skia.Rect(cx + 125, 410, cx + 175, 470), 180, 180, False, P('#C9C2D6', stroke=8)); box(c, cx + 118, 440, cx + 182, 500, YEL_G, '#C98A1E', 8)
        desk(c, 800, 600, 1600, ('#7A4E3A', '#4E2E22')); chair_back(c, 1200, 660)
        lamp(c, 1450, 600, 170, YEL)
    return Place('budget', {'far': (.85, far, 2400), 'main': (1.0, main, 2400)}, subject=(1100, 500))
BUDGET = budget_office()
def clipboard(c, x, surface, w, h_, rot=-4):
    """Clipboard propped on a surface (bottom edge ON the surface, kickstand behind): returns the paper rect centre for a card."""
    c.save(); c.translate(x, surface); c.rotate(rot)
    c.drawLine(w * .2, 0, w * .32, -h_ * .55, P('#5A3A1E', stroke=8)); shadow(c, 0, 4, w * .55, 80)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h_, w / 2, 0), 12, 12), P('#9A6A3E')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w * .18, -h_ - 14, w * .18, -h_ + 18), 6, 6), P('#C9C2D6'))
    c.restore()
def ledger(c, x, surface, rot=-4, total='$265,000,000', title='GTA V - COST (2013)', tag_txt='REPORTED'):
    """Cost ledger (paper.py look) on a clipboard propped on the desk: cost rows, TOTAL, the amount on its own line, a REPORTED tag."""
    clipboard(c, x, surface, 330, 380, rot)
    c.save(); c.translate(x, surface); c.rotate(rot); paper.card(c, 0, -185, 290, 330, 0, kind='lined')
    paper.T(c, title, 145, 50, 22, paper.INK, align='center')
    for i, a in enumerate(('Development', 'Marketing')): paper.T(c, a, 70, 112 + i * 44, 22, paper.INK)
    paper.T(c, 'TOTAL', 145, 222, 26, paper.INK, paper.F_TITLE, 'center'); paper.T(c, total, 145, 276, 34, LOSS, paper.F_TITLE, 'center')
    c.restore(); c.restore(); tag(c, tag_txt, x - 150, surface - 400, 26, CYAN, 'left')

# ================================================================== P10 arena jumbotron scoreboard
def arena():
    """Checklist: an indoor arena at night: tiers of empty seats in rows, aisle stairs, roof trusses with lights, a four-sided jumbotron
    hanging on cables from the roof; court floor at the bottom with a centre circle; a few jointless silhouettes in the stands."""
    def far(c):
        box(c, 0, 0, 3000, 1080, '#0E0626', '#1A0B3B')
        for x in range(0, 3000, 300): c.drawLine(x, 0, x + 150, 160, P('#2A1E3E', stroke=8)); c.drawLine(x + 300, 0, x + 150, 160, P('#2A1E3E', stroke=8))
        c.drawRect(skia.Rect(0, 150, 3000, 166), P('#2A1E3E'))
        for x in range(150, 3000, 300): glow(c, x, 170, 120, LILAC, 80); c.drawRect(skia.Rect(x - 20, 160, x + 20, 176), P('#F4EEFF'))
        for r_ in range(9):
            y = 520 + r_ * 50
            c.drawRect(skia.Rect(0, y, 3000, y + 40), P(mix('#5A1E8E', '#2A0E4E', r_ / 9)))
            for x in range(0, 3000, 48): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 6, y + 4, x + 40, y + 30), 6, 6), P(mix('#FF2E88', '#7B2FBF', r_ / 9), a=200))
        for x in (700, 1500, 2300): c.drawRect(skia.Rect(x - 40, 520, x + 40, 970), P('#3A2458'))
        crowd(c, 200, 2800, 760, 70, 9, seed=55, a=200, col='#0A0316')
        box(c, 0, 970, 3000, H, '#C98A5A', '#A86E42'); c.drawOval(skia.Rect(1300, 990, 1700, 1100), P('#FFFFFF', stroke=4, a=160))
    return Place('arena', {'far': (.9, far, 3000)}, subject=(1500, 380))
ARENA = arena()
SCORE_ROWS = [('MINECRAFT', '300M+', False), ('GTA V', '230M+', True), ('RED DEAD 2', '85M+', True), ('CYBERPUNK 2077', '40M+', False)]
def jumbotron(c, t, rows=SCORE_ROWS, shown=4, x0=1050, y0=200, x1=1950, y1=640):
    """Hanging scoreboard (cables to the roof): best-sellers rows flip in one by one; Rockstar rows in sun yellow."""
    for x in (x0 + 80, x1 - 80): c.drawLine(x, 160, x, y0, P('#3A2E50', stroke=6))
    drop(c, x0, y0, x1, y1, r=16, a=140); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 16, 16), P('#0B0614')); neon_rect(c, x0, y0, x1, y1, PINK, 4, 16)
    txt(c, 'BEST-SELLING GAMES EVER', (x0 + x1) / 2, y0 + 64, 44, LILAC, BC)
    n_rank = 0
    for i, row in enumerate(rows[:shown]):
        nm, v, rk = row[:3]; star_row = len(row) > 3 and row[3] == '*'           # '*' = a starred row outside the ranking (GTA VI)
        y = y0 + 110 + i * (y1 - y0 - 130) / len(rows); col = YEL if rk else WHITE
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 30, y, x1 - 30, y + (y1 - y0 - 130) / len(rows) - 12), 8, 8), P('#1E0E3E'))
        if star_row: star(c, x0 + 70, y + 38, 26, col)
        else: n_rank += 1; txt(c, f'{n_rank}', x0 + 70, y + 54, 48, col, AL)
        txt(c, nm, x0 + 120, y + 54, 48, col, AL, 'left'); txt(c, v, x1 - 60, y + 54, 48, col, AL, 'right')

# ================================================================== P11 Dundee 1997 office + P12 New York loft 1998 (flashbacks)
def dundee():
    """Checklist: small 1990s office at night: beige PC tower + CRT showing a top-down city, keyboard, mouse, papers, mug, desk lamp,
    swivel chair; sash window with stone tenements across the street (no rain); cork board with notes; carpet."""
    def view(c):
        sky(c, 0, 0, 2400, 1080, 'night', sun=(1100, 220, 30), seed=41)
        for k, x in enumerate(range(200, 1400, 260)):
            box(c, x, 300, x + 250, 1080, '#7A6E80', '#5A4E62')
            for wy in range(340, 760, 90):
                for wx in range(x + 30, x + 220, 70): c.drawRect(skia.Rect(wx, wy, wx + 40, wy + 60), P('#FFD58A' if (wx + wy + k) % 3 == 0 else '#3A3048'))
    def far(c):
        wall(c, 0, 2400, 800, '#6E5E7E', '#4A3E5A'); window(c, 300, 150, 800, 620, view, frame='#E6DCC8', bars=(1, 2))
        c.drawRect(skia.Rect(1500, 200, 1900, 460), P('#B88A55'))
        for k in range(6): paper.card(c, 1560 + (k % 3) * 120, 270 + (k // 3) * 110, 90, 80, (k - 3) * 3, col=('#FFE48A', '#FFFFFF')[k % 2]); c.restore()
        floor(c, 0, 800, 2400, '#5A4E6E', '#3A3048')
    def main(c):
        desk(c, 900, 600, 1900, ('#B89A72', '#8A6E4E')); box(c, 960, 380, 1110, 600, '#D9CFB8', '#B8AC92', 6)            # beige tower
        monitor(c, 1400, 600, 380, crt=True, screen=scr_topdown); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1250, 590, 1560, 604), 4, 4), P('#C9BFA8'))
        c.drawRect(skia.Rect(1700, 560, 1740, 600), P('#E8E2D2')); lamp(c, 1820, 600, 150, YEL); chair_back(c, 1400, 680, col='#3A2E50')
    return Place('dundee', {'far': (.85, far, 2400), 'main': (1.0, main, 2400)}, subject=(1300, 450))
def scr_topdown(c, r_, t):
    """A simple top-down city (our own drawing, not the 1997 game): roads, blocks, tiny cars."""
    x0, y0, x1, y1 = r_; c.drawRect(skia.Rect(*r_), P('#2E3A2A'))
    for k in range(5): c.drawRect(skia.Rect(x0, y0 + k * (y1 - y0) / 5 + 20, x1, y0 + k * (y1 - y0) / 5 + 36), P('#555048'))
    for k in range(5): c.drawRect(skia.Rect(x0 + k * (x1 - x0) / 5 + 30, y0, x0 + k * (x1 - x0) / 5 + 46, y1), P('#555048'))
    rnd = random.Random(4)
    for _ in range(9): x, y = rnd.uniform(x0, x1), y0 + rnd.randint(0, 4) * (y1 - y0) / 5 + 22; c.drawRect(skia.Rect(x, y, x + 14, y + 10), P(rnd.choice((PINK, CYAN, YEL, '#FFFFFF'))))
DUNDEE = dundee()
def loft():
    """Checklist: New York loft, 1998: exposed brick, tall arched windows with rooftop water towers outside, wood floor, stacked moving
    boxes (some open), a folding table with a phone + papers, a door with a rough R* painted on it, a ladder against the wall."""
    def view(c):
        sky(c, 0, 0, 2600, 1080, 'day', seed=51)
        for x in range(0, 2600, 230): box(c, x, 380 + (x * 7) % 160, x + 210, 1080, '#B07A5E', '#8A5A44')
        for x in (420, 1300): c.drawRect(skia.Rect(x, 300, x + 80, 380), P('#7A5A3E')); c.drawPath(poly([(x - 6, 300), (x + 86, 300), (x + 40, 260)]), P('#5A3E2A'))
    def far(c):
        box(c, 0, 0, 2600, 820, '#9A4E3A', '#7A3A2A')
        for y in range(0, 820, 28):
            for x in range((y // 28) % 2 * 40, 2600, 80): c.drawRect(skia.Rect(x, y, x + 76, y + 24), P('#A8583F' if (x + y) % 3 else '#8E4632'))
        for x in (400, 1100): window(c, x, 140, x + 420, 640, view, frame='#2A1E1A', bars=(3, 3))
        c.drawRect(skia.Rect(1900, 260, 2200, 820), P('#5A3E2A')); rockstar_logo(c, 2050, 450, .9); c.drawCircle(2160, 560, 10, P('#C9A84E'))
        floor(c, 0, 820, 2600, '#A8754E', '#7A5236', planks=True)
        c.drawLine(1700, 820, 1780, 260, P('#C9A84E', stroke=10)); c.drawLine(1790, 820, 1870, 260, P('#C9A84E', stroke=10))
        for y in range(330, 820, 80): c.drawLine(1708 + (820 - y) * .0 + (y - 260) * 0, y, 1800, y, P('#C9A84E', stroke=6))
    def main(c):
        for i, (x, w_, h_, o) in enumerate(((300, 220, 180, False), (520, 200, 160, True), (410, 200, 150, False), (1500, 240, 190, True))):
            cardboard(c, x, 860 if i != 2 else 680, w_, h_, i, o, 'ROCKSTAR' if i == 0 else None)
        c.drawRect(skia.Rect(900, 700, 1350, 716), P('#D9CFB8')); c.drawLine(940, 716, 920, 860, P('#5A5068', stroke=8)); c.drawLine(1310, 716, 1330, 860, P('#5A5068', stroke=8))
        box(c, 1000, 660, 1100, 700, '#2A2238', '#14101E', 8); paper.card(c, 1220, 690, 120, 70, -4); c.restore()
    return Place('loft', {'far': (.85, far, 2600), 'main': (1.0, main, 2600)}, subject=(1300, 450))
LOFT = loft()

# ================================================================== P14 billboards (Times Square-style) + the record phone
def billboards():
    """Checklist: a big-city square at night: tall buildings covered in lit screens and signs, one giant central screen (the trailer),
    a crosswalk with crowds of silhouettes, yellow taxis, street lights. Generic brands only."""
    def far(c):
        sky(c, 0, 0, 3000, 600, 'night', seed=61)
        for i, (x, w_) in enumerate(((0, 600), (620, 520), (1160, 700), (1880, 520), (2420, 580))):
            box(c, x, 40, x + w_, 860, '#24103F', '#12061F')
            rnd = random.Random(i)
            for k in range(5):
                sy = 100 + k * 150; sh = rnd.uniform(90, 130); col = rnd.choice((PINK, CYAN, VIOLET, YEL, MINT, '#FF7A59'))
                if i == 2 and 1 <= k <= 4: continue
                c.drawRect(skia.Rect(x + 20, sy, x + w_ - 20, sy + sh), P(mix(col, '#000000', .3))); glow(c, x + w_ / 2, sy + sh / 2, w_ * .5, col, 50)
                txt(c, rnd.choice(('SALE', 'NEWS', 'LIVE', 'SODA', 'SHOW', 'TECH')), x + w_ / 2, sy + sh * .7, sh * .5, WHITE, AL)
        c.drawRect(skia.Rect(1166, 236, 1854, 714), P('#0B0614'))
        box(c, 0, 860, 3000, H, '#2A1238', '#12061F')
        for x in range(900, 2100, 80): c.drawRect(skia.Rect(x, 900, x + 50, 1000), P('#E6D9FF', a=120))
    def main(c):
        crowd(c, 200, 2800, 940, 120, 30, seed=63, a=225, col='#0A0316', depth=.1)
        for x in (300, 2500): box(c, x, 950, x + 280, 1010, '#FFC23F', '#D99A1E', 14); c.drawRect(skia.Rect(x + 50, 920, x + 230, 952), P('#3A2E50')); [c.drawCircle(x + wx, 1010, 22, P('#14101E')) for wx in (60, 220)]
    return Place('billboards', {'far': (.85, far, 3000), 'main': (1.0, main, 3000)}, subject=(1500, 400))
BILLBOARDS = billboards()
BIG_SCREEN = (1180, 250, 1840, 700)   # world rect (far layer) of the giant trailer screen

# ================================================================== P15 Rockstar studio at night + server room + P19 empty desks (firings)
def studio(fired=False):
    """Checklist: open-plan studio at night: rows of desks with two monitors each (game-art wallpapers), empty chairs pushed in,
    whiteboard, glass-walled server room at the back with racks + blinking lights (red alert when hacked), window wall to the city.
    fired=True: some desks cleared, a cardboard box with a badge on top on each cleared desk, monitors dark."""
    def far(c):
        wall(c, 0, 3000, 760, '#2B1257', '#1A0B3B'); window(c, 100, 120, 1100, 600, city_view('night', 71), bars=(4, 2))
        c.drawRect(skia.Rect(1900, 140, 2800, 760), P('#120A20')); c.drawRect(skia.Rect(1900, 140, 2800, 760), P(CYAN, a=20))
        for x in range(1960, 2760, 140):
            box(c, x, 200, x + 100, 740, '#1E1830', '#14101E', 4)
            for y in range(230, 720, 40): c.drawCircle(x + 20, y, 4, P(MINT)); c.drawCircle(x + 36, y, 4, P(CYAN))
        c.drawRect(skia.Rect(1300, 220, 1750, 480), P('#F4F1FA')); [c.drawLine(1340, y, 1700 - (y % 70), y, P(VIOLET, stroke=4)) for y in range(270, 460, 40)]
        floor(c, 0, 760, 3000, '#3A2A5A', '#1E1430'); ceiling_lights(c, 0, 3000, 600)
    def main(c):
        for row, (y, sc) in enumerate(((700, .8), (860, 1.0))):
            for k, x in enumerate(range(200 + row * 120, 2900, 640)):
                desk(c, x, y, x + 460 * sc, ('#4A3A6E', '#2E2448'), front=True)
                cleared = fired and (k + row) % 2 == 0
                for m in (0, 1):
                    mx = x + 120 * sc + m * 220 * sc
                    monitor(c, mx, y, 190 * sc, screen=(None if cleared else (lambda kk, r_, t, s=k + m: cover_art(kk, *r_)) if (k + m) % 3 == 0 else (lambda kk, r_, t: scr_topdown(kk, r_, t))))
                if cleared:
                    cardboard(c, x + 360 * sc, y, 120 * sc, 90 * sc, k, True); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 340 * sc, y - 108 * sc, x + 380 * sc, y - 92 * sc), 4, 4), P(CYAN))
                chair_back(c, x + 230 * sc, y + 70 * sc, 130 * sc)
    return Place('studio_fired' if fired else 'studio', {'far': (.85, far, 3000), 'main': (1.0, main, 3000)}, subject=(1500, 500))
STUDIO, STUDIO_FIRED = studio(False), studio(True)
def server_alert(c, t):
    """Red alert over the server room glass + clips spilling out (90+ clip thumbnails) - live on the far layer."""
    on = (int(t * 3) % 2 == 0); c.drawRect(skia.Rect(1900, 140, 2800, 760), P(LOSS, a=60 if on else 20)); neon_text(c, 'BREACH', 2120, 230, 70, LOSS, AL, on=1.0 if on else .5)

# ================================================================== P16 London courtroom (empty)
def courtroom():
    """Checklist: an English courtroom: oak-panelled walls, the raised judge's bench with a high-backed chair, a royal-style crest above
    (generic shapes), the clerk's desk below with papers, the witness box, the dock with glass panels, benches in rows, green leather
    seats; empty (no people)."""
    def far(c):
        box(c, 0, 0, 2800, 840, '#8A5A3A', '#5E3A24')
        for x in range(0, 2800, 200): c.drawRect(skia.Rect(x + 10, 60, x + 190, 380), P('#7A4E32')); c.drawRect(skia.Rect(x + 10, 420, x + 190, 800), P('#7A4E32'))
        c.drawPath(poly([(1340, 70), (1460, 70), (1460, 160), (1400, 210), (1340, 160)]), P('#C9A84E')); c.drawPath(poly([(1352, 82), (1448, 82), (1448, 156), (1400, 196), (1352, 156)]), P('#8E1E2E'))
        for sx in (-1, 1): c.drawPath(poly([(1400 + sx * 70, 200), (1400 + sx * 70, 100), (1400 + sx * 100, 80), (1400 + sx * 130, 110), (1400 + sx * 120, 200)]), P('#C9A84E'))
        c.drawRect(skia.Rect(1310, 196, 1490, 214), P('#C9A84E'))
        box(c, 800, 380, 2000, 620, '#6A4026', '#4A2C1A'); c.drawRect(skia.Rect(790, 370, 2010, 392), P('#9A6A44'))      # judge's bench
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1250, 280, 1550, 380), 18, 18), P('#2E5A3E')); [c.drawCircle(x, 320, 6, P('#1E3E2A')) for x in range(1280, 1540, 40)]   # wide high-backed chair (top only)
        floor(c, 0, 840, 2800, '#6A4A3A', '#3E2A20', planks=True)
    def main(c):
        desk(c, 1000, 640, 1800, ('#7A4E32', '#5E3A24'))
        box(c, 300, 560, 640, 840, '#7A4E32', '#5E3A24'); c.drawRect(skia.Rect(290, 550, 650, 570), P('#9A6A44')); txt(c, 'WITNESS', 470, 700, 34, '#E6D2B0', BC)
        box(c, 2150, 520, 2650, 840, '#7A4E32', '#5E3A24'); c.drawRect(skia.Rect(2150, 380, 2650, 520), P('#CFE8F0', a=60)); [c.drawRect(skia.Rect(x, 380, x + 8, 520), P('#C9A84E')) for x in range(2150, 2660, 125)]
    def fore(c):
        for y in (960, 1060):
            box(c, 100, y - 60, 2700, y, '#6A4026', '#4A2C1A'); c.drawRect(skia.Rect(100, y - 100, 2700, y - 60), P('#2E5A3E'))
    return Place('courtroom', {'far': (.85, far, 2800), 'main': (1.0, main, 2800), 'fore': (1.3, fore, 2800)}, subject=(1400, 520))
COURTROOM = courtroom()
def court_paper(c, x=1400, surface=640):
    """The court record on a clipboard propped on the clerk's desk."""
    clipboard(c, x, surface, 360, 300, -3)
    c.save(); c.translate(x, surface); c.rotate(-3); paper.card(c, 0, -145, 320, 250, 0)
    paper.T(c, 'COURT RECORD', 160, 50, 28, paper.INK, align='center'); paper.T(c, 'Cost of the hack:', 30, 104, 22, paper.INK)
    paper.T(c, '$5,000,000', 160, 166, 42, LOSS, paper.F_TITLE, 'center'); paper.T(c, '+ thousands of staff hours', 160, 212, 20, paper.INK, align='center'); c.restore(); c.restore()

# ================================================================== P17 release-calendar wall + P18 kitchen table (401k) + P22 investor room
def calendar_wall():
    """Checklist: an office wall: a cork board on the wall with three wall-calendar pages pinned (FALL 2025, MAY 26 2026, NOV 19 2026),
    a wall clock, a desk edge with a mug in `fore`; red-pink circles and cross-outs drawn on the pages (live)."""
    def far(c):
        wall(c, 0, 2400, 900, '#3A2A5A', '#24183A'); c.drawRect(skia.Rect(300, 160, 2100, 760), P('#B88A55')); c.drawRect(skia.Rect(300, 160, 2100, 760), P('#6A4A2A', stroke=14))
        c.drawCircle(2250, 200, 80, P('#F4F1FA')); c.drawCircle(2250, 200, 80, P('#2A1E3E', stroke=8)); c.drawLine(2250, 200, 2250, 140, P('#2A1E3E', stroke=6)); c.drawLine(2250, 200, 2290, 220, P('#2A1E3E', stroke=6))
        floor(c, 0, 900, 2400, '#3A2A50', '#1E1430')
    def fore(c):
        c.drawRect(skia.Rect(0, 960, 2400, 990), P('#7A4E3A')); box(c, 0, 990, 2400, H, '#5E3A2A', '#3E2418')
        box(c, 1800, 880, 1880, 962, '#F4F1FA', '#C9C2D6', 10); c.drawArc(skia.Rect(1870, 900, 1910, 940), -90, 180, False, P('#C9C2D6', stroke=8))
    return Place('calendar', {'far': (.9, far, 2400), 'fore': (1.25, fore, 2400)}, subject=(1200, 460))
CALENDAR = calendar_wall()
def calendar_pages(c, t, state=3):
    """Pinned pages; state 1 = FALL 2025 circled, 2 = crossed + MAY 26 2026 circled, 3 = both crossed + NOV 19 2026 circled."""
    for i, (mon, day, dow) in enumerate((('FALL 2025', '?', 'PLANNED'), ('MAY', '26', '2026'), ('NOVEMBER', '19', '2026'))):
        x = 620 + i * 580; paper.calendar_page(c, x, 460, rot=(-3, 2, -1)[i], mon=mon, day=day, dow=dow)
        if state > i: ov = skia.Path(); ov.addOval(skia.Rect(x - 170, 380, x + 170, 600)); neon_path(c, ov, PINK, 4)
        if state > i + 1:
            p = skia.Path(); p.moveTo(x - 160, 330); p.lineTo(x + 160, 640); p.moveTo(x + 160, 330); p.lineTo(x - 160, 640); c.drawPath(p, P(LOSS, stroke=14))

def kitchen():
    """Checklist: a kitchen at night: cabinets + counter + fridge on the back wall, a pendant lamp over the table, a phone propped on the
    table showing the stock line, the 401(k) statement and a coffee mug on the table (table edge in `fore`), a window to the night."""
    def far(c):
        wall(c, 0, 2400, 760, '#3E2A6E', '#2A1A4E'); window(c, 1600, 140, 2100, 520, city_view('night', 81), bars=(2, 2))
        box(c, 200, 120, 1300, 360, '#E6DCF4', '#C9BFE0', 6); [c.drawRect(skia.Rect(x, 120, x + 4, 360), P('#9A8EBA')) for x in range(475, 1300, 275)]
        box(c, 200, 520, 1300, 760, '#E6DCF4', '#C9BFE0', 6); c.drawRect(skia.Rect(190, 500, 1310, 524), P('#5A4E7A'))
        box(c, 1350, 160, 1560, 760, '#F4F1FA', '#D8D2E6', 14); c.drawRect(skia.Rect(1520, 300, 1530, 420), P('#9A8EBA'))
        floor(c, 0, 760, 2400, '#5A3E6E', '#2E1E40', tiles=True)
        c.drawLine(1100, 0, 1100, 300, P('#3A2E50', stroke=4)); c.drawPath(poly([(1000, 380), (1200, 380), (1150, 300), (1050, 300)]), P('#FFE7B0')); glow(c, 1100, 420, 380, YEL_G, 90)
    def fore(c):
        c.drawRect(skia.Rect(300, 820, 2100, 850), P('#C9A07A')); box(c, 300, 850, 2100, H, '#A07A56', '#7A5636')
        box(c, 1700, 730, 1790, 822, '#FF2E88', '#C81E68', 10); c.drawArc(skia.Rect(1780, 750, 1830, 800), -90, 180, False, P('#C81E68', stroke=9))
    return Place('kitchen', {'far': (.85, far, 2400), 'fore': (1.25, fore, 2400)}, subject=(1150, 560))
KITCHEN = kitchen()
def k401(c, x=900, y=800, dip=True):
    paper.card(c, x, y, 460, 300, -2); paper.T(c, '401(k) STATEMENT', 230, 54, 32, paper.INK, paper.F_TITLE, 'center')
    paper.T(c, 'S&P 500 INDEX FUND', 230, 100, 24, paper.INK, align='center')
    pts = [(40 + k * 19, 220 - k * 3 - (14 if dip and k == 19 else 0)) for k in range(21)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    c.drawPath(p, P(paper.BLUE, stroke=5)); c.drawCircle(*pts[-1], 8, P(LOSS)); c.restore()

def investor_room():
    """Checklist: a corporate meeting room at night in New York: long table with chairs on both sides, a big wall screen (forecast bars),
    the Take-Two wordmark on the side wall, glass wall with the NYC skyline, water bottles + notepads on the table (table in `fore`)."""
    def view(c):
        sky(c, 0, 0, 2800, 1080, 'night', sun=(2200, 160, 40), seed=91); rnd = random.Random(9); x = 0
        while x < 2800:
            bw = rnd.uniform(80, 180); bh = rnd.uniform(300, 900); c.drawRect(skia.Rect(x, 1080 - bh, x + bw, 1080), P('#1E0B3A'))
            for wy in range(int(1080 - bh + 16), 1070, 22):
                for wx in range(int(x + 8), int(x + bw - 10), 18):
                    if rnd.random() < .3: c.drawRect(skia.Rect(wx, wy, wx + 9, wy + 10), P('#FFD58A', a=200))
            x += bw + 8
    def far(c):
        window(c, 0, 0, 2800, 760, view, frame='#14101E', bars=(6, 1)); c.drawRect(skia.Rect(0, 740, 2800, 760), P('#14101E'))
        c.drawRect(skia.Rect(750, 60, 2050, 560), P('#0B0614')); floor(c, 0, 760, 2800, '#2A2040', '#14101E')
    def main(c):
        for x in range(500, 2400, 260): chair_back(c, x, 760, 150, '#1E1830')
    def fore(c):
        c.drawPath(poly([(300, 860), (2500, 860), (2700, 1000), (100, 1000)]), P('#3A2E50')); box(c, 100, 1000, 2700, H, '#24183A', '#14101E')
        for x in range(500, 2400, 420): c.drawRect(skia.Rect(x, 870, x + 120, 900), P('#F4F1FA')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + 160, 800, x + 190, 880), 8, 8), P('#9EE8FF', a=200))
    return Place('investor', {'far': (.85, far, 2800), 'main': (1.0, main, 2800), 'fore': (1.25, fore, 2800)}, subject=(1400, 380))
INVESTOR = investor_room()
INVESTOR_SCREEN = (770, 80, 2030, 540)

# ================================================================== P21 hacker room (no person)
HACK_X = (720, 1100, 1480)
def hacker_room():
    """Checklist: a dark bedroom-office: desk with three monitors on stands, RGB keyboard + mouse, energy-drink cans, a hoodie draped over
    the empty gaming chair, a tower PC glowing under the desk, a window with blinds (night), posters; no person in it."""
    def far(c):
        wall(c, 0, 2400, 820, '#160A2A', '#0B0614'); window(c, 1800, 140, 2200, 520, city_view('night', 101), bars=(1, 1))
        for y in range(150, 520, 26): c.drawRect(skia.Rect(1800, y, 2200, y + 12), P('#2A1E3E', a=220))
        c.drawRect(skia.Rect(200, 160, 460, 520), P('#24103F')); neon_text(c, '404', 330, 380, 110, MINT, AL)
        floor(c, 0, 820, 2400, '#1E1430', '#0B0614')
    def main(c):
        desk(c, 500, 640, 1700, ('#1E1830', '#100C1A')); box(c, 1450, 650, 1620, 880, '#14101E', '#0B0712', 8); glow(c, 1535, 760, 120, VIOLET, 120)
        for x in HACK_X: monitor(c, x, 640, 360)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(900, 610, 1300, 636), 6, 6), P('#2A1E3E')); [c.drawRect(skia.Rect(910 + k * 26, 614, 930 + k * 26, 632), P((PINK, CYAN, VIOLET, MINT)[k % 4], a=200)) for k in range(15)]
        for x in (620, 660): box(c, x, 560, x + 34, 640, MINT, '#1E9E80', 6)
        chair_back(c, 1100, 700, 200, '#2A1E3E'); c.drawPath(poly([(1000, 520), (1200, 520), (1230, 640), (970, 640)]), P('#3A2E50'))   # hoodie on the chair back
    return Place('hacker', {'far': (.85, far, 2400), 'main': (1.0, main, 2400)}, subject=(1100, 450))
HACKER = hacker_room()
HACK_SCREENS = [(x - 170, 640 - 50 - 360 * .58, x + 170, 570) for x in HACK_X]   # the three monitor screens (main layer)

# ================================================================== used-games bin (store prop) + edition screen
def used_bin(c, x=1300, base=980, w=520, drop_u=1.0):
    """PRE-OWNED bin: wire basket on legs full of old GTA V cases; the GTA VI case drops in (drop_u) and opens: empty."""
    c.drawRect(skia.Rect(x - w / 2, base - 300, x + w / 2, base - 40), P('#3A2E50', a=120))
    for k in range(12): c.drawLine(x - w / 2 + k * w / 11, base - 300, x - w / 2 + k * w / 11, base - 40, P('#9A8EBA', stroke=3))
    for k in range(5): c.drawLine(x - w / 2, base - 300 + k * 65, x + w / 2, base - 300 + k * 65, P('#9A8EBA', stroke=3))
    for k in range(6): old_box(c, x - w * .35 + k * w * .14, base - 140 - (k % 2) * 30, 80, 'V', rot=(k - 3) * .12)
    for dx in (-w / 2 + 20, w / 2 - 20): c.drawRect(skia.Rect(x + dx - 6, base - 40, x + dx + 6, base), P('#9A8EBA'))
    shadow(c, x, base, w * .6, 80); tag(c, 'PRE-OWNED', x, base - 330, 40, CYAN)
    if drop_u > 0: gta_box(c, x + 40, lerp(base - 700, base - 200, ease(drop_u)), 120, .2, 'open' if drop_u >= 1 else 'closed', 'blank')
def scr_editions(c, r_, t, fill=.82):
    screen_bg(c, r_); x0, y0, x1, y1 = r_; w_ = x1 - x0; k = min(w_ / 900, (y1 - y0) / 500)
    for i, (nm, pr, v) in enumerate((('STANDARD', '$79.99', 1 - fill), ('ULTIMATE', '$99.99', fill))):
        cx = x0 + w_ * (.25 + .5 * i); txt(c, nm, cx, y0 + 70 * k, 48 * k, WHITE, AL); txt(c, pr, cx, y0 + 125 * k, 44 * k, YEL, AL)
        bh = (y1 - y0 - 230 * k) * v; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - w_ * .14, y1 - 30 * k - bh, cx + w_ * .14, y1 - 30 * k), 10, 10), P(PINK if i else VIOLET))
        if fill >= .8: txt(c, ('<20%', '80%+')[i], cx, y1 - 44 * k - bh, 48 * k, WHITE, AL)   # source: "more than eight in ten" (no exact figure)

ALL = {'living': LIVING, 'warehouse': WAREHOUSE, 'cinema': CINEMA, 'store2013': STORE2013, 'consoles': CONSOLES, 'release_row': RELEASE_ROW,
       'budget': BUDGET, 'arena': ARENA, 'dundee': DUNDEE, 'loft': LOFT, 'billboards': BILLBOARDS, 'studio': STUDIO, 'studio_fired': STUDIO_FIRED,
       'courtroom': COURTROOM, 'calendar': CALENDAR, 'kitchen': KITCHEN, 'investor': INVESTOR, 'hacker': HACKER}
def phone_stand(c, x, surface, w, screen=None, t=0.0):
    """Phone upright in a small desk stand resting on the surface."""
    h_ = w * 2.05; c.drawPath(poly([(x - w * .5, surface), (x + w * .5, surface), (x + w * .3, surface - w * .25), (x - w * .3, surface - w * .25)]), P('#2A1E3E'))
    shadow(c, x, surface, w * .7, 80); phone(c, x, surface - w * .2 - h_ / 2, w, screen, t, rot=-.06)

def paper_flat(c, x, surface, w, title=None):
    """A sheet lying FLAT on a table (perspective trapezoid, grey text lines); the readable version is the close-up insert."""
    d = w * .22; pts = [(x - w * .42, surface + 6), (x + w * .42, surface + 6), (x + w * .5, surface + 6 + d), (x - w * .5, surface + 6 + d)]
    c.drawPath(poly([(a + 6, b + 8) for a, b in pts]), P('#000000', a=60, blur=6)); c.drawPath(poly(pts), P('#FFFFFF'))
    for k in range(4): yy = surface + 6 + d * (.2 + k * .2); c.drawLine(x - w * (.38 + k * .02), yy, x + w * (.2 + k * .03), yy, P('#BFC6D6', stroke=3))
