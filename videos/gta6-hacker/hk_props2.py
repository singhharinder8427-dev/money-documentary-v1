"""Props batch 2 for the GTA 6 hacker video (R1-R13 of asset_plan.md). Paper props use engine/paper.py (LOCKED look, CLAUDE.md 3e);
objects are flat-vector (no ink outlines, soft gradients, contact shadows). Company marks are rough 2D versions in real colours (3b).
REAL SIZES (SCALE_REFERENCE.md, s=1 -> 3.3 px/cm; insert shots may show paper bigger, held or filling the frame):
  ransom note A4 28 cm | graphics card 27 cm long | phone 15 cm, SIM 2.5 cm | treasure chest 60 cm wide | badge 8.5 x 5.4 cm
  brass scales 50 cm tall | mini buildings = desk models 25 cm | stopwatch 6 cm (insert) | trophy 40 cm | time card 18 cm
  TV 55 inch = 122 cm wide on a 90 cm AV cart.
R1 ransom_note, gpu          R2 phones_row (SIMs fly out, NO SERVICE)     R3 btc_chest (full -> empty, CLAIMED tag)
R4 badge_roll (Nvidia staff badges spill out)                            R5 logos: samsung / microsoft / bt / revolut (+ ee / uber in
   hk_places3, nvidia in engine.props, rockstar in flat_gta)            R6 bill_card (Uber / Revolut / EE pieces for the bills board)
R7 scales (bills vs BORN 2005 card + medical folder)                     R8 mini_buildings (police / court / hospital, a coin drops in)
R9 stopwatch (0:00 -> 1:54)  R10 trophy  R11 clip_thumb (3 leaked-clip frames, generic drawings - no game footage)
R12 time_cards, tally_sheet, licence_diagram, diary_page                R13 trailer_cart (TV on a cart, 90,000,000 views counter)"""
import math, random, skia
from hk_lib import *                                             # noqa: F401,F403
from engine.paper import card, T, bars, round_stamp, stamp as pstamp, INK, GREY, CORAL, P as PP_, fill
from engine.props import nvidia_logo
from hk_props import FG, slam_stamp, MANILA, MANILA_D
from hk_places3 import ee_mark, uber_mark
BTC = '#F7931A'                 # bitcoin orange (the coin's own colour, a real object)
SAMSUNG = '#1428A0'             # Samsung blue (samsung.com brand identity page)
BT_PURPLE = '#6400AA'           # BT Purple (bt.com design guidelines)
MS = ('#F25022', '#7FBA00', '#00A4EF', '#FFB900')   # Microsoft squares (third-party palettes, consistent)
REVOLUT = '#191C1F'             # Revolut near-black (third-party; Revolut's own guide shows a neutral core palette)

# ------------------------------------------------------------------ R5 rough company marks
def samsung_mark(c, x, y, h, on_dark=False):
    """rough Samsung wordmark: bold wide blue SAMSUNG."""
    text(c, 'SAMSUNG', x, y + h * .36, h, '#FFFFFF' if on_dark else SAMSUNG, F_TITLE, 'center')
def ms_mark(c, x, y, h, word=True, on_dark=False):
    """rough Microsoft mark: four squares (red, green, blue, yellow) + the name in grey."""
    q = h * .46; gap = h * .08
    for i, colr in enumerate(MS):
        qx = x - h * 1.6 + (i % 2) * (q + gap); qy = y - h / 2 + (i // 2) * (q + gap); c.drawRect(skia.Rect(qx, qy, qx + q, qy + q), fp(colr))
    if word: text(c, 'Microsoft', x - h * .45, y + h * .22, h * .56, '#FFFFFF' if on_dark else '#737373', F_LABEL)
def bt_mark(c, x, y, h):
    """rough BT mark: a purple circle with BT in white."""
    c.drawCircle(x, y, h / 2, fp(BT_PURPLE)); text(c, 'BT', x, y + h * .17, h * .46, '#FFFFFF', F_TITLE, 'center')
def revolut_mark(c, x, y, h, word=True):
    """rough Revolut mark: a near-black rounded square with a white R, + the name."""
    rrect(c, x - h / 2, y - h / 2, x + h / 2, y + h / 2, h * .24, fp(REVOLUT)); text(c, 'R', x, y + h * .3, h * .8, '#FFFFFF', F_TITLE, 'center')
    if word: text(c, 'Revolut', x + h * .7, y + h * .2, h * .56, REVOLUT, F_TITLE)
def logo_strip(c, x, y, h, names, u=1.0):
    """the crew's targets (n011): marks pop in one by one on white chips. names from samsung / microsoft / nvidia / bt / ee / uber / revolut."""
    fns = dict(samsung=lambda c, x, y: samsung_mark(c, x, y, h * .24), microsoft=lambda c, x, y: ms_mark(c, x + h * .02, y, h * .3),
               nvidia=lambda c, x, y: (nvidia_logo(c, x - h * .5, y, h / 330, word=False), text(c, 'NVIDIA', x + h * .3, y + h * .09, h * .24, '#111111', F_TITLE, 'center')), bt=lambda c, x, y: bt_mark(c, x, y, h * .6),
               ee=lambda c, x, y: ee_mark(c, x, y, h * .34), uber=lambda c, x, y: (rrect(c, x - h * .7, y - h * .32, x + h * .7, y + h * .32, 12, fp('#000000')), uber_mark(c, x, y, h * .36)),
               revolut=lambda c, x, y: revolut_mark(c, x - h * .5, y, h * .4))
    wch = h * 1.9
    for i, n in enumerate(names):
        k = clamp(u * len(names) - i)
        if k <= 0: continue
        cx_ = x + (i - (len(names) - 1) / 2) * (wch + h * .2); sc = ease_out(k)
        c.save(); c.translate(cx_, y); c.scale(sc, sc)
        shadow(c, -wch / 2 + 6, -h / 2 + 8, wch / 2 + 6, h / 2 + 8, 110, 12); rrect(c, -wch / 2, -h / 2, wch / 2, h / 2, 18, fp('#FFFFFF'))
        fns[n](c, 0, 0); c.restore()

# ------------------------------------------------------------------ R1 ransom note + graphics card
def ransom_note(c, x, y, w=520, rot=-4, demand='$4,000,000', to='TO: BT / EE', u=1.0):
    """typed demand on paper. u 0..1 types the lines in."""
    h = w * 1.3; card(c, x, y, w, h, rot)
    T(c, to, w * .08, h * .1, w * .055, GREY, F_TYPE); T(c, 'PAY US', w * .08, h * .24, w * .1, INK, F_TITLE)
    n = int(clamp(u * 1.6) * 4); bars(c, w * .08, h * .32, w * .9, n, h=w * .02, seed=4)
    if u > .6: T(c, demand, w * .5, h * .72, w * .13, CORAL, F_TITLE, 'center')
    T(c, 'OR ELSE.', w * .08, h * .88, w * .06, INK, F_TYPE); c.restore()
def gpu(c, x, y, w=420, rot=0, lock=0.0):
    """a graphics card (27 cm): black shroud, two fans, gold PCIe contacts, a small green Nvidia-style mark; lock 0..1 = a padlock
    snaps open over it (the crew demanded the mining limit be removed, n020)."""
    c.save(); c.translate(x, y); c.rotate(rot); h = w * .38
    shadow(c, -w / 2 + 8, -h / 2 + 10, w / 2 + 8, h / 2 + 14, 120, 12)
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 14, sp(linear(0, -h / 2, 0, h / 2, [col('#3A3E48'), col('#16181E')])))
    for k in (-1, 1):
        cx_ = k * w * .22; c.drawCircle(cx_, 0, h * .38, fp('#0E0F14'))
        for a in range(7): c.drawLine(cx_, 0, cx_ + h * .34 * math.cos(a * .9), h * .34 * math.sin(a * .9), kit.ink(h * .06, '#2A2D36'))
        c.drawCircle(cx_, 0, h * .1, fp('#3A3E48'))
    c.drawRect(skia.Rect(-w * .3, h / 2, w * .2, h / 2 + h * .1), fp('#2A6A3A'))
    for k in range(18): c.drawRect(skia.Rect(-w * .29 + k * w * .027, h / 2 + h * .02, -w * .29 + k * w * .027 + w * .016, h / 2 + h * .1), fp('#E8B23A'))
    nvidia_logo(c, 0, -h * .35, w / 2400, word=False)
    if lock > 0:
        k = ease_out(lock); c.translate(w * .38, -h * .1)
        rrect(c, -h * .22, -h * .05, h * .22, h * .3, 6, fp('#E8B23A')); c.drawArc(skia.Rect(-h * .14, -h * .3 - h * .14 * k, h * .14, h * .02 - h * .14 * k), 180, 180, False, kit.ink(h * .06, '#9AA0AE'))
    c.restore()

# ------------------------------------------------------------------ R2 hijacked phones
def phones_row(c, x, y, n=5, w=110, hijack=0.0, t=0.0):
    """n phones standing in a row (15 cm). hijack 0..1: one by one each SIM card pops out and flies right, the screen goes NO SERVICE."""
    for i in range(n):
        px = x + (i - (n - 1) / 2) * w * 1.35; k = clamp(hijack * n - i); ph = w * 2.05
        shadow(c, px - w / 2 + 4, y - ph + 8, px + w / 2 + 4, y + 8, 110, 10); contact(c, px, y, w * .6)
        rrect(c, px - w / 2, y - ph, px + w / 2, y, w * .14, fp('#16181E'))
        if k < .5: g(c, px - w * .42, y - ph * .94, px + w * .42, y - ph * .06, '#3A6AD0', '#1E3A8A', r=w * .08); text(c, '12:04', px, y - ph * .7, w * .2, '#FFFFFF', F_LABEL, 'center')
        else:
            g(c, px - w * .42, y - ph * .94, px + w * .42, y - ph * .06, '#2A2D3A', '#15161E', r=w * .08)
            text(c, 'NO', px, y - ph * .56, w * .2, CORAL, F_TITLE, 'center'); text(c, 'SERVICE', px, y - ph * .44, w * .15, CORAL, F_TITLE, 'center')
        if k > 0:                                                                       # the SIM flies out to the right
            f = ease_out(k); sx = px + w * .5 + f * w * 2.6; sy = y - ph * .5 - math.sin(f * math.pi) * w * 1.2
            if f < .98:
                c.save(); c.translate(sx, sy); c.rotate(f * 300)
                c.drawPath(path([(-w * .14, -w * .1), (w * .08, -w * .1), (w * .14, -w * .04), (w * .14, w * .1), (-w * .14, w * .1)]), fp('#F4F4F4'))
                c.drawRect(skia.Rect(-w * .07, -w * .05, w * .05, w * .06), fp('#E8B23A')); c.restore()

# ------------------------------------------------------------------ R3 bitcoin chest
def _coin(c, x, y, r, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawCircle(0, 0, r, sp(linear(0, -r, 0, r, [col('#FFC24A'), col(BTC)]))); c.drawCircle(0, 0, r * .8, kit.ink(r * .08, '#FFFFFF', 120))
    text(c, 'B', 0, r * .36, r * 1.0, '#FFFFFF', F_TITLE, 'center'); c.drawLine(-r * .1, -r * .6, -r * .1, r * .6, kit.ink(r * .08, '#FFFFFF')); c.restore()
def btc_chest(c, x, y, w=420, fill_=1.0, lid=1.0, t=0.0):
    """a wooden treasure chest (60 cm) on the floor at (x, y = bottom). fill_ 1 = heaped with bitcoin, 0 = empty; lid 1 = open."""
    h = w * .55; contact(c, x, y, w * .6)
    if lid > 0:                                                                          # open lid tipped back: its inside + curved top
        lh = h * .75 * lid; g(c, x - w / 2, y - h - lh, x + w / 2, y - h, '#4A2C14', '#2A180C', r=w * .06)
        c.drawPath(path([(x - w / 2, y - h - lh + w * .05), (x - w * .3, y - h - lh - w * .06), (x + w * .3, y - h - lh - w * .06), (x + w / 2, y - h - lh + w * .05)]), fp('#8A5A34'))
        for k in (-1, 1): c.drawRect(skia.Rect(x + k * w * .38 - w * .02, y - h - lh - w * .04, x + k * w * .38 + w * .02, y - h), fp('#B8862A'))
    g(c, x - w / 2, y - h, x + w / 2, y - h + 14, '#3A2414', '#2A180C')                 # inside rim
    rnd = random.Random(3)
    for i in range(int(46 * fill_)):                                                     # the heap of coins
        a = rnd.uniform(0, 1); cx_ = x + (a - .5) * w * .86; cy = y - h - (1 - abs(a - .5) * 2) * h * .45 * fill_ + rnd.uniform(-6, 12)
        _coin(c, cx_, cy, w * .06, rnd.uniform(-.4, .4) * 57)
    if fill_ > .5: glow(c, x, y - h, w * .7, '#FFC24A', int(90 * fill_))
    g(c, x - w / 2, y - h, x + w / 2, y, '#8A5A34', '#5E3A1C', r=10)                     # front
    for k in range(1, 4): c.drawLine(x - w / 2, y - h + k * h / 4, x + w / 2, y - h + k * h / 4, kit.ink(2, '#4A2C14', 120))
    for k in (-1, 1): c.drawRect(skia.Rect(x + k * w * .38 - w * .02, y - h, x + k * w * .38 + w * .02, y), fp('#B8862A'))
    rrect(c, x - w * .05, y - h * .72, x + w * .05, y - h * .4, 4, fp('#E8B23A')); c.drawCircle(x, y - h * .58, w * .012, fp('#3A2414'))

# ------------------------------------------------------------------ R4 Nvidia staff badges
def badge(c, x, y, w=150, rot=0, i=0):
    """an employee ID badge (8.5 cm): white card, green top band with the rough Nvidia mark, a blank grey face, bars for the name."""
    h = w * .64; c.save(); c.translate(x, y); c.rotate(rot)
    shadow(c, -w / 2 + 4, -h / 2 + 6, w / 2 + 4, h / 2 + 8, 100, 6); rrect(c, -w / 2, -h / 2, w / 2, h / 2, 8, fp('#FFFFFF'))
    c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, -h / 2 + h * .26), fp('#76B900')); nvidia_logo(c, -w * .32, -h * .37, w / 1100, word=False)
    rrect(c, -w * .42, -h * .05, -w * .12, h * .4, 4, fp('#C9CED6')); c.drawCircle(-w * .27, h * .1, h * .1, fp('#9AA0AE'))
    bars(c, -w * .04, -h * .02, w * .42, 3, h=h * .07, gap=h * .14, seed=i); c.restore()
def badge_roll(c, x, y, u=1.0, n=14, w=140):
    """badges spilling out of a slot in a cascade (n019: logins of 71,000+ staff end up online)."""
    rnd = random.Random(8)
    for i in range(n):
        k = clamp(u * n * .8 - i * .8)
        if k <= 0: continue
        f = ease_out(k); bx = x + rnd.uniform(-1, 1) * w * 2.4 * f; by = y + f * w * (1.2 + rnd.uniform(0, 1.8)); badge(c, bx, by, w, rnd.uniform(-25, 25) * f, i)

# ------------------------------------------------------------------ R6 bills for the board
def bill_card(c, x, y, who='uber', w=440, rot=-2, u=1.0):
    """one bill on the board: the company's mark at the top + what it cost them. uber = $2.8M+ (orange, a loss), revolut = customers'
    data exposed, ee = numbers hijacked."""
    h = w * .78; card(c, x, y, w, h, rot)
    if who == 'uber': rrect(c, w * .08, h * .08, w * .42, h * .3, 10, fp('#000000')); uber_mark(c, w * .25, h * .19, h * .14)
    elif who == 'revolut': revolut_mark(c, w * .14, h * .19, h * .16)
    elif who == 'ee': ee_mark(c, w * .2, h * .19, h * .12)
    T(c, 'THE BILL', w * .92, h * .2, w * .05, GREY, F_TYPE, 'right'); c.drawLine(w * .08, h * .38, w * .92, h * .38, PP_(INK, stroke=2))
    big, sub = dict(uber=('$2.8M+', 'prosecutors say'), revolut=('DATA', "thousands of customers' exposed"), ee=('NUMBERS', 'hijacked from customers'))[who]
    if u > 0: T(c, big, w * .5, h * .66, w * .16, CORAL, F_TITLE, 'center')
    T(c, sub, w * .5, h * .84, w * .05, INK, F_TYPE, 'center'); c.restore()

# ------------------------------------------------------------------ R7 brass scales
def scales(c, x, y, h=520, tilt=0.0, left=None, right=None):
    """brass scales (50 cm) standing on a surface at (x, y = base). tilt -1..1 (+ = right pan down). left / right = fn(c, px, py)
    drawing what sits in each pan (bills / the BORN 2005 card + medical folder)."""
    contact(c, x, y, h * .3); g(c, x - h * .22, y - h * .06, x + h * .22, y, '#B8862A', '#8A6418', r=8)
    g(c, x - h * .03, y - h * .86, x + h * .03, y - h * .06, '#E8B23A', '#B8862A'); c.drawCircle(x, y - h * .88, h * .04, fp('#E8B23A'))
    a = tilt * .22; bx = math.cos(a) * h * .5; by = math.sin(a) * h * .5
    c.drawLine(x - bx, y - h * .86 - by, x + bx, y - h * .86 + by, kit.ink(h * .028, '#C9962E'))
    for side, fn in ((-1, left), (1, right)):
        px, py = x + side * bx, y - h * .86 + side * by
        for k in (-1, 1): c.drawLine(px, py, px + k * h * .16, py + h * .4, kit.ink(2, '#8A6418'))
        pan = py + h * .4
        if fn: fn(c, px, pan)
        c.drawPath(path([(px - h * .2, pan), (px + h * .2, pan), (px + h * .13, pan + h * .07), (px - h * .13, pan + h * .07)]), sp(linear(0, pan, 0, pan + h * .07, [col('#E8B23A'), col('#9A7020')])))
def bills_pile(c, px, py, n=4, w=160):
    for k in range(n): card(c, px + (k % 2) * 8 - 4, py - 16 - k * 22, w, w * .55, (k * 7) % 9 - 4); bars(c, w * .1, w * .12, w * .8, 2, h=8, gap=20, seed=k); c.restore()
def birth_card(c, px, py, w=170):
    shadow(c, px - w * .5, py - w * .78, px + w * .3, py - w * .1, 90, 6); g(c, px - w * .5, py - w * .78, px + w * .3, py - 4, MANILA, MANILA_D, r=6)   # medical folder
    T(c, 'MEDICAL', px - w * .1, py - w * .2, w * .1, '#6A4426', F_TITLE, 'center')
    card(c, px + w * .1, py - w * .55, w * .7, w * .44, 6); T(c, 'BORN', w * .35, w * .16, w * .09, GREY, F_TYPE, 'center'); T(c, '2005', w * .35, w * .36, w * .2, INK, F_TITLE, 'center'); c.restore()

# ------------------------------------------------------------------ R8 mini buildings
def mini_buildings(c, x, y, w=900, coin=(-1, -1, -1)):
    """three desk-model buildings (25 cm) side by side on a surface at y: POLICE (blue lamp), COURT (columns), HOSPITAL (H).
    coin[i] 0..1 = a gold coin drops through the roof slot of building i (who pays: the public, n081 / n115)."""
    for i, kind in enumerate(('police', 'court', 'hospital')):
        bx = x + (i - 1) * w / 3; bw = w * .26; bh = bw * .9; contact(c, bx, y, bw * .6)
        if kind == 'police':
            g(c, bx - bw / 2, y - bh, bx + bw / 2, y, '#4A5A86', '#34426A'); g(c, bx - bw * .55, y - bh - 14, bx + bw * .55, y - bh, '#2C3658', '#1E2848')
            rrect(c, bx - 18, y - bh - 60, bx + 18, y - bh - 14, 8, fp('#3C6BFF')); glow(c, bx, y - bh - 40, 80, '#3C6BFF', 90)
            text(c, 'POLICE', bx, y - bh * .7, bw * .14, '#FFFFFF', F_TITLE, 'center')
        elif kind == 'court':
            c.drawPath(path([(bx - bw * .6, y - bh), (bx, y - bh - bw * .3), (bx + bw * .6, y - bh)]), fp('#D8D2C2'))
            g(c, bx - bw / 2, y - bh, bx + bw / 2, y, '#EDE8DA', '#CFC8B4')
            for k in range(5): g(c, bx - bw * .42 + k * bw * .2, y - bh * .9, bx - bw * .34 + k * bw * .2, y - bh * .06, '#FFFFFF', '#DAD4C2')
            text(c, 'COURT', bx, y - bh - bw * .08, bw * .1, '#6A5A3A', F_TITLE, 'center')
        else:
            g(c, bx - bw / 2, y - bh * 1.1, bx + bw / 2, y, '#F4F5F8', '#D2D6DE')
            c.drawRect(skia.Rect(bx - bw * .08, y - bh * .95, bx + bw * .08, y - bh * .55), fp('#2A5BD7')); c.drawRect(skia.Rect(bx - bw * .2, y - bh * .83, bx + bw * .2, y - bh * .67), fp('#2A5BD7'))
            text(c, 'HOSPITAL', bx, y - bh * .05, bw * .12, '#2A5BD7', F_TITLE, 'center')
        for r_ in range(2 if kind == 'police' else 0):
            for k in range(3): c.drawRect(skia.Rect(bx - bw * .36 + k * bw * .26, y - bh * .48 + r_ * bh * .2, bx - bw * .2 + k * bw * .26, y - bh * .36 + r_ * bh * .2), fp('#FFD58A', 200))
        top = {'police': y - bh - 14, 'court': y - bh - bw * .3 + 10, 'hospital': y - bh * 1.1 + 6}[kind]   # the slot sits IN the roof
        c.drawRect(skia.Rect(bx - 22, top - 6, bx + 22, top), fp('#111111'))                       # coin slot in the roof
        if coin[i] >= 0:
            f = clamp(coin[i]); cy = top - 220 + 220 * ease(f)
            if f < 1: _coin_gold(c, bx, cy, 26)
def _coin_gold(c, x, y, r):
    c.drawCircle(x, y, r, sp(linear(0, y - r, 0, y + r, [col('#FFE38A'), col(GOLD)]))); text(c, '$', x, y + r * .36, r * 1.1, '#8A5A10', F_TITLE, 'center')

# ------------------------------------------------------------------ R9 stopwatch, R10 trophy
def stopwatch(c, x, y, r=220, secs=0.0):
    """chrome stopwatch (insert shot). secs counts up; the hand sweeps; the display reads m:ss."""
    shadow(c, x - r + 8, y - r + 12, x + r + 8, y + r + 16, 120, 16)
    g(c, x - 26, y - r - 70, x + 26, y - r - 10, '#D2D6DE', '#9AA0AE', r=8); g(c, x - 50, y - r - 96, x + 50, y - r - 66, '#E4E8EE', '#AEB4C0', r=12)
    c.drawCircle(x, y, r, sp(linear(0, y - r, 0, y + r, [col('#E4E8EE'), col('#9AA0AE')]))); c.drawCircle(x, y, r * .88, fp('#FFFDF7'))
    for k in range(60):
        a = k / 60 * 2 * math.pi - math.pi / 2; r0 = r * (.74 if k % 5 == 0 else .8)
        c.drawLine(x + r0 * math.cos(a), y + r0 * math.sin(a), x + r * .84 * math.cos(a), y + r * .84 * math.sin(a), kit.ink(4 if k % 5 == 0 else 2, INK))
    m, s_ = int(secs // 60), int(secs % 60); rrect(c, x - r * .32, y + r * .2, x + r * .32, y + r * .46, 10, fp('#1A1C24'))
    text(c, f'{m}:{s_:02d}', x, y + r * .42, r * .22, '#FFFFFF', F_TITLE, 'center')
    a = (secs % 60) / 60 * 2 * math.pi - math.pi / 2; c.drawLine(x, y, x + r * .7 * math.cos(a), y + r * .7 * math.sin(a), kit.ink(6, RED)); c.drawCircle(x, y, 12, fp(INK))
def trophy(c, x, y, h=420, u=1.0):
    """gold cup trophy (40 cm) on a dark base at (x, y = bottom), plaque BIGGEST LAUNCH; u scales it up."""
    s = ease_out(u); c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, h * .3)
    g(c, -h * .3, -h * .16, h * .3, 0, '#2A2C36', '#15161E', r=6); g(c, -h * .25, -h * .13, h * .25, -h * .04, '#E8B23A', '#B8862A', r=3)
    text(c, 'BIGGEST LAUNCH', 0, -h * .068, h * .036, '#2A1A08', F_TITLE, 'center')
    g(c, -h * .06, -h * .36, h * .06, -h * .16, '#FFD970', '#C9962E')
    c.drawPath(path([(-h * .3, -h), (h * .3, -h), (h * .22, -h * .55), (0, -h * .4), (-h * .22, -h * .55)]), sp(linear(-h * .3, 0, h * .3, 0, [col('#FFE38A'), col(GOLD), col('#B8862A')])))
    c.drawArc(skia.Rect(-h * .4, -h * .92, -h * .16, -h * .62), 90, 180, False, kit.ink(h * .035, '#E8B23A'))       # handles
    c.drawArc(skia.Rect(h * .16, -h * .92, h * .4, -h * .62), -90, 180, False, kit.ink(h * .035, '#E8B23A'))
    glow(c, 0, -h * .7, h * .6, '#FFE38A', 70); c.restore()

# ------------------------------------------------------------------ R11 leaked clip frames (generic, no game footage)
def clip_thumb(c, x, y, w=520, kind='diner', rot=0, t=0.0):
    """a shaky leaked-video frame in a player: 'diner' (two masked figures at a diner counter), 'lead' (a woman in a cap, side-on,
    silhouette), 'city' (a neon waterfront skyline with palms). Grainy, desaturated, a timecode, a play bar - clearly unfinished."""
    h = w * .5625; c.save(); c.translate(x, y); c.rotate(rot); x0, y0 = -w / 2, -h / 2
    shadow(c, x0 + 6, y0 + 8, -x0 + 6, -y0 + 10, 120, 10); c.drawRect(skia.Rect(x0 - 8, y0 - 8, -x0 + 8, -y0 + 30), fp('#0B0C12'))
    c.save(); c.clipRect(skia.Rect(x0, y0, -x0, -y0))
    if kind == 'diner':
        g(c, x0, y0, -x0, -y0, '#6A6E7E', '#3A3E4E'); g(c, x0, h * .05, -x0, -y0, '#8A6A5A', '#5A4436')
        for k in range(4): c.drawCircle(x0 + w * (.2 + k * .2), y0 + h * .2, h * .05, fp('#FFE9B8', 200))
        sil(c, x0 + w * .35, h * .3, h * .7, seed=1, a=230, arms_up=.6); sil(c, x0 + w * .65, h * .3, h * .66, seed=2, a=230)
    elif kind == 'lead':
        g(c, x0, y0, -x0, -y0, '#7A8A9E', '#4A5A6E')
        c.drawCircle(0, -h * .05, h * .2, fp('#1E1E28')); c.drawPath(path([(-h * .2, -h * .12), (-h * .16, -h * .3), (h * .2, -h * .3), (h * .36, -h * .2), (h * .18, -h * .18)]), fp('#1E1E28'))   # head + cap
        c.drawPath(path([(-h * .16, -h * .1), (-h * .36, h * .02), (-h * .3, h * .12), (-h * .12, h * .02)]), fp('#1E1E28'))   # ponytail
        c.drawPath(path([(-h * .34, h * .5), (-h * .26, h * .15), (h * .26, h * .15), (h * .34, h * .5)]), fp('#1E1E28'))
    else:
        g(c, x0, y0, -x0, -y0, '#3A2E6E', '#FF7A6A'); rnd = random.Random(6); bx = x0
        while bx < -x0:
            bw = rnd.uniform(.05, .1) * w; bh = rnd.uniform(.15, .45) * h; c.drawRect(skia.Rect(bx, h * .2 - bh, bx + bw, h * .2), fp('#1E1A3E')); bx += bw + 3
        c.drawRect(skia.Rect(x0, h * .2, -x0, -y0), fp('#2A5A8A')); c.drawLine(x0, h * .2, -x0, h * .2, kit.ink(3, '#FF4FA8'))
        for px in (x0 + w * .15, -x0 - w * .12):
            c.drawLine(px, -y0, px + 10, h * .0, kit.ink(6, '#111122'))
            for a in range(5): c.drawLine(px + 10, 0, px + 10 + h * .14 * math.cos(a * 1.25 + 3.4), h * .07 * math.sin(a * 1.25 + 3.4) - 6, kit.ink(5, '#111122'))
    rnd = random.Random(int(t * 12))
    for _ in range(160): c.drawCircle(rnd.uniform(x0, -x0), rnd.uniform(y0, -y0), 1.4, fp('#FFFFFF', 50))   # grain
    c.restore()
    c.drawRect(skia.Rect(x0, -y0 + 12, -x0, -y0 + 18), fp('#3A3E4E')); c.drawRect(skia.Rect(x0, -y0 + 12, x0 + w * .38, -y0 + 18), fp(RED))
    c.drawPath(path([(x0 + 6, -y0 + 6 + 16), (x0 + 6, -y0 + 6 + 16), (x0 + 6, -y0 + 6 + 16)]), fp('#FFFFFF'))
    text(c, '00:0' + str(4 + int(t) % 5), -x0 - 10, y0 + 30, h * .07, '#FFFFFF', F_LABEL, 'right'); c.restore()

# ------------------------------------------------------------------ R12 time cards, tally, licence diagram, diary
def time_cards(c, x, y, w=300, n=6, u=1.0):
    """a fanning stack of staff time cards (18 cm) - thousands of hours of staff time (n071)."""
    for i in range(int(clamp(u) * n)):
        card(c, x + i * 14, y - i * 10, w, w * .62, -8 + i * 3)
        T(c, 'TIME CARD', w * .08, w * .1, w * .06, INK, F_TITLE); T(c, 'HOURS', w * .62, w * .1, w * .045, GREY, F_TYPE)
        for r_ in range(5): c.drawLine(w * .08, w * (.18 + r_ * .08), w * .92, w * (.18 + r_ * .08), PP_('#D5DEEA', stroke=2)); T(c, str(8 + (i + r_) % 4), w * .86, w * (.24 + r_ * .08), w * .05, INK, F_TYPE, 'right')
        c.restore()
def tally_sheet(c, x, y, w=420, n=0, rot=2):
    """a pad of tally marks (days counted, n104): n marks in fives."""
    h = w * 1.2; card(c, x, y, w, h, rot, kind='lined'); T(c, 'DAYS COUNTED', w * .5, h * .1, w * .07, INK, F_TITLE, 'center')
    for i in range(n):
        grp, k = divmod(i, 5); gx = w * .12 + (grp % 5) * w * .16; gy = h * .2 + (grp // 5) * h * .14
        if k < 4: c.drawLine(gx + k * w * .025, gy, gx + k * w * .025, gy + h * .1, PP_(INK, stroke=4))
        else: c.drawLine(gx - w * .01, gy + h * .08, gx + w * .1, gy + h * .02, PP_(RED, stroke=4))
    c.restore()
def licence_diagram(c, x, y, w=900, u=1.0, back_u=-1.0):
    """two panels (n106): PRISON (bars) -> OUT ON LICENCE (a door + a rule list); back_u >= 0 draws the red arrow back inside."""
    h = w * .5; card(c, x, y, w, h, 0)
    for i, lbl in enumerate(('PRISON', 'OUT ON LICENCE')):
        px = w * (.27 + i * .46); T(c, lbl, px, h * .16, w * .045, INK, F_TITLE, 'center')
        if i == 0:
            g(c, px - w * .12, h * .24, px + w * .12, h * .82, '#5A5F70', '#3E4252', r=8)
            for k in range(6): c.drawRect(skia.Rect(px - w * .1 + k * w * .04, h * .24, px - w * .09 + k * w * .04, h * .82), fp('#C9CED6'))
        elif u > 0:
            g(c, px - w * .16, h * .24, px - w * .02, h * .82, '#7FA6C9', '#5A7AA8', r=6)
            for r_, ln in enumerate(('Report in', 'Obey rules', 'Break them...')): T(c, ln, px, h * (.36 + r_ * .14), w * .026, INK, F_TYPE)
    c.drawLine(w * .48, h * .5, w * .55, h * .5, PP_(INK, stroke=5)); c.drawPath(path([(w * .55, h * .44), (w * .58, h * .5), (w * .55, h * .56)]), PP_(INK))
    if back_u >= 0:
        f = ease(clamp(back_u)); sx, ex = w * .7, w * .27; mx = sx + (ex - sx) * f
        c.drawLine(sx, h * .9, mx, h * .9, PP_(RED, stroke=7))
        if f > .95: c.drawPath(path([(ex + 20, h * .84), (ex, h * .9), (ex + 20, h * .96)]), PP_(RED)); T(c, 'back inside', w * .48, h * .98, w * .03, RED, F_TYPE, 'center')
    c.restore()
def diary_page(c, x, y, w=440, mon='NOVEMBER', day='9', line='TRIAL STARTS', rot=-3, circle=1.0):
    """a court-diary page (n089): month, big day number, a typed entry; circle 0..1 draws a red ring round the day."""
    h = w * 1.15; card(c, x, y, w, h, rot); c.drawRect(skia.Rect(0, 0, w, h * .16), fp(RED)); T(c, mon, w * .5, h * .11, w * .08, '#FFFFFF', F_TITLE, 'center')
    T(c, day, w * .5, h * .52, w * .34, INK, F_TITLE, 'center'); T(c, line, w * .5, h * .74, w * .06, INK, F_TYPE, 'center')
    if circle > 0: c.drawArc(skia.Rect(w * .24, h * .22, w * .76, h * .6), -90, 360 * clamp(circle), False, PP_(RED, stroke=6))
    bars(c, w * .12, h * .82, w * .88, 2, h=8, gap=22, seed=2); c.restore()

# ------------------------------------------------------------------ R13 trailer on a cart
def trailer_cart(c, x, y, w=600, views=0, t=0.0, play=True):
    """a 55-inch TV (122 cm) on a rolling AV cart (90 cm) standing on the floor at (x, y). The screen shows our own sunset title card
    (FG.cover_art, no Rockstar footage) + a white view counter under it."""
    h = w * .5625; top = y - w * .74 - h                                           # cart height = .74 * w (90 / 122)
    contact(c, x, y, w * .5)
    for k in (-1, 1):
        c.drawLine(x + k * w * .3, y - 20, x + k * w * .3, y - w * .74, kit.ink(10, '#3A3F55'))
        c.drawCircle(x + k * w * .3, y - 10, 12, fp('#111318'))
    g(c, x - w * .36, y - w * .42, x + w * .36, y - w * .38, '#3A3F55', '#242838'); g(c, x - w * .36, y - w * .76, x + w * .36, y - w * .72, '#3A3F55', '#242838')
    shadow(c, x - w / 2 + 8, top + 10, x + w / 2 + 8, top + h + 14, 120, 12); g(c, x - w / 2 - 10, top - 10, x + w / 2 + 10, top + h + 10, '#15161E', '#0B0C12', r=8)
    FG.cover_art(c, x - w / 2, top, x + w / 2, top + h); glow(c, x, top + h / 2, w * .7, '#FF8A5A', 50)
    if play: c.drawRect(skia.Rect(x - w / 2, top + h - 8, x - w / 2 + w * ((t * .1) % 1), top + h - 2), fp(RED))
    rrect(c, x - w * .4, y - w * .72 + 14, x + w * .4, y - w * .72 + 14 + w * .12, 10, fp('#0B1230'))
    text(c, f'{int(views):,} VIEWS', x, y - w * .72 + 14 + w * .088, w * .07, '#FFFFFF', F_TITLE, 'center')
