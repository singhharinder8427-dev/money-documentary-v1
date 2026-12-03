"""Showcase v5 (owner, 3 Dec 2026): the liked paper style (still3_3 / 4_2 / 4_3 / 4_4) as PROPS inside our LOCKED sets with our LOCKED cast.
Paper props: chart card (graph paper + line), bar card (dotted paper + bars), receipt (typed, total, stamp).
Writes still5_1..5.png into this folder."""
import sys, pathlib, skia
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / '.claude/skills/documentary-animator')); sys.path.insert(0, str(OUT))
from engine import widgets as w
from engine.sets import get_set
from engine.actor import Actor
from engine.core import W, H, F_TITLE, F_TYPE
from illus_bg import P, grad, poly, fill
INK, CORAL, BLUE, LINE = '#1B2340', '#E0592A', '#2F80C8', '#BFD6EA'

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

def scene(set_name, actors, props, n, hud=(), back=()):
    s = skia.Surface(W, H); c = s.getCanvas(); st = get_set(set_name)
    st.draw(c, back=[lambda c, a=a: a.draw(c, 1.0) for a in back], front=[lambda c, a=a: a.draw(c, 1.0) for a in actors] + props)
    for f in hud: f(c)
    s.makeImageSnapshot().save(str(OUT / f'still5_{n}.png'), skia.kPNG); print('still5', n)

def s1():   # boardroom: analyst presents the bar chart card
    st = get_set('day/boardroom')
    a = Actor('analyst', 560, 1060, 1.0, rim=st.rim, light=st.light, face=.35, mouth='open', brow=.2, arms=None); a.pose(0, ('down', 'present'))
    scene('day/boardroom', [a], [lambda c: bar_card(c, 1260, 470, 'HOUSE PRICES: 3X', [('2015', .3, LINE), ('2020', .58, BLUE), ('2025', 1.0, CORAL)]),
                                lambda c: w.icon(c, 'rocket', 1640, 230, 1.0, size=150, rot=20)], 1,
          [lambda c: w.lower_third(c, 'THE ANALYST', 'BOARD MEETING', 1.0)])

def s2():   # bank: the saver with the bailout receipt at the teller counter
    st = get_set('day/bank')
    a = Actor('saver', 640, 1020, 1.0, rim=st.rim, light=st.light, face=.3, mouth='o', eyes='wide', brow=.4); a.pose(0, ('down', 'hold'))
    scene('day/bank', [a], [lambda c: receipt(c, 1200, 560, 'BAILOUT RECEIPT', [('BANKS', '$245.0 B'), ('INSURERS', '$67.8 B'), ('CAR MAKERS', '$79.7 B'), ('OTHER', '$47.5 B')], '$440 B', 'PAID'),
                            lambda c: w.icon(c, 'money-bag', 1620, 880, 1.0, size=170, rot=-8), lambda c: w.tag(c, 'TAXPAYERS', 1620, 990, 1.0, rot=4)], 2)

def s3():   # stock exchange: trader in shock, falling chart card held up big
    st = get_set('day/stock_exchange')
    a = Actor('trader', 470, 1070, 1.25, rim=st.rim, light=st.light, face=.3, mouth='o', eyes='wide', brow=.6, sweat=1.0); a.pose(0, ('shrug', 'shrug'))
    scene('day/stock_exchange', [a], [lambda c: chart_card(c, 1260, 520, '-$1.7 TRILLION', 'WIPED OUT IN ONE MORNING', up=False),
                                      lambda c: w.icon(c, 'thumb-down', 1660, 840, 1.0, size=170, rot=10)], 3,
          [lambda c: w.date_tag(c, 'NEW YORK, 9:30 AM', 1.0)])

def s4():   # kitchen: retiree with the monthly bills receipt, OVERDUE stamp
    st = get_set('day/kitchen')
    a = Actor('retiree', 560, 1000, 1.0, rim=st.rim, light=st.light, face=.3, mouth='flat', eyes='half', brow=-.3); a.pose(0, ('chin', 'down'))
    scene('day/kitchen', [a], [lambda c: receipt(c, 1160, 520, 'MONTHLY BILLS', [('RENT', '$1,850'), ('POWER', '$212'), ('MEDS', '$640'), ('CARD', '$538')], '$3,240', 'OVERDUE', rot=-4),
                               lambda c: w.icon(c, 'calculator', 1560, 860, 1.0, size=160, rot=10)], 4)

def s5():   # night office: CEO behind the desk, profit chart card pinned on the window (paper look on a dark set)
    st = get_set('night/office')
    a = Actor('ceo', 930, 950, 1.08, rim=st.rim, light=st.light, face=-.2, mouth='smirk', eyes='half'); a.pose(0, ('cross', 'cross'))
    scene('night/office', [], [lambda c: chart_card(c, 1500, 330, '+$900 BILLION', 'PROFIT IN ONE YEAR', up=True, w_=640, h_=400, rot=3),
                                lambda c: w.icon(c, 'trophy', 330, 520, 1.0, size=150, rot=-8)], 5,
          [lambda c: w.lower_third(c, 'THE CEO', 'RECORD YEAR', 1.0)], back=[a])   # behind the desk

if __name__ == '__main__':
    s1(); s2(); s3(); s4(); s5()
