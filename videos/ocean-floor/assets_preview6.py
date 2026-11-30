"""Owner preview + QA, batch 6 (30 Nov 2026): water column, seabed top / close, ISA HQ, extra story props, and the foreground-drift
option (two stills of the same shot, t=0 and t=6 s). Stills only. Run from the skill folder:
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/ocean-floor/assets_preview6.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render, widgets as Wd, props_ocean as P
from engine.actor import Actor
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM = '#9FB8F0'
def act(who, x, y, s, face=.3, arms=('down', 'down'), **e): return Actor(who, x, y, s, face=face, rim=RIM).pose(0, arms).expression(0, **e)

def mid(c, t): P.collector(c, 960, 760, .55, t=t, lamps=True); P.depth_gauge(c, 1700, 560, .8, depth=9000)
def top(c, t): P.growth_ruler(c, 960, 860, .8, u=1)
def close(c, t): Wd.tag(c, 'LIFE ON THE ROCKS', 1300, 420, 1, hang=(1100, 560))
def pa(c, t): Wd.framed_bg(c); P.products(c, 900, 360, 1.0, t=t, u=1, streams=1, src=(-560, 40)); P.nodule(c, 340, 400, 70); P.pressure_cup(c, 520, 900, .8, crush=1); P.thermometer(c, 1300, 780, .7)
def pb(c, t): Wd.framed_bg(c); P.age_bar(c, 960, 260, 1.0, u=1); P.sponsor_chain(c, 960, 700, .8, u=1)
def pc(c, t): Wd.framed_bg(c); P.door(c, 330, 1000, .9, open_k=.8, behind='usa', t=t); P.hourglass(c, 850, 560, .9, u=.4); P.no_icons(c, 1450, 360, .8, u=1); P.document(c, 1450, 820, .45, 'letter', rot=3)
def pd(c, t): Wd.framed_bg(c); P.hands_pass(c, 960, 640, 1.0, u=.75, t=t)
def loud(c, t): P.collector(c, 1100, 900, .8, t=t, livery='generic', intake=1, plume=.8, noise=1)
lab = lambda: [act('sweetman', 640, 900, 1.0, face=.3, mouth='open'), act('scientist', 1240, 900, 1.0, face=-.3, mouth='o')]
near = lambda c, t: P.specimen_jar(c, 1560, 900, .5, t=t)
stills = [render.still(shots.wide('night/midwater', overlay=mid), 1.0, str(OUT / 'pv_midwater.png')),
          render.still(shots.wide('night/seabed_top', overlay=top), 1.0, str(OUT / 'pv_seabed_top.png')),
          render.still(shots.wide('night/seabed_close', overlay=close), 1.0, str(OUT / 'pv_seabed_close.png')),
          render.still(shots.wide('night/isa_hq', [act('diplomat', 560, 900, .65, face=.3, mouth='smile')]), 1.0, str(OUT / 'pv_isa_hq.png')),
          render.still(shots.wide('night/seabed', overlay=loud), 2.0, str(OUT / 'pv_collector_loud.png')),
          render.still(pa, 1.0, str(OUT / 'pv_props6_a.png')), render.still(pb, 1.0, str(OUT / 'pv_props6_b.png')),
          render.still(pc, 1.0, str(OUT / 'pv_props6_c.png')), render.still(pd, 1.0, str(OUT / 'pv_props6_d.png')),
          render.still(shots.wide('night/marine_lab', lab(), drift=1, near=near), 0.0, str(OUT / 'pv_drift_t0.png')),
          render.still(shots.wide('night/marine_lab', lab(), drift=1, near=near), 6.0, str(OUT / 'pv_drift_t6.png'))]
render.contact_sheet(stills, str(OUT / 'qa_batch6.jpg'), cols=3); print(OUT / 'qa_batch6.jpg')
