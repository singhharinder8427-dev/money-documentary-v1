"""Small story props for "Who's Still Lending America $40 Trillion?" (flat-vector look). All draw at (x, y) with scale s and
progress values 0..1 so shots can animate them on the right word."""
import math, sys, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import R, P, hx, poly, rr, rect, text, font, grad, shadow, envelope, receipt, water_tower, revolving_door, us_flag
from engine.kit import ease, ease_out, lerp, K
from engine.core import BRASS, BRASS_OLD, GOLD, LAMP_WARM, OBJ_AMBER_B8892E, WARM_YELLOW  # theme colours (owner, 4 Dec 2026)
W, H = 1920, 1080
FB = 'BarlowCondensed-Bold.ttf'; FA = 'AlfaSlabOne-Regular.ttf'

def desk_top(c):
    """Top-down wooden desk (flat-vector) - background for envelope / document beats."""
    r = R(c, 'vector'); grad(c, skia.Rect(0, 0, W, H), ['#9A6A44', '#6E4A2E'])
    for k in range(0, H, 90): c.drawLine(0, k + 20 * math.sin(k), W, k + 30, P('#7A4E30', stroke=3, a=110))
    r.glow(420, 260, 520, LAMP_WARM, 70); r.fill(rr(1480, 120, 1800, 360, 12), '#FBF8EE', '#E6E0CC', .8)
    for k in range(6): c.drawLine(1510, 170 + k * 30, 1760, 170 + k * 30, P('#9A9AAA', stroke=3))
    r.fill(skia.Path().addCircle(240, 880, 70), '#F3EEE2', depth=.8); c.drawCircle(240, 880, 52, P('#5A3A24'))
def flag(c, kind, x, y, w=180, t=0.0):
    h = w * .62; wv = 4 * math.sin(t * 4)
    c.save(); c.translate(x, y + wv * .2)
    if kind == 'us':
        for k in range(13): c.drawRect(skia.Rect(0, k * h / 13, w, (k + 1) * h / 13), P('#B22234' if k % 2 == 0 else '#FFFFFF'))
        c.drawRect(skia.Rect(0, 0, w * .42, h * .54), P('#3C3B6E'))
    elif kind == 'japan': c.drawRect(skia.Rect(0, 0, w, h), P('#FFFFFF')); c.drawCircle(w / 2, h / 2, h * .3, P('#BC002D'))
    elif kind == 'china':
        c.drawRect(skia.Rect(0, 0, w, h), P('#DE2910')); c.drawCircle(w * .17, h * .27, h * .13, P('#FFDE00'))
        for k in range(4): c.drawCircle(w * .33 + (k % 2) * w * .04, h * .1 + k * h * .1, h * .04, P('#FFDE00'))
    elif kind == 'russia':
        for k, col in enumerate(('#FFFFFF', '#0039A6', '#D52B1E')): c.drawRect(skia.Rect(0, k * h / 3, w, (k + 1) * h / 3), P(col))
    elif kind == 'uk':
        c.drawRect(skia.Rect(0, 0, w, h), P('#012169')); c.drawLine(0, 0, w, h, P('#FFFFFF', stroke=h * .2)); c.drawLine(w, 0, 0, h, P('#FFFFFF', stroke=h * .2))
        c.drawLine(0, 0, w, h, P('#C8102E', stroke=h * .07)); c.drawLine(w, 0, 0, h, P('#C8102E', stroke=h * .07))
        c.drawRect(skia.Rect(w * .42, 0, w * .58, h), P('#FFFFFF')); c.drawRect(skia.Rect(0, h * .37, w, h * .63), P('#FFFFFF'))
        c.drawRect(skia.Rect(w * .45, 0, w * .55, h), P('#C8102E')); c.drawRect(skia.Rect(0, h * .41, w, h * .59), P('#C8102E'))
    c.drawRect(skia.Rect(0, 0, w, h), P('#000000', stroke=2, a=80)); c.restore()
def stack(c, x, base, n, kind='BONDS', s=1.0, flag_kind=None):
    """A pile of Treasury IOU envelopes (n high) - a lender's holdings; shrink n to show selling."""
    r = R(c, 'vector'); shadow(c, x, base, 110 * s, 90)
    for k in range(int(n)): envelope(r, x + (k % 2) * 6 * s, base - 30 * s - k * 26 * s, 150 * s, kind)
    if flag_kind: flag(c, flag_kind, x + 100 * s, base - 80 * s, 90 * s)
def price_scale(c, x, y, s=1.0, tilt=0.0, new=1.0):
    """Balance beam: OLD 2% bond tag (left) vs NEW 5% tag (right); tilt 0..1 drops the old side."""
    r = R(c, 'vector'); a = math.radians(-14 * tilt)
    r.fill(poly([(x - 40 * s, y + 260 * s), (x + 40 * s, y + 260 * s), (x + 12 * s, y), (x - 12 * s, y)]), BRASS_OLD, '#8C6E14', .8)
    lx, ly = x - 300 * s * math.cos(a), y + 300 * s * math.sin(a); rx, ry = x + 300 * s * math.cos(a), y - 300 * s * math.sin(a)
    c.drawLine(lx, ly, rx, ry, P('#8C6E14', stroke=14 * s)); c.drawCircle(x, y, 18 * s, P(BRASS))
    for (px, py, txt, col, alpha) in ((lx, ly, 'OLD BOND  2%', '#9AA0B4', 1), (rx, ry, 'NEW BOND  5%', GOLD, new)):
        if alpha <= 0: continue
        c.drawLine(px, py, px, py + 80 * s, P('#5A4A2A', stroke=4 * s)); c.saveLayerAlpha(None, int(255 * alpha))
        r.fill(rr(px - 120 * s, py + 80 * s, px + 120 * s, py + 180 * s, 14 * s), '#FBF8EE', '#E6E0CC', .8)
        text(c, txt, px, py + 146 * s, font(FB, 44 * s), col if col != '#9AA0B4' else '#5A5E70', 'center'); c.restore()
def vault_door(c, x, y, s=1.0, lock=0.0, t=0.0):
    """Reserve vault with a Russia flag; lock 0..1 snaps a padlock shut (frozen reserves)."""
    r = R(c, 'vector'); r.fill(skia.Path().addCircle(x, y, 260 * s), '#6E7488', '#3E4458', 1.6); r.fill(skia.Path().addCircle(x, y, 200 * s), '#9AA0B4', '#5E6478', .6)
    for k in range(8): a = k * math.pi / 4 + t * .2; c.drawLine(x + 60 * s * math.cos(a), y + 60 * s * math.sin(a), x + 120 * s * math.cos(a), y + 120 * s * math.sin(a), P('#C9CFE0', stroke=14 * s))
    c.drawCircle(x, y, 50 * s, P('#C9CFE0')); flag(c, 'russia', x - 70 * s, y - 330 * s, 140 * s, t)
    if lock > 0:
        k = ease_out(lock); py = lerp(y - 420 * s, y + 40 * s, k)
        c.drawArc(skia.Rect(x - 60 * s, py - 70 * s, x + 60 * s, py + 50 * s), 180, 180, False, P(BRASS_OLD, stroke=18 * s))
        r.fill(rr(x - 80 * s, py - 10 * s, x + 80 * s, py + 110 * s, 14 * s), BRASS, OBJ_AMBER_B8892E, 1); c.drawCircle(x, py + 50 * s, 14 * s, P('#5A4A2A'))
def rate_dial(c, x, y, s=1.0, value=2.5, pin=1.0):
    """Gauge 0-6% with a needle; pin 0..1 hammers a nail through the needle at 2.5% (1942-1951 peg)."""
    r = R(c, 'vector'); r.fill(skia.Path().addCircle(x, y, 240 * s), '#E6DCC4', '#C4B494', 1.2); c.drawCircle(x, y, 240 * s, P('#5A4A2A', stroke=10 * s))
    for k in range(7):
        a = math.radians(-210 + k * 40); c.drawLine(x + 190 * s * math.cos(a), y + 190 * s * math.sin(a), x + 220 * s * math.cos(a), y + 220 * s * math.sin(a), P('#3A2E1A', stroke=6 * s))
        text(c, f'{k}%', x + 155 * s * math.cos(a), y + 155 * s * math.sin(a) + 14 * s, font(FB, 36 * s), '#3A2E1A', 'center')
    a = math.radians(-210 + value * 40); c.drawLine(x, y, x + 180 * s * math.cos(a), y + 180 * s * math.sin(a), P('#8C2F39', stroke=10 * s)); c.drawCircle(x, y, 18 * s, P('#3A2E1A'))
    if pin > 0:
        nx, ny = x + 120 * s * math.cos(a), y + 120 * s * math.sin(a) - 200 * s * (1 - ease_out(pin))
        c.drawLine(nx, ny - 60 * s, nx, ny + 10 * s, P('#7A7E8C', stroke=8 * s)); r.fill(rr(nx - 26 * s, ny - 72 * s, nx + 26 * s, ny - 58 * s, 4), '#5A5E70', depth=0)
def lever(c, x, y, s=1.0, pull=0.0, col=GOLD, label=''):
    r = R(c, 'vector'); r.fill(rr(x - 60 * s, y - 20 * s, x + 60 * s, y + 60 * s, 12 * s), '#3A3E50', '#22252F', 1)
    a = math.radians(lerp(-20, 30, ease_out(pull))); ex, ey = x + 260 * s * math.sin(a), y - 260 * s * math.cos(a)
    c.drawLine(x, y, ex, ey, P('#9AA0B4', stroke=18 * s)); r.fill(skia.Path().addCircle(ex, ey, 32 * s), col, col, .6)
    if label: text(c, label, x, y + 110 * s, font(FA, 34 * s), col, 'center')
def crane_lift(c, x, y, s=1.0, k=0.0):
    """Crane hook lifting a bundle of long BONDS back into the Treasury (buybacks)."""
    r = R(c, 'vector'); c.drawLine(x, y - 520 * s, x + 420 * s, y - 520 * s, P(WARM_YELLOW, stroke=16 * s)); c.drawLine(x, y - 520 * s, x, y + 200 * s, P(WARM_YELLOW, stroke=16 * s))
    hy = lerp(y + 120 * s, y - 360 * s, ease(k)); c.drawLine(x + 360 * s, y - 520 * s, x + 360 * s, hy, P('#2A2A33', stroke=4 * s))
    for j in range(3): envelope(r, x + 360 * s, hy + 60 * s + j * 28 * s, 130 * s, 'BONDS')
def check_cut(c, x, y, s=1.0, k=0.0):
    """Benefit check; k 0..1 cuts it so 78% stays (2026 Trustees: ~78% of OASI benefits payable after 2032)."""
    r = R(c, 'vector'); w, h = 520 * s, 220 * s; cut = x - w / 2 + w * .78
    r.fill(rr(x - w / 2, y - h / 2, cut, y + h / 2, 10 * s), '#E6F0E0', '#C4D4BC', .8)
    text(c, 'SOCIAL SECURITY', x - w / 2 + 24 * s, y - h / 2 + 50 * s, font(FB, 34 * s), '#2E5A3A'); text(c, '78%', x - 40 * s, y + 50 * s, font(FA, 80 * s), '#2E5A3A', 'center')
    off = 140 * s * ease_out(k); r.fill(rr(cut + off, y - h / 2 + 40 * s * k, x + w / 2 + off, y + h / 2 + 40 * s * k, 10 * s), '#E6F0E0', '#C4D4BC', .5)
    if k > 0: c.drawLine(cut, y - h / 2 - 20 * s, cut, y + h / 2 + 20 * s, P('#C0392B', stroke=4 * s))
def name_card(c, x, y, s=1.0, txt='', flip=1.0):
    r = R(c, 'vector'); sx = abs(math.cos(math.pi * (1 - ease(flip)) / 2 * 2)) if flip < 1 else 1.0
    c.save(); c.translate(x, y); c.scale(max(sx, .02), 1)
    r.fill(poly([(-200 * s, 40 * s), (200 * s, 40 * s), (180 * s, -60 * s), (-180 * s, -60 * s)]), '#FBF8EE', '#E6E0CC', .8)
    if flip > .5 and txt: text(c, txt, 0, 10 * s, font(FB, 46 * s), '#14213D', 'center')
    c.restore()
def piggy(c, x, y, s=1.0):
    r = R(c, 'vector'); r.fill(skia.Path().addOval(skia.Rect(x - 60 * s, y - 45 * s, x + 60 * s, y + 45 * s)), '#F4A6B8', '#C97A8E', .5)
    c.drawCircle(x + 46 * s, y - 14 * s, 5 * s, P('#3A2416')); r.fill(rr(x - 10 * s, y - 52 * s, x + 20 * s, y - 44 * s, 3), '#8E4A5E', depth=0)
    for k in (-30, 30): c.drawLine(x + k * s, y + 38 * s, x + k * s, y + 60 * s, P('#C97A8E', stroke=12 * s))
def thermometer(c, x, y, s=1.0, k=0.5, tag='GAS $4.29'):
    r = R(c, 'vector'); r.fill(rr(x - 26 * s, y - 300 * s, x + 26 * s, y, 26 * s), '#F3EEE2', '#C9C4BA', .8); r.fill(skia.Path().addCircle(x, y + 10 * s, 46 * s), '#C0392B', depth=.4)
    c.drawRect(skia.Rect(x - 12 * s, y - 280 * s * k, x + 12 * s, y), P('#C0392B'))
    r.fill(rr(x + 50 * s, y - 280 * s * k - 26 * s, x + 260 * s, y - 280 * s * k + 26 * s, 8 * s), '#FBF8EE', depth=.3); text(c, tag, x + 155 * s, y - 280 * s * k + 14 * s, font(FB, 36 * s), '#C0392B', 'center')
def gauge(c, x, y, s=1.0, v=0.5, label='RATES'):
    r = R(c, 'vector'); r.fill(skia.Path().addCircle(x, y, 140 * s), '#14183A', depth=1)
    for k in range(5): a = math.radians(-200 + k * 55); c.drawArc(skia.Rect(x - 120 * s, y - 120 * s, x + 120 * s, y + 120 * s), -200 + k * 55, 54, False, P(['#3EE07A', '#9ED24E', WARM_YELLOW, '#F37A2B', '#E0392B'][k], stroke=18 * s))
    a = math.radians(-200 + 275 * v); c.drawLine(x, y, x + 100 * s * math.cos(a), y + 100 * s * math.sin(a), P('#FFFFFF', stroke=8 * s)); c.drawCircle(x, y, 12 * s, P('#FFFFFF'))
    text(c, label, x, y + 80 * s, font(FB, 34 * s), '#FFFFFF', 'center')
def certificate(c, x, y, s=1.0, k=1.0):
    r = R(c, 'vector'); c.saveLayerAlpha(None, int(255 * min(1, k * 2)))
    r.fill(rr(x - 300 * s, y - 190 * s, x + 300 * s, y + 190 * s, 10 * s), '#FBF4DC', '#E6D8AE', 1); c.drawRect(skia.Rect(x - 280 * s, y - 170 * s, x + 280 * s, y + 170 * s), P(OBJ_AMBER_B8892E, stroke=5 * s))
    alphabet_logo(c, x - 22 * s, y - 138 * s, .48 * s, word=False); text(c, 'ALPHABET INC.', x, y - 64 * s, font(FA, 44 * s), '#3A2E1A', 'center'); text(c, '100-YEAR BOND', x, y + 0 * s, font(FB, 46 * s), '#3A2E1A', 'center')
    text(c, 'MATURES 2126', x, y + 110 * s, font(FA, 44 * s), '#C0392B', 'center'); c.restore()

def lectern(c, x, base, s=1.0):
    """Slim wooden lectern with a top shelf (podium for speeches) - leaves the speaker's chest and head visible."""
    r = R(c, 'vector'); r.fill(poly([(x - 70 * s, base - 200 * s), (x + 70 * s, base - 200 * s), (x + 55 * s, base), (x - 55 * s, base)]), '#7A4E30', '#4A2E1C', 1)
    r.fill(rr(x - 90 * s, base - 218 * s, x + 90 * s, base - 196 * s, 6 * s), '#8A5E3A', depth=.5)
    c.drawLine(x - 20 * s, base - 218 * s, x - 40 * s, base - 260 * s, P('#2A2A33', stroke=4 * s)); c.drawCircle(x - 42 * s, base - 264 * s, 7 * s, P('#1A1A22'))
def keys(c, x, y, s=1.0):
    """House keys on a ring."""
    c.drawCircle(x, y, 14 * s, P(BRASS_OLD, stroke=4 * s))
    for k, a in enumerate((-.5, .4)):
        ex, ey = x + 50 * s * math.cos(a), y + 50 * s * math.sin(a) + 20 * s; c.drawLine(x + 10 * s, y + 6 * s, ex, ey, P(BRASS, stroke=9 * s))
        for j in range(3): c.drawRect(skia.Rect(ex - 6 * s + j * 5 * s, ey, ex - 3 * s + j * 5 * s, ey + 8 * s), P(BRASS))

# ---------------- company marks (CLAUDE.md 3b: rough 2D versions drawn fresh in our flat style, real colours - most-cited
# values, no official hex published; owner-approved 2 Dec 2026, listed in sources.md)
SVB_LIGHT, SVB_DARK = '#00A1E4', '#005B7F'; ALPHABET_RED = '#ED1C24'; BNP_GREEN = '#008859'
def svb_logo(c, x, y, s=1.0, word=True):
    """Silicon Valley Bank: white right-pointing chevron in a two-blue square (+ wordmark)."""
    r = R(c, 'vector'); h = 90 * s
    r.fill(rr(x, y - h / 2, x + h, y + h / 2, 10 * s), SVB_DARK, SVB_DARK, .3); c.drawRect(skia.Rect(x + h * .12, y - h * .38, x + h * .88, y + h * .38), P(SVB_LIGHT))
    c.drawPath(poly([(x + h * .32, y - h * .28), (x + h * .7, y), (x + h * .32, y + h * .28), (x + h * .44, y)]), P('#FFFFFF'))
    if word: text(c, 'SVB', x + h * 1.2, y + 20 * s, font(FA, 56 * s), SVB_DARK, 'left')
def alphabet_logo(c, x, y, s=1.0, word=True):
    """Alphabet: red rounded 'A' mark (+ wordmark)."""
    r = R(c, 'vector'); h = 90 * s
    r.fill(rr(x, y - h / 2, x + h, y + h / 2, 22 * s), ALPHABET_RED, ALPHABET_RED, .3)
    c.drawPath(poly([(x + h * .5, y - h * .3), (x + h * .76, y + h * .3), (x + h * .62, y + h * .3), (x + h * .5, y - h * .02), (x + h * .38, y + h * .3), (x + h * .24, y + h * .3)]), P('#FFFFFF'))
    c.drawRect(skia.Rect(x + h * .38, y + h * .1, x + h * .62, y + h * .18), P('#FFFFFF'))
    if word: text(c, 'Alphabet', x + h * 1.2, y + 20 * s, font('BarlowCondensed-Bold.ttf', 64 * s), '#3A3A48', 'left')
def bnp_logo(c, x, y, s=1.0, word=True):
    """BNP Paribas: green square with four white stars rising like birds (+ wordmark)."""
    r = R(c, 'vector'); h = 90 * s
    r.fill(rr(x, y - h / 2, x + h, y + h / 2, 8 * s), BNP_GREEN, BNP_GREEN, .3)
    def star(cx, cy, rad):
        p = skia.Path()
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; q = rad if k % 2 == 0 else rad * .45
            (p.moveTo if k == 0 else p.lineTo)(cx + q * math.cos(a), cy + q * math.sin(a))
        p.close(); c.drawPath(p, P('#FFFFFF'))
    for k, (dx, dy, rad) in enumerate(((.22, .26, .07), (.4, .08, .09), (.58, -.12, .11), (.78, -.3, .13))): star(x + h * dx, y + h * dy, h * rad)
    if word: text(c, 'BNP PARIBAS', x + h * 1.2, y + 20 * s, font(FA, 48 * s), BNP_GREEN, 'left')
