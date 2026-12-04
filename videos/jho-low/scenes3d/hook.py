"""Jho Low - the hook (n001-n008) as ONE continuous camera ride in the new 3D engine (engine3d, owner test, 4 Dec 2026).
Picture: engine3d/src/scenes/JhoLowHook.tsx. This file = the Python side: cast, paper props / photos, name tags, event times, sound.
Run from videos/jho-low:   python ../../.claude/skills/documentary-animator/bridge3d.py hook
Ride: red carpet (NY, DEC 2013) -> through the cinema doors -> the screen -> back along the projector beam into the booth ->
gold DOJ stamp on the film budget -> out the window past WALL ST, up to the globe -> Malaysia -> dive into Kuala Lumpur ->
pull back: KL is a photo on the FBI case board (Agent + Analyst) -> push into the 1MDB vault photo -> the real vault opens, empty,
its own display counts $4.5 BILLION (orange = loss). Hero object for the whole video: the 1MDB vault."""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent; V = HERE.parent; sys.path.insert(0, str(V))
from engine import flatlib  # noqa: F401  (adds the flat-vector helper folders to the path, needed by jl_props)
import skia
from engine import paper as PP, widgets as Wd
from engine.core import F_TITLE, F_TYPE, F_LABEL, F_HAND, GOLD
import jl_props as J, jl_sets as JS

LINES = ['n001', 'n002', 'n003', 'n004', 'n005', 'n006', 'n007', 'n008']

# ---- cast (LOCKED characters, drawn by engine/actor.py) - same roles and tags as the 2D version of this scene
CAST = {'agent': dict(who='agent', side='left', face=.35, pose=('down', 'down'), expr=dict(mouth='flat', brow=-.2),
                      gestures=[('n007', 'Malaysia', 'point', 1)]),
        'analyst': dict(who='analyst', side='right', face=-.35, pose=('down', 'down'), expr=dict(mouth='flat', brow=.2),
                        exprs=[('n006', 0.0, dict(mouth='o', brow=.6)), ('n007', 0.4, dict(mouth='flat', brow=.35))])}
SPEAKERS = {'n005': 'agent', 'n006': 'analyst', 'n007': 'agent'}
CAST_SPAN = ('n005', 'n007')
TAGS = {}   # owner, 4 Dec 2026: no name tags on generic roles (CLAUDE.md section 2, point 5) - the FBI room and the case board show who they are

# ---- picture events: (line, 'start' | 'end' | fraction of the line, offset s) -> scene seconds (timing.json "ev")
EVENTS = {
    'flash_a': ('n001', 'start', 0.1), 'taxi': ('n001', .35, 0), 'doors': ('n001', 'end', -0.2),
    'thru_doors': ('n002', 'start', 0.25), 'screen_grab': ('n002', .55, 0), 'cash_fly': ('n002', .72, 0),
    'turn_beam': ('n003', 'start', -0.15), 'thru_window': ('n003', .32, 0), 'stamp': ('n003', 'end', -0.45),
    'out_window': ('n004', 'start', 0.0), 'rise': ('n004', .3, 0), 'malaysia': ('n004', 'end', -0.15), 'dive': ('n004', 'end', 0.25),
    'to_photo': ('n005', 'start', -0.1), 'string': ('n005', .5, 0), 'string2': ('n007', .55, 0), 'into_vault': ('n007', 'end', 0.05),
    'vault_open': ('n008', 'start', 0.1), 'lights': ('n008', 'start', 0.75), 'count': ('n008', .38, 0), 'count_end': ('n008', .38, 1.8),
}
SFX = [('flash_a', 'lib:camera-shutter', None, .7), (('n001', .3, 0), 'lib:shutter', None, .6), (('n001', .62, 0), 'lib:shutter-2', None, .6),
       ('taxi', 'car_pass', 2.4, .8), ('doors', 'lib:whoosh-clean', None, .7),
       ('thru_doors', 'lib:whoosh-deep', None, .6), ('screen_grab', 'cash', None, .6), ('cash_fly', 'lib:money', None, .5),
       (('n003', 'start', -0.5), 'lib:paper-flip', None, .5), ('turn_beam', 'lib:whoosh-short', None, .55), ('thru_window', 'lib:whoosh-wind-transition', None, .55),
       (('n003', .32, 0.85), 'lib:paper-slide', None, .55),
       (('n003', 'end', -1.1), 'paper', None, .7), ('stamp', 'stamp', None, 1.0), (('stamp', ), 'lib:punch', None, .0),
       ('out_window', 'lib:whoosh-wind', None, .6), ('rise', 'lib:riser-suspense', 1.6, .5), ('malaysia', 'lib:lens-flare', None, .55),
       ('dive', 'lib:whoosh-long', None, .6), ('to_photo', 'lib:whoosh-memory', None, .45), ('string', 'lib:pencil', None, .5),
       (('n005', .3, 0), 'pop', None, .4), ('string2', 'lib:pencil', None, .45), ('into_vault', 'lib:whoosh-fast', None, .6),
       ('vault_open', 'lib:thud-heavy', None, .9), ('lights', 'boom', None, .5), ('count', 'lib:digital-counting-short', None, .6), ('count_end', 'low_tone', None, .7)]
SFX = [s for s in SFX if s[0] != ('stamp',)]
BED = [(('n001', 'start', -0.6), 'doors', 'amb:murmur', .55),            # crowd at the premiere
       ('thru_doors', 'thru_window', 'amb:rumble', .3),                  # cinema: projector + room
       ('thru_window', 'out_window', 'amb:rumble', .42),                 # booth: the projector right there
       ('out_window', 'to_photo', 'lib:whoosh-wind', .25),               # night air over the city / the sky
       ('to_photo', 'into_vault', 'amb:hum', .32),                       # FBI office
       ('vault_open', 'end', 'amb:hum', .4)]                             # vault: machines / empty room
MUSIC = 'suspense'
PADS = {'n004': 0.6, 'n005': 1.3, 'n006': 0.3, 'n007': 0.5}   # room for: the stamp to land, the dive to KL + the board reveal, reactions

# ---- paper props + photos (LOCKED paper look: engine/paper.py; photos are flat-vector drawings, no outlines)
def _photo(c, w, h, cap, inner):
    """Instant photo: white border, picture area drawn by inner(c, pw, ph), handwritten caption."""
    PP.card(c, w / 2, h / 2, w - 20, h - 20, 0, '#FFFFFF', '#F2F2EE'); bx, by, pw, ph = 22, 22, w - 64, h - 130
    c.save(); c.translate(bx, by); c.clipRect(skia.Rect(0, 0, pw, ph)); inner(c, pw, ph); c.restore()
    PP.T(c, cap, (w - 20) / 2, h - 52, 46, PP.INK, F_HAND, 'center'); c.restore()
def _night(c, pw, ph):
    c.drawRect(skia.Rect(0, 0, pw, ph), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, ph)], [skia.Color(11, 18, 48), skia.Color(58, 46, 110)])))
def kl_photo_inner(c, pw, ph):
    """Kuala Lumpur at night, the Petronas Towers in the middle (matches the last frame of the 3D KL dive)."""
    _night(c, pw, ph); P = lambda col, a=255: skia.Paint(Color=skia.Color(*bytes.fromhex(col[1:]), a), AntiAlias=True)
    for i in range(70):                                                     # low skyline with warm windows
        x = (i * 53) % pw; bw = 30 + (i * 17) % 40; bh = 60 + (i * 29) % 120
        c.drawRect(skia.Rect(x, ph - bh, x + bw, ph), P('#2E3770'))
        for wy in range(int(ph - bh + 10), int(ph) - 8, 16):
            if (wy + i * 7) % 3: c.drawRect(skia.Rect(x + 6, wy, x + 10, wy + 6), P('#FFC060', 200))
    for sx in (-1, 1):                                                      # the twin towers: tapering tiers + spires
        cx = pw / 2 + sx * pw * .07; top = ph * .14
        for k in range(8):
            y0 = top + k * (ph * .8 - top) / 8; hw = 11 + k * 3.2
            c.drawRect(skia.Rect(cx - hw, y0, cx + hw, ph), P('#C9D3E6' if k % 2 else '#AEB9D0'))
        c.drawRect(skia.Rect(cx - 2.5, top - 60, cx + 2.5, top), P('#DDE4F2'))
        for wy in range(int(top + 10), int(ph), 9): c.drawRect(skia.Rect(cx - 9, wy, cx + 9, wy + 3), P('#FFE7B0', 120))
    c.drawRect(skia.Rect(pw / 2 - pw * .07, ph * .55, pw / 2 + pw * .07, ph * .55 + 8), P('#DDE4F2'))   # the skybridge
def premiere_inner(c, pw, ph):
    _night(c, pw, ph); P = lambda col, a=255: skia.Paint(Color=skia.Color(*bytes.fromhex(col[1:]), a), AntiAlias=True)
    c.drawRect(skia.Rect(0, ph * .72, pw, ph), P('#8E1B2A'))                # the red carpet
    J.film_reel(c, pw * .5, ph * .42, .7, spin=.1)
def vault_inner(c, pw, ph):
    c.drawRect(skia.Rect(0, 0, pw, ph), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, ph)], [skia.Color(70, 78, 98), skia.Color(36, 40, 54)])))
    P = lambda col, a=255: skia.Paint(Color=skia.Color(*bytes.fromhex(col[1:]), a), AntiAlias=True)
    cx, cy, r = pw / 2, ph * .56, ph * .4
    c.drawCircle(cx, cy, r + 14, P('#5E6678')); c.drawCircle(cx, cy, r, P('#B9C0CE')); c.drawCircle(cx, cy, r * .82, P('#A3ABBB'))
    for k in range(8):
        a = k * math.pi / 4; c.drawLine(cx, cy, cx + r * .5 * math.cos(a), cy + r * .5 * math.sin(a), skia.Paint(Color=skia.Color(94, 102, 120), StrokeWidth=10, AntiAlias=True))
    c.drawCircle(cx, cy, r * .16, P('#D9DEE8'))
    c.drawRect(skia.Rect(cx - 140, ph * .04, cx + 140, ph * .04 + 104), P('#F4EFE2')); J.mdb_logo(c, cx + 20, ph * .04 + 32, .5)
def budget(c):
    PP.card(c, 270, 350, 500, 660, 0)
    PP.T(c, 'THE WOLF OF', 250, 74, 40, PP.INK, F_TITLE, 'center'); PP.T(c, 'WALL STREET', 250, 118, 40, PP.INK, F_TITLE, 'center')
    PP.T(c, 'PRODUCTION BUDGET', 250, 168, 30, PP.GREY, F_LABEL, 'center')
    for i, lab in enumerate(('CAST', 'CREW', 'SETS', 'MARKETING')):
        PP.T(c, lab, 40, 250 + i * 64, 30, PP.INK, F_TYPE); PP.bars(c, 220, 236 + i * 64, 460, 1, h=12, seed=i + 3)
    c.drawLine(40, 520, 460, 520, PP.P(PP.INK, stroke=2)); PP.T(c, 'PAID IN FULL', 250, 590, 44, PP.INK, F_TYPE, 'center'); c.restore()
def doj_folder(c):
    P = lambda col, a=255: skia.Paint(Color=skia.Color(*bytes.fromhex(col[1:]), a), AntiAlias=True)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(20, 0, 300, 70), 14, 14), P('#D9B66E'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(0, 40, 700, 860), 16, 16), P('#E8C98A'))
    c.drawRect(skia.Rect(0, 40, 700, 70), P('#D9B66E'))
    PP.T(c, 'U.S. DEPARTMENT OF JUSTICE', 350, 128, 38, '#5A4420', F_LABEL, 'center'); PP.T(c, 'CASE FILE', 350, 172, 30, '#7A6030', F_TYPE, 'center')
def stamp_img(c): Wd.stamp(c, 'STOLEN FUNDS - ALLEGED', 700, 200, 1.0, color=GOLD, rot=-8, size=74)

def globe_tex(c, malaysia=False):
    """Equirectangular texture for the 3D globe: the SAME continent shapes as our 2D world map (jl_props._LAND), navy ocean.
    malaysia=True: only the Malaysia highlight (gold), laid over the globe when the narrator says 'a whole country'."""
    sx, sy = 2048 / 1920, 1024 / 1080; P = lambda col, a=255, blur=0: skia.Paint(Color=skia.Color(*bytes.fromhex(col[1:]), a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur) if blur else None)
    def blob(pts):
        pth = skia.Path(); pts = [(x * sx, y * sy) for x, y in pts]; pth.moveTo(*pts[0])
        for i in range(len(pts)): a, b = pts[i], pts[(i + 1) % len(pts)]; pth.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        pth.close(); return pth
    my = [(1392, 528), (1412, 532), (1432, 556), (1440, 582), (1424, 586), (1404, 566), (1394, 546)]   # the Malay peninsula + KL, on the map's layout
    mx, my_ = sum(p[0] for p in my) / len(my), sum(p[1] for p in my) / len(my); my = [(mx + (x - mx) * 1.8, my_ + (y - my_) * 1.8) for x, y in my]   # big enough to read on the globe
    if malaysia:
        c.drawPath(blob(my), P('#FCA311', 200, blur=14)); c.drawPath(blob(my), P('#FFD58A')); return
    c.drawRect(skia.Rect(0, 0, 2048, 1024), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 1024)], [skia.Color(26, 42, 92), skia.Color(16, 28, 66)])))
    for gx in range(0, 2048, 128): c.drawLine(gx, 0, gx, 1024, P('#2A3F7A', 160))
    for gy in range(0, 1024, 128): c.drawLine(0, gy, 2048, gy, P('#2A3F7A', 160))
    for pts in J._LAND: c.drawPath(blob(pts), P('#E2D6B8'))
    c.drawPath(blob(my), P('#D9CBA6'))

def papers():
    return {'budget': (540, 700, budget), 'doj_folder': (700, 860, doj_folder), 'stamp': (1400, 400, stamp_img),
            'photo_kl': (760, 620, lambda c: _photo(c, 760, 620, 'KUALA LUMPUR', kl_photo_inner)),
            'photo_movie': (620, 560, lambda c: _photo(c, 620, 560, 'THE MOVIE', premiere_inner)),
            'photo_vault': (620, 560, lambda c: _photo(c, 620, 560, '1MDB FUND', vault_inner)),
            'mdb_plate': (420, 170, lambda c: (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, 420, 170), 14, 14), skia.Paint(Color=skia.Color(244, 239, 226), AntiAlias=True)), J.mdb_logo(c, 230, 60, .8))),
            'my_flag': (300, 150, lambda c: JS.my_flag(c, 0, 0, 300)),
            'globe': (2048, 1024, globe_tex), 'globe_my': (2048, 1024, lambda c: globe_tex(c, True))}
