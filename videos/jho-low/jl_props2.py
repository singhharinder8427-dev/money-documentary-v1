"""Jho Low video - extra props needed by the shot list (batch 2, 3 Dec 2026, owner: "make whichever new assets are needed").
Same rules as jl_props.py: paper props use engine/paper.py helpers (CLAUDE.md 3e), physical props are flat vector + soft shading, no outlines (3d).
Every prop: fn(c, x, y, ..., k=anim 0..1) centred at (x, y) unless it says base. LOCKED by the owner (3 Dec 2026).
Preview: python videos/jho-low/jl_props2.py -> previews/props2_1.jpg"""
import sys, math, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from jl_props import _at, _sh, my_flag, GOLD, NAVY
from engine.paper import card, T, bars, stamp, squiggle, INK, CORAL, BLUE, GREY, PAPER, YEL
from engine.core import F_TITLE, F_TYPE, F_LABEL
from engine.kit import FONT_HAND
from detailed import R, P, poly, rr, rect
from engine.core import OBJ_AMBER_F6D23A  # theme colours (owner, 4 Dec 2026)

def _ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)

# ---------------------------------------------------------------- wire slip + IOU (replace the generic Ponzi cheque / Uncle Sam IOU)
def wire_check(c, x, y, rot=0, payee='PETROSAUDI', amount='', memo='', frm='1MDB'):
    """Bank wire slip, 640x280 centred at (x, y). amount='' leaves the big amount field empty for a counter (rot=0 -> counter centre (x, y+35))."""
    card(c, x, y, 640, 280, rot, '#EAF4FC', '#D9EBF8')
    T(c, 'WIRE TRANSFER', 30, 52, 34, BLUE, F_TITLE); T(c, 'FROM: ' + frm, 610, 48, 22, INK, F_TYPE, 'right')
    T(c, 'PAY TO', 30, 112, 26, GREY); T(c, payee, 150, 112, 34, INK, F_TYPE)
    c.drawLine(140, 120, 610, 120, skia.Paint(Color=skia.Color(27, 35, 64, 255), StrokeWidth=2, Style=skia.Paint.kStroke_Style))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(30, 140, 610, 230), 10, 10), P('#FFFFFF'))
    if amount: T(c, amount, 320, 208, 62, INK, F_TITLE, 'center')
    if memo: T(c, memo, 30, 258, 26, GREY, F_TYPE)
    squiggle(c, 400, 262, 190); c.restore()
def pm_statement(c, x, y, rot=-2):
    """Personal account statement of the Prime Minister (n072): big transfers in, balance field left empty for a counter (rot=0 -> counter centre (x, y+220))."""
    card(c, x, y, 520, 600, rot)
    c.drawRect(skia.Rect(0, 0, 520, 90), P(BLUE)); T(c, 'PERSONAL ACCOUNT', 30, 58, 34, '#FFFFFF', F_TITLE)
    for i, (d, t) in enumerate((('07/11', 'TRANSFER IN'), ('07/12', 'TRANSFER IN'), ('07/13', 'TRANSFER IN'))):
        yy = 150 + i * 60; T(c, d, 30, yy, 28, GREY, F_TYPE); T(c, t, 140, yy, 28, INK, F_TYPE); T(c, 'MYR', 490, yy, 28, BLUE, F_TYPE, 'right')
        c.drawLine(30, yy + 20, 490, yy + 20, P('#E3E9F1', stroke=1.5))
    T(c, 'BALANCE', 30, 400, 38, INK, F_TITLE); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(30, 430, 490, 560), 10, 10), P('#F4F7FB', stroke=3)); c.restore()
def iou_card(c, x, y, rot=3, what='1MDB BONDS', sign='- Malaysia'):
    card(c, x, y, 480, 320, rot, kind='lined')
    T(c, 'I.O.U.', 240, 120, 80, INK, FONT_HAND, 'center'); T(c, what, 240, 210, 56, CORAL, FONT_HAND, 'center')
    T(c, sign, 430, 280, 40, INK, FONT_HAND, 'right'); c.restore()

# ---------------------------------------------------------------- passport (n020): UK stamp then US stamp
def passport(c, x, y, rot=-4, uk=0.0, us=0.0):
    """Open passport page on a desk; uk / us 0..1 = the entry stamps landing (LONDON, PHILADELPHIA)."""
    card(c, x, y, 760, 500, rot, '#F2ECD8', '#E4DCC0', r=10)
    c.drawRect(skia.Rect(378, 6, 382, 494), P('#CFC6A6'))
    T(c, 'PASSPORT', 190, 70, 40, '#1E2A4A', F_TITLE, 'center'); c.drawCircle(190, 190, 70, P('#D8CFB0')); c.drawCircle(190, 170, 26, P('#BDB394')); c.drawRect(skia.Rect(150, 200, 230, 250), P('#BDB394'))
    T(c, 'LOW TAEK JHO', 190, 330, 30, INK, F_TYPE, 'center'); bars(c, 60, 370, 320, 3, seed=5)
    for kk, lbl, cx, cy, rt, col in ((uk, 'LONDON', 570, 150, -10, BLUE), (us, 'PHILADELPHIA', 570, 340, 8, CORAL)):
        if kk > 0:
            s = 1.5 - .5 * _ease(kk * 2); c.save(); c.translate(cx, cy); c.rotate(math.radians(rt)); c.scale(s, s)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-150, -50, 150, 50), 12, 12), P(col, stroke=6, a=int(230 * min(1, kk * 3))))
            fs = min(38, 38 * 244 / skia.Font(F_TITLE, 38).measureText(lbl))   # QA fix: PHILADELPHIA (320 px) shrinks inside the 300 px stamp with padding
            T(c, lbl, 0, 10 + (38 - fs) * .3, fs, col, F_TITLE, 'center'); T(c, 'ENTRY', 0, 42, 22, col, F_LABEL, 'center'); c.restore()
    c.restore()

# ---------------------------------------------------------------- org chart (n029): Low is not on it, strings run off to him
def org_chart(c, x, y, k=1.0, strings=0.0):
    """Company org chart card. k 0..1 pops the boxes in; strings 0..1 = red strings from every box running off the right edge."""
    card(c, x, y, 960, 620, 0, PAPER, '#F4F7FB', r=8)
    T(c, '1MDB - WHO RUNS IT', 480, 60, 36, INK, F_TITLE, 'center')
    boxes = [(480, 150, 'CHAIRMAN'), (260, 300, 'CEO'), (700, 300, 'BOARD'), (130, 470, 'FINANCE'), (390, 470, 'LEGAL'), (610, 470, 'ADVISERS'), (830, 470, 'DEALS')]
    for i, (bx, by, lbl) in enumerate(boxes):
        kk = _ease(k * len(boxes) - i)
        if kk <= 0: continue
        c.save(); c.translate(bx, by); c.scale(kk, kk); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-100, -34, 100, 34), 8, 8), P('#E8EEF8')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-100, -34, 100, 34), 8, 8), P(INK, stroke=3))
        T(c, lbl, 0, 10, 28, INK, F_LABEL, 'center'); c.restore()
        if i in (1, 2): c.drawLine(480, 184, bx, by - 34, P(GREY, stroke=3))
        if i >= 3: c.drawLine(260 if i < 5 else 700, 334, bx, by - 34, P(GREY, stroke=3))
    if strings > 0:
        for bx, by, _ in boxes:
            ex = bx + (1100 - bx) * strings; ey = by + (330 - by) * strings; c.drawLine(bx + 100, by, ex, ey, P(CORAL, stroke=5))
    c.restore()

# ---------------------------------------------------------------- family tree (n067)
def family_tree(c, x, y, k=1.0, money=0.0):
    """NAJIB -> STEPSON -> RED GRANITE boxes link up (prosecutors' account); money 0..1 = a gold line running along the links."""
    card(c, x, y, 1000, 460, 0, '#EEF3FA', '#DFE8F4', r=8)
    T(c, 'WHO WAS CLOSE TO WHOM', 500, 56, 32, INK, F_TITLE, 'center')
    pts = [(160, 250, 'NAJIB', 'Prime Minister'), (500, 250, 'HIS STEPSON', 'film producer'), (840, 250, 'RED GRANITE', 'studio')]
    for i, (bx, by, a, b) in enumerate(pts):
        kk = _ease(k * 3 - i)
        if kk <= 0: continue
        c.save(); c.translate(bx, by); c.scale(kk, kk); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-130, -70, 130, 70), 10, 10), P('#FFFFFF')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-130, -70, 130, 70), 10, 10), P(INK, stroke=3))
        T(c, a, 0, -6, 34 if len(a) < 8 else 26, INK, F_TITLE, 'center'); T(c, b, 0, 34, 26, GREY, F_LABEL, 'center'); c.restore()
    for i in range(2):
        kk = _ease(k * 3 - i - 1)
        if kk > 0: c.drawLine(pts[i][0] + 130, 250, pts[i][0] + 130 + 80 * kk, 250, P(INK, stroke=5))
    if money > 0: c.drawLine(160, 360, 160 + 680 * money, 360, P(GOLD, stroke=12)); c.drawCircle(160 + 680 * money, 360, 16, P(GOLD))
    c.restore()

# ---------------------------------------------------------------- prison calendar wall (n101)
def prison_calendar(c, x, y, k=1.0, new=0.0):
    """Wall chart of years: an earlier sentence bar (navy), then the new bar (coral) stacks after it (new 0..1)."""
    card(c, x, y, 1100, 520, 0, '#E9E4D6', '#D6D0BE', r=6)
    T(c, 'TIME TO SERVE', 550, 60, 36, INK, F_TITLE, 'center')
    for i in range(0, 26): c.drawLine(60 + i * 38, 100, 60 + i * 38, 440, P('#CFC8B2', stroke=2))
    c.drawRect(skia.Rect(60, 150, 60 + 12 * 38 * min(1, k * 2), 220), P('#1E2A4A')); T(c, 'EARLIER 1MDB CASE', 80, 195, 28, '#FFFFFF', F_LABEL)
    if new > 0:
        c.drawRect(skia.Rect(60 + 12 * 38, 150, 60 + 12 * 38 + 15 * 38 * new, 220), P(CORAL))
        if new > .6: T(c, 'NEW: 15 YEARS', 60 + 12 * 38 + 20, 195, 28, '#FFFFFF', F_LABEL)
    for i in range(0, 26, 5): T(c, f'{i}', 60 + i * 38, 470, 24, GREY, F_LABEL, 'center')
    c.restore()

# ---------------------------------------------------------------- cell door + sentence timer (n097, n098)
def cell_door(c, x, base, s=1.0, close=1.0, years='10 YRS', name='ROGER NG'):
    """Steel barred door swinging shut (close 0..1); timer plate above it (gold LED digits) + name plate."""
    r = _at(c, x, base, s); _sh(c, 190, 0)
    r.fill(rect(-180, -520, 180, 0), '#2A2E44', '#1E2134', .8)
    w = 150 * (.15 + .85 * _ease(close))
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * 150, 0); c.scale(-sgn * (w / 150) * (1 if sgn < 0 else 1), 1)
        c.drawRect(skia.Rect(0, -500, 150, -10), P('#5E6678')); c.drawRect(skia.Rect(0, -500, 150, -10), P('#2A2E44', stroke=6))
        for i in range(1, 6): c.drawRect(skia.Rect(i * 24, -500, i * 24 + 8, -10), P('#8A93A8'))
        c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-150, -620, 150, -540), 8, 8), P('#0E0F14')); T(c, years, 0, -562, 56, GOLD, F_TITLE, 'center')
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-130, -530, 130, -500), 6, 6), P('#E6E0D0')); T(c, name, 0, -508, 24, INK, F_LABEL, 'center'); c.restore()

# ---------------------------------------------------------------- NFL stadium (n009): the money outline holds two of them
def stadium(c, x, y, s=1.0, col='#C9CED8', field='#3F7F4A'):
    r = _at(c, x, y, s); _sh(c, 230, 90)
    r.fill(skia.Path().addOval(skia.Rect(-250, -110, 250, 110)), col, '#8A92A4', 1.0); r.fill(skia.Path().addOval(skia.Rect(-196, -76, 196, 76)), '#2A2E3A', depth=0)
    c.drawOval(skia.Rect(-170, -58, 170, 58), P(field))
    for i in range(-3, 4): c.drawLine(i * 48, -52, i * 48, 52, P('#FFFFFF', stroke=2, a=90))
    for sx in (-1, 1): c.drawRect(skia.Rect(sx * 130 - 3, -90, sx * 130 + 3, -70), P('#FFE48A'))
    c.restore()

# ---------------------------------------------------------------- silhouette person (n011, n012, n058, n106)
def silhouette(c, x, base, s=1.0, lit=0.0, suit='#1E2A4A', skin='#E8B48A', cross=0.0, badge=None, hold=None):
    """Flat person: dark navy silhouette (lit 0) -> colour (lit 1). cross 0..1 draws a coral X over it; badge = text on an ID card; hold = bill/None."""
    r = _at(c, x, base, s); _sh(c, 90, 0, 70)
    k = min(max(lit, 0.0), 1.0); k = k * k * (3 - 2 * k)          # owner, 4 Dec 2026: the colour comes up smoothly, no on/off switch
    def mix(a, b):
        ca, cb = (tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)) for h in (a, b))
        return '#%02X%02X%02X' % tuple(round(x + (y - x) * k) for x, y in zip(ca, cb))
    body = mix('#0E1630', suit); head = mix('#0E1630', skin)
    r.fill(rr(-70, -330, 70, -90, 24), body, depth=.5); r.fill(rect(-50, -90, -6, 0), mix('#0A1026', '#141824'), depth=0); r.fill(rect(6, -90, 50, 0), mix('#0A1026', '#141824'), depth=0)
    r.fill(skia.Path().addCircle(0, -390, 48), head, depth=.4)
    # no face on generic silhouette people (owner, 4 Dec 2026: no smiley faces) - real people use their locked cast character
    if badge:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-56, -270, 56, -190), 6, 6), P('#FFFFFF')); T(c, 'ID', 0, -240, 24, GREY, F_LABEL, 'center'); T(c, badge, 0, -208, 22, CORAL, F_TITLE, 'center')
    if hold: c.save(); c.translate(70, -150); c.rotate(-.2); c.drawRect(skia.Rect(-30, -16, 30, 16), P('#7FB77E')); T(c, '$', 0, 8, 22, '#2F6A3C', F_TITLE, 'center'); c.restore()
    if cross > 0:
        L = 140 * cross; c.drawLine(-L * .6, -330 - L * .6 + 140, L * .6, -330 + L * .6 + 140 - 0, P(CORAL, stroke=14)); c.drawLine(L * .6, -330 - L * .6 + 140, -L * .6, -330 + L * .6 + 140, P(CORAL, stroke=14))
    c.restore()

# ---------------------------------------------------------------- mansion photo (n061, pinned on the cork board)
def mansion_photo(c, x, y, rot=-5, s=1.0):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(s, s)
    c.drawRect(skia.Rect(-120, -110, 130, 140), P('#05081A', blur=12, a=110)); c.drawRect(skia.Rect(-130, -120, 130, 130), P('#F8F4EA'))
    c.drawRect(skia.Rect(-110, -100, 110, 70), P('#9ED2F2')); c.drawRect(skia.Rect(-110, 20, 110, 70), P('#6FA86F'))
    c.drawRect(skia.Rect(-80, -20, 80, 40), P('#F2E6CF')); poly_ = poly([(-92, -20), (0, -80), (92, -20)]); c.drawPath(poly_, P('#B5533C'))
    for xx in (-56, -16, 24): c.drawRect(skia.Rect(xx, -4, xx + 28, 22), P('#7EA9D8'))
    c.drawRect(skia.Rect(-10, 22, 10, 40), P('#7A4B2A')); T(c, 'BEVERLY HILLS', 0, 110, 22, INK, FONT_HAND, 'center'); c.restore()

# ---------------------------------------------------------------- election results board (n087)
def results_board(c, x, y, flip=0.0):
    """Two-column results board; flip 0..1 = the ruling side's number falls and the opposition leads."""
    card(c, x, y, 1000, 560, 0, '#14213D', '#0E1730', r=10)
    T(c, 'GENERAL ELECTION - MAY 2018', 500, 64, 34, '#FFFFFF', F_TITLE, 'center')
    a = 133 + (79 - 133) * flip; b = 79 + (122 - 79) * flip
    for xx, lbl, v, col in ((250, 'RULING SIDE', int(a), '#FFFFFF' if flip < .5 else CORAL), (750, 'OPPOSITION', int(b), GOLD)):
        T(c, lbl, xx, 150, 34, '#BFD0EA', F_LABEL, 'center'); T(c, str(v), xx, 340, 150, col, F_TITLE, 'center'); T(c, 'SEATS', xx, 400, 30, '#BFD0EA', F_LABEL, 'center')
    if flip > .6: T(c, 'RULING SIDE LOSES', 500, 500, 44, CORAL, F_TITLE, 'center')
    c.restore()

# ---------------------------------------------------------------- 401(k) statement (n010, n103)
def k401(c, x, y, rot=3, glow=0.0, tiny=0.0):
    """Retirement statement; one line (a fund holding Goldman) glows; tiny 0..1 = a small deduction line appears."""
    card(c, x, y, 700, 860, rot, PAPER, '#F4F7FB', r=6)
    T(c, '401(k) STATEMENT', 350, 70, 40, INK, F_TITLE, 'center'); T(c, 'ACCOUNT HOLDER: A. SAVER', 60, 130, 24, GREY, F_TYPE)
    rows = ['S&P 500 INDEX FUND', 'TARGET DATE 2045', 'BOND FUND', 'LARGE-CAP FUND', 'CASH']
    for i, rw in enumerate(rows):
        yy = 230 + i * 100; hl = glow if i == 3 else 0
        if hl > 0: c.drawRect(skia.Rect(40, yy - 46, 660, yy + 30), P(GOLD, a=int(110 * hl)))
        T(c, rw, 60, yy, 28, INK, F_TYPE); T(c, f'${[18420, 22190, 9840, 15730, 2110][i]:,}', 640, yy, 28, INK, F_LABEL, 'right')
        if i == 3 and hl > 0:   # tiny bank-tower icon on the glowing line
            c.drawRect(skia.Rect(320, yy - 36, 346, yy + 4), P('#6B96C3')); T(c, 'GS', 333, yy - 8, 14, '#FFFFFF', F_LABEL, 'center')
    if tiny > 0: c.drawRect(skia.Rect(60, 760, 60 + 200 * tiny, 772), P(CORAL)); T(c, 'fine, your share', 280, 774, 22, CORAL, F_TYPE) if tiny > .5 else None
    c.restore()

# ---------------------------------------------------------------- birthday banner (n055)
def banner(c, x, y, w=1200, txt='HAPPY BIRTHDAY JHO', drop=1.0):
    d = _ease(drop); yy = y - 400 * (1 - d)
    c.save(); c.translate(x, yy); c.drawRect(skia.Rect(-w / 2, -60, w / 2, 60), P('#C8102E')); c.drawRect(skia.Rect(-w / 2, 40, w / 2, 60), P('#8E0F20'))
    T(c, txt, 0, 22, 78, '#FFE48A', F_TITLE, 'center'); c.drawCircle(-w / 2, -60, 12, P('#FFE48A')); c.drawCircle(w / 2, -60, 12, P('#FFE48A')); c.restore()

# ---------------------------------------------------------------- police tape (n085)
def police_tape(c, x0, y0, x1, y1, t=0.0, txt='POLICE LINE'):
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0)); L = math.hypot(x1 - x0, y1 - y0)
    c.save(); c.translate(x0, y0); c.rotate(math.radians(ang) + .02 * math.sin(t * 4)); c.drawRect(skia.Rect(0, -30, L, 30), P(OBJ_AMBER_F6D23A))
    for i in range(int(L // 70) + 1): T(c, txt, i * 340 + 10, 12, 34, '#1B1B22', F_TITLE)
    c.restore()

# ---------------------------------------------------------------- gavel (n099)
def gavel(c, x, base, s=1.0, hit=0.0):
    """Judge's gavel on its sound block (flat look). hit 0..1 swings the head down onto the block (owner, 4 Dec 2026: real size on the bench)."""
    r = _at(c, x, base, s); _sh(c, 90, 0, 40)
    r.fill(rr(-70, -26, 70, 0, 8), '#6B4222', '#3E2412', .6); r.fill(rr(-62, -32, 62, -22, 5), '#8A5A33', depth=.2)       # sound block
    k = min(max(hit, 0.0), 1.0); k = k * k
    c.save(); c.translate(150, -60); c.rotate(-45 * (1 - k))                                                        # pivot = the judge's hand end
    r.fill(rr(-150, -8, 0, 8, 6), '#A56C3A', '#6B4222', .4)                                                        # handle
    r.fill(rr(-190, -34, -110, 34, 14), '#8A5A33', '#5E3A1E', .8); c.drawRect(skia.Rect(-165, -34, -155, 34), P(GOLD))   # head + band
    c.restore()
    if k >= 1:
        for a in (200, 240, 300, 340): c.drawLine(80 * math.cos(math.radians(a)), -30 + 50 * math.sin(math.radians(a)), 120 * math.cos(math.radians(a)), -30 + 80 * math.sin(math.radians(a)), P(GOLD, stroke=5))
    c.restore()

# ---------------------------------------------------------------- wire slip / money bag (n019, n035)
def money_bag(c, x, base, s=1.0):
    r = _at(c, x, base, s); _sh(c, 120, 0)
    r.fill(skia.Path().addOval(skia.Rect(-110, -200, 110, 0)), '#B89B5E', '#8A7240', 1.0); r.fill(rr(-50, -230, 50, -190, 10), '#9A7F46', depth=.4)
    c.drawRect(skia.Rect(-56, -212, 56, -196), P('#C8102E')); T(c, '$', 0, -80, 90, '#FFF2C2', F_TITLE, 'center'); c.restore()

# ---------------------------------------------------------------- whale shadow over the casino (n014), screen-space life
def whale_shadow(c, t, y=420, s=1.0, speed=170):
    x = -500 + (t * speed) % 3000; c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-340, 0); p.cubicTo(-200, -120, 200, -120, 330, -20); p.lineTo(470, -80); p.lineTo(440, 10); p.lineTo(480, 90); p.lineTo(320, 20)
    p.cubicTo(200, 120, -200, 110, -340, 0); p.close()
    c.drawPath(p, P('#05081A', a=150, blur=10)); c.restore()

# ---------------------------------------------------------------- last frame of the movie on a theatre screen (n112)
def reel_last_frame(c, x0, y0, x1, y1, k=1.0):
    """Film frame inside a screen box: a silhouette behind a cell door that closes (k 0..1)."""
    w, h = x1 - x0, y1 - y0; c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); c.drawRect(skia.Rect(x0, y0, x1, y1), P('#241C14'))
    c.drawOval(skia.Rect(x0 + w * .35, y0 + h * .2, x0 + w * .65, y0 + h * .98), P('#0A0A0F', a=230))
    c.drawCircle(x0 + w * .5, y0 + h * .3, h * .1, P('#0A0A0F'))
    for i in range(7):
        bx = x0 + w * (.08 + i * .14); c.drawRect(skia.Rect(bx, y0 - 10, bx + 16, y0 + (h + 10) * min(1, k * 1.2)), P('#8A93A8'))
    c.restore()

# ================================================================ preview sheet
if __name__ == '__main__':
    from PIL import Image
    out = HERE / 'previews'; out.mkdir(exist_ok=True)
    items = [('passport', lambda c: passport(c, 480, 320, uk=1, us=1)), ('org_chart', lambda c: org_chart(c, 480, 320, 1, .5)), ('family_tree', lambda c: family_tree(c, 480, 320, 1, .6)),
             ('prison_calendar', lambda c: prison_calendar(c, 480, 320, 1, .8)), ('cell_door', lambda c: cell_door(c, 480, 560, .9, 1, '10 YRS', 'ROGER NG')), ('stadium', lambda c: stadium(c, 480, 320, 1.4)),
             ('silhouettes', lambda c: [silhouette(c, 160 + i * 160, 600, .8, lit=l, cross=cr, badge=b) for i, (l, cr, b) in enumerate(((0, 0, None), (0, 1, None), (1, 0, 'NONE'), (1, 0, None)))]),
             ('mansion_photo', lambda c: mansion_photo(c, 480, 320, s=2.0)), ('results_board', lambda c: results_board(c, 480, 320, 1)), ('k401', lambda c: k401(c, 480, 320, 3, 1, 1)),
             ('banner', lambda c: banner(c, 480, 300, 900)), ('police_tape', lambda c: police_tape(c, 40, 500, 920, 200)), ('gavel', lambda c: gavel(c, 480, 600, 1.4, 1)),
             ('money_bag', lambda c: money_bag(c, 480, 600, 1.6)), ('whale_shadow', lambda c: (c.drawRect(skia.Rect(0, 0, 960, 640), P('#8A5A3A')), whale_shadow(c, 3.0, 320, .8))), ('reel_last_frame', lambda c: reel_last_frame(c, 80, 80, 880, 560, 1))]
    sheet = Image.new('RGB', (4 * 480, 4 * 320), (226, 220, 206)); tmp = HERE / 'previews' / '_t2.png'
    for i, (n, fn) in enumerate(items):
        s = skia.Surface(960, 640); c = s.getCanvas(); c.clear(skia.Color(236, 230, 216)); fn(c); c.drawString(n, 12, 34, skia.Font(None, 30), P('#B00020'))
        tmp.unlink(missing_ok=True); s.makeImageSnapshot().save(str(tmp), skia.kPNG); sheet.paste(Image.open(tmp).convert('RGB').resize((480, 320)), ((i % 4) * 480, (i // 4) * 320))
    f = out / 'props2_1.jpg'; f.unlink(missing_ok=True); sheet.save(str(f), quality=88); print(f)
