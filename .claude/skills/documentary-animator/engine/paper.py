"""LOCKED paper-prop style (owner, 3 Dec 2026). Paper props for flat-vector scenes (videos/national-debt/flat_sets.py).
Fixed look - do NOT change colours, papers, fonts, shadow or stamp style without the owner's OK:
  navy INK text, CORAL = bad / loss, BLUE = good / gain; white / cream / graph / dotted / ruled / sticky-yellow papers;
  Alfa Slab (F_TITLE) big numbers, Barlow (F_LABEL) labels, Special Elite (F_TYPE) forms, Caveat Brush (FONT_HAND) notes;
  soft drop shadow; coral outline stamps; 3D icons only when a shot really needs one.
New props are built ONLY from the helpers here (card, sheet, T, bars, stamp, squiggle) and these constants.
Every prop: fn(c, x, y, rot=...) draws centred at (x, y). Words and numbers are per story (pass them in / edit per video).
Catalogue: experiments/asset-showcase/props_1..4.png; scene tests: still6_1..5.png."""
import math, random, skia
from engine import widgets as w
from engine.core import F_TITLE, F_TYPE, F_LABEL
from engine.kit import FONT_HAND
from engine.core import GOLD, GOLD_HI, STICKY_SHADE  # theme colours (owner, 4 Dec 2026)

def hx(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def P(col, a=255, blur=0, stroke=0):
    p = skia.Paint(AntiAlias=True, Color=hx(col, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def grad(y0, y1, cols): return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [hx(c) for c in cols]))
def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def fill(c, path, col, col2=None, shadow=0):
    if shadow: c.save(); c.translate(0, shadow); c.drawPath(path, P('#05081A', 90, blur=shadow * 1.5)); c.restore()
    if col2: b = path.getBounds(); c.drawPath(path, grad(b.top(), b.bottom(), [col, col2]))
    else: c.drawPath(path, P(col))

INK, CORAL, BLUE, LINE, GREY, PAPER, YEL = '#1B2340', '#E0592A', '#2F80C8', '#BFD6EA', '#9AA6B8', '#FFFFFF', '#FFE48A'
STAMP_RED = '#C8102E'   # stamps are red, not the brand orange (owner, 5 Dec 2026: "use red instead, it looks perfect")

def card(c, x, y, w_, h_, rot=0, col=PAPER, col2='#F4F7FB', kind=None, r=10):
    """Paper card centred at (x, y); leaves the canvas in card coords (0,0 top-left). Caller calls c.restore()."""
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w_ / 2, -h_ / 2)
    path = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, w_, h_), r, r)); fill(c, path, col, col2, shadow=16)
    c.save(); c.clipPath(path, doAntiAlias=True)
    if kind == 'grid':
        for gx in range(0, int(w_), 36): c.drawLine(gx, 0, gx, h_, P(LINE, stroke=1.2))
        for gy in range(0, int(h_), 36): c.drawLine(0, gy, w_, gy, P(LINE, stroke=1.2))
    elif kind == 'lined':
        for gy in range(80, int(h_), 44): c.drawLine(0, gy, w_, gy, P(LINE, stroke=1.6))
        c.drawLine(60, 0, 60, h_, P('#F2A0A0', stroke=2))
    c.restore()
def T(c, s, x, y, size, col=INK, tf=F_LABEL, align='left'): w.text(c, s, x, y, size, col, tf=tf, align=align)
def bars(c, x0, y0, x1, n, h=10, col='#D5DEEA', gap=26, seed=1):   # grey "text lines" filler
    rnd = random.Random(seed)
    for i in range(n): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0 + i * gap, x0 + (x1 - x0) * rnd.uniform(.55, 1), y0 + i * gap + h), 5, 5), P(col))
def stamp(c, s, x, y, col=STAMP_RED, rot=-12, size=60):
    f = skia.Font(F_TITLE, size); tw = f.measureText(s); c.save(); c.translate(x, y); c.rotate(rot)
    rr = skia.RRect.MakeRectXY(skia.Rect(-tw / 2 - 24, -size * .78, tw / 2 + 24, size * .42), 12, 12)
    c.drawRRect(rr, P(INK, 235, stroke=13)); c.drawRRect(rr, P(col, 235, stroke=7))   # thick ink outline (standing rule)
    f = skia.Font(F_TITLE, size); c.drawString(s, -f.measureText(s) / 2, size * .2, f, P(INK, 235, stroke=max(5, size * .09)))
    T(c, s, 0, size * .2, size, col, F_TITLE, 'center'); c.restore()
def round_stamp(c, ring_top, word, x, y, r=140, col=STAMP_RED, rot=-12, ring_bottom='stars', word2=None, seed=3):
    """Circular rubber stamp (owner, 5 Dec 2026: the flat red stamp was not visible -> "a circular one, which is visible").
    Two thick red rings, the ring text round the top (and bottom), a solid red band across the middle with the word in paper
    colour, ink speckle so it reads as a real stamp. Centred at (x, y), radius r."""
    c.save(); c.translate(x, y); c.rotate(rot)
    ink = P(col, 245); c.drawCircle(0, 0, r, P(col, 245, stroke=r * .095)); c.drawCircle(0, 0, r * .72, P(col, 245, stroke=r * .04))
    def arc_text(txt, rad, top=True):
        f = skia.Font(F_LABEL, r * .2); f.setEmbolden(True); widths = [f.measureText(ch) for ch in txt]; total = sum(widths) + r * .02 * len(txt)
        ang = -total / rad / 2
        for ch, wd in zip(txt, widths):
            a = ang + (wd / 2) / rad; c.save()
            if top: c.rotate(math.degrees(a)); c.translate(0, -rad); c.drawString(ch, -wd / 2, r * .07, f, ink)
            else: c.rotate(-math.degrees(a)); c.translate(0, rad); c.drawString(ch, -wd / 2, r * .07, f, ink)
            c.restore(); ang += (wd + r * .02) / rad
    arc_text(ring_top, r * .855, True)
    if ring_bottom == 'stars':                                                    # three small stars along the bottom of the ring
        for k in (-1, 0, 1):
            a = math.pi / 2 + k * .32; sx, sy, sr = r * .86 * math.cos(a), r * .86 * math.sin(a), r * .075
            c.drawPath(poly([(sx + (sr if i % 2 == 0 else sr * .45) * math.cos(-math.pi / 2 + i * math.pi / 5), sy + (sr if i % 2 == 0 else sr * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]), ink)
    elif ring_bottom: arc_text(ring_bottom, r * .86, False)
    bh = r * (.46 if word2 else .34); c.drawRect(skia.Rect(-r * 1.02, -bh / 2, r * 1.02, bh / 2), ink)          # the band across the middle
    for i, wd_ in enumerate([word] + ([word2] if word2 else [])):
        size = r * (.26 if word2 else .3); f = skia.Font(F_TITLE, size)
        while f.measureText(wd_) > r * 1.8: size *= .92; f = skia.Font(F_TITLE, size)
        yy = (size * .36) if not word2 else (-bh / 2 + size * 1.0 + i * size * 1.05)
        c.drawString(wd_, -f.measureText(wd_) / 2, yy, f, P(PAPER if False else '#FBF6E8'))
    rnd = random.Random(seed)                                                     # worn ink: little paper-coloured gaps
    for _ in range(int(r * .9)):
        a = rnd.uniform(0, 2 * math.pi); d = r * math.sqrt(rnd.uniform(0, 1.05)); c.drawCircle(d * math.cos(a), d * math.sin(a), rnd.uniform(.6, 2.2) * r / 140, P('#FBF6E8', 150))
    c.restore()
def squiggle(c, x, y, wdt, col=INK):   # a signature
    p = skia.Path(); p.moveTo(x, y)
    for i in range(1, 9): p.cubicTo(x + wdt * (i - .7) / 8, y - 30, x + wdt * (i - .3) / 8, y + 22, x + wdt * i / 8, y - 4)
    c.drawPath(p, P(col, stroke=4))

# ------------------------------------------------------------------ the 20 props
def bank_check(c, x, y, rot=0):
    card(c, x, y, 640, 280, rot, '#EAF4FC', '#D9EBF8')
    T(c, 'FIRST CITY BANK', 30, 50, 34, BLUE, F_TITLE); T(c, 'NO. 1042', 610, 48, 28, INK, F_TYPE, 'right')
    T(c, 'PAY TO THE ORDER OF', 30, 120, 26, GREY); c.drawLine(300, 124, 440, 124, P(INK, stroke=2)); T(c, 'C. PONZI', 310, 114, 34, INK, FONT_HAND)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(450, 84, 615, 134), 8, 8), P('#FFFFFF')); T(c, '$1,000,000', 532, 118, 26, INK, F_TYPE, 'center')
    T(c, 'One million dollars', 40, 182, 34, INK, FONT_HAND); c.drawLine(30, 190, 440, 190, P(INK, stroke=1.5)); T(c, 'DOLLARS', 450, 188, 24, GREY)
    c.drawLine(360, 230, 610, 230, P(INK, stroke=2)); squiggle(c, 380, 216, 210); T(c, '⑈042⑈ 7781 2290', 30, 240, 26, GREY, F_TYPE)
    c.restore()

def invoice(c, x, y, rot=0):
    card(c, x, y, 440, 580, rot)
    T(c, 'INVOICE', 34, 76, 58, INK, F_TITLE); T(c, '#0071', 406, 72, 30, GREY, F_TYPE, 'right')
    for i, (a, b) in enumerate((('CONSULTING', '$48,000'), ('TRAVEL', '$12,500'), ('"SERVICES"', '$390,000'))):
        T(c, a, 34, 170 + i * 56, 30, INK, F_TYPE); T(c, b, 406, 170 + i * 56, 30, INK, F_TYPE, 'right')
    c.drawLine(34, 350, 406, 350, P(INK, stroke=2)); T(c, 'DUE', 34, 420, 44, INK, F_TITLE); T(c, '$450,500', 406, 422, 50, CORAL, F_TITLE, 'right')
    stamp(c, 'UNPAID', 230, 510, size=56); c.restore()

def bank_statement(c, x, y, rot=0):
    card(c, x, y, 520, 600, rot)
    c.drawRect(skia.Rect(0, 0, 520, 90), P(BLUE)); T(c, 'ACCOUNT STATEMENT', 30, 58, 36, '#FFFFFF', F_TITLE)
    rows = (('03/01', 'PAYCHECK', '+2,140'), ('03/02', 'RENT', '-1,850'), ('03/05', 'CARD', '-538'), ('03/09', 'FEE', '-35'), ('03/12', 'LOAN', '-410'))
    for i, (d, t, a) in enumerate(rows):
        yy = 150 + i * 60; T(c, d, 30, yy, 28, GREY, F_TYPE); T(c, t, 140, yy, 28, INK, F_TYPE); T(c, a, 490, yy, 28, BLUE if a[0] == '+' else INK, F_TYPE, 'right')
        c.drawLine(30, yy + 20, 490, yy + 20, P('#E3E9F1', stroke=1.5))
    T(c, 'BALANCE', 30, 520, 40, INK, F_TITLE); T(c, '-$693', 490, 524, 56, CORAL, F_TITLE, 'right'); c.restore()

def final_notice(c, x, y, rot=0):
    card(c, x, y, 620, 380, rot, '#F7F1E4', '#EFE6D2', r=6)
    c.drawPath(poly([(0, 0), (310, 170), (620, 0)]), P('#E5DAC2', stroke=3))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(60, 210, 360, 320), 8, 8), P('#FFFFFF')); bars(c, 80, 236, 320, 3, gap=24)
    c.drawRect(skia.Rect(500, 30, 580, 120), P('#F2C2B2')); stamp(c, 'FINAL NOTICE', 440, 290, rot=-8, size=50); c.restore()

def sticky_note(c, x, y, rot=-4, text=('SELL', 'EVERYTHING', 'BY FRIDAY')):
    card(c, x, y, 360, 340, rot, YEL, STICKY_SHADE, r=4)
    c.drawRect(skia.Rect(120, -18, 240, 26), P('#FFFFFF', 150))   # tape
    for i, s in enumerate(text): T(c, s, 180, 110 + i * 82, 64, INK, FONT_HAND, 'center')
    c.restore()

def newspaper_clip(c, x, y, rot=0, head='BANK COLLAPSES'):
    c.save(); c.translate(x, y); c.rotate(rot); w_, h_ = 600, 520; c.translate(-w_ / 2, -h_ / 2)
    rnd = random.Random(2); edge = [(w_ * i / 30, h_ + rnd.uniform(-10, 10)) for i in range(31)]
    fill(c, poly([(0, 0), (w_, 0)] + edge[::-1]), '#F6F3EC', '#ECE6DA', shadow=16)
    T(c, 'THE DAILY LEDGER', w_ / 2, 50, 30, GREY, F_TITLE, 'center'); c.drawLine(30, 70, w_ - 30, 70, P(INK, stroke=2))
    size = min(70, 70 * (w_ - 60) / skia.Font(F_TITLE, 70).measureText(head)); T(c, head, w_ / 2, 150, size, INK, F_TITLE, 'center')
    c.drawRect(skia.Rect(30, 190, 290, 380), P('#D5DEEA')); c.drawCircle(160, 270, 40, P('#AFC0D6'))
    bars(c, 310, 200, w_ - 30, 7, gap=26, seed=3); bars(c, 30, 410, w_ - 30, 3, gap=26, seed=5); c.restore()

def pie_card(c, x, y, rot=0, parts=((.52, CORAL, 'BANKS'), (.30, BLUE, 'FUNDS'), (.18, '#BFD6EA', 'PUBLIC'))):
    card(c, x, y, 540, 420, rot, kind='grid')
    T(c, 'WHO OWNS IT', 270, 64, 46, INK, F_TITLE, 'center'); a0 = -90
    for frac, col, lab in parts:
        p = skia.Path(); p.moveTo(170, 250); p.arcTo(skia.Rect(60, 140, 280, 360), a0, frac * 360, False); p.close(); c.drawPath(p, P(col)); a0 += frac * 360
    for i, (frac, col, lab) in enumerate(parts):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(320, 180 + i * 64, 352, 212 + i * 64), 6, 6), P(col)); T(c, f'{lab} {int(frac * 100)}%', 366, 208 + i * 64, 34, INK)
    c.restore()

def price_tag(c, x, y, rot=-8, old='$3.99', new='$6.49'):
    c.save(); c.translate(x, y); c.rotate(rot)
    pts = [(-200, -110), (160, -110), (230, 0), (160, 110), (-200, 110)]; fill(c, poly(pts), PAPER, '#F4F7FB', shadow=14)
    c.drawCircle(140, 0, 16, P('#D5DEEA')); c.drawLine(156, 0, 300, -60, P(GREY, stroke=3))
    T(c, old, -20, -30, 50, GREY, F_TITLE, 'center'); c.drawLine(-110, -48, 70, -48, P(CORAL, stroke=6))
    T(c, new, -20, 70, 90, CORAL, F_TITLE, 'center'); c.restore()

def calendar_page(c, x, y, rot=0, mon='MARCH', day='10', dow='FRIDAY'):
    card(c, x, y, 360, 420, rot)
    c.drawRect(skia.Rect(0, 0, 360, 110), P(CORAL)); T(c, mon, 180, 76, 52, '#FFFFFF', F_TITLE, 'center')
    for hx_ in (90, 270): c.drawCircle(hx_, -4, 14, P(GREY))
    T(c, day, 180, 320, 190, INK, F_TITLE, 'center'); T(c, dow, 180, 390, 40, GREY, F_LABEL, 'center'); c.restore()

def contract(c, x, y, rot=0):
    card(c, x, y, 460, 600, rot)
    T(c, 'AGREEMENT', 230, 70, 46, INK, F_TITLE, 'center'); bars(c, 40, 110, 420, 9, gap=30, seed=7)
    c.drawLine(40, 470, 260, 470, P(INK, stroke=2)); squiggle(c, 50, 456, 190); T(c, 'SIGNATURE', 40, 500, 24, GREY)
    c.drawCircle(360, 480, 62, P(GOLD)); c.drawCircle(360, 480, 48, P(GOLD_HI, stroke=4)); T(c, 'SEAL', 360, 492, 32, '#8A5A00', F_TITLE, 'center')
    c.restore()

def iou_note(c, x, y, rot=3):
    card(c, x, y, 480, 320, rot, kind='lined')
    T(c, 'I.O.U.', 240, 120, 80, INK, FONT_HAND, 'center'); T(c, '$40 TRILLION', 240, 210, 66, CORAL, FONT_HAND, 'center')
    T(c, '- Uncle Sam', 400, 280, 40, INK, FONT_HAND, 'right'); c.restore()

def ticker_tape(c, x, y, rot=-3, items=(('DOW', '-4.2%'), ('S&P', '-3.8%'), ('BANKS', '-11%'), ('GOLD', '+2.1%'))):
    w_ = 340 * len(items); card(c, x, y, w_, 130, rot, '#F6F3EC', '#ECE6DA', r=4)
    for i, (k, v) in enumerate(items):
        x0 = i * 340 + 30; T(c, k, x0, 82, 40, INK, F_TITLE); T(c, v, x0 + 290, 82, 40, BLUE if v[0] == '+' else CORAL, F_TITLE, 'right')
        if i: c.drawLine(x0 - 30, 30, x0 - 30, 100, P('#D5CBB8', stroke=2))
    c.restore()

def tax_form(c, x, y, rot=0):
    card(c, x, y, 480, 620, rot)
    T(c, 'TAX RETURN', 30, 64, 40, INK, F_TITLE); T(c, '2025', 450, 62, 32, BLUE, F_TITLE, 'right'); c.drawLine(30, 84, 450, 84, P(INK, stroke=3))
    for i, lab in enumerate(('WAGES', 'INTEREST', 'DEDUCTIONS', 'TAX OWED')):
        yy = 150 + i * 90; T(c, lab, 30, yy, 30, INK); c.drawRect(skia.Rect(260, yy - 34, 450, yy + 10), P('#D5DEEA', stroke=2))
    T(c, '$58,200', 440, 150, 32, INK, F_TYPE, 'right'); T(c, '$12,940', 440, 420, 32, CORAL, F_TYPE, 'right')
    for i in range(3): c.drawRect(skia.Rect(30, 500 + i * 34, 54, 524 + i * 34), P(INK, stroke=2))
    c.drawPath(poly([(34, 512), (42, 520), (58, 496), (54, 494), (42, 512), (38, 508)]), P(BLUE)); bars(c, 70, 504, 440, 3, gap=34, seed=9)
    c.restore()

def coupon(c, x, y, rot=-5):
    card(c, x, y, 520, 300, rot, '#FFF6E0', '#FFEEC8')
    eff = skia.Paint(AntiAlias=True, Color=skia.Color(150, 150, 160), Style=skia.Paint.kStroke_Style, StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([18, 12], 0))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(16, 16, 504, 284), 10, 10), eff)
    T(c, '20% OFF', 260, 150, 84, CORAL, F_TITLE, 'center'); T(c, 'YOUR NEXT LOAN*', 260, 214, 40, INK, align='center'); T(c, '*APR 39.9%', 260, 262, 26, GREY, align='center')
    c.restore()

def eviction_notice(c, x, y, rot=2):
    card(c, x, y, 480, 620, rot, '#FFFFFF', '#F7F4EE', r=4)
    c.drawRect(skia.Rect(0, 0, 480, 120), P(CORAL)); T(c, 'NOTICE', 240, 60, 54, '#FFFFFF', F_TITLE, 'center'); T(c, 'TO VACATE', 240, 104, 38, '#FFFFFF', F_TITLE, 'center')
    bars(c, 40, 170, 440, 6, gap=34, seed=11); T(c, 'YOU HAVE', 240, 440, 40, INK, align='center'); T(c, '30 DAYS', 240, 530, 90, CORAL, F_TITLE, 'center')
    c.drawCircle(30, 16, 9, P('#FFFFFF')); c.drawCircle(450, 16, 9, P('#FFFFFF')); c.restore()

def debt_meter(c, x, y, rot=0, level=.86, label='DEBT METER'):
    card(c, x, y, 560, 400, rot, kind='grid'); cx, cy, r = 280, 300, 200
    for i, col in enumerate((BLUE, GOLD, CORAL)):
        p = skia.Path(); p.addArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), 180 + i * 60, 60); c.drawPath(p, P(col, stroke=44))
    a = math.pi * (1 + level); c.drawLine(cx, cy, cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a), P(INK, stroke=10)); c.drawCircle(cx, cy, 20, P(INK))
    T(c, label, cx, 370, 40, INK, F_TITLE, 'center'); c.restore()

def bond_certificate(c, x, y, rot=0):
    card(c, x, y, 680, 440, rot, '#FBF6E8', '#F3EAD2', r=4)
    for k, col in ((16, '#C9A45C'), (28, '#E2C98E')): c.drawRect(skia.Rect(k, k, 680 - k, 440 - k), P(col, stroke=4))
    T(c, 'TREASURY BOND', 340, 110, 56, INK, F_TITLE, 'center'); T(c, 'PAYS THE BEARER', 340, 170, 30, GREY, align='center')
    T(c, '$1,000', 340, 280, 110, BLUE, F_TITLE, 'center'); T(c, '4.5% • 30 YEARS', 340, 340, 34, INK, align='center')
    c.drawCircle(580, 360, 46, P(GOLD)); squiggle(c, 70, 380, 180); c.restore()

def loan_letter(c, x, y, rot=0):
    card(c, x, y, 480, 600, rot)
    T(c, 'LOAN DECISION', 40, 70, 40, BLUE, F_TITLE); c.drawLine(40, 90, 440, 90, P(BLUE, stroke=3))
    T(c, 'Dear applicant,', 40, 150, 32, INK, F_TYPE); bars(c, 40, 180, 440, 5, gap=32, seed=13)
    T(c, 'AMOUNT', 40, 400, 30, GREY); T(c, '$350,000', 440, 400, 40, INK, F_TITLE, 'right')
    stamp(c, 'DENIED', 240, 520, size=76); c.restore()

def budget_list(c, x, y, rot=-3):
    card(c, x, y, 440, 580, rot, kind='lined')
    T(c, 'BUDGET', 220, 60, 58, INK, FONT_HAND, 'center')
    items = (('Rent', '1,850', True), ('Food', '640', True), ('Car', '410', True), ('Savings', '0', False), ('Fun', '0', False))
    for i, (a, b, ok) in enumerate(items):
        yy = 168 + i * 88; T(c, a, 80, yy, 50, INK, FONT_HAND); T(c, '$' + b, 410, yy, 50, INK if ok else CORAL, FONT_HAND, 'right')
        if not ok: c.drawLine(76, yy - 16, 410, yy - 18, P(CORAL, stroke=5))
    c.restore()

def compare_card(c, x, y, rot=0):
    card(c, x, y, 640, 420, rot, kind='grid')
    T(c, 'PRICES VS PAY', 320, 64, 48, INK, F_TITLE, 'center')
    for pts, col, lab in (([(40, 360), (200, 330), (360, 260), (520, 170), (600, 120)], CORAL, 'PRICES'), ([(40, 360), (200, 350), (360, 330), (520, 320), (600, 305)], BLUE, 'PAY')):
        p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(col, stroke=8)); T(c, lab, 590, pts[-1][1] - 16, 32, col, F_LABEL, 'right')
    c.restore()

# ------------------------------------------------------------------ chart card, bar card, receipt (stills 4_2/4_3/4_4, 6_x)
def sheet(c, x, y, w_, h_, rot, kind='grid'):
    """White paper card centred at (x, y), rotated; leaves the canvas in card coords (0,0 = top-left). Caller must c.restore()."""
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w_ / 2, -h_ / 2)
    r = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, w_, h_), 10, 10))
    fill(c, r, '#FFFFFF', '#F4F7FB', shadow=18)
    c.save(); c.clipPath(r, doAntiAlias=True)
    if kind == 'grid':
        for gx in range(0, int(w_), 40): c.drawLine(gx, 0, gx, h_, P(LINE, stroke=1.2))
        for gy in range(0, int(h_), 40): c.drawLine(0, gy, w_, gy, P(LINE, stroke=1.2))
    elif kind == 'dots':
        for gx in range(20, int(w_), 30):
            for gy in range(20, int(h_), 30): c.drawCircle(gx, gy, 1.8, P(LINE))
    c.restore()
def pline(c, pts, col, wdt):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(col, stroke=wdt))

def chart_card(c, x, y, big, sub, up=True, w_=760, h_=480, rot=-3, pin=True):
    sheet(c, x, y, w_, h_, rot); col = BLUE if up else CORAL
    pts = [(0, .92), (.16, .9), (.3, .91), (.44, .86), (.6, .84), (.74, .78), (.88, .74), (1, .64)]   # line stays under the text
    if not up: pts = [(a, 1.56 - b) for a, b in pts]
    size = min(96, 96 * w_ * .88 / skia.Font(F_TITLE, 96).measureText(big))   # shrink the number to fit the card
    pline(c, [(a * w_, b * h_) for a, b in pts], col, 7)
    w.text(c, big, w_ / 2, h_ * .38, size, col, tf=F_TITLE, align='center'); w.text(c, sub, w_ / 2, h_ * .52, 40, INK, align='center')
    if pin: c.drawCircle(w_ / 2, 22, 12, P(CORAL)); c.drawCircle(w_ / 2 - 3, 19, 4, P('#FFFFFF', 180))
    c.restore()

def bar_card(c, x, y, title, bars, w_=720, h_=520, rot=2):
    sheet(c, x, y, w_, h_, rot, 'dots')
    w.text(c, title, w_ / 2, 92, 66, INK, tf=F_TITLE, align='center'); base = h_ - 80; bw = w_ * .18
    for i, (lab, frac, col) in enumerate(bars):
        bx = w_ * (.16 + i * .26); fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(bx, base - frac * (h_ - 230), bx + bw, base), 8, 8)), col, shadow=4)
        w.text(c, lab, bx + bw / 2, base + 46, 34, INK, align='center')
    c.drawLine(w_ * .1, base, w_ * .9, base, P(INK, stroke=3)); c.restore()

def receipt(c, x, y, title, items, total, stamp_txt, w_=470, h_=640, rot=4):
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w_ / 2, -h_ / 2)
    edge = [(w_ * i / 20, h_ + (10 if i % 2 else 0)) for i in range(21)]
    fill(c, poly([(0, 0), (w_, 0)] + edge[::-1]), '#FFFFFF', shadow=16)
    w.text(c, title, w_ / 2, 70, 38, INK, tf=F_TYPE, align='center')
    for i, (a, b) in enumerate(items):
        yy = 150 + i * 58; w.text(c, a, 36, yy, 32, INK, tf=F_TYPE); w.text(c, b, w_ - 36, yy, 32, INK, tf=F_TYPE, align='right')
    yt = 150 + len(items) * 58 + 10; c.drawLine(36, yt, w_ - 36, yt, P(INK, stroke=2.5))
    w.text(c, 'TOTAL', 36, yt + 80, 42, INK, tf=F_TITLE); w.text(c, total, w_ - 36, yt + 84, 58, CORAL, tf=F_TITLE, align='right')
    w.stamp(c, stamp_txt, w_ * .58, yt + 190, 1.0, color=CORAL, rot=-12, size=84)
    c.restore()

PROPS = [('bank_check', bank_check), ('invoice', invoice), ('bank_statement', bank_statement), ('final_notice', final_notice), ('sticky_note', sticky_note),
         ('newspaper_clip', newspaper_clip), ('pie_card', pie_card), ('price_tag', price_tag), ('calendar_page', calendar_page), ('contract', contract),
         ('iou_note', iou_note), ('ticker_tape', ticker_tape), ('tax_form', tax_form), ('coupon', coupon), ('eviction_notice', eviction_notice),
         ('debt_meter', debt_meter), ('bond_certificate', bond_certificate), ('loan_letter', loan_letter), ('budget_list', budget_list), ('compare_card', compare_card)]
PROPS += [('chart_card', chart_card), ('bar_card', bar_card), ('receipt', receipt)]
