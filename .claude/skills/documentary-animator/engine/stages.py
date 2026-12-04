"""Text / graphic stages (LOCKED by the owner, 30 Nov 2026): text cards, counters and diagrams sit INSIDE a story object instead of on the
same navy frame every time. Rule: never reuse a stage within ~60 s (make_video.py qa warns).
    bg(c, name, t, set_name)  -> draws the stage
    AREA[name]                -> where text / graphics go: box (x0, y0, x1, y1), ink colour, font, gold colour
Owner, 4 Dec 2026: ONE typewriter font (core.TYPE_FONT) and ONE brand gold (core.GOLD) on every stage; on light paper the gold
letters get a thin navy edge (core.GOLD_EDGE) instead of a darker gold.
Stages: 'desk' (paper on a night desk, top-down), 'cork' (index card on a corkboard), 'board' (chalkboard),
'monitor' (computer screen in a dark office), 'phone' (phone in a hand, chat bubble), 'blur' (the story's own set blurred
behind a frosted card - pass set_name). The old 'framed' navy stage and the 'black' typed card still exist; use them sparingly."""
import math, random
import skia
from engine.core import W, H, NAVY, NAVY2, NAVY3, WHITE, GOLD, PAPER, F_TYPE, F_LABEL, F_LABEL2, TYPE_FONT
from engine.kit import fp, ink, rect, circ, poly, sp, radial, linear, hx, FONT_HAND, INK
from engine.core import GOLD, GOLD_HI  # theme colours (owner, 4 Dec 2026)

NAMES = ('desk', 'cork', 'board', 'monitor', 'phone', 'blur', 'parchment')
CHALK_GOLD = GOLD
SIZE = {'phone': 64, 'board': 112}
AREA = {
    'desk':    dict(box=(420, 250, 1500, 830), color=NAVY, tf=TYPE_FONT, gold=GOLD, edge=True),
    'cork':    dict(box=(470, 290, 1450, 800), color=NAVY, tf=TYPE_FONT, gold=GOLD, edge=True),
    'board':   dict(box=(250, 170, 1670, 820), color='#F2F2EE', tf=TYPE_FONT, gold=GOLD),
    'monitor': dict(box=(330, 230, 1590, 800), color=WHITE, tf=TYPE_FONT, gold=GOLD),
    'phone':   dict(box=(705, 250, 1175, 560), color=NAVY, tf=TYPE_FONT, gold=GOLD, edge=True),
    'blur':    dict(box=(390, 270, 1530, 810), color=WHITE, tf=TYPE_FONT, gold=GOLD),
    'parchment': dict(box=(300, 190, 1620, 880), color=NAVY, tf=TYPE_FONT, gold=GOLD, edge=True),   # PENDING owner approval (4 Dec 2026)
}

def _dots(c, x0, y0, x1, y1, col, a=70, step=14, r=1.6, seed=1):
    """Halftone print dots in the shadows (night-print look)."""
    p = fp(col, a)
    for j, y in enumerate(range(int(y0), int(y1), step)):
        for x in range(int(x0) + (j % 2) * step // 2, int(x1), step): c.drawCircle(x, y, r, p)

def _grain(c, n=1400, seed=3):
    rnd = random.Random(seed)
    for _ in range(n): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(.6, 1.4), fp((255, 255, 255), rnd.randint(6, 16)))

def _lamp(c, x, y, r, a=120):
    """Warm gold lamp pool spilling on the surface."""
    c.drawCircle(x, y, r, sp(radial(x, y, r, [hx(GOLD, a), hx(GOLD, 0)]), blend=skia.BlendMode.kScreen))

def _desk(c):
    c.drawRect(skia.Rect(0, 0, W, H), fp('#2E2329'))
    for i in range(0, H, 120):                                                        # dark walnut planks
        c.drawRect(skia.Rect(0, i, W, i + 118), fp('#35292C' if (i // 120) % 2 else '#31262A'))
        c.drawLine(0, i, W, i, ink(4, '#1C1519'))
        rnd = random.Random(i)
        for _ in range(5):
            y = i + rnd.uniform(18, 100); x = rnd.uniform(-200, W)
            c.drawLine(x, y, x + rnd.uniform(300, 700), y + rnd.uniform(-6, 6), ink(2, '#3E3034', 160))
    _lamp(c, 380, 160, 900, 90)
    _dots(c, 0, 760, W, H, '#120E14', 90)
    c.save(); c.translate(1650, 190)                                                   # coffee mug, top-down
    c.drawCircle(14, 18, 112, fp((0, 0, 0), 90, blur=14)); circ(c, 0, 0, 105, '#E9E2D4', 6); circ(c, 0, 0, 78, '#3B2418', 5)
    rect(c, 96, -24, 150, 24, '#E9E2D4', 6, r=18); c.restore()
    c.save(); c.translate(1600, 920); c.rotate(-28)                                    # pen
    rect(c, -200, -16, 170, 16, NAVY, 5, r=14); poly(c, [(170, -14), (225, 0), (170, 14)], '#C9C3B5', 5); rect(c, -150, -24, -40, -14, GOLD, 4)
    c.restore()
    c.save(); c.translate(960, 540); c.rotate(-1.5)                                    # the sheet of paper
    c.drawRect(skia.Rect(-570, -330, 600, 360), fp((0, 0, 0), 110, blur=18)); rect(c, -580, -340, 580, 340, PAPER, 6)
    for k in range(9): c.drawLine(-520, -230 + k * 64, 520, -230 + k * 64, ink(2, '#D9CFBC'))
    c.drawLine(-470, -330, -470, 330, ink(3, '#E3B8A8'))
    rect(c, 330, -370, 380, -250, None, 7, r=24, v='#9AA3B5'); c.restore()               # paperclip

def _cork(c):
    c.drawRect(skia.Rect(0, 0, W, H), fp('#0F1830')); _dots(c, 0, 0, W, H, '#1B2A4C', 90)
    rect(c, 90, 50, 1830, 1030, '#4A3424', 8, r=10)                                    # wooden frame
    rect(c, 125, 85, 1795, 995, '#7A5A3C', 5)                                          # cork
    rnd = random.Random(7)
    for _ in range(2600): c.drawCircle(rnd.uniform(130, 1790), rnd.uniform(90, 990), rnd.uniform(1, 2.6), fp(rnd.choice(('#5E4430', '#8E6C49', '#6B4E35')), 200))
    _lamp(c, 960, 120, 1000, 70)
    pins = [(300, 230), (1640, 210), (280, 850), (1660, 860)]
    for (x, y), rot, kind in zip(pins, (-6, 5, 4, -7), ('photo', 'note', 'note', 'photo')):  # pinned items around the card
        c.save(); c.translate(x, y + 70); c.rotate(rot)
        c.drawRect(skia.Rect(-100, -110, 120, 120), fp((0, 0, 0), 90, blur=10))
        if kind == 'photo': rect(c, -110, -120, 110, 110, '#F4F1EA', 5); rect(c, -90, -100, 90, 50, '#2B3F70', 4); circ(c, 0, -30, 34, '#5A6E9E', 3)
        else: rect(c, -100, -100, 100, 100, GOLD, 5); [c.drawLine(-70, -40 + k * 34, 70, -40 + k * 34, ink(3, GOLD)) for k in range(4)]
        c.restore()
    path = skia.Path(); path.moveTo(*pins[0]); [path.lineTo(*p) for p in (pins[1], pins[3], pins[2], pins[0])]
    c.drawPath(path, ink(4, GOLD, 200))                                                # gold string between the pins
    for x, y in pins: circ(c, x, y, 16, GOLD, 4)
    c.save(); c.translate(960, 545); c.rotate(1.2)                                     # the index card
    c.drawRect(skia.Rect(-510, -270, 540, 300), fp((0, 0, 0), 120, blur=16)); rect(c, -530, -290, 530, 290, '#FBF8F0', 6)
    c.drawLine(-490, -200, 490, -200, ink(4, '#E3A08A'))
    for k in range(6): c.drawLine(-490, -120 + k * 70, 490, -120 + k * 70, ink(2, '#BFD0E6'))
    c.restore(); circ(c, 960, 268, 20, GOLD, 5)

def _board(c):
    c.drawRect(skia.Rect(0, 0, W, H), fp('#121A2E'))
    rect(c, 110, 60, 1810, 960, '#5A3E28', 8, r=8)                                     # wooden frame
    rect(c, 150, 100, 1770, 920, '#1F2836', 5)                                         # dark slate (no green)
    rnd = random.Random(4)
    for _ in range(14):                                                                # old chalk smudges
        x, y = rnd.uniform(250, 1650), rnd.uniform(160, 860); w = rnd.uniform(160, 420)
        c.drawOval(skia.Rect(x, y, x + w, y + w * .35), fp((255, 255, 255), rnd.randint(8, 18), blur=30))
    rect(c, 130, 940, 1790, 985, '#4A3424', 6)                                         # chalk tray
    for x, col in ((420, '#F2F2EE'), (520, CHALK_GOLD), (600, '#F2F2EE')): rect(c, x, 920, x + 70, 942, col, 3, r=8)
    rect(c, 1420, 900, 1620, 945, '#2B4A7A', 5, r=6); rect(c, 1420, 930, 1620, 945, '#CFCFCF', 3)  # eraser
    _lamp(c, 960, 0, 1100, 40); _dots(c, 0, 985, W, H, '#05080F', 120)

def _monitor(c):
    c.drawRect(skia.Rect(0, 0, W, H), sp(radial(960, 500, 1200, [hx('#1A2748'), hx('#0A1124')])))
    for y in range(40, 900, 46): c.drawRect(skia.Rect(1700, y, 1920, y + 22), fp('#22325A', 120))  # window blinds, right
    c.drawRect(skia.Rect(150, 70, 1770, 950), fp(GOLD, 26, blur=60))                    # screen glow
    rect(c, 200, 100, 1720, 900, '#161B26', 8, r=26)                                   # bezel
    rect(c, 250, 145, 1670, 855, '#0B1428', 4, r=8)                                    # screen
    rect(c, 250, 145, 1670, 200, '#1E3157', 0, r=8)
    for k, col in enumerate(('#F35B04', GOLD, '#9DB0DA')): c.drawCircle(290 + k * 36, 172, 11, fp(col))
    rect(c, 860, 900, 1060, 990, '#161B26', 6); rect(c, 700, 985, 1220, 1020, '#161B26', 6, r=10)  # stand
    rect(c, -40, 1030, 1960, 1140, '#1C2438', 6, r=20)                                 # keyboard edge
    _dots(c, 0, 1000, W, H, '#05080F', 110)

def _phone(c):
    c.drawRect(skia.Rect(0, 0, W, H), sp(radial(960, 540, 1100, [hx('#1E2C50'), hx('#0A1124')])))
    rnd = random.Random(11)
    for _ in range(26):                                                                # bokeh of a room at night
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(30, 90)
        if 560 < x < 1360: continue
        c.drawCircle(x, y, r, fp(rnd.choice((GOLD, '#9DB0DA', GOLD_HI)), rnd.randint(25, 60), blur=18))
    c.save(); c.translate(960, 560); c.rotate(-4)
    c.drawRect(skia.Rect(-300, -480, 330, 560), fp((0, 0, 0), 120, blur=24))
    rect(c, -310, -500, 310, 560, '#151A24', 8, r=60); rect(c, -280, -460, 280, 530, '#D5DCE8', 4, r=36)  # body + screen
    rect(c, -280, -460, 280, -330, '#1E3157', 0, r=36); c.drawRect(skia.Rect(-280, -380, 280, -330), fp('#1E3157'))
    circ(c, -200, -395, 34, '#5A6E9E', 3)
    rect(c, -80, -488, 80, -470, '#000000', 0, r=8)                                    # speaker
    c.restore()
    for (x, y, r) in ((1250, 820, 70), (1270, 690, 62), (1262, 570, 56)): circ(c, x, y, r, '#E8B48A', 6)  # ball-hand fingers gripping the side
    circ(c, 690, 900, 80, '#E8B48A', 6)                                                # thumb side

def _parchment(c):
    """Calm explainer background (owner note 4, 4 Dec 2026): one big sheet of old, torn, aged paper on a dark navy desk.
    Low contrast and muted on purpose - diagrams, maps, comparisons and numbers sit on it and stay the focus."""
    c.drawRect(skia.Rect(0, 0, W, H), sp(radial(960, 540, 1250, [hx('#1C2848'), hx('#0B1230')])))
    rnd = random.Random(21); edge = skia.Path(); x0, y0, x1, y1 = 120, 70, 1800, 1010
    pts = [(x0 + (x1 - x0) * i / 40, y0 + rnd.uniform(-10, 12)) for i in range(41)] + \
          [(x1 + rnd.uniform(-12, 10), y0 + (y1 - y0) * i / 24) for i in range(1, 25)] + \
          [(x1 - (x1 - x0) * i / 40, y1 + rnd.uniform(-12, 10)) for i in range(1, 41)] + \
          [(x0 + rnd.uniform(-10, 12), y1 - (y1 - y0) * i / 24) for i in range(1, 24)]
    edge.moveTo(*pts[0]); [edge.lineTo(*p) for p in pts[1:]]; edge.close()
    c.save(); c.translate(10, 16); c.drawPath(edge, fp((0, 0, 0), 120, blur=22)); c.restore()           # soft shadow under the sheet
    c.drawPath(edge, sp(radial(960, 520, 1050, [hx('#F1E6CC'), hx('#E6D6B2'), hx('#CDB78A')], [0, .62, 1])))
    c.save(); c.clipPath(edge, skia.ClipOp.kIntersect, True)
    for _ in range(900):                                                               # paper fibres + age specks, very faint
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); c.drawCircle(x, y, rnd.uniform(.6, 1.8), fp(rnd.choice(('#B9A378', '#FFF8E6')), rnd.randint(18, 45)))
    for _ in range(4):                                                                  # old water / coffee rings
        x, y, r = rnd.uniform(300, 1600), rnd.uniform(200, 880), rnd.uniform(60, 130); c.drawCircle(x, y, r, ink(3, '#B79E6E', 40))
    c.drawPath(edge, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=40, Color=hx('#B59D6E', 70), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18)))   # darker, aged rim inside the edge
    c.restore()
    c.drawPath(edge, ink(2, '#9C855A', 160))                                            # torn edge line

_CACHE = {}
_DRAW = {'desk': _desk, 'cork': _cork, 'board': _board, 'monitor': _monitor, 'phone': _phone, 'parchment': _parchment}

def _static(name):
    if name not in _CACHE:
        s = skia.Surface(W, H); cc = s.getCanvas(); _DRAW[name](cc); _grain(cc); _CACHE[name] = s.makeImageSnapshot()
    return _CACHE[name]

def _blur_set(set_name, blur=16):
    key = ('blur', set_name)
    if key not in _CACHE:
        from engine.sets import get_set
        st = get_set(set_name); s = skia.Surface(W, H); cc = s.getCanvas(); p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        cc.save(); cc.translate(W / 2, H / 2); cc.scale(1.12, 1.12); cc.translate(-W / 2, -H / 2); cc.drawImage(st.base, 0, 0, skia.SamplingOptions(), p); cc.restore()
        cc.drawRect(skia.Rect(0, 0, W, H), fp((10, 16, 36), 110))
        b = AREA['blur']['box']; r = skia.RRect.MakeRectXY(skia.Rect(b[0] - 50, b[1] - 50, b[2] + 50, b[3] + 50), 30, 30)
        cc.drawRRect(r, fp((0, 0, 0), 120, blur=24)); cc.drawRRect(r, fp('#14213D', 205)); cc.drawRRect(r, ink(5, GOLD))
        _CACHE[key] = s.makeImageSnapshot()
    return _CACHE[key]

def bg(c, name, t=0.0, set_name=None):
    if name == 'blur':
        if not set_name: raise ValueError("stage 'blur' needs set_name= (the story set to blur behind the card)")
        c.drawImage(_blur_set(set_name), 0, 0)
    else: c.drawImage(_static(name), 0, 0)

def bubble(c, s, size=64):
    """Phone stage: the white chat bubble sized to the full message (text is typed into it by text_card)."""
    from engine.widgets import wrap
    b = AREA['phone']['box']; lines = wrap(s.split(), AREA['phone']['tf'], size, b[2] - b[0] - 40)
    h = len(lines) * size * 1.35 + 50; cy = b[1] + h / 2
    c.save(); c.translate(960, 560); c.rotate(-4); c.translate(-960, -560)
    rr = skia.RRect.MakeRectXY(skia.Rect(b[0] - 10, cy - h / 2, b[2] + 10, cy + h / 2), 34, 34)
    c.drawRRect(rr, fp('#FFFFFF')); c.drawRRect(rr, ink(4, '#C9D2E3'))
    c.restore(); return (b[0], cy - h / 2, b[2], cy + h / 2 + size * .2)

def text(c, name, s, t, gold_words=(), dur=3.0, set_name=None):
    """A typed text card on a stage (typing + typewriter sound timing identical to the black card)."""
    from engine.widgets import text_card
    a = AREA[name]; bg(c, name, t, set_name); box = a['box']
    if name == 'phone':
        box = bubble(c, s); c.save(); c.translate(960, 560); c.rotate(-4); c.translate(-960, -560)
    text_card(c, s, t, gold_words, bg=None, size=SIZE.get(name, 78), color=a['color'], dur=dur, box=box, tf=a['tf'], gold=a['gold'], edge=a.get('edge', False))
    if name == 'phone': c.restore()
