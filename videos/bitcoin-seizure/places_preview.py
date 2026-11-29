"""Owner preview / QA sheet of the new places (29 Nov 2026), each with a character in front. Stills only, no video. Run from the skill folder:
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/bitcoin-seizure/places_preview.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render
from engine.actor import Actor
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM = '#9FB8F0'
def act(who, x, y, s, face=.3, **e): return Actor(who, x, y, s, face=face, rim=RIM).pose(.2, ('down', 'down')).expression(0, **e)
PLACES = [('mining_farm', [act('analyst', 960, 1000, .9, mouth='o')]),
          ('prince_hq', [act('chen', 760, 900, .6, mouth='flat')]),
          ('compound', [act('grad', 960, 960, .75, face=-.3, mouth='flat')]),
          ('scam_floor', [act('scammer', 960, 1040, 1.0, mouth='smile')]),
          ('phone_farm', [act('agent', 960, 1010, 1.0, mouth='o')]),
          ('brooklyn_court', [act('reporter2', 700, 900, .6, mouth='flat'), act('lawyer', 1220, 900, .6, face=-.3, mouth='flat')])]
stills = [render.still(shots.wide('night/' + n, cast), 1.0, str(OUT / f'pv_{n}.png')) for n, cast in PLACES]
render.contact_sheet(stills, str(OUT / 'qa_places.jpg'), cols=2); print(OUT / 'qa_places.jpg')
