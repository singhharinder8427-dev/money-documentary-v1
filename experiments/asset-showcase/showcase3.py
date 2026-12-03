"""Showcase v3 (owner, 3 Dec 2026): LIGHT illustration backgrounds, dark text, 3D icons kept.
Writes light_sheet.png + still3_1..5.png into this folder."""
import sys, pathlib, skia
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / '.claude/skills/documentary-animator')); sys.path.insert(0, str(OUT))
from engine import widgets as w
from engine.widgets import text_card
from engine.actor import Actor
from engine.core import W, H, F_TYPE, F_TITLE
import illus_bg_light as B
INK, CORAL, GOLD_D = B.INK, '#E0592A', '#C77800'

def surf(name): s = skia.Surface(W, H); c = s.getCanvas(); B.draw(c, name); return s, c
def save(s, n): s.makeImageSnapshot().save(str(OUT / n), skia.kPNG); print(n)

def sheet():
    big = skia.Surface(W, H); bc = big.getCanvas(); bc.clear(skia.ColorWHITE); cw, ch = W // 4, H // 3
    for i, n in enumerate(B.NAMES):
        s, _ = surf(n); x, y = (i % 4) * cw, (i // 4) * ch
        bc.drawImageRect(s.makeImageSnapshot(), skia.Rect(x + 4, y + 4, x + cw - 4, y + ch - 30), skia.SamplingOptions(skia.FilterMode.kLinear))
        w.text(bc, n, x + 10, y + ch - 6, 26, INK)
    save(big, 'light_sheet.png')

def s1():   # headline reveal on peach rays
    s, c = surf('peach_rays')
    w.text(c, '$40 TRILLION', 960, 560, 210, INK, tf=F_TITLE, align='center')
    w.text(c, 'AND NOBODY NOTICED', 960, 690, 76, CORAL, align='center')
    for name, x, y, sz, r in (('money-bag', 260, 300, 200, -12), ('dollar', 1660, 280, 180, 14), ('fire', 1650, 830, 190, 8), ('chart', 270, 830, 190, -8)):
        w.icon(c, name, x, y, 1.0, size=sz, rot=r)
    save(s, 'still3_1.png')

def s2():   # typed quote on the white torn note over sky blue
    s, c = surf('torn_note')
    text_card(c, '"We will never run out of money. We can always print more."', 9.0, ('print', 'more."'), bg=None, size=72, color=INK,
              box=(260, 360, 1660, 720), tf=F_TYPE, gold=CORAL)
    w.icon(c, 'megaphone', 1700, 230, 1.0, size=180, rot=10); w.date_tag(c, 'WASHINGTON, 2026', 1.0)
    save(s, 'still3_2.png')

def s3():   # loss number on graph paper, coral falling line
    s, c = surf('chart_down')
    w.text(c, '-$1.7 TRILLION', 960, 470, 170, CORAL, tf=F_TITLE, align='center')
    w.text(c, 'WIPED OUT IN ONE MORNING', 960, 590, 70, INK, align='center')
    w.icon(c, 'thumb-down', 430, 760, 1.0, size=190, rot=-10); w.icon(c, 'credit-card', 1490, 760, 1.0, size=200, rot=12)
    w.tag(c, 'SAVINGS', 430, 900, 1.0, rot=-6); w.tag(c, 'DEBT', 1490, 905, 1.0, rot=5)
    save(s, 'still3_3.png')

def s4():   # character in a bright day city, icons as props, name tag
    s, c = surf('city_day')
    Actor('scammer', 640, 1010, 1.55, face=.25, mouth='smirk', eyes='half', brow=.2).draw(c, 1.0)
    for name, x, y, sz, r in (('lock', 1230, 300, 160, -8), ('locker', 1500, 460, 210, 6), ('key', 1220, 620, 160, 14), ('money', 1540, 760, 190, -6)):
        w.icon(c, name, x, y, 1.0, size=sz, rot=r)
    w.tag(c, 'OFFSHORE', 1500, 600, 1.0, rot=-4, hang=(1500, 555)); w.lower_third(c, 'THE SCAMMER', 'MOVING THE MONEY', 1.0)
    save(s, 'still3_4.png')

def s5():   # before / after on the bright split
    s, c = surf('split_bright')
    w.text(c, 'BEFORE', 480, 300, 100, INK, tf=F_TITLE, align='center'); w.text(c, 'AFTER', 1440, 300, 100, CORAL, tf=F_TITLE, align='center')
    w.icon(c, 'wallet', 480, 560, 1.0, size=300, rot=-6); w.icon(c, 'trash-can', 1440, 560, 1.0, size=280, rot=6)
    w.text(c, '$12,400 SAVED', 480, 820, 76, INK, align='center'); w.text(c, '$0 LEFT', 1440, 820, 76, CORAL, align='center')
    save(s, 'still3_5.png')

if __name__ == '__main__':
    sheet(); s1(); s2(); s3(); s4(); s5()
