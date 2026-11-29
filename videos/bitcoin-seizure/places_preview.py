"""Owner preview of PENDING places (29 Nov 2026). Run from the skill folder:
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/bitcoin-seizure/places_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render
from engine.actor import Actor
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM = '#9FB8F0'
def act(who, x, y, s, face=.3, **e): return Actor(who, x, y, s, face=face, rim=RIM).pose(.2, ('down', 'down')).expression(0, **e)
stills = [render.still(shots.wide('night/mining_farm', [act('analyst', 960, 1000, .9, mouth='o')]), 1.0, str(OUT / 'pv_mining_farm.png')),
          render.still(shots.wide('night/prince_hq', [act('chen', 760, 900, .6, mouth='flat')]), 1.0, str(OUT / 'pv_prince_hq.png'))]
render.contact_sheet(stills, str(OUT / 'places_1.jpg'), cols=2); print(OUT / 'places_1.jpg')
