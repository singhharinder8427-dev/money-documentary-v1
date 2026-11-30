"""Owner preview, batch 2 (30 Nov 2026): ship at sea, ship deck, control room, winch, lander. Stills only. Run from the skill folder:
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/ocean-floor/assets_preview2.py
   (Characters here are LOCKED stand-ins; the geologist / engineers are built in batch 3.)"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render, widgets as Wd, anim, props_ocean as P
from engine.actor import Actor
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM = '#9FB8F0'
def act(who, x, y, s, face=.3, **e): return Actor(who, x, y, s, face=face, rim=RIM).pose(.2, ('down', 'down')).expression(0, **e)

def sea(c, t): anim.flag(c, 'china', 780, 70, 70, 46, t=t)
def winch(c, t): Wd.framed_bg(c); P.winch(c, 860, 520, 1.0, t=t, pay=1, cable=420); Wd.tag(c, 'HAIWEI GD11000', 1500, 230, 1, hang=(1290, 340))
def seabed(c, t): P.lander(c, 1150, 930, .8, t=t, sensor=1); P.bubbles(c, 700, 930, .8, t=t, spark=.6)

stills = [render.still(shots.wide('night/ship_sea', overlay=sea), 1.0, str(OUT / 'pv_ship_sea.png')),
          render.still(shots.wide('night/ship_deck', [act('analyst', 720, 1010, 1.0, mouth='smile'), act('clerk', 1260, 1010, 1.0, face=-.3, mouth='o')]), 1.0, str(OUT / 'pv_ship_deck.png')),
          render.still(shots.wide('night/control_room', [act('worker', 640, 1040, 1.0, face=-.2, mouth='flat'), act('grad', 1280, 1040, 1.0, face=-.4, mouth='o')]), 1.0, str(OUT / 'pv_control_room.png')),
          render.still(winch, 1.0, str(OUT / 'pv_winch.png')),
          render.still(shots.wide('night/seabed', overlay=seabed), 2.0, str(OUT / 'pv_lander.png'))]
render.contact_sheet(stills, str(OUT / 'qa_batch2.jpg'), cols=2); print(OUT / 'qa_batch2.jpg')
