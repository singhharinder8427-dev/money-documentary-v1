"""Showcase v6 (owner, 3 Dec 2026): paper props + LOCKED cast inside the flat-vector sets of the latest video
(videos/national-debt/flat_sets.py), not the old print sets. Writes still6_1..5.png into this folder."""
import sys, pathlib, skia
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(__file__).parent
for p in (ROOT / '.claude/skills/documentary-animator', OUT, ROOT / 'videos/national-debt', ROOT / 'experiments/style-looks'): sys.path.insert(0, str(p))
import flat_sets   # registers the flat/* sets
from engine import widgets as w
from engine.sets import get_set
from engine.actor import Actor
from engine.paper import chart_card, bar_card, receipt, LINE, BLUE, CORAL
W, H, RIM = 1920, 1080, '#FFFFFF'

def scene(set_name, actors, props, n, hud=(), back=()):
    s = skia.Surface(W, H); c = s.getCanvas(); st = get_set(set_name)
    st.draw(c, back=[lambda c, a=a: a.draw(c, 1.0) for a in back], front=[lambda c, a=a: a.draw(c, 1.0) for a in actors] + props)
    for f in hud: f(c)
    s.makeImageSnapshot().save(str(OUT / f'still6_{n}.png'), skia.kPNG); print('still6', n)
def act(who, x, y, s, arms, **e): return Actor(who, x, y, s, rim=RIM, light=1, **e).pose(0, arms)

def s1():   # Fed boardroom: the CEO presents the profit chart card
    a = act('ceo', 520, 1040, 1.05, ('down', 'present'), face=.35, mouth='smirk', eyes='half')
    scene('flat/fed_board', [a], [lambda c: chart_card(c, 1250, 430, '+$900 BILLION', 'PROFIT IN ONE YEAR', up=True, w_=720, h_=450, rot=-2),
                                  lambda c: w.icon(c, 'trophy', 1660, 760, 1.0, size=160, rot=8), lambda c: w.tag(c, 'RECORD', 1660, 880, 1.0, rot=4)], 1,
          [lambda c: w.lower_third(c, 'THE CEO', 'RECORD YEAR', 1.0)])

def s2():   # Treasury cash room: the saver and the bailout receipt in front of the vault
    a = act('saver', 520, 1030, 1.0, ('down', 'hold'), face=.3, mouth='o', eyes='wide', brow=.4)
    scene('flat/cash_room', [a], [lambda c: receipt(c, 1250, 540, 'BAILOUT RECEIPT', [('BANKS', '$245.0 B'), ('INSURERS', '$67.8 B'), ('CAR MAKERS', '$79.7 B'), ('OTHER', '$47.5 B')], '$440 B', 'PAID'),
                                  lambda c: w.icon(c, 'money-bag', 1660, 880, 1.0, size=170, rot=-8), lambda c: w.tag(c, 'TAXPAYERS', 1660, 990, 1.0, rot=4)], 2)

def s3():   # day street: the trader in shock with the falling chart card
    a = act('trader', 450, 1060, 1.2, ('shrug', 'shrug'), face=.3, mouth='o', eyes='wide', brow=.6, sweat=1.0)
    scene('flat/street_day', [a], [lambda c: chart_card(c, 1260, 470, '-$1.7 TRILLION', 'WIPED OUT IN ONE MORNING', up=False),
                                   lambda c: w.icon(c, 'thumb-down', 1680, 820, 1.0, size=160, rot=10)], 3,
          [lambda c: w.date_tag(c, 'NEW YORK, 9:30 AM', 1.0)])

def s4():   # supermarket checkout: the retiree and a grocery receipt that went up
    a = act('retiree', 470, 1050, 1.05, ('chin', 'down'), face=.3, mouth='flat', eyes='half', brow=-.3)
    scene('flat/checkout', [a], [lambda c: receipt(c, 1250, 520, 'GROCERY RECEIPT', [('EGGS', '$6.49'), ('MILK', '$4.89'), ('BEEF', '$9.99'), ('COFFEE', '$14.50')], '$187', 'UP 38%', rot=-4),
                                 lambda c: w.icon(c, 'wallet', 1680, 860, 1.0, size=160, rot=10)], 4)

def s5():   # open house: the grad and the house-price bar card
    a = act('grad', 470, 1060, 1.1, ('down', 'present'), face=.35, mouth='o', eyes='wide', brow=.4)
    scene('flat/open_house', [a], [lambda c: bar_card(c, 1260, 470, 'HOUSE PRICES: 3X', [('2015', .3, LINE), ('2020', .58, BLUE), ('2025', 1.0, CORAL)]),
                                   lambda c: w.icon(c, 'key', 1680, 830, 1.0, size=150, rot=12), lambda c: w.tag(c, 'OUT OF REACH', 1640, 950, 1.0, rot=4)], 5,
          [lambda c: w.lower_third(c, 'THE GRAD', 'FIRST-TIME BUYER', 1.0)])

if __name__ == '__main__':
    s1(); s2(); s3(); s4(); s5()
