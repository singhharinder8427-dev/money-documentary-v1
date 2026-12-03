"""Showcase v4 (owner, 3 Dec 2026): 5 stills in the still3_3 recipe - clean light paper ground, ONE simple drawn element,
big Alfa Slab number, navy Barlow line, small 3D icons with paper tags. Writes still4_1..5.png into this folder."""
import sys, math, random, pathlib, skia
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / '.claude/skills/documentary-animator')); sys.path.insert(0, str(OUT))
from engine import widgets as w
from engine.core import W, H, F_TITLE, F_LABEL, F_TYPE
from illus_bg import P, grad, poly, fill
INK, CORAL, BLUE, GOLD, LINE = '#1B2340', '#E0592A', '#2F80C8', '#E8A01C', '#BFD6EA'

def paper(c, kind):
    c.drawRect(skia.Rect(0, 0, W, H), grad(0, H, ['#FFFFFF', '#F4F7FB']))
    if kind == 'grid':
        for x in range(0, W, 80): c.drawLine(x, 0, x, H, P(LINE, stroke=1.5))
        for y in range(0, H, 80): c.drawLine(0, y, W, y, P(LINE, stroke=1.5))
    elif kind == 'dots':
        for x in range(40, W, 60):
            for y in range(40, H, 60): c.drawCircle(x, y, 2.6, P(LINE))
    elif kind == 'ruled':
        for y in range(140, H, 70): c.drawLine(0, y, W, y, P(LINE, stroke=2))
        c.drawLine(230, 0, 230, H, P('#F2A0A0', stroke=3))
def line(c, pts, col, wdt=10):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(col, stroke=wdt))
def save(s, n): s.makeImageSnapshot().save(str(OUT / n), skia.kPNG); print(n)
def new(): s = skia.Surface(W, H); return s, s.getCanvas()

def s1():   # debt on ruled notebook paper, number circled by hand in coral
    s, c = new(); paper(c, 'ruled')
    w.text(c, 'CREDIT CARD DEBT', 960, 330, 64, INK, align='center')
    w.text(c, '$12,400', 960, 560, 230, INK, tf=F_TITLE, align='center')
    c.drawOval(skia.Rect(470, 360, 1450, 640), P(CORAL, stroke=9))   # hand-drawn circle round the number
    w.text(c, 'AT 24% INTEREST', 960, 760, 70, CORAL, align='center')
    w.icon(c, 'credit-card', 1620, 330, 1.0, size=210, rot=12); w.tag(c, '24% APR', 1620, 470, 1.0, rot=5)
    w.icon(c, 'calculator', 330, 820, 1.0, size=190, rot=-10)
    save(s, 'still4_1.png')

def s2():   # growth bars on dotted paper
    s, c = new(); paper(c, 'dots')
    w.text(c, '3X IN 10 YEARS', 960, 250, 150, INK, tf=F_TITLE, align='center')
    for i, (x, hgt, col, lab) in enumerate(((560, 180, LINE, '2015'), (860, 330, BLUE, '2020'), (1160, 540, CORAL, '2025'))):
        fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x, 960 - hgt, x + 200, 960), 14, 14)), col, shadow=6)
        w.text(c, lab, x + 100, 1020, 54, INK, align='center')
    line(c, [(470, 960), (1450, 960)], INK, 5)
    w.icon(c, 'rocket', 1600, 560, 1.0, size=220, rot=20); w.icon(c, 'chart', 300, 640, 1.0, size=190, rot=-8); w.tag(c, 'HOUSE PRICES', 300, 790, 1.0, rot=-5)
    save(s, 'still4_2.png')

def s3():   # a receipt on light grey with the total and a coral PAID stamp
    s, c = new(); c.drawRect(skia.Rect(0, 0, W, H), grad(0, H, ['#F4F7FB', '#E6ECF3']))
    rnd = random.Random(3); x0, x1, y0, y1 = 610, 1310, 60, 1000
    edge = [(x0 + (x1 - x0) * i / 28, y1 + (14 if i % 2 else 0)) for i in range(29)]
    fill(c, poly([(x0, y0), (x1, y0)] + edge[::-1]), '#FFFFFF', shadow=16)
    w.text(c, 'BAILOUT RECEIPT', 960, 170, 58, INK, tf=F_TYPE, align='center')
    for i, (item, amt) in enumerate((('BANKS', '$245.0 B'), ('INSURERS', '$67.8 B'), ('CAR MAKERS', '$79.7 B'), ('OTHER', '$47.5 B'))):
        y = 290 + i * 80; w.text(c, item, 670, y, 46, INK, tf=F_TYPE); w.text(c, amt, 1250, y, 46, INK, tf=F_TYPE, align='right')
    c.drawLine(670, 640, 1250, 640, P(INK, stroke=3))
    w.text(c, 'TOTAL', 670, 740, 60, INK, tf=F_TITLE); w.text(c, '$440 B', 1250, 740, 80, CORAL, tf=F_TITLE, align='right')
    w.stamp(c, 'PAID', 1080, 880, 1.0, color=CORAL, rot=-12, size=120)
    w.icon(c, 'money-bag', 330, 360, 1.0, size=210, rot=-10); w.tag(c, 'TAXPAYERS', 330, 520, 1.0, rot=-5)
    w.icon(c, 'locker', 1600, 700, 1.0, size=220, rot=8)
    save(s, 'still4_3.png')

def s4():   # profit on graph paper, blue rising line (the still3_3 twin for gains)
    s, c = new(); paper(c, 'grid')
    line(c, [(0, 1000), (300, 980), (560, 990), (820, 930), (1100, 900), (1380, 820), (1640, 760), (W, 640)], BLUE)
    w.text(c, '+$900 BILLION', 960, 470, 170, BLUE, tf=F_TITLE, align='center')
    w.text(c, 'PROFIT IN ONE YEAR', 960, 590, 70, INK, align='center')
    w.icon(c, 'trophy', 430, 760, 1.0, size=190, rot=-8); w.icon(c, 'money', 1490, 640, 1.0, size=200, rot=10)
    w.tag(c, 'RECORD', 430, 900, 1.0, rot=-6); w.tag(c, 'CASH', 1490, 780, 1.0, rot=5)
    save(s, 'still4_4.png')

def s5():   # date page: calendar date big, coral underline, one-line event
    s, c = new(); paper(c, 'grid')
    w.text(c, 'FRIDAY', 960, 300, 70, CORAL, align='center')
    w.text(c, 'MARCH 10, 2023', 960, 500, 160, INK, tf=F_TITLE, align='center')
    line(c, [(420, 560), (1500, 548)], CORAL, 12)
    w.text(c, 'THE DAY THE BANK FELL', 960, 680, 76, INK, align='center')
    w.icon(c, 'calender', 330, 820, 1.0, size=200, rot=-8); w.icon(c, 'bell', 1600, 820, 1.0, size=190, rot=10)
    w.tag(c, '48 HOURS', 1600, 960, 1.0, rot=5)
    save(s, 'still4_5.png')

if __name__ == '__main__':
    s1(); s2(); s3(); s4(); s5()
