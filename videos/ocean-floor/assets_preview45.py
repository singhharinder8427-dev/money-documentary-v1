"""Owner preview + QA, batches 4-5 (30 Nov 2026): places, small props, logos, flags, diplomat / executive variants. Stills only.
   cd .claude/skills/documentary-animator && D:/pyenv/Scripts/python.exe ../../../videos/ocean-floor/assets_preview45.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from engine import shots, render, widgets as Wd, anim, logos, props_ocean as P
from engine.actor import Actor
from engine.kit import label, rect
from engine.core import NAVY, GOLD, WHITE, F_LABEL
OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True); RIM, DRIM = '#9FB8F0', '#FFE3A6'
def act(who, x, y, s, face=.3, arms=('down', 'down'), rim=RIM, **e): return Actor(who, x, y, s, face=face, rim=rim, light=-1 if rim == RIM else 1).pose(0, arms).expression(0, **e)
def cap(c, s, x, y): label(c, s, x, y, 30, WHITE, font=F_LABEL, align='center', skew=0)

def props_a(c, t):
    Wd.framed_bg(c); P.legend_ink(c, 620, 330, .9, u=1); P.timer(c, 1500, 330, .8, u=.6); P.lever(c, 1500, 820, .7, pull=1)
    P.rule_book(c, 330, 800, .8, 'UN RULES', '#5B92E5', rot=-6); P.rule_book(c, 700, 800, .8, 'US RULES', NAVY, rot=5); anim.flag(c, 'usa', 700, 640, 110, 66, t=.4); P.book_tower(c, 1080, 1000, .7)
def props_b(c, t):
    Wd.framed_bg(c)
    for i, k in enumerate(('treaty', 'order', 'application', 'funding', 'report')): P.document(c, 220 + i * 370, 540, .62, k, rot=(-3, 2, -2, 3, -1)[i])
def props_c(c, t):
    Wd.framed_bg(c); P.specimen_jar(c, 300, 700, 1.0, t=t); P.growth_ruler(c, 1140, 330, .9, u=1)
    for i, (n, nm) in enumerate((('noaa', 'NOAA'), ('tmc', 'TMC'), ('isa', 'ISA'), ('cn_flag', 'CREW PATCH'))):
        x = 760 + i * 250; logos.badge(c, n, x, 650, 80); cap(c, nm, x, 790)
    for i, k in enumerate(('nauru', 'germany', 'china', 'usa')): anim.flag(c, k, 760 + i * 250, 920, 200, 120, t=.6)
def mapc(c, t): Wd.framed_bg(c); P.ccz_map(c, 960, 540, 1.1, u=1, overlay=1)
def variants(c, t):
    Wd.framed_bg(c)
    for i, (w, nm) in enumerate((('diplomat', 'THE DIPLOMAT (director + UN lanyard)'), ('executive', 'THE EXECUTIVE (CEO + TMC badge)'))):
        Actor(w, 640 + i * 640, 760, 1.0, face=.2 - i * .4, light=1, rim=DRIM, mouth='flat').draw(c, 1.0); cap(c, nm, 640 + i * 640, 900)

stills = [render.still(shots.wide('night/isa_hall', [act('delegate', 1650, 620, .62, face=-.4, arms=('down', 'point'), mouth='flat'), act('diplomat', 520, 1060, 1.0, face=.4, mouth='smile')],
                                  overlay=lambda c, t: Wd.lower_third(c, 'THE DELEGATE', 'Nauru', 1)), 1.0, str(OUT / 'pv_isa_hall.png')),
          render.still(shots.wide('night/nauru_air', overlay=lambda c, t: anim.flag(c, 'nauru', 1700, 140, 200, 120, t=t)), 1.0, str(OUT / 'pv_nauru_air.png')),
          render.still(shots.wide('night/refinery', [act('engineer2', 560, 980, .8, face=.3, mouth='flat')]), 1.0, str(OUT / 'pv_refinery.png')),
          render.still(shots.wide('night/marine_lab', [act('sweetman', 640, 900, 1.0, face=.3, mouth='open'), act('scientist', 1240, 900, 1.0, face=-.3, mouth='o')],
                                  overlay=lambda c, t: Wd.lower_third(c, 'Andrew Sweetman', 'Marine scientist', 1)), 1.0, str(OUT / 'pv_marine_lab.png')),
          render.still(shots.wide('day/showroom', [act('saver', 420, 1040, 1.0, face=.4, rim=DRIM, mouth='o'), act('manager', 1600, 1040, 1.0, face=-.4, rim=DRIM, mouth='smile')]), 1.0, str(OUT / 'pv_showroom.png')),
          render.still(shots.wide('day/nickel_mine'), 1.0, str(OUT / 'pv_nickel_mine.png')),
          render.still(props_a, 1.0, str(OUT / 'pv_props_a.png')), render.still(props_b, 1.0, str(OUT / 'pv_props_b.png')),
          render.still(props_c, 1.0, str(OUT / 'pv_props_c.png')), render.still(mapc, 1.0, str(OUT / 'pv_map.png')),
          render.still(variants, 1.0, str(OUT / 'pv_variants.png'))]
render.contact_sheet(stills, str(OUT / 'qa_batch45.jpg'), cols=3); print(OUT / 'qa_batch45.jpg')
