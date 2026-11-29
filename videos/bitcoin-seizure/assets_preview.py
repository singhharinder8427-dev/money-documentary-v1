"""Owner preview / QA sheet: courtroom, judge, auction room, props, flags (29 Nov 2026). Stills only, no video. Run from the skill folder:
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/bitcoin-seizure/assets_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render, widgets as Wd, anim, props_btc as P
from engine.actor import Actor
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM = '#9FB8F0'
def act(who, x, y, s, face=.3, **e): return Actor(who, x, y, s, face=face, rim=RIM).pose(.2, ('down', 'down')).expression(0, **e)

def props(c, t):
    Wd.framed_bg(c)
    P.wallet(c, 330, 260, .55, t=1.2, drain=.45); P.address_match(c, 980, 250, .55, u=1); P.golden_key(c, 1600, 250, .7, glint=.5)
    P.watch(c, 230, 760, .9, t=7); P.yacht(c, 720, 760, .6, t=1); P.jet(c, 1240, 740, .55); P.painting(c, 1700, 760, .55)
def props2(c, t):
    Wd.framed_bg(c)
    P.gavel(c, 380, 360, 1.2, slam=1); P.wallet(c, 1150, 330, .6, lock=1)
    for i, k in enumerate(('cambodia', 'uk', 'usa', 'china')): anim.flag(c, k, 300 + i * 440, 820, 300, 190, t=.6)
    for i in range(5): P.btc_coin(c, 1500 + i * 70, 600, 30, rot=i * .5)

stills = [render.still(shots.wide('night/courtroom', [act('lawyer', 480, 1000, 1.0, mouth='flat'), act('saver', 1440, 1000, 1.0, face=-.3, mouth='flat')]), 1.0, str(OUT / 'pv_courtroom.png')),
          render.still(shots.wide('night/courtroom_bench', [act('judge', 960, 640, .85, mouth='flat')]), 1.0, str(OUT / 'pv_judge.png')),
          render.still(shots.wide('night/auction', [act('banker', 1480, 640, .6, mouth='smile'), act('grad', 360, 800, .8, mouth='o')]), 1.0, str(OUT / 'pv_auction.png')),
          render.still(props, 1.0, str(OUT / 'pv_props.png')),
          render.still(props2, 1.0, str(OUT / 'pv_props2.png'))]
render.contact_sheet(stills, str(OUT / 'qa_assets.jpg'), cols=2); print(OUT / 'qa_assets.jpg')
