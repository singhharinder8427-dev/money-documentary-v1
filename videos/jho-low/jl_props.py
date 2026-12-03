"""Jho Low video - new props (LOCKED by the owner 3 Dec 2026). Paper props use the LOCKED engine/paper.py helpers (CLAUDE.md 3e);
physical props are flat vector + soft shading, no ink outlines (3d). Every prop: fn(c, x, y, ..., k=anim 0..1) centred at (x, y).
Reused as-is (not redrawn): props_btc.jet / painting, widgets.cash_stack, anim.map_route / newspaper / phone_ring, paper.price_tag / stamp.
Company logos are rough 2D marks drawn fresh in code (3b); colours + checks in sources.md.
Preview: python videos/jho-low/jl_props.py -> previews/props_1.jpg, props_2.jpg"""
import sys, math, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import paper as PP
from engine.paper import card, T, bars, stamp, squiggle, INK, CORAL, BLUE, GREY, PAPER, YEL
from engine.core import F_TITLE, F_TYPE, F_LABEL
from engine.kit import FONT_HAND
from detailed import R, P, poly, rr, rect
GOLD, NAVY = '#FCA311', '#14213D'
GS_BLUE = '#6B96C3'      # Goldman Sachs logo blue (no official hex published; unofficial sources agree on ~#6B96C3, sources.md)
RG_RED = '#C8102E'       # Red Granite Pictures: red painted circle + red wordmark (avid.wiki description; shade approximate)

def _fit(txt, font, size, maxw):
    """QA fix (owner, 3 Dec 2026): shrink a font size so the text stays inside its box (like PHILADELPHIA on the passport)."""
    return min(size, size * maxw / skia.Font(font, size).measureText(txt))

def _at(c, x, y, s=1.0, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); return R(c, 'vector')
def _sh(c, w, y=0, a=90): c.drawOval(skia.Rect(-w, y - w * .1, w, y + w * .1), P('#05081A', blur=w * .1 + 4, a=a))
def my_flag(c, x, y, w=120):   # Malaysia flag (real colours), top-left at (x, y)
    import jl_sets; jl_sets.my_flag(c, x, y, w)

# ================================================================ METAPHOR 1: the movie (film reel + ticket)
def film_reel(c, x, y, s=1.0, spin=0.0, k=0.0):
    """Silver film reel with a strip unspooling to the right; spin = turns; k 0..1 = how much strip is out."""
    r = _at(c, x, y, s); _sh(c, 200, 230)
    r.fill(skia.Path().addCircle(0, 0, 210), '#C9CED8', '#8A92A4', 1.4); r.fill(skia.Path().addCircle(0, 0, 196), '#2A2E3A', depth=0)
    c.save(); c.rotate(spin * 360)
    for i in range(6):
        a = i * math.pi / 3; c.drawCircle(110 * math.cos(a), 110 * math.sin(a), 52, P('#DDE1EA'))
    c.restore()
    r.fill(skia.Path().addCircle(0, 0, 34), '#E6E9F0', '#A8AEBC', .3); c.drawCircle(0, 0, 12, P('#2A2E3A'))
    if k > 0:   # unspooled strip with 3 frames (story art goes inside the frames)
        L = 760 * k; c.drawRect(skia.Rect(180, 120, 180 + L, 250), P('#1E2230'))
        for xx in range(190, int(180 + L) - 10, 34):
            for yy in (128, 232): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(xx, yy, xx + 18, yy + 10), 3, 3), P('#F4EFE2'))
        for i in range(int(L // 240)): c.drawRect(skia.Rect(200 + i * 240, 146, 400 + i * 240, 224), P('#FFE6A8', a=230))
    c.restore()
def film_frame_border(c, x0, y0, x1, y1, a=255):
    """Motif: a film-strip border wrapped around any shot area (n022, n057)."""
    for (l, t, rr_, b) in ((x0 - 60, y0, x0, y1), (x1, y0, x1 + 60, y1)):
        c.drawRect(skia.Rect(l, t, rr_, b), P('#1E2230', a=a))
        for yy in range(int(t) + 14, int(b) - 20, 46): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l + 18, yy, l + 42, yy + 26), 4, 4), P('#F4EFE2', a=a))
def movie_ticket(c, x, y, rot=-6, flip=0.0):
    """Paper ticket; flip 0 = front ADMIT ONE, 1 = back (story stamps it). Horizontal squash for the flip."""
    sx = abs(math.cos(flip * math.pi)) or .02; back = flip > .5
    c.save(); c.translate(x, y); c.scale(sx, 1); card(c, 0, 0, 560, 250, rot, '#FFF4DA', '#F6E6BE', r=8)
    for yy in range(20, 240, 34): c.drawCircle(0, yy, 7, P('#E9D8AE')); c.drawCircle(560, yy, 7, P('#E9D8AE'))
    c.drawLine(420, 16, 420, 234, P(GREY, stroke=3))
    if not back:
        T(c, 'ADMIT ONE', 210, 92, 56, CORAL, F_TITLE, 'center'); T(c, 'WORLD PREMIERE', 210, 150, 34, INK, align='center'); T(c, 'DEC 2013 • NEW YORK', 210, 200, 28, GREY, F_TYPE, 'center')
        T(c, 'No 0001', 490, 140, 26, INK, F_TYPE, 'center')
    else: bars(c, 40, 60, 380, 5, seed=4)
    c.restore(); c.restore()

# ================================================================ METAPHOR 2: the fund (vault in jl_sets) + blueprint
def blueprint(c, x, y, rot=-2, k=1.0, loot=0.0):
    """Blueprint sheet on a desk. k 0..1 unrolls it; loot 0..1 morphs the plan drawings (plant, towers) into a reel, a yacht and a cake (n107)."""
    w_, h_ = 900 * max(.08, k), 560
    card(c, x, y, w_, h_, rot, '#2F6DB0', '#245A94', r=4)
    c.save(); c.clipRect(skia.Rect(0, 0, w_, h_))
    for gx in range(0, 900, 40): c.drawLine(gx, 0, gx, h_, P('#9FC4FF', stroke=1, a=60))
    for gy in range(0, h_, 40): c.drawLine(0, gy, 900, gy, P('#9FC4FF', stroke=1, a=60))
    ln = P('#EAF3FF', stroke=4, a=int(255 * (1 - loot)))
    c.drawRect(skia.Rect(80, 260, 300, 460), ln); c.drawRect(skia.Rect(120, 140, 160, 260), ln); c.drawRect(skia.Rect(200, 170, 240, 260), ln)   # power plant + stacks
    for i, h in enumerate((300, 360, 260)): c.drawRect(skia.Rect(400 + i * 120, 460 - h, 480 + i * 120, 460), ln)                          # office towers
    c.drawLine(60, 460, 840, 460, ln); T(c, '1MDB  MASTER PLAN', 450, 520, 34, '#EAF3FF', F_TYPE, 'center')
    if loot > 0:
        lp = P('#FFE6A8', stroke=5, a=int(255 * loot))
        c.drawCircle(190, 330, 110, lp); c.drawCircle(190, 330, 30, lp)                                                                  # reel
        hull = poly([(330, 400), (620, 400), (590, 450), (360, 450)]); c.drawPath(hull, lp); c.drawRect(skia.Rect(390, 350, 560, 400), lp)  # yacht
        for i, (w2, h2) in enumerate(((180, 70), (130, 60), (80, 50))): yb = 450 - i * 70; c.drawRect(skia.Rect(760 - w2 / 2, yb - h2, 760 + w2 / 2, yb), lp)   # cake
    c.restore(); c.restore()

# ================================================================ METAPHOR 3: the IOU / bonds
def big_iou(c, x, y, rot=2, w_=900, h_=480):
    """The country's IOU (n028): lined paper, Malaysia flag, '1MDB' debt; people hold its corners in the shot."""
    card(c, x, y, w_, h_, rot, kind='lined'); my_flag(c, w_ - 190, 26, 150)
    T(c, 'I.O.U.', w_ / 2, 170, 110, INK, FONT_HAND, 'center'); T(c, 'every dollar 1MDB borrows', w_ / 2, 260, 52, INK, FONT_HAND, 'center')
    T(c, '- Malaysia', w_ - 70, h_ - 50, 56, CORAL, FONT_HAND, 'right'); c.restore()
def bond_1mdb(c, x, y, rot=0, amount='$1.75 BILLION', due=False):
    """1MDB bond certificate (paper look of paper.bond_certificate). due=True adds the DUE stamp (n102)."""
    card(c, x, y, 680, 440, rot, '#FBF6E8', '#F3EAD2', r=4)
    for k, col in ((16, '#C9A45C'), (28, '#E2C98E')): c.drawRect(skia.Rect(k, k, 680 - k, 440 - k), P(col, stroke=4))
    T(c, '1MDB BOND', 340, 112, 60, INK, F_TITLE, 'center'); T(c, 'ARRANGED IN NEW YORK • PAYS THE BEARER', 340, 166, 26, GREY, align='center')
    T(c, amount, 340, 270, 76, BLUE, F_TITLE, 'center'); my_flag(c, 60, 330, 96); squiggle(c, 440, 370, 170)
    if due: stamp(c, 'DUE', 360, 230, CORAL, -14, 110)
    c.restore()
def bond_stack(c, x, base, n=8, top_amount='$6.5 BILLION', due=False):
    """Stack of bond certificates seen from the front-top; the top one readable (counter sits on it)."""
    for i in range(n): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 330 + (i % 2) * 6, base - i * 16 - 16, x + 330 + (i % 2) * 6, base - i * 16), 3, 3), P('#F3EAD2' if i % 2 else '#E8DCC0'))
    bond_1mdb(c, x, base - n * 16 - 200, 0, top_amount, due)

# ================================================================ METAPHOR 4: the yacht (drawn in jl_sets.superyacht) - price tag = paper.price_tag(old='$250M', new='$126M')

# ================================================================ casino
def chip_stack(c, x, base, n=10, col='#C8102E', s=1.0):
    r = _at(c, x, base, s); _sh(c, 64, 0, 70)
    for i in range(n):
        y = -i * 12; r.fill(skia.Path().addOval(skia.Rect(-60, y - 20, 60, y + 4)), col, depth=0)
        for k in range(6): a = k * math.pi / 3; c.drawRect(skia.Rect(-60 + 60 + 54 * math.cos(a) - 5, y - 10, 54 * math.cos(a) + 5, y - 2), P('#FFFFFF', a=200 if math.sin(a) > -.2 else 0))
    c.drawOval(skia.Rect(-60, -n * 12 - 20, 60, -n * 12 + 4), P(col)); c.drawOval(skia.Rect(-36, -n * 12 - 15, 36, -n * 12 - 1), P('#FFFFFF', stroke=3, a=200)); c.restore()
def chip_tower(c, x, base, s=1.0):   # dealer's "tower of chips" (n017)
    for i, (dx, col, n) in enumerate(((-130, '#C8102E', 14), (0, '#1B1B22', 18), (130, '#E6B54A', 12), (-65, '#2E5AA8', 8), (65, '#C8102E', 10))):
        chip_stack(c, x + dx * s, base + (40 if i > 2 else 0) * s, n, col, s)

# ================================================================ party
def cake(c, x, y, s=1.0, burst=0.0, t=0.0):
    """Giant 3-tier stage cake (n056). burst 0..1 opens the top tier + confetti; the performer is a generic silhouette added by the shot."""
    r = _at(c, x, y, s); _sh(c, 320, 0, 110)
    tiers = ((300, 170, '#FFF4E6', '#F1DCC4'), (220, 150, '#FFE8EF', '#F2C6D4'), (140, 130, '#FFF4E6', '#F1DCC4'))
    yb = 0
    for i, (hw, h, a, b) in enumerate(tiers):
        if i == 2 and burst > 0: c.save(); c.translate(0, -burst * 120); c.rotate(-burst * 20)
        r.fill(rr(-hw, yb - h, hw, yb, 14), a, b, .6)
        for k in range(int(-hw) + 20, int(hw) - 10, 38): c.drawCircle(k, yb - h + 8, 12, P('#FFFFFF'))                    # frosting drops
        c.drawRect(skia.Rect(-hw, yb - 46, hw, yb - 34), P(GOLD));
        if i == 2 and burst > 0: c.restore()
        yb -= h
    if burst > 0:
        r.glow(0, yb, 300, '#FFF3D0', int(160 * burst))
        for i in range(60):
            a = i * 2.39; d = 80 + (i * 37) % 420; px, py = math.cos(a) * d * burst, yb - abs(math.sin(a)) * d * burst * 1.2 + (t * 60) % 40
            c.save(); c.translate(px, py); c.rotate(i * 33 + t * 200); c.drawRect(skia.Rect(-7, -3, 7, 3), P(('#FCA311', '#FF5A8A', '#4FD6FF', '#FFFFFF', '#C07CFF')[i % 5])); c.restore()
    c.restore()
def party_invite(c, x, y, rot=4):   # the top bond peels off and becomes this (n053)
    card(c, x, y, 560, 380, rot, '#14213D', '#1E2A52', r=10); c.drawRect(skia.Rect(16, 16, 544, 364), P(GOLD, stroke=4))
    T(c, "YOU'RE INVITED", 280, 120, 52, GOLD, F_TITLE, 'center'); T(c, 'BIRTHDAY • LAS VEGAS', 280, 190, 36, '#FFFFFF', align='center'); T(c, 'NOV 2012', 280, 250, 32, '#FFE6A8', F_TYPE, 'center')
    T(c, 'dress code: gold', 280, 320, 40, '#FFE6A8', FONT_HAND, 'center'); c.restore()

# ================================================================ the money trail
def petrosaudi_sign(c, x, y, s=1.0):
    """Rough 2D PetroSaudi company sign (n034). Colours NOT verified (company defunct; see sources.md) - neutral oil-company navy + sand."""
    r = _at(c, x, y, s); _sh(c, 260, 160)
    for dx in (-200, 200): r.fill(rect(dx - 10, 0, dx + 10, 160), '#8A93A8', '#5E6678', .3)
    r.fill(rr(-260, -150, 260, 10, 12), '#F4EFE2', '#E2D8C2', .8)
    c.drawPath(poly([(-210, -40), (-170, -120), (-130, -40)]), P('#C99A2E')); c.drawCircle(-170, -66, 14, P('#14213D'))   # drop/flame mark
    T(c, 'PetroSaudi', 40, -70, 66, '#14213D', F_TITLE, 'center'); T(c, 'OIL & GAS', 40, -24, 30, '#6A6A74', align='center'); c.restore()
def oil_rig(c, x, base, s=1.0):
    r = _at(c, x, base, s); lp = P('#3A3E4A', stroke=8)
    for a, b in (((-120, 0), (-20, -520)), ((120, 0), (20, -520)), ((-90, -120), (90, -120)), ((-60, -260), (60, -260)), ((-38, -390), (38, -390)), ((-90, -120), (60, -260)), ((90, -120), (-60, -260)), ((-60, -260), (38, -390)), ((60, -260), (-38, -390))):
        c.drawLine(*a, *b, lp)
    r.fill(rect(-160, -10, 160, 10), '#5E6678', depth=.4); r.glow(0, -530, 30, '#FF6B5A', 200); c.restore()
def shell_mailbox(c, x, base, s=1.0, name='GOOD STAR'):
    """A lone mailbox = the whole 'company' (n037): name plate + a gold star sticker (dry joke)."""
    r = _at(c, x, base, s); _sh(c, 120, 0)
    r.fill(rect(-12, -260, 12, 0), '#5E6678', '#3E4458', .3)
    body = skia.Path(); body.moveTo(-120, -260); body.lineTo(-120, -380); body.quadTo(0, -470, 120, -380); body.lineTo(120, -260); body.close(); r.fill(body, '#3A4E8A', '#24346A', 1)
    r.fill(rr(-90, -350, 90, -300, 6), '#F4EFE2', depth=.2); T(c, name, 0, -316, 26, INK, F_TITLE, 'center')
    st = skia.Path()
    for k in range(10): a = -math.pi / 2 + k * math.pi / 5; rad = 34 if k % 2 == 0 else 14; (st.moveTo if k == 0 else st.lineTo)(70 + rad * math.cos(a), -410 + rad * math.sin(a))
    st.close(); c.drawPath(st, P(GOLD)); c.drawPath(st, P('#C98A10', stroke=2))
    r.fill(rect(120, -400, 132, -330), '#C8102E', depth=0); c.restore()
def name_plate(c, x, y, s=1.0, name='AABAR INVESTMENTS', flip=0.0, back='NOT THE FUND'):
    """Brass office name plate (n049). Two side by side = the look-alike; flip 0..1 turns one to show its back label."""
    sx = abs(math.cos(flip * math.pi)) or .02; r = _at(c, x, y, s); c.scale(sx, 1); _sh(c, 300, 110, 70)
    r.fill(rr(-300, -80, 300, 80, 10), '#E6C478', '#B8902E', 1); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-286, -66, 286, 66), 6, 6), P('#8A6A1E', stroke=3))
    if flip < .5: T(c, name, 0, 14, 36, '#3A2A10', F_TITLE, 'center')
    else: c.drawRect(skia.Rect(-286, -66, 286, 66), P('#F4EFE2')); T(c, 'OWNER:', 0, -12, 30, GREY, F_TYPE, 'center'); T(c, back, 0, 44, 50, CORAL, F_TITLE, 'center')
    c.restore()
def bank_tray(c, x, y, s=1.0, tip=0.0):
    """Teller cash tray that tips toward a pipe (n048); cash = widgets.cash_stack drawn by the shot inside it."""
    r = _at(c, x, y, s, tip * 25); r.fill(poly([(-220, -60), (220, -60), (190, 40), (-190, 40)]), '#9AA3B8', '#5E6678', 1); r.fill(rect(-200, -60, 200, -44), '#C9CFE0', depth=0); c.restore()
def money_pipe(c, x0, y0, x1, y1, flow=0.0):
    """A chunky pipe from (x0,y0) to (x1,y1) with gold $ packets sliding through it (flow = time)."""
    c.drawLine(x0, y0, x1, y1, P('#5E6678', stroke=70)); c.drawLine(x0, y0 - 14, x1, y1 - 14, P('#9AA3B8', stroke=10, a=160))
    L = math.hypot(x1 - x0, y1 - y0)
    for k in range(int(L // 160) + 1):
        f = ((k * 160 + flow * 220) % L) / L; px, py = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px - 26, py - 16, px + 26, py + 16), 6, 6), P(GOLD)); T(c, '$', px, py + 11, 28, NAVY, F_TITLE, 'center')

# ================================================================ things he bought / gave (gifts, jewelry, evidence)
def gift_box(c, x, base, s=1.0, col='#C8102E', open_=0.0):
    r = _at(c, x, base, s); _sh(c, 130, 0)
    r.fill(rect(-120, -200, 120, 0), col, '#7E0C1C' if col == '#C8102E' else '#1B2340', .8); c.drawRect(skia.Rect(-14, -200, 14, 0), P(GOLD))
    c.save(); c.translate(-130, -200); c.rotate(-open_ * 70); c.translate(130, 0)
    r.fill(rect(-130, -46, 130, 0), col, depth=.4); c.drawRect(skia.Rect(-14, -46, 14, 0), P(GOLD))
    for sg in (-1, 1): c.drawOval(skia.Rect(sg * 50 - 40, -86, sg * 50 + 40, -46), P(GOLD, stroke=12))
    c.restore()
    if open_ > .5: R(c, 'vector').glow(0, -220, 160, '#FFE6A8', int(200 * open_))
    c.restore()
def gold_statuette(c, x, base, s=1.0):
    """Generic gold award statuette on a black base (n063: 'an Oscar that once belonged to Marlon Brando'). Simplified figure, not a copy of the real design."""
    r = _at(c, x, base, s); _sh(c, 70, 0)
    r.fill(rect(-60, -60, 60, 0), '#1B1B22', '#0E0E14', .6); r.fill(rect(-40, -90, 40, -60), '#2A2A33', depth=0)
    fig = skia.Path(); fig.moveTo(-18, -90); fig.lineTo(-22, -260); fig.quadTo(-30, -300, -12, -320); fig.lineTo(12, -320); fig.quadTo(30, -300, 22, -260); fig.lineTo(18, -90); fig.close()
    r.fill(fig, '#F4D27A', '#B8862A', .4); c.drawCircle(0, -340, 22, P('#E6B54A')); r.glow(0, -240, 140, '#FFE6A8', 70); c.restore()
def jewelry_case(c, x, base, s=1.0, open_=1.0, t=0.0):
    """Velvet case; the diamond pendant sparkles when open (n065). Price tag = paper.price_tag next to it."""
    r = _at(c, x, base, s); _sh(c, 200, 0)
    r.fill(rr(-190, -110, 190, 0, 16), '#1E2A6E', '#121A46', 1); r.fill(rr(-160, -96, 160, -14, 10), '#F4EFE2', '#D8D2C2', 0)
    lid = 150 * open_ + 18; r.fill(rr(-190, -110 - lid, 190, -96, 16), '#24306A', '#1E2A6E', .4)
    if open_ > .3: r.fill(rr(-164, -96 - lid + 16, 164, -110, 10), '#F4EFE2', '#E2DCCC', 0)
    r.fill(rr(-190, -110, 190, 0, 16), '#1E2A6E', '#121A46', .6); r.fill(rr(-160, -96, 160, -14, 10), '#F4EFE2', '#D8D2C2', 0)
    if open_ > .3:
        c.drawPath(skia.Path().addArc(skia.Rect(-110, -96, 110, 40), 200, 140), P('#C9CFE0', stroke=3))
        d = poly([(0, -30), (-30, -60), (-18, -78), (18, -78), (30, -60)]); r.fill(d, '#DDF2FF', '#9AD0F0', 0); c.drawPath(d, P('#FFFFFF', stroke=2))
        for k in range(4): a = t * 3 + k * 1.6; R(c, 'vector').glow(18 * math.cos(a), -60 + 18 * math.sin(a), 16, '#FFFFFF', int(120 + 120 * abs(math.sin(t * 5 + k))))
    c.restore()
def handbag(c, x, base, s=1.0, col='#C8102E'):
    r = _at(c, x, base, s); c.drawArc(skia.Rect(-50, -170, 50, -80), 180, 180, False, P('#3A2A1E', stroke=10))
    r.fill(poly([(-80, -110), (80, -110), (96, 0), (-96, 0)]), col, None, .5); r.fill(rect(-80, -110, 80, -84), col, depth=0)
    c.drawRect(skia.Rect(-80, -88, 80, -84), P('#000000', a=60)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-16, -80, 16, -62), 4, 4), P('#E6B54A')); c.restore()
def handbag_row(c, x0, base, n=6, step=200, s=1.0):   # fills a raid-closet shelf (flat/jl_raid shelves at y 240/400/560/720)
    cols = ('#C8102E', '#1B1B22', '#E6B54A', '#F2E6D0', '#7E1C2E', '#2E5AA8', '#C9A97A', '#E86A9A')
    for i in range(n): handbag(c, x0 + i * step, base, s, cols[(i * 3 + int(x0)) % len(cols)])
def evidence_cart(c, x, base, s=1.0):
    """FBI evidence cart; the shot stacks boxes / the case on its top shelf (top surface at base - 260*s)."""
    r = _at(c, x, base, s); _sh(c, 260, 0)
    for yy in (-260, -110): r.fill(rect(-240, yy - 14, 240, yy), '#9AA3B8', '#6E7688', .6)
    for xx in (-230, 230): r.fill(rect(xx - 8, -274, xx + 8, -40), '#7A8296', depth=0)
    for xx in (-200, 200): c.drawCircle(xx, -22, 22, P('#2A2A33')); c.drawCircle(xx, -22, 8, P('#9AA3B8'))
    c.drawLine(240, -274, 290, -340, P('#7A8296', stroke=10)); r.fill(rr(-120, -100, 120, -56, 4), '#F4EFE2', depth=.2); T(c, 'EVIDENCE', 0, -68, 32, CORAL, F_TITLE, 'center'); c.restore()
def evidence_tag(c, x, y, rot=8, txt='SEIZED'):   # small paper tag (n082) - hangs on a string
    c.drawLine(x, y - 70, x, y - 30, P(GREY, stroke=3)); card(c, x, y, 200, 90, rot, '#FFF4DA', '#F6E6BE', r=6)
    c.drawCircle(24, 45, 8, P('#D5DEEA')); T(c, txt, 112, 60, 40, CORAL, F_TITLE, 'center'); c.restore()

# ================================================================ endgame paper + objects
def wanted_poster(c, x, y, rot=-3, flap=0.0, photo=True):
    """WANTED poster left behind (n013, callback n108). Face window left empty: the shot puts Jho Low's head there. flap = wind (0..1)."""
    c.save(); c.translate(x, y); c.skew(flap * .06, 0); card(c, 0, 0, 520, 700, rot, '#F4E9CC', '#E6D6AE', r=4)
    T(c, 'WANTED', 260, 110 - (104 - _fit('WANTED', F_TITLE, 104, 430)) * .3, _fit('WANTED', F_TITLE, 104, 430), INK, F_TITLE, 'center'); c.drawRect(skia.Rect(80, 150, 440, 470), P('#E9DDBE'))
    if photo:   # owner 3 Dec 2026: Jho Low's head in the photo window (locked jholow character, mugshot style), printed look
        from engine import kit; from engine.cast import CAST
        c.save(); c.clipRect(skia.Rect(80, 150, 440, 470)); c.drawRect(skia.Rect(80, 150, 440, 470), P('#B9B09A'))
        kit.draw_char(c, 260, 850, 1.2, CAST['jholow'], face=0.0, mouth='flat', rim=None); c.drawRect(skia.Rect(80, 150, 440, 470), P('#E9DDBE', a=46)); c.restore()
    c.drawRect(skia.Rect(80, 150, 440, 470), P(INK, stroke=4))
    T(c, 'JHO LOW', 260, 540, 64, INK, F_TITLE, 'center'); T(c, 'CHARGED • DENIES WRONGDOING', 260, 590, 28, GREY, align='center'); T(c, 'last seen: ???', 260, 650, 40, CORAL, FONT_HAND, 'center')
    c.drawCircle(30, 26, 9, P('#C8102E')); c.drawCircle(490, 26, 9, P('#C8102E')); c.restore(); c.restore()
def pardon_form(c, x, y, rot=-2, t=0.0):
    """Pardon application on a desk (n110); status box PENDING blinks with t."""
    card(c, x, y, 640, 820, rot, PAPER, '#F4F7FB', r=4)
    T(c, 'APPLICATION FOR', 320, 80, 32, GREY, F_TYPE, 'center'); T(c, 'PARDON', 320, 150, 76, INK, F_TITLE, 'center')
    T(c, 'NAME: LOW TAEK JHO', 60, 240, 32, INK, F_TYPE); bars(c, 60, 290, 580, 8, seed=7)
    T(c, 'STATUS:', 60, 600, 36, INK, F_TYPE)
    on = int(t * 2) % 2 == 0; c.drawRect(skia.Rect(240, 556, 560, 616), P('#FFE48A' if on else PAPER)); c.drawRect(skia.Rect(240, 556, 560, 616), P(INK, stroke=4))
    T(c, 'PENDING', 400, 602, 44, CORAL if on else INK, F_TITLE, 'center'); T(c, 'as of NOV 2026', 400, 660, 30, GREY, F_TYPE, 'center')
    squiggle(c, 60, 760, 200); c.restore()
def asset_list(c, x, y, rot=2):
    """DOJ settlement list (n092): long list of assets + lawyer signature; the shot adds the $700M+ tag."""
    card(c, x, y, 600, 860, rot, PAPER, '#F4F7FB', r=4); T(c, 'U.S. v. ASSETS', 300, 80, 44, INK, F_TITLE, 'center'); T(c, 'SETTLEMENT - NO ADMISSION', 300, 124, 26, GREY, F_TYPE, 'center')
    for i, it in enumerate(('BEVERLY HILLS MANSION', 'NEW YORK PENTHOUSE', 'PRIVATE JET', 'PAINTINGS', 'FILM RIGHTS', 'JEWELRY', '... AND MORE')):
        T(c, f'{i + 1}.  {it}', 60, 200 + i * 70, 32, INK, F_TYPE)
    T(c, 'LAWYER:', 60, 760, 28, GREY, F_TYPE); squiggle(c, 200, 754, 220); c.restore()
def ballot_box(c, x, base, s=1.0):
    r = _at(c, x, base, s); _sh(c, 170, 0)
    r.fill(rect(-150, -220, 150, 0), '#F4EFE2', '#D8D2C2', 1); r.fill(rect(-160, -236, 160, -214), '#E6E0D0', depth=.4); c.drawRect(skia.Rect(-70, -230, 70, -220), P('#1B1B22'))
    my_flag(c, -60, -170, 120); T(c, 'UNDI', 0, -40, 40, INK, F_TITLE, 'center'); c.restore()   # 'undi' = vote (Malay, as printed on real boxes)
def shredder(c, x, base, s=1.0, k=0.0):
    """Office shredder (n096): k 0..1 = a check sinking in, strips falling into the bin."""
    r = _at(c, x, base, s); _sh(c, 170, 0)
    r.fill(rr(-150, -260, 150, 0, 10), '#3A3E4A', '#24272F', 1); r.fill(rr(-130, -240, 130, -20, 6), '#5E6678', '#3A3E4A', 0)
    r.fill(rr(-170, -320, 170, -260, 10), '#2A2D36', '#1B1D24', .8); c.drawRect(skia.Rect(-120, -296, 120, -284), P('#0E0F14'))
    if k > 0:
        c.save(); c.clipRect(skia.Rect(-200, -1000, 200, -290)); card(c, 0, -290 - 140 * (1 - k), 230, 140, 0, '#EAF4FC', '#D9EBF8', r=4); T(c, '$600M', 115, 90, 46, BLUE, F_TITLE, 'center'); c.restore(); c.restore()
        for i in range(10): c.drawRect(skia.Rect(-110 + i * 24, -240, -100 + i * 24, -240 + 200 * k), P('#EAF4FC'))
    c.drawCircle(120, -290, 8, P('#3EE07A' if k > 0 else '#5E6678')); c.restore()

# ================================================================ rough company logos (3b) - simplified shapes, drawn fresh
def goldman_logo(c, x, y, s=1.0):
    """Goldman Sachs: light-blue square with the name stacked in white serif."""
    c.save(); c.translate(x, y); c.scale(s, s); c.drawRect(skia.Rect(-90, -90, 90, 90), P(GS_BLUE))
    T(c, 'Goldman', 0, -6, 30, '#FFFFFF', F_TITLE, 'center'); T(c, 'Sachs', 0, 34, 30, '#FFFFFF', F_TITLE, 'center'); c.restore()
def mdb_logo(c, x, y, s=1.0):
    """1MDB wordmark (colours unverified - plain navy + Malaysian-flag accent, see sources.md)."""
    c.save(); c.translate(x, y); c.scale(s, s); T(c, '1MDB', 0, 30, 96, '#14213D', F_TITLE, 'center'); my_flag(c, -120, 48, 72); c.restore()
def red_granite_logo(c, x, y, s=1.0):
    """Red Granite Pictures: red painted circle + red wordmark + small PICTURES."""
    c.save(); c.translate(x, y); c.scale(s, s)
    tw = skia.Font(F_TITLE, 56).measureText('RED GRANITE'); tx = -125 + tw / 2; c.translate(-(-256 + (-125 + tw)) / 2, 0)   # QA fix: wordmark starts clear of the circle, whole logo stays centred
    for k in range(5): c.drawCircle(-210, -8, 46 - k * 2, P(RG_RED, stroke=8 - k, a=255 - k * 30))
    T(c, 'RED GRANITE', tx, 10, 56, RG_RED, F_TITLE, 'center'); T(c, 'PICTURES', tx, 50, 28, RG_RED, F_LABEL, 'center'); c.restore()
def mdb_sign(c, x, y, s=1.0, reveal=1.0):
    """Unveiling board for the fund (n026): drape slides off (reveal 0..1)."""
    r = _at(c, x, y, s); _sh(c, 280, 220)
    for dx in (-220, 220): r.fill(rect(dx - 10, 0, dx + 10, 220), '#5E6678', depth=.3)
    r.fill(rr(-280, -180, 280, 20, 10), '#F4EFE2', '#E2D8C2', 1); mdb_logo(c, 0, -110, 1.0); T(c, '1MALAYSIA DEVELOPMENT BERHAD', 0, -6, 28, '#4A4E66', align='center')
    if reveal < 1: r.fill(rect(-290, -190, -290 + 580 * (1 - reveal), 30), '#8E1B2A', '#5E0E18', .6)
    c.restore()


# ================================================================ flags (real national flags, simplified) + world map
def flag(c, kind, x, y, w=120):
    """Rectangular flag, top-left (x, y). kind: malaysia | uae | saudi | indonesia | usa | china."""
    h = w * (.5 if kind in ('malaysia', 'uae', 'usa') else 2 / 3)
    if kind == 'malaysia': my_flag(c, x, y, w); return
    if kind == 'uae':
        for k, col in enumerate(('#00732F', '#FFFFFF', '#000000')): c.drawRect(skia.Rect(x + w * .25, y + k * h / 3, x + w, y + (k + 1) * h / 3), P(col))
        c.drawRect(skia.Rect(x, y, x + w * .25, y + h), P('#FF0000'))
    elif kind == 'saudi':   # green field, white script band (abstract strokes, not real text) + sword
        c.drawRect(skia.Rect(x, y, x + w, y + h), P('#006C35'))
        for k in range(6): c.drawArc(skia.Rect(x + w * (.18 + k * .11), y + h * .22, x + w * (.28 + k * .11), y + h * .48), 180, 180, False, P('#FFFFFF', stroke=max(2, w * .02)))
        c.drawLine(x + w * .2, y + h * .7, x + w * .8, y + h * .7, P('#FFFFFF', stroke=max(2, w * .03)))
    elif kind == 'indonesia': c.drawRect(skia.Rect(x, y, x + w, y + h / 2), P('#FF0000')); c.drawRect(skia.Rect(x, y + h / 2, x + w, y + h), P('#FFFFFF'))
    elif kind == 'china':
        c.drawRect(skia.Rect(x, y, x + w, y + h), P('#EE1C25'))
        for (dx, dy, rad) in ((.17, .25, .1), (.33, .1, .035), (.4, .2, .035), (.4, .35, .035), (.33, .45, .035)): _star(c, x + w * dx, y + h * dy * 2 / 1.33 if False else y + h * dy * 1.5, w * rad, '#FFDE00')
    elif kind == 'usa':
        for k in range(13): c.drawRect(skia.Rect(x, y + k * h / 13, x + w, y + (k + 1) * h / 13), P('#B22234' if k % 2 == 0 else '#FFFFFF'))
        c.drawRect(skia.Rect(x, y, x + w * .4, y + h * 7 / 13), P('#3C3B6E'))
        for i in range(5):
            for j in range(4): c.drawCircle(x + w * (.04 + i * .08), y + h * (.06 + j * .12), w * .012, P('#FFFFFF'))
    c.drawRect(skia.Rect(x, y, x + w, y + h), P('#000000', stroke=1.5, a=50))
def _star(c, cx, cy, rad, col):
    st = skia.Path()
    for k in range(10): a = -math.pi / 2 + k * math.pi / 5; rr_ = rad if k % 2 == 0 else rad * .4; (st.moveTo if k == 0 else st.lineTo)(cx + rr_ * math.cos(a), cy + rr_ * math.sin(a))
    st.close(); c.drawPath(st, P(col))
_LAND = (   # rough continent blobs on a 1920x1080 equirectangular-ish layout (stylised, not to scale)
    [(150, 220), (420, 160), (620, 230), (560, 380), (470, 470), (380, 520), (300, 430), (200, 360)],   # North America
    [(470, 560), (590, 600), (640, 720), (560, 900), (500, 920), (470, 760)],                         # South America
    [(860, 200), (1060, 170), (1080, 300), (980, 340), (880, 320)],                                      # Europe
    [(880, 380), (1080, 370), (1140, 520), (1060, 760), (980, 800), (900, 600), (860, 460)],             # Africa
    [(1080, 170), (1600, 150), (1760, 260), (1660, 420), (1520, 500), (1420, 560), (1300, 520), (1180, 440), (1090, 330)],   # Asia
    [(1180, 380), (1260, 400), (1250, 470), (1200, 470)],                                                # Arabia
    [(1290, 430), (1400, 440), (1350, 580)],                                                             # India
    [(1380, 560), (1480, 600), (1560, 620), (1500, 650), (1400, 610)],                                   # SE Asia islands
    [(1560, 720), (1720, 700), (1780, 820), (1660, 880), (1560, 820)],                                   # Australia
)
CITY = {'new_york': (520, 330), 'kuala_lumpur': (1420, 560), 'abu_dhabi': (1240, 440), 'las_vegas': (250, 360), 'los_angeles': (210, 380),
        'shanghai': (1580, 400), 'macau': (1530, 460), 'penang': (1400, 540), 'bali': (1500, 640), 'london': (900, 240)}
def world_map(c, routes=(), k=1.0, pins=(), t=0.0, qmarks=()):
    """Flat world map on light paper (light text background rule). routes = [(city_a, city_b)], k 0..1 draws them with an envelope
    travelling; pins = [(city, label, flag_kind or None)]; qmarks = cities that get a bobbing '?' (n109)."""
    c.drawRect(skia.Rect(0, 0, 1920, 1080), P('#EAF2F8'))
    for gx in range(0, 1920, 120): c.drawLine(gx, 0, gx, 1080, P('#D3E2EE', stroke=1.5))
    for gy in range(0, 1080, 120): c.drawLine(0, gy, 1920, gy, P('#D3E2EE', stroke=1.5))
    for pts in _LAND:
        pth = skia.Path(); pth.moveTo(*pts[0])
        for i in range(len(pts)): a, b = pts[i], pts[(i + 1) % len(pts)]; pth.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        pth.close(); c.save(); c.translate(0, 8); c.drawPath(pth, P('#05081A', blur=10, a=50)); c.restore(); c.drawPath(pth, PP.grad(150, 900, ['#F6EFDC', '#E2D6B8']))
    for (a_, b_) in routes:
        (x0, y0), (x1, y1) = CITY[a_], CITY[b_]; mx, my = (x0 + x1) / 2, min(y0, y1) - 220
        pth = skia.Path(); pth.moveTo(x0, y0); pth.quadTo(mx, my, x1, y1)
        meas = skia.PathMeasure(pth, False); L = meas.getLength(); seg = skia.Path(); meas.getSegment(0, L * k, seg, True)
        pd = P(GOLD, stroke=7); pd.setPathEffect(skia.DashPathEffect.Make([22, 16], -t * 60)); c.drawPath(seg, pd)
        if 0 < k < 1:
            pos, _ = meas.getPosTan(L * k)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(pos.x() - 30, pos.y() - 20, pos.x() + 30, pos.y() + 20), 4, 4), P('#FFFFFF')); c.drawPath(poly([(pos.x() - 30, pos.y() - 20), (pos.x(), pos.y() + 2), (pos.x() + 30, pos.y() - 20)]), P(GREY, stroke=3))
    for (city, label, fk) in pins:
        x, y = CITY[city]; c.drawCircle(x, y + 4, 14, P('#05081A', blur=5, a=80)); c.drawCircle(x, y, 14, P(CORAL)); c.drawCircle(x, y, 6, P('#FFFFFF'))
        f = skia.Font(F_LABEL, 34); tw = f.measureText(label); bx = x - tw / 2 - (34 if fk else 0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx - 14, y - 78, x + tw / 2 + 14, y - 28), 8, 8), P('#FFFFFF')); T(c, label, x + (0 if not fk else 0), y - 41, 34, INK, F_LABEL, 'center')
        if fk: flag(c, fk, bx - 60, y - 70, 54)
    for city in qmarks:
        x, y = CITY[city]; T(c, '?', x, y - 40 - 10 * abs(math.sin(t * 3 + x)), 90, CORAL, F_TITLE, 'center')

# ================================================================ preview sheets
if __name__ == '__main__':
    from PIL import Image
    from engine import widgets as Wd, props_btc as PB
    W, H = 1920, 1080; out = HERE / 'previews'; tmp = REPO / '.cache' / 'flat_sets'
    def tile(fn, label, bg='#EDE6D6'):
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(PP.hx(bg)); fn(c)
        f = skia.Font(F_LABEL, 60); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(24, 24, 60 + f.measureText(label), 104), 10, 10), P('#000000', a=150)); c.drawString(label, 42, 86, f, P('#FFFFFF'))
        p = tmp / f'_prop_{abs(hash(label))}.png'; p.unlink(missing_ok=True); s.makeImageSnapshot().save(str(p), skia.kPNG); im = Image.open(p).convert('RGB').resize((640, 360)); p.unlink(); return im
    tiles = [
        (lambda c: film_reel(c, 520, 520, 1.1, .1, 1.0), 'film_reel + strip'),
        (lambda c: (movie_ticket(c, 560, 560, -6, 0), movie_ticket(c, 1340, 560, 5, 1.0), stamp(c, 'STOLEN FUNDS', 1300, 545, GOLD, -10, 44), stamp(c, 'ALLEGED', 1300, 610, GOLD, -10, 34)), 'movie_ticket front / back'),
        (lambda c: (blueprint(c, 520, 560, -2, 1, 0), blueprint(c, 1420, 560, 2, 1, 1)), 'blueprint plan / loot'),
        (lambda c: big_iou(c, 960, 560), 'big_iou'),
        (lambda c: (bond_stack(c, 560, 1000), bond_1mdb(c, 1400, 560, 4, due=True)), 'bond_stack / DUE'),
        (lambda c: (chip_tower(c, 600, 820, 1.4), chip_stack(c, 1400, 820, 22, '#E6B54A', 1.4)), 'chip_tower / chip_stack'),
        (lambda c: (cake(c, 560, 1000, .9), cake(c, 1400, 1000, .9, .8, 1.0)), 'cake / burst', '#2A1A48'),
        (lambda c: party_invite(c, 960, 540), 'party_invite'),
        (lambda c: (oil_rig(c, 500, 980, 1.2), petrosaudi_sign(c, 1300, 760)), 'oil_rig / petrosaudi_sign'),
        (lambda c: (shell_mailbox(c, 960, 1000, 1.5)), 'shell_mailbox GOOD STAR'),
        (lambda c: (name_plate(c, 520, 540, .95), name_plate(c, 1400, 540, .95, flip=1.0)), 'name_plate / flipped'),
        (lambda c: (bank_tray(c, 420, 700, 1.0, .5), money_pipe(c, 640, 760, 1800, 400, 1.0)), 'bank_tray + money_pipe'),
        (lambda c: (gift_box(c, 400, 900, 1.3, '#C8102E', 1.0), gold_statuette(c, 400, 760, 1.2), gift_box(c, 960, 900, 1.3, '#2E5AA8'), PB.painting(c, 1500, 560, .9)), 'gift_box / statuette / painting'),
        (lambda c: (jewelry_case(c, 700, 760, 1.6, 1.0, 1.0), PP.price_tag(c, 1400, 600, -8, '', '$8M')), 'jewelry_case + price_tag'),
        (lambda c: (handbag_row(c, 260, 500, 8, 200, 1.0), handbag_row(c, 360, 900, 7, 200, 1.0)), 'handbag_row'),
        (lambda c: (evidence_cart(c, 760, 960, 1.4), evidence_tag(c, 1560, 520)), 'evidence_cart / evidence_tag'),
        (lambda c: (wanted_poster(c, 600, 560, -3), pardon_form(c, 1380, 560, -2, 0)), 'wanted_poster / pardon_form'),
        (lambda c: (asset_list(c, 560, 560), ballot_box(c, 1380, 900, 1.6)), 'asset_list / ballot_box'),
        (lambda c: shredder(c, 960, 1000, 1.6, .5), 'shredder (check going in)'),
        (lambda c: (goldman_logo(c, 300, 540, 1.6), mdb_logo(c, 900, 520, 1.4), red_granite_logo(c, 1540, 540, 1.4)), 'logos: Goldman / 1MDB / Red Granite', '#FFFFFF'),
        (lambda c: (mdb_sign(c, 560, 600, 1.2), mdb_sign(c, 1400, 600, 1.2, .4)), 'mdb_sign / unveiling'),
        (lambda c: (c.drawRect(skia.Rect(400, 200, 1520, 880), P('#2A1A48')), film_frame_border(c, 400, 200, 1520, 880)), 'film_frame_border (motif)'),
        (lambda c: world_map(c, [('new_york', 'kuala_lumpur'), ('new_york', 'abu_dhabi')], .7, [('new_york', 'NEW YORK', 'usa'), ('kuala_lumpur', 'KUALA LUMPUR', 'malaysia'), ('abu_dhabi', 'ABU DHABI', 'uae')], 1.0), 'world_map: bond money (n047)'),
        (lambda c: (world_map(c, (), 1, [('shanghai', 'SHANGHAI', 'china'), ('macau', 'MACAU', None)], 1.0, ('shanghai', 'macau')), stamp(c, 'DENIED', 1500, 200, CORAL, -12, 80)), 'world_map: where is he? (n109)'),
        (lambda c: [flag(c, k, 160 + i * 300, 460, 240) for i, k in enumerate(('malaysia', 'uae', 'saudi', 'indonesia', 'usa', 'china'))], 'flags'),
    ]
    for part in range(0, len(tiles), 12):
        grp = tiles[part:part + 12]; sheet = Image.new('RGB', (4 * 640, 3 * 360), (20, 20, 30))
        for i, tl in enumerate(grp): sheet.paste(tile(*tl), ((i % 4) * 640, (i // 4) * 360))
        f = out / f'props_{part // 12 + 1}.jpg'; f.unlink(missing_ok=True); sheet.save(str(f), quality=88); print(f)
