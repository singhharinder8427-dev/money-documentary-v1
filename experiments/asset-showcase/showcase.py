"""5 showcase stills of the new imported assets (owner, 3 Dec 2026): icons, recoloured backgrounds, text stages, a wipe transition.
Run: D:\\pyenv\\Scripts\\python.exe experiments\\asset-showcase\\showcase.py  -> experiments/asset-showcase/still_1..5.png"""
import sys, pathlib, subprocess, numpy as np, skia
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / '.claude/skills/documentary-animator'))
from engine import widgets as w, stages
from engine.actor import Actor
from engine.core import W, H, GOLD, WHITE, NAVY, ORANGE, F_TITLE

def raw_bg(c, name):   # the recoloured picture alone (no frosted card)
    c.drawImageRect(skia.Image.open(str(ROOT / 'assets/bg' / f'{name}.jpg')), skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear))

def save(s, n): s.makeImageSnapshot().save(str(OUT / f'still_{n}.png'), skia.kPNG); print('still', n)

def still1():   # comic explosion headline: the big reveal
    s = skia.Surface(W, H); c = s.getCanvas(); raw_bg(c, 'bg2/j51')
    w.pop_label(c, '$40 TRILLION', 960, 520, 1.0, color=NAVY, size=170, rot=-5, stroke=0)
    w.pop_label(c, 'AND NOBODY NOTICED', 960, 650, 1.0, color=WHITE, size=70, rot=-5, stroke=14)
    for name, x, y, sz, r in (('money-bag', 300, 300, 230, -12), ('dollar', 1630, 280, 200, 14), ('fire', 1600, 820, 210, 8), ('chart', 320, 820, 210, -8)):
        w.icon(c, name, x, y, 1.0, size=sz, rot=r)
    save(s, 1)

def still2():   # typed quote on a library background behind the frosted card
    s = skia.Surface(W, H); c = s.getCanvas()
    stages.text(c, 'img:abstract/039', '"We will never run out of money. We can always print more."', 9.0, gold_words=('print', 'more."'), dur=3.0)
    w.icon(c, 'megaphone', 1560, 250, 1.0, size=190, rot=10)
    w.date_tag(c, 'WASHINGTON, 2026', 1.0)
    save(s, 2)

def still3():   # counter on a sunburst with icon badges + paper tags
    s = skia.Surface(W, H); c = s.getCanvas(); raw_bg(c, 'bg2/p13')
    w.counter(c, 960, 470, 0, 1_700_000_000_000, 1.0, label='WIPED OUT IN ONE MORNING', loss=True, size=110)
    w.icon(c, 'thumb-down', 430, 780, 1.0, size=200, rot=-10); w.icon(c, 'credit-card', 1490, 780, 1.0, size=210, rot=12)
    w.tag(c, 'SAVINGS', 430, 930, 1.0, rot=-6, color=NAVY); w.tag(c, 'DEBT', 1490, 935, 1.0, rot=5, color=NAVY)
    save(s, 3)

def still4():   # character scene: our cast in front of a library background, icons as thought props + name tag
    s = skia.Surface(W, H); c = s.getCanvas(); raw_bg(c, 'abstract/071')
    Actor('scammer', 700, 1010, 1.55, face=.25, mouth='smirk', eyes='half', brow=.2).draw(c, 1.0)
    for name, x, y, sz, r in (('lock', 1250, 300, 170, -8), ('locker', 1520, 470, 220, 6), ('key', 1240, 640, 170, 14), ('money', 1560, 780, 200, -6)):
        w.icon(c, name, x, y, 1.0, size=sz, rot=r)
    w.tag(c, 'OFFSHORE', 1520, 610, 1.0, rot=-4, hang=(1520, 560))
    w.lower_third(c, 'THE SCAMMER', 'MOVING THE MONEY', 1.0)
    save(s, 4)

def wipe_frame(n, t):   # one frame of a wipe transition with its alpha, recoloured from grey to navy/indigo
    tmp = OUT / '_wipe.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-c:v', 'libvpx-vp9', '-ss', str(t), '-i', str(ROOT / f'assets/transitions/wipe/wipe-{n:02d}.webm'),
                    '-frames:v', '1', str(tmp)], check=True)
    from PIL import Image
    a = np.asarray(Image.open(tmp).convert('RGBA'), float); tmp.unlink(); L = a[..., :3].mean(2, keepdims=True) / 255
    rgb = np.array([11, 18, 48]) * (1 - L) + np.array([58, 46, 110]) * L       # #0B1230 -> #3A2E6E
    rgba = np.dstack([rgb, a[..., 3]]).astype(np.uint8)
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)

def still5():   # transition mid-way: still 4 being wiped away by a navy stone wipe, revealing a quote card
    s = skia.Surface(W, H); c = s.getCanvas()
    c.drawImage(skia.Image.open(str(OUT / 'still_4.png')), 0, 0)
    c.drawImage(wipe_frame(21, 1.0), 0, 0)
    w.pop_label(c, 'MEANWHILE...', 960, 560, 1.0, color=GOLD, size=120, rot=-3, stroke=16)
    save(s, 5)

if __name__ == '__main__':
    still1(); still2(); still3(); still4(); still5()
