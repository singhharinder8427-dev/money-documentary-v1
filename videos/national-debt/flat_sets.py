"""Engine sets in the flat-vector look for this video (branch style/flat-vector).
Each LOCKED preview scene is drawn in SET MODE (no characters, labels or story props) -> Set.base; things that stand in front of
actors (podiums, tables, desks) -> Set.fg; moving background life -> ambience layer 'flat:<name>' drawn every frame behind actors.
Use: import flat_sets (registers everything), then shots.wide('flat/treasury', ...)."""
import sys, math, random, pathlib
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'experiments' / 'style-looks'))
from engine import sets as ES, ambience
from engine.sets import Set
import detailed
from detailed import R, P, poly, rr, rect, text, font, MODE
import assets_preview1 as A1, assets_preview2 as A2, assets_preview3 as A3, bglife as B
import flat_more as FM, flat_assets as FA
from engine.core import BRASS, GOLD  # theme colours (owner, 4 Dec 2026)

W, H = 1920, 1080
CACHE = REPO / '.cache' / 'flat_sets'; CACHE.mkdir(parents=True, exist_ok=True)

def _scene(fn):
    MODE.on, MODE.surf, MODE.props, MODE.calm = True, None, False, True
    try: fn()
    finally: MODE.on = False
    s = MODE.surf; MODE.surf = None; return s.makeImageSnapshot()
def _fg(draw):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); draw(R(c, 'vector')); return s.makeImageSnapshot()

# ---------------- foreground pieces (same shapes + coordinates as the locked previews)
def fg_auction(r): r.fill(poly([(860, 640), (1060, 640), (1040, 880), (880, 880)]), '#7A4E30', '#4A2E1C', 1.2); r.fill(rr(840, 620, 1080, 650, 6), '#8A5E3A', depth=.6); A3.seal(r.c, 960, 760, 50, txt='USA')
def fg_fedboard(r):
    A3.table(r, 260, 1660, 860, 90, ('#8A5E3A', '#5E3A22'))
    for x in (560, 1360): r.fill(rr(x - 40, 880, x + 40, 900, 4), '#F3EEE2', depth=.2)
def fg_beijing(r): A3.table(r, 200, 1720, 840, 100, ('#5A2E1E', '#3A1A10'))
def fg_oval(r):
    c = r.c; r.fill(poly([(640, 760), (1280, 760), (1320, 820), (600, 820)]), '#7A4E30', '#5E3A22', 1.2); r.fill(rect(620, 820, 1300, 980), '#6E4428', '#4A2E1C', 1)
    for (x0, x1) in ((660, 880), (1040, 1260)): c.drawRect(skia.Rect(x0, 850, x1, 950), P('#4A2E1C', stroke=4))
    A3.seal(c, 960, 900, 44, BRASS, '#5A3A24')
def fg_tarmac(r): A1.podium(r.c, r, 1400, 965)
def fg_kitchen(r):
    c = r.c; r.fill(poly([(420, 800), (1500, 800), (1640, 920), (280, 920)]), '#9A6A44', '#7A4E30', 1); r.fill(rect(300, 920, 1620, 960), '#6A4228', depth=0)
    r.fill(rect(340, 960, 380, H), '#5A3620', depth=0); r.fill(rect(1540, 960, 1580, H), '#5A3620', depth=0)

# ---------------- moving life per set: f(c, t) on the absolute video clock
def L_treasury(c, t, tower=.86, door=1.0, label='$40T', dusk=False):
    r = R(c, 'vector'); tv = tower(t) if callable(tower) else tower; dv = door(t) if callable(door) else door
    A1.water_tower(r, 1745, 905, .74, tv, label)
    if dv is not None: A1.revolving_door(r, 900, 760, 1.0, dv)
    # (no moving clouds here: they passed in front of the flag on the roof - owner QA 2 Dec 2026)
def L_rain(c, t, n=600, col='#E6EEFF', a=120, y0=0, y1=H, ang=-.12, splash=(850, H)):
    rnd = random.Random(int(t * 30))
    A2.rain(c, rnd, n, ang, col, a, y0, y1)
    if splash: A2.splashes(c, rnd, splash[0], splash[1], 60)
def L_petals(c, t): B.falling_leaves(c, 7, t, (0, 0, W, H), 30, ('#FFC0D6', '#FFD3E2', '#F29BBB'))
def L_snow(c, t, area=(980, 110, 1820, 640)): c.save(); c.clipRect(skia.Rect(*area)); B.snowfall(c, 4, t, area, 160); c.restore()
def L_birds(c, t, y=200, x0=600): [A2.bird(c, (x0 + i * 32 + 40 * t) % 2200 - 100, y + abs(i - 3) * 12, .8, .5 + abs(math.sin(t * 6 + i)) * .6) for i in range(7)]
def L_street(c, t):
    r = R(c, 'vector')
    for k, (who, x0, d) in enumerate((('saver', 200, 1), ('analyst', 900, -1), ('reporter2', 1400, 1), ('banker', 1700, -1))):
        B.walker(c, who, x0, 905, .3, t, 55, d, phase=k)
    B.vehicle(r, (300 + 120 * t) % 2400 - 240, 1060, .9, 'car', '#2F5D8C', 1, t); B.vehicle(r, 2100 - (200 + 140 * t) % 2400, 1010, 1.0, 'taxi', face=-1, t=t)
def L_living(c, t):
    r = R(c, 'vector'); B.window_drops(c, (120, 120, 640, 600), t)
def L_ss(c, t): r = R(c, 'vector'); c.save(); c.clipRect(skia.Rect(1240, 120, 1800, 560)); L_rain(c, t, 120, splash=None, y0=120, y1=560); c.restore()
def L_tarmac(c, t):
    r = R(c, 'vector'); L_birds(c, t, 330, 700)
    for k in range(8):
        if int(t * 2 + k) % 2 == 0: r.glow(80 + k * 240, 720, 16, '#FF6B5A', 140)
def L_datacenter(c, t):
    rnd = random.Random(int(t * 4))
    for _ in range(60): x, y = rnd.uniform(100, 1820), rnd.uniform(120, 900); c.drawCircle(x, y, 3, P(rnd.choice(['#4FA3FF', '#3EE07A', GOLD]), a=200))
def L_kitchen(c, t): B.steam(c, 1425, 812, 1.0, t)
def L_fed(c, t): L_petals(c, t); L_birds(c, t, 200, 700)
def L_open(c, t): B.butterfly(c, 420, 640, 1.0, t); B.butterfly(c, 1500, 600, .8, t + 2, '#C07CFF'); L_birds(c, t, 250, 1200)
def L_paris(c, t): L_snow(c, t)
def L_tokyo(c, t): L_rain(c, t, 650, '#C9D8FF', 110, ang=-.1, splash=(830, H))
def L_london(c, t): L_rain(c, t, 380, '#E6EEFF', 80, ang=-.15, splash=None)
def L_capitol(c, t): L_rain(c, t, 700)

ambience.enable()
ambience.FX['flatlife'] = lambda c, t, fn, **kw: fn(c, t, **kw)

#   name             scene function            fg            life          vignette (k, inner)   spots
SPECS = {
 'flat/treasury':  (A1.b4,  None,         None,         (.55, .5)),   # life passed per shot (tower level, door angle)
 'flat/capitol':   (A2.b1,  None,         L_birds,    (.4, .5)),
 'flat/fed':       (A2.b2,  None,         L_birds,        (.3, .5)),
 'flat/svb':       (A2.b3,  None,         L_birds,      (.3, .5)),
 'flat/tokyo':     (A2.b4,  None,         None,      (.55, .5)),
 'flat/london':    (A2.b5,  None,         None,     (.45, .5)),
 'flat/tarmac':    (A2.b6,  fg_tarmac,    L_tarmac,     (.45, .5)),
 'flat/cash_room': (A3.b1,  None,         None,         (.35, .5)),
 'flat/auction':   (A3.b2,  fg_auction,   None,         (.35, .5)),
 'flat/fed_vault': (A3.b3,  None,         None,         (.45, .5)),
 'flat/fed_board': (A3.b4,  fg_fedboard,  None,         (.35, .5)),
 'flat/beijing':   (A3.b5,  fg_beijing,   None,         (.55, .5)),
 'flat/ss_office': (A3.b6,  None,         None,         (.35, .5)),
 'flat/datacenter':(A3.b7,  None,         L_datacenter, (.55, .5)),
 'flat/paris':     (A3.b8,  None,         None,      (.55, .5)),
 'flat/bessent':   (A3.b9,  None,         None,         (.45, .5)),
 'flat/oval':      (A3.b10, fg_oval,      None,         (.3, .5)),
 'flat/open_house':(A3.b11, None,         L_open,       (.25, .5)),
 'flat/parade':    (A3.b12, None,         None,         (.35, .5)),
 'flat/checkout':  (A3.b13, None,         None,         (.25, .5)),
 'flat/street_day':(FM.flat5, None,       L_street,     (.25, .5)),
 'flat/trading':   (FM.flat7, None,       None,         (.5, .5)),
 'flat/living':    (FM.flat8, None,       None,     (.5, .5)),
 'flat/airport':   (FM.flat9, None,       None,         (.45, .5)),
 'flat/kitchen':   (FA.flat3, None,       L_kitchen,    (.45, .5)),
}

def _png(img, p): img.save(str(p), skia.kPNG)
def _load(p): return skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(str(p)))
def make(name):
    fn, fg, life, vig = SPECS[name]; key = name.replace('/', '_'); bp, fp_ = CACHE / f'{key}_base.png', CACHE / f'{key}_fg.png'
    if not bp.exists():
        _png(_scene(fn), bp)
        if fg: _png(_fg(fg), fp_)
    base = _load(bp); fgi = _load(fp_) if (fg and fp_.exists()) else None
    st = Set(name, base, fgi, {}, 'day', vignette=vig); ES._MEM[name] = st
    ES.SETS.setdefault(name, dict(spots={}))
    if life: ambience.AMBIENCE[name] = [('flatlife', dict(fn=life))]
    return st
for _n in SPECS: make(_n)

if __name__ == '__main__':   # contact sheet of every set (base + fg + life at t = 2 s)
    from PIL import Image
    names = list(SPECS); cols = 5; rows = (len(names) + cols - 1) // cols; sheet = Image.new('RGB', (cols * 384, rows * 216))
    for i, n in enumerate(names):
        st = ES._MEM[n]; s = skia.Surface(W, H); c = s.getCanvas(); c.drawImage(st.base, 0, 0); ambience.draw(c, 2.0, n)
        if st.fg is not None: c.drawImage(st.fg, 0, 0)
        text(c, n, 30, 70, font('BarlowCondensed-Bold.ttf', 60), '#FFFFFF')
        p = CACHE / '_tmp.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); sheet.paste(Image.open(p).convert('RGB').resize((384, 216)), ((i % cols) * 384, (i // cols) * 216))
    sheet.save(str(HERE / 'previews' / 'sets_sheet.jpg'), quality=88); print('sets_sheet.jpg')
