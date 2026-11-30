"""Owner preview, batch 1 (30 Nov 2026): seabed sets + the 4 metaphor props + Kunpeng collector. Stills only, no video. Run from the skill folder:
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/ocean-floor/assets_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render, widgets as Wd, props_ocean as P
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)

def seabed_wide(c, t):
    P.collector(c, 1240, 900, .8, t=t, intake=.8, plume=.7)
    P.bubbles(c, 430, 900, 1.0, t=t, spark=.8)
def seabed_low(c, t):
    P.chessboard(c, 960, 1000, 1.0, red=1, blue=1, nauru=1, door=1)
def hand(c, t):
    Wd.framed_bg(c); P.hand_rock(c, 600, 520, 1.0, t=t); P.hand_rock(c, 1380, 520, 1.0, crack=1, glow=1, t=t)
def metals(c, t):
    Wd.framed_bg(c); P.metal_chips(c, 760, 520, 1.0, u=1); P.depth_gauge(c, 1620, 560, .95, depth=17500)

stills = [render.still(shots.wide('night/seabed', overlay=seabed_wide), 2.0, str(OUT / 'pv_seabed_collector.png')),
          render.still(shots.wide('night/seabed_low', overlay=seabed_low), 2.0, str(OUT / 'pv_seabed_chess.png')),
          render.still(hand, 1.0, str(OUT / 'pv_rock_hand.png')),
          render.still(metals, 1.0, str(OUT / 'pv_metals_gauge.png'))]
render.contact_sheet(stills, str(OUT / 'qa_batch1.jpg'), cols=2); print(OUT / 'qa_batch1.jpg')
