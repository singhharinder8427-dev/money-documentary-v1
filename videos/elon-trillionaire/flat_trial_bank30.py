"""Owner experiment (5 Dec 2026): the whole 0-32.5 s opening played INSIDE the flat First City Bank, every line acted out.
2D only (no 3D engine), faked depth = layers moving at different speeds + soft shading + shadows; ONE continuous camera, no cuts.
Look (owner, round 3): the library night flat-vector look (navy walls, warm gold lamps, brand vignette) and dark monitor-style screens
(white text, gold = money); cinematic dark title + chapter cards (no "chapter N" label, just what the chapter is about).
Timing: every picture sits on the REAL spoken word (flat_words_0_33.json, Whisper on the mix), not the estimated caption times.
Audio = the existing opening mix (owner's narration + teller/banker voices + SFX) from engine3d/public/elon-trillionaire/full/mix.wav.
   cd .claude/skills/documentary-animator && py -3.12 ../../../videos/elon-trillionaire/flat_trial_bank30.py [still SECONDS ...]"""
import sys, math, time, json, random, re, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator')); sys.path.insert(0, str(REPO / 'experiments' / 'style-looks'))
import skia
from detailed import P, poly, rr, rect, font, R
from engine.actor import Actor
from engine.core import W, H, GOLD
from engine import brandvig, widgets

FULL = REPO / '.claude' / 'skills' / 'documentary-animator' / 'engine3d' / 'public' / 'elon-trillionaire' / 'full'
TIM = json.loads((FULL / 'timing.json').read_text(encoding='utf-8'))
AL, BC = 'AlfaSlabOne-Regular.ttf', 'BarlowCondensed-Bold.ttf'
DUR, FPS, SC = 32.5, 30, 2                       # ends on the first chapter card; layers drawn at 2x so push-ins stay sharp
WHITE, SOFT, NAVY, NAVY_D, PEN = '#FFFFFF', '#AFC0E2', '#14213D', '#0B1230', '#E8505B'
BRASS = '#C9A45C'                                # real brass (object colour)

# ------------------------------------------------------------------ real word times (Whisper on the mix, 0-33 s)
HEARD = json.loads((HERE / 'flat_words_0_33.json').read_text(encoding='utf-8'))
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def wt(word, n=1):
    """Start time of the n-th time this word is spoken."""
    hits = [a for w, a, b in HEARD if _norm(w) == _norm(word)]
    return hits[n - 1]
def wend(word, n=1): return [b for w, a, b in HEARD if _norm(w) == _norm(word)][n - 1]
def _real_caps():
    """Captions from the script lines n001-n007 (the old caption list skipped n003), every word on its real spoken time;
    a new caption starts after a comma / full stop or every 6 words."""
    lines = [TIM['lines'][k]['text'].split() for k in sorted(TIM['lines']) if TIM['lines'][k]['t0'] < 30]
    assert sum(map(len, lines)) == len(HEARD), (sum(map(len, lines)), len(HEARD))
    caps, i = [], 0
    for ln in lines:
        cur = []
        for w in ln:
            cur.append([w, HEARD[i][1], HEARD[i][2]]); i += 1
            if w[-1] in ',.?!' or len(cur) == 6: caps.append(cur); cur = []
        if cur: caps.append(cur)
    caps = [dict(t0=g[0][1], t1=g[-1][2] + .25, words=g) for g in caps]
    for a, b in zip(caps, caps[1:]): a['t1'] = min(a['t1'], b['t0'])
    return caps
CAPS = _real_caps()

def _rgb(h): h = h.lstrip('#'); return skia.Color(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))
def grad(c, r_, a, b): c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(r_.left(), r_.top()), (r_.left(), r_.bottom())], [_rgb(a), _rgb(b)])))
def shadow(c, x, y, w, a=110): c.drawOval(skia.Rect(x - w, y - w * .13, x + w, y + w * .13), P('#000000', blur=w * .12 + 4, a=a))
_GLOW = {}
def glow(c, x, y, r_, col, a):   # soft light: a radial-gradient sprite drawn once per (size, colour), then reused (full-frame gradients are slow on the CPU)
    key = (int(r_), col, int(a)); R_ = int(r_ * 1.3)
    if key not in _GLOW:
        g = surf(2 * R_, 2 * R_); g.getCanvas().drawCircle(R_, R_, R_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((R_, R_), R_, [skia.ColorSetA(_rgb(col), int(a)), skia.ColorSetA(_rgb(col), 0)])))
        _GLOW[key] = g.makeImageSnapshot()
    c.drawImage(_GLOW[key], x - R_, y - R_)
def txt(c, s, x, y, size, col, f=AL, align='center', a=255):
    fo = font(f, size); w = fo.measureText(s); x = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    c.drawString(s, x, y, fo, P(col, a=a)); return w
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def pop(t, t0, d=.25):
    u = min(max((t - t0) / d, 0), 1)
    return 0 if u <= 0 else (1 + .12 * math.sin(u * math.pi) * (1 - u) if u < 1 else 1.0)
def lerp(a, b, u): return a + (b - a) * u
def surf(w=W, h=H): s = skia.Surface(w, h); s.getCanvas().clear(skia.ColorTRANSPARENT); return s

TV = (660, 118, 1260, 456)                       # wall TV screen (16:9), layer coordinates
TERM = (932, 566, 996, 602)                      # teller terminal screen (16:9), near layer
WIN = [(500, 740), (760, 1000), (1020, 1260), (1280, 1520)]
COUNTER_Y, COUNTER_FRONT, FLOOR_Y = 610, 800, 820
QUEUE = ((300, 985, 470), (640, 975, 440), (1600, 990, 480))   # (x, feet y, height): standing in line behind the rope
SIL = 150                                        # silhouette opacity (owner: all translucent black, with arms and legs)
SUBJECT = (995, 470)                             # brand vignette centre (the tellers + TV)

# ------------------------------------------------------------------ static layers (drawn once): library night flat-vector look
def far(c):
    r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 110), '#141B3F', '#1E2756')                      # ceiling
    grad(c, skia.Rect(0, 110, W, FLOOR_Y), '#2E3770', '#1C2452')                # navy wall
    grad(c, skia.Rect(0, 650, W, FLOOR_Y), '#3A2A22', '#2A1C16')                # dark walnut wainscot
    c.drawRect(skia.Rect(0, 644, W, 652), P(BRASS))
    c.drawRect(skia.Rect(0, 104, W, 116), P(BRASS))                              # brass cornice
    for x in (320, 960, 1600):                                                   # pendant lamps + warm light on the wall
        c.drawLine(x, 0, x, 52, P(NAVY_D, stroke=4)); r.fill(poly([(x - 46, 82), (x + 46, 82), (x + 22, 52), (x - 22, 52)]), BRASS, '#9A7420')
        glow(c, x, 130, 240, '#FFD58A', 75); c.drawOval(skia.Rect(x - 30, 76, x + 30, 92), P('#FFF3D0'))
    txt(c, 'FIRST CITY BANK', 305, 214, 44, GOLD)                                # gold bank name (left wall)
    c.drawCircle(250, 430, 150, P('#0E1230'))                                    # open vault
    grad(c, skia.Rect(170, 320, 330, 590), '#3A4270', '#20264A'); [c.drawRect(skia.Rect(186 + k * 30, 336, 198 + k * 30, 590), P('#2A3160')) for k in range(5)]
    for k in range(4): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(196, 470 + k * 26, 304, 490 + k * 26), 3, 3), P('#E0B04A'))   # gold bars
    glow(c, 250, 520, 120, '#FFD58A', 40)
    c.drawCircle(250, 430, 150, P('#9AA3B8', stroke=16))
    r.fill(rr(380, 290, 450, 570, 32), '#C9CFDA', '#8E96A8'); c.drawCircle(415, 430, 24, P('#6E768A', stroke=7))
    txt(c, 'VAULT', 250, 630, 30, '#C9CFDA', BC)
    x0, y0, x1, y1 = TV                                                          # wall TV bezel (screen drawn live)
    glow(c, (x0 + x1) / 2, (y0 + y1) / 2, 380, '#6F8FE0', 45)                    # screen light on the wall
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 10, y0 + 16, x1 + 10, y1 + 16), 10, 10), P('#000000', blur=14, a=120))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 - 14, y0 - 14, x1 + 14, y1 + 14), 12, 12), P('#0A0C12'))
    for i, (t1, t2, col) in enumerate((('HOME', 'LOANS', '#2F6FD6'), ('STUDENT', 'LOANS', '#E8505B'), ('AUTO', 'LOANS', '#2E9C8C'), ('SAVINGS', '& CDs', '#E59A2E'))):
        px, py = 1590 + (i % 2) * 160, 170 + (i // 2) * 210                      # product posters (real bank lobby), lit by the lamp
        c.drawRect(skia.Rect(px + 6, py + 8, px + 136, py + 186), P('#000000', blur=6, a=100))
        grad(c, skia.Rect(px, py, px + 130, py + 178), '#FFFFFF', '#E6E2D8'); c.drawRect(skia.Rect(px, py, px + 130, py + 56), P(col))
        txt(c, t1, px + 65, py + 104, 30, NAVY, BC); txt(c, t2, px + 65, py + 140, 30, NAVY, BC)
    grad(c, skia.Rect(0, FLOOR_Y, W, H), '#B9A27C', '#8A7350')                  # warm marble floor
    for x in range(-1200, W + 1300, 150): c.drawLine(960 + (x - 960) * 2.6, H, x, FLOOR_Y, P('#9C8660', stroke=2))
    for y in (850, 900, 970, 1060): c.drawLine(0, y, W, y, P('#9C8660', stroke=2))
    for x in (320, 960, 1600): c.drawOval(skia.Rect(x - 130, 870, x + 130, 940), P('#FFE3A8', blur=26, a=80))   # lamp reflections

def near(c):
    r = R(c, 'vector')
    for x0, x1 in WIN:
        c.drawRect(skia.Rect(x0, 470, x1, COUNTER_Y), P('#BFD3EA', a=34))
        c.drawPath(poly([(x0 + 14, 470), (x0 + 60, 470), (x0 + 24, COUNTER_Y - 8), (x0 + 14, COUNTER_Y - 8)]), P('#FFFFFF', a=44))
    for x in [w[0] for w in WIN] + [WIN[-1][1]]: c.drawRect(skia.Rect(x - 8, 470, x + 8, COUNTER_Y), P(BRASS)); c.drawCircle(x, 470, 11, P(BRASS))
    r.fill(rect(470, COUNTER_Y, 1550, COUNTER_Y + 26), '#A06A3E', '#7A4E2A'); c.drawRect(skia.Rect(470, COUNTER_Y + 26, 1550, COUNTER_Y + 34), P(BRASS))
    r.fill(rect(480, COUNTER_Y + 34, 1540, COUNTER_FRONT), '#6E4426', '#4E2E18')
    for x in range(480, 1540 - 116, 132): r.fill(rr(x + 16, COUNTER_Y + 62, x + 116, COUNTER_FRONT - 24, 6), '#7A4E2C', '#5A361E')
    for i, (x0, x1) in enumerate(WIN):
        m = (x0 + x1) / 2; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(m - 66, COUNTER_Y + 40, m + 66, COUNTER_Y + 80), 6, 6), P(NAVY_D))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(m - 66, COUNTER_Y + 40, m + 66, COUNTER_Y + 80), 6, 6), P(BRASS, stroke=3))
        txt(c, f'TELLER {i + 1}', m, COUNTER_Y + 70, 28, GOLD, BC)
    c.drawRect(skia.Rect(470, COUNTER_FRONT, 1550, COUNTER_FRONT + 14), P('#2A160A'))
    c.drawRect(skia.Rect(470, COUNTER_FRONT + 14, 1550, COUNTER_FRONT + 40), P('#000000', blur=14, a=90))
    r.fill(rr(560, COUNTER_Y - 12, 640, COUNTER_Y, 3), '#6FAF6A', '#4E8A4C')     # cash bundle (real cash colour)

def fore(c):
    for x in (120, 560, 1360, 1800):
        shadow(c, x, 1048, 34, 90); c.drawRect(skia.Rect(x - 7, 900, x + 7, 1046), P(BRASS)); c.drawOval(skia.Rect(x - 26, 1036, x + 26, 1052), P('#9A7A3A')); c.drawCircle(x, 898, 13, P(BRASS))
    for a, b in ((120, 560), (1360, 1800)): c.drawPath(skia.Path().moveTo(a, 906).quadTo((a + b) / 2, 960, b, 906), P('#9E2B3A', stroke=12))   # red velvet rope

def build():
    out = {}
    for k, fn in (('far', far), ('near', near), ('fore', fore)):
        s = surf(W * SC, H * SC); c = s.getCanvas(); c.scale(SC, SC); fn(c); img = s.makeImageSnapshot()
        if k != 'fore':                                                          # brand vignette, baked once, background layers only
            s = surf(W * SC, H * SC); c = s.getCanvas(); c.saveLayer(); c.drawImage(img, 0, 0); c.scale(SC, SC); brandvig.paint(c, *SUBJECT); c.restore(); img = s.makeImageSnapshot()
        out[k] = img
    return out

# ------------------------------------------------------------------ screens: dark monitor look (white text, gold = money)
MUSK = Actor('musk', 470, 1000, 1.25, face=.25, light=1, mouth='smirk')
KID = Actor('musk_kid', 960, 900, .8, face=0, light=1, mouth='flat', brow=.3)
_T = [0.0]                                                       # screen clock, so the grid drifts (motion everywhere)
_DARK = []
def dark(c):
    if not _DARK:                                                # drawn once, 60 px bigger so it can slide (the grid drift)
        d = surf(W + 60, H + 60); k = d.getCanvas(); grad(k, skia.Rect(0, 0, W + 60, H + 60), '#1A2A56', NAVY_D)
        for g in range(0, W + 120, 60): k.drawLine(g, 0, g, H + 60, P('#24356A', stroke=2))
        for g in range(0, H + 120, 60): k.drawLine(0, g, W + 60, g, P('#24356A', stroke=2))
        _DARK.append(d.makeImageSnapshot())
    o = (_T[0] * 24) % 60; c.drawImage(_DARK[0], o - 60, o - 60)
def topbar(c, s, alert=False):
    c.drawRect(skia.Rect(0, 0, W, 110), P(GOLD if alert else NAVY_D)); txt(c, s, 60, 76, 52, NAVY_D if alert else WHITE, BC, 'left')
    c.drawCircle(W - 90, 55, 16, P(NAVY_D if alert else GOLD)); txt(c, 'LIVE', W - 120, 74, 46, NAVY_D if alert else WHITE, BC, 'right')
TICK = '      SPCX  ·  IPO DAY      /      NASDAQ  ·  NEW YORK      /      OPENING BELL 9:30 AM ET      /'
def ticker(c, t):                                                # scrolling market band under the top bar (facts only, no invented prices)
    c.drawRect(skia.Rect(0, 110, W, 170), P('#22305E')); fo = font(BC, 40); w = fo.measureText(TICK); x = -(t * 220) % w - w
    while x < W: c.drawString(TICK, x, 155, fo, P(SOFT)); x += w
def calendar(c, t):                                              # tear-off calendar flips from frame 0, lands on June 12 on "June"
    day = min(12, 1 + int(t / .05)); land = pop(t, .55, .3) or 1
    c.save(); c.translate(960, 600); c.scale(land, land)
    glow(c, 0, 0, 520, '#6F8FE0', 50)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-312, -318, 312, 352), 22, 22), P('#000000', blur=16, a=120))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-300, -330, 300, 330), 18, 18), P(WHITE))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-300, -330, 300, -150), 18, 18), P(PEN)); c.drawRect(skia.Rect(-300, -190, 300, -150), P(PEN))
    txt(c, 'JUNE', 0, -205, 100, WHITE); txt(c, str(day), 0, 140, 300, NAVY); txt(c, '2026', 0, 280, 80, '#4A5568', BC)
    c.restore()
    for d in range(max(1, day - 5), day):                        # torn pages peel off the FRONT and fly away
        age = t - d * .05
        if 0 <= age < .35:
            c.save(); c.translate(960 + 3000 * age, 640 - 1300 * age + 2600 * age * age); c.rotate(160 * age); c.saveLayerAlpha(None, int(255 * (1 - age / .35)))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-300, -150, 300, 330), 18, 18), P('#000000', blur=10, a=60))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-300, -150, 300, 330), 18, 18), P(WHITE)); txt(c, str(d), 0, 140, 300, NAVY); c.restore(); c.restore()
def money(v): return '$' + f'{int(round(v)):,}'                  # 1.1e12 -> "$1,100,000,000,000"

# word cues (real voice)
T_ROCKET, T_RINGS, T_AT, T_NASDAQ, T_BY, T_BELL2 = wt('rocket'), wt('rings'), wt('at'), wt('nasdaq'), wt('by'), wt('bell', 2)
T_ONE, T_TRILLION, T_NOBODY, T_IS, T_TYPO_END = wt('one'), wt('trillion'), wt('nobody'), wt('is', 2), wend('typo')   # 2nd 'is' = "Is that a typo?"
T_COUNT, T_ZEROS_END, T_45, T_HE, T_KID = wt('count'), wend('zeros'), wt('45'), wt('he', 1), wt('kid')
T_OTHER, T_PICK, T_THIS, T_THERE, T_HERE = wt('other'), wt('pick'), wt('this'), wt('there'), wt('here')
T_DATE_END = wend('2026')
T_TITLE, T_TITLE_END = TIM['title']; T_CHAP = TIM['chapters'][0]['t0']; CHAPTER = TIM['chapters'][0]['title']

def screen(c, t):
    _T[0] = t; screen_body(c, t)
    if t < T_BY: ticker(c, t)
def screen_body(c, t):
    if t < T_DATE_END + .1:                                  # "June 12, 2026."
        dark(c); topbar(c, 'NASDAQ · NEW YORK'); calendar(c, t)
    elif t < T_RINGS:                                        # "A rocket company" - lifts off on "rocket"
        grad(c, skia.Rect(0, 0, W, H), NAVY_D, '#2E3770'); topbar(c, 'ROCKET COMPANY GOES PUBLIC')
        rnd = random.Random(5)
        for k in range(70): c.drawCircle(rnd.uniform(0, W), rnd.uniform(120, 860), rnd.uniform(1.5, 3.5), P(WHITE, a=int(120 + 100 * math.sin(t * 4 + k))))
        c.drawRect(skia.Rect(0, 930, W, H), P('#1A1F38')); c.drawRect(skia.Rect(860, 760, 900, 930), P('#3A4268'))
        y = 560 - 520 * ease((t - T_ROCKET) / .75) ** 1.6
        for k in range(10):                                  # smoke puffs
            u = (t * 3 + k * .37) % 1; c.drawCircle(1000 + (k - 5) * 30 * u, y + 330 + 120 * u, 40 + 60 * u, P('#C9D3EA', a=int(200 * (1 - u))))
        glow(c, 1000, y + 300, 120, '#FFB040', 140)
        c.drawPath(poly([(980, y + 250), (1020, y + 250), (1000, y + 330 + 30 * math.sin(t * 40))]), P('#FFB040'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(965, y - 40, 1035, y + 250), 30, 30), P('#F4F6FA')); c.drawPath(poly([(965, y), (1035, y), (1000, y - 110)]), P('#F4F6FA'))
        c.drawPath(poly([(965, y + 180), (930, y + 260), (965, y + 250)]), P('#3A4252')); c.drawPath(poly([(1035, y + 180), (1070, y + 260), (1035, y + 250)]), P('#3A4252'))
        c.save(); c.translate(1010, y + 200); c.rotate(-90); txt(c, 'SPCX', 0, 0, 40, NAVY, BC); c.restore()
    elif t < T_AT:                                           # "rings the opening bell"
        dark(c); topbar(c, 'OPENING BELL'); glow(c, 960, 520, 420, '#FFD58A', 70)
        rnd = random.Random(3)
        for k in range(90):                                  # confetti (gold / white / light blue - no green)
            x = rnd.uniform(0, W); sp_ = rnd.uniform(160, 320); y = (rnd.uniform(-400, 0) + (t - T_RINGS) * sp_) % 1180 - 60
            c.save(); c.translate(x, y); c.rotate((t * 200 + k * 37) % 360); c.drawRect(skia.Rect(-10, -5, 10, 5), P(rnd.choice([GOLD, WHITE, '#9FC4FF']))); c.restore()
        ang = 22 * math.sin((t - T_RINGS) * 7) * math.exp(-(t - T_RINGS) * .4)
        c.save(); c.translate(960, 260); c.rotate(ang)
        c.drawPath(poly([(-150, 420), (150, 420), (110, 120), (60, 40), (-60, 40), (-110, 120)]), P('#D9A441')); c.drawRect(skia.Rect(-170, 410, 170, 450), P('#B8862E'))
        c.drawCircle(0, 490, 40, P('#8A6420')); c.restore()
        c.drawRect(skia.Rect(930, 160, 990, 270), P('#6E7888'))
    elif t < T_BY:                                           # "at the Nasdaq in New York." price jumps on "Nasdaq"
        dark(c); topbar(c, 'SPCX · NASDAQ')
        u = ease((t - T_NASDAQ) / 1.2); price = 135 + 26 * u
        txt(c, f'${price:,.2f}', 520, 520, 170, GOLD)
        if u > .98: txt(c, '+19%', 520, 660, 110, GOLD)
        pts = [(1000 + k * 14, 860 - 380 * ease(k / 60) - 30 * math.sin(k * .9) * (1 - k / 60)) for k in range(61)]
        n = max(2, int(61 * min(1, max(0, (t - T_NASDAQ) / 1.3))))
        p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:n]]; c.drawPath(p, P(GOLD, stroke=12))
        c.drawCircle(*pts[n - 1], 18, P(GOLD)); glow(c, *pts[n - 1], 60, GOLD, 90)
    elif t < T_ONE:                                          # "By the closing bell," clock hits 4:00 on "bell"
        dark(c); topbar(c, 'CLOSING BELL')
        sec = 50 + 10 * ease((t - T_BY) / (T_BELL2 - T_BY))
        glow(c, 960, 600, 380, '#6F8FE0', 60)
        c.drawCircle(960, 600, 300, P(WHITE)); c.drawCircle(960, 600, 300, P(NAVY, stroke=16))
        for k in range(12): a = k * math.pi / 6; c.drawLine(960 + 250 * math.sin(a), 600 - 250 * math.cos(a), 960 + 280 * math.sin(a), 600 - 280 * math.cos(a), P(NAVY, stroke=10))
        mins = 59 + sec / 60
        for ln, ang, w in ((170, (3 + mins / 60) / 12 * 2 * math.pi, 18), (250, mins / 60 * 2 * math.pi, 12), (260, sec / 60 * 2 * math.pi, 5)):
            c.drawLine(960, 600, 960 + ln * math.sin(ang), 600 - ln * math.cos(ang), P(GOLD if w == 5 else NAVY, stroke=w))
        txt(c, '4:00 PM' if sec >= 59.9 else '3:59 PM', 960, 1010, 70, WHITE, BC)
    elif t < T_45:                                           # net worth -> $1 TRILLION on "trillion" -> FIRST PERSON EVER (held)
        dark(c); breaking = t >= T_TRILLION
        topbar(c, 'BREAKING' if breaking else 'NET WORTH · ELON MUSK', alert=breaking)
        k = pop(t, T_ONE); c.save(); c.translate(470, 1000); c.scale(k, k); c.translate(-470, -1000)
        c.drawCircle(470, 560, 330, P('#22336A')); glow(c, 470, 560, 330, '#6F8FE0', 50); MUSK.draw(c, t); c.restore()
        if t < T_TRILLION:
            v = 9.6e11 + 4e10 * ease((t - T_ONE - .15) / (T_TRILLION - T_ONE - .15)); txt(c, money(v), 1290, 560, 92, GOLD)
            txt(c, 'NET WORTH', 1290, 420, 60, SOFT, BC)
        elif t < T_NOBODY:
            txt(c, money(1.1e12), 1290, 470, 92, GOLD); k = pop(t, T_TRILLION)
            c.save(); c.translate(1290, 650); c.scale(k, k); txt(c, '$1 TRILLION', 0, 40, 130, GOLD); c.restore()
        else:
            txt(c, 'FIRST PERSON EVER', 1290, 470, 96, WHITE); txt(c, 'WORTH', 1290, 620, 96, WHITE); txt(c, '$1 TRILLION', 1290, 770, 120, GOLD)
    elif t < T_HE:                                           # "45 years earlier," rewind 2026 -> 1981
        dark(c); topbar(c, 'REWIND')
        u = ease((t - T_45 - .1) / (T_HE - T_45 - .25)); yr = round(2026 - 45 * u); worth = 1.1 * (1 - u)
        for k in range(2): c.drawPath(poly([(760 + k * 90, 300), (760 + k * 90, 420), (680 + k * 90, 360)]), P(WHITE))
        txt(c, str(yr), 960, 660, 230, WHITE); txt(c, f'${worth:.1f} TRILLION' if worth > .05 else '$0', 960, 860, 110, GOLD if worth > .05 else SOFT)
        rnd = random.Random(int(t * 30))
        for k in range(6): y = rnd.uniform(0, H); c.drawRect(skia.Rect(0, y, W, y + rnd.uniform(4, 14)), P(WHITE, a=60))
    elif t < T_THIS:                                         # 1981 class photo: circled, shoved, hit by a paper ball
        class_photo(c, t)
    else:                                                    # "from there to here"
        dark(c); topbar(c, 'FROM THERE TO HERE')
        c.save(); c.translate(120, 300); c.scale(.36, .36); class_photo(c, T_THIS - .1, frame_only=True); c.restore()
        txt(c, 'THERE · 1981', 465, 780, 64, WHITE, BC)
        u = min(1, max(0, (t - T_THERE) / (T_HERE - T_THERE)))
        for k in range(int(22 * u)): c.drawCircle(860 + k * 22, 560 - 60 * math.sin(k / 21 * math.pi), 7, P(GOLD))
        if t >= T_HERE:
            k = pop(t, T_HERE); c.save(); c.translate(1560, 560); c.scale(k, k)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-280, -150, 280, 150), 20, 20), P(NAVY_D)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-280, -150, 280, 150), 20, 20), P(GOLD, stroke=8))
            txt(c, '$1.1 TRILLION', 0, 24, 58, GOLD); c.restore(); txt(c, 'HERE · 2026', 1560, 780, 64, WHITE, BC)

def class_photo(c, t, frame_only=False):                     # an old print: warm sepia tones (history flashback)
    c.drawRect(skia.Rect(0, 0, W, H), P('#2A2018'))
    c.drawRect(skia.Rect(60, 60, W - 60, H - 60), P('#E8DCC4')); grad(c, skia.Rect(90, 90, W - 90, 640), '#C9B48E', '#A88E64'); c.drawRect(skia.Rect(90, 640, W - 90, H - 90), P('#8A6E4A'))
    if not frame_only: txt(c, '1981', W - 200, 170, 64, '#5A3E22')
    shove = ease((t - T_OTHER) / .25) - ease((t - T_OTHER - .6) / .35)    # the boy on the right shoves him on "other kids"
    for row, (feet, h, xs) in enumerate(((650, 330, (420, 640, 1280, 1500)), (905, 380, (300, 560, 1180, 1620)))):
        for x in xs:                                         # faceless classmates (generic people never get faces)
            bully = row == 1 and x == 1180
            sil(c, x - (60 * shove if bully else 0), feet, h, push=shove if bully else 0)
    kx = 960 - 70 * shove
    c.save(); c.translate(kx - 960, 0); c.rotate(-6 * shove); KID.draw(c, t); c.restore()
    if frame_only: return
    if t >= T_KID:                                           # red pen circle drawn on "kid"
        u = min(1, (t - T_KID) / .35); p = skia.Path(); p.addArc(skia.Rect(kx - 200, 250, kx + 200, 680), -90, 360 * u); c.drawPath(p, P(PEN, stroke=12))
    t_hit = T_PICK + .05
    if t_hit - .4 <= t < t_hit + .45:                        # paper ball flies in and hits on "pick on"
        u = min(1, (t - t_hit + .4) / .4); bx, by = 1700 - (1700 - kx - 40) * u, 300 + 200 * u - 160 * math.sin(u * math.pi)
        c.drawCircle(bx, by, 26, P(WHITE)); c.drawCircle(bx, by, 26, P('#B8B8B8', stroke=4))
        if u >= 1: txt(c, 'BONK', kx + 140, 400, 60, PEN, BC)

# ------------------------------------------------------------------ one continuous camera
def cam_scene(c, z, fx, fy, k):
    """Camera for layer depth k: world point (fx, fy) at the frame centre; near layers grow and slide more."""
    sk = 1 + (z - 1) * k; c.translate(960, 540); c.scale(sk, sk); c.translate(-(960 + (fx - 960) * k), -(540 + (fy - 540) * k))
TVZ = (1 + ((W / (TV[2] - TV[0])) - 1) / .75)                  # zoom at which the TV fills the frame on the far layer
TVF = ((TV[0] + TV[2]) / 2 - 960) / .75 + 960, ((TV[1] + TV[3]) / 2 - 540) / .75 + 540
TERMZ = 1 + (W / (TERM[2] - TERM[0]) - 1) / 1.12                # zoom at which the terminal screen fills the frame (near layer)
TERMF = ((TERM[0] + TERM[2]) / 2 - 960) / 1.12 + 960, ((TERM[1] + TERM[3]) / 2 - 540) / 1.12 + 540
T_OUT = T_AT                                                     # leave the TV on "at the Nasdaq"
PATH = [  # (time, zoom, focus x, focus y): ONE camera move through the whole bank, no cuts
    (T_OUT, TVZ, *TVF),           # out of the TV ...
    (7.2, 1.03, 960, 540),        # ... to the whole bank
    (9.6, 1.10, 960, 545),
    (11.8, 1.20, 930, 560),       # drift over the queue (phones)
    (13.4, 1.30, 1000, 560),
    (T_IS - .2, 2.05, 995, 520),  # push in to the teller and banker before "Is that a typo?"
    (17.6, 2.25, 985, 530),
    (18.6, TERMZ, *TERMF),        # dive into her terminal (zeros)
    (19.3, TERMZ, *TERMF),
    (20.1, 1.7, 960, 420),        # back out ...
    (20.9, TVZ, *TVF),            # ... and into the TV (rewind)
]
def mono(xs, ys, t):
    """Smooth (C1) monotone cubic through the keys: no overshoot past a key, zero speed at both ends."""
    n = len(xs); i = max(0, min(n - 2, max(k for k in range(n) if xs[k] <= t) if t >= xs[0] else 0))
    d = [(ys[k + 1] - ys[k]) / (xs[k + 1] - xs[k]) for k in range(n - 1)]
    def m(k):
        if k in (0, n - 1) or d[k - 1] * d[k] <= 0: return 0.0
        h0, h1 = xs[k] - xs[k - 1], xs[k + 1] - xs[k]
        return 3 * (h0 + h1) / ((2 * h1 + h0) / d[k - 1] + (h1 + 2 * h0) / d[k])
    h = xs[i + 1] - xs[i]; u = min(max((t - xs[i]) / h, 0), 1)
    return (ys[i] * (2 * u**3 - 3 * u**2 + 1) + h * m(i) * (u**3 - 2 * u**2 + u) + ys[i + 1] * (-2 * u**3 + 3 * u**2) + h * m(i + 1) * (u**3 - u**2))
_PT = [p[0] for p in PATH]
def cam_path(t): return (math.exp(mono(_PT, [math.log(p[1]) for p in PATH], t)), mono(_PT, [p[2] for p in PATH], t), mono(_PT, [p[3] for p in PATH], t))
SHOTS = [(0.0, 'tv'), (T_OUT, 'scene'), (18.6, 'term'), (19.3, 'scene'), (20.9, 'tv'), (T_TITLE, 'title')]   # 'tv'/'term' = the screen filling the frame (same picture as the path's end)
def shot_at(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t); t0 = SHOTS[i][0]; t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else DUR
    return SHOTS[i], (t - t0) / (t1 - t0)
assert abs(cam_path(18.9)[0] - TERMZ) < 1e-6 and max(cam_path(T_OUT + k / 10)[0] for k in range(int((20.9 - T_OUT) * 10))) <= TERMZ + 1e-6   # holds on the terminal, never past it
assert all(a[0] < b[0] for a, b in zip(PATH, PATH[1:]))         # keys in time order

def make_cast():
    teller = Actor('clerk', 850, 812, .72, face=-.15, light=1, mouth='flat', brow=0)
    teller.pose(0, ('down', 'down')); teller.pose(T_IS - .1, ('down', 'point'))
    teller.expression(0, mouth='flat'); teller.expression(T_IS - 1.0, brow=.7, mouth='flat')     # squints at the terminal
    banker = Actor('banker', 1140, 806, .68, face=-.3, light=1, mouth='smile')
    banker.pose(0, ('down', 'down')); banker.pose(T_COUNT - .1, ('count', 'down'))
    for a, (s0, s1, rest) in ((teller, (T_IS, T_TYPO_END, 'o')), (banker, (T_COUNT, T_ZEROS_END, 'smile'))):   # mouths on the real voice lines
        k = 0
        while s0 + k * .12 < s1: a.expression(s0 + k * .12, mouth=('mid', 'o', 'flat')[k % 3]); k += 1
        a.expression(s1, mouth=rest)
    return teller, banker

def sil(c, x, feet, h, arm_up=0.0, push=0.0):
    """Faceless person (owner: translucent black, with arms and legs): one layer, so overlapping limbs never darken.
    arm_up 0..1 lifts the right arm overhead, push 0..1 swings the left arm out sideways. Returns the right hand."""
    shadow(c, x, feet, .2 * h, 70)                                   # grounded: contact shadow under the feet
    hip, sh = feet - .47 * h, feet - .78 * h
    hand = (lerp(x + .19 * h, x + .12 * h, arm_up), lerp(hip + .02 * h, feet - 1.1 * h, arm_up))
    lhand = (lerp(x - .19 * h, x - .36 * h, push), lerp(hip + .02 * h, sh + .05 * h, push))
    c.saveLayerAlpha(None, SIL); k = P('#000000'); limb = P('#000000', stroke=.085 * h); limb.setStrokeCap(skia.Paint.kRound_Cap)
    for sx in (-1, 1): c.drawLine(x + sx * .05 * h, hip, x + sx * .065 * h, feet - .03 * h, limb)          # legs
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - .13 * h, sh - .03 * h, x + .13 * h, hip + .05 * h), .07 * h, .07 * h), k)   # body
    c.drawCircle(x, feet - .9 * h, .09 * h, k)                                                            # head
    limb.setStrokeWidth(.068 * h); c.drawLine(x - .14 * h, sh + .03 * h, *lhand, limb); c.drawLine(x + .14 * h, sh + .03 * h, *hand, limb)   # arms
    c.restore(); return hand

PHONE_T = (T_TRILLION, T_TRILLION + .15, T_TRILLION + .3)        # customers lift phones on "trillion"
def people(c, t):
    """Queue customers from behind: translucent black silhouettes; on "trillion" they lift their phones."""
    for (x, feet, h), t0 in zip(QUEUE, PHONE_T):
        u = ease((t - t0) / .3); hx, hyy = sil(c, x, feet, h, arm_up=u); s = h / 560; hyy -= 40 * s
        if u <= 0: continue
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(hx - 32 * s, hyy - 66 * s, hx + 32 * s, hyy + 30 * s), 8, 8), P('#16181D'))
        c.drawRect(skia.Rect(hx - 26 * s, hyy - 60 * s, hx + 26 * s, hyy + 24 * s), P(NAVY)); c.drawRect(skia.Rect(hx - 26 * s, hyy - 60 * s, hx + 26 * s, hyy - 44 * s), P(GOLD))
        for f0 in (t0 + .5, t0 + 1.4, t0 + 2.6, t0 + 3.3):        # camera flashes
            if 0 <= t - f0 < .12: glow(c, hx, hyy - 20 * s, 120, WHITE, 230)

def terminal(c, t):                                               # her terminal (library monitor look): count the 11 zeros
    grad(c, skia.Rect(0, 0, W, H), '#16244A', NAVY_D)
    c.drawRect(skia.Rect(0, 0, W, 110), P(NAVY_D)); txt(c, 'ACCOUNT LOOKUP · E. MUSK', 60, 76, 52, WHITE, BC, 'left')
    txt(c, 'NET WORTH', 960, 400, 64, SOFT, BC)
    s = money(1.1e12); fo = font(AL, 130); lit = int(max(0, (t - T_ZEROS_END - .1) / .045)); x0 = 960 - fo.measureText(s) / 2
    c.drawString(s, x0, 620, fo, P(WHITE))
    x, n = x0, 0                                                  # light up the zeros one by one
    for ch in s:
        w = fo.measureText(ch)
        if ch == '0':
            n += 1
            if n <= lit: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 2, 500, x + w + 2, 650), 8, 8), P(GOLD)); c.drawString(ch, x, 620, fo, P(NAVY_D))
        x += w
    if lit >= 11: txt(c, '11 ZEROS', 960, 820, 110, WHITE)

# ------------------------------------------------------------------ cinematic dark cards (owner: no "chapter N", just what it is about)
from flat25 import cine_bg                                       # shared card background (owner, 5 Dec 2026: no stars; next place out of focus)
def cine_text(c, t, t_in, t_out, lines):
    """Lines fade + rise in, slow push, a light sweep passes across; fade out at t_out."""
    a = ease((t - t_in) / .6) * (1 - ease((t - t_out) / .35)); s = 1 + .04 * min(1, max(0, (t - t_in) / 3))
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a)); c.translate(960, 540); c.scale(s, s); c.translate(-960, -540 - 24 * (1 - ease((t - t_in) / .6)))
    for (s_, y, size, col, f) in lines: txt(c, s_, 960, y, size, col, f)
    sx = -400 + 2800 * ((t - t_in - .3) / 1.4)                    # light sweep
    sweep = skia.Paint(Shader=skia.GradientShader.MakeLinear([(sx - 200, 0), (sx + 200, 0)], [skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, 150), skia.Color(255, 255, 255, 0)]))
    sweep.setBlendMode(skia.BlendMode.kSrcATop); c.drawRect(skia.Rect(0, 0, W, H), sweep); c.restore()
def letterbox(c, t, t0):
    k = ease((t - t0) / .5) * 96
    c.drawRect(skia.Rect(0, 0, W, k), P('#000000')); c.drawRect(skia.Rect(0, H - k, W, H), P('#000000'))
_CH1 = []
def _ch1():                                                       # Chapter 1 module (its Pretoria street is the chapter card's background)
    if not _CH1: import flat_ch1; _CH1.append(flat_ch1)
    return _CH1[0]
def cards(c, t):
    def behind(k):                                               # title: the price screen it came from; chapter: Pretoria (Chapter 1's first place)
        if t < T_CHAP: k.save(); k.translate(960, 540); k.scale(1.06, 1.06); k.translate(-960, -540); screen(k, t); k.restore()
        else: _ch1().s_street1(k, t)
        if T_CHAP - .35 < t < T_CHAP: k.drawRect(skia.Rect(0, 0, W, H), P('#05070F', a=int(255 * min(1, (t - T_CHAP + .35) / .2))))
    cine_bg(c, t, T_TITLE, behind)
    cine_text(c, t, T_TITLE + .3, T_TITLE_END - .1, [('HOW ELON MUSK BECAME', 490, 96, WHITE, AL), ('THE FIRST TRILLIONAIRE', 630, 112, GOLD, AL)])
    cine_text(c, t, T_CHAP, 99, [(CHAPTER.upper(), 540, 120, WHITE, AL), ('PRETORIA, SOUTH AFRICA', 640, 46, SOFT, BC)])
    if t >= T_CHAP:                                              # thin gold rule grows under the chapter title
        u = ease((t - T_CHAP - .3) / .6); c.drawRect(skia.Rect(960 - 260 * u, 576, 960 + 260 * u, 580), P(GOLD))
    letterbox(c, t, T_TITLE)

def captions(c, t):
    cp = next((x for x in CAPS if x['t0'] <= t < x['t1']), None)
    if not cp: return
    fo = font(BC, 60); words = cp['words']; gap = 16; total = sum(fo.measureText(w[0] + ' ') + gap for w in words); x = 960 - total / 2
    stroke = P('#000000', stroke=10); stroke.setStrokeJoin(skia.Paint.kRound_Join)
    for w, a, b in words:
        s = w + ' '; c.drawString(s, x, 1010, fo, stroke); c.drawString(s, x, 1010, fo, P(GOLD if a <= t < b else WHITE)); x += fo.measureText(s) + gap

def frame(c, t, L, cast):
    (t0, kind), u = shot_at(t)
    c.clear(skia.ColorBLACK)
    def zoomed(z, fn):
        c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); fn(c, t); c.restore()
    def inset(rect, fn):   # a live screen inside the set: vector, so it stays sharp while the camera dives in
        c.save(); c.clipRect(skia.Rect(*rect)); c.translate(rect[0], rect[1]); c.scale((rect[2] - rect[0]) / W, (rect[2] - rect[0]) / W); fn(c, t); c.restore()
    if kind == 'tv': zoomed((1 + .12 * (1 - u) ** 2) if t0 == 0 else (1 + .06 * u), screen)   # opening: moving from frame 0, ends where the pull-back starts
    elif kind == 'term': terminal(c, t)
    elif kind == 'title':                                    # the last screen dissolves into the dark cinematic cards: no cut
        cards(c, t); c.saveLayerAlpha(None, int(255 * (1 - ease((t - t0) / .45)))); zoomed(1.06, screen); c.restore()
    else:
        z, fx, fy = cam_path(t)
        c.save(); cam_scene(c, z, fx, fy, .75); c.save(); c.scale(1 / SC, 1 / SC); c.drawImage(L['far'], 0, 0); c.restore(); inset(TV, screen); c.restore()
        c.save(); cam_scene(c, z, fx, fy, 1.0); [a.draw(c, t) for a in cast]; c.restore()
        c.save(); cam_scene(c, z, fx, fy, 1.12); c.save(); c.scale(1 / SC, 1 / SC); c.drawImage(L['near'], 0, 0); c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(TERM[0] - 6, TERM[1] - 6, TERM[2] + 6, TERM[3] + 6), 4, 4), P('#0A0C12')); c.drawRect(skia.Rect(958, TERM[3] + 6, 970, COUNTER_Y), P('#0A0C12'))  # terminal drawn live: sharp during the dive
        inset(TERM, terminal); c.restore()
        c.save(); cam_scene(c, z, fx, fy, 1.6); c.translate(0, 4 * math.sin(t * 1.3)); people(c, t); c.scale(1 / SC, 1 / SC); c.drawImage(L['fore'], 0, 0); c.restore()
    tag_u = min((t - T_ONE - .2) / .5, (T_NOBODY - .2 - t) / .3)      # real person's first appearance: name + role tag
    if tag_u > 0: widgets.lower_third(c, 'Elon Musk', 'CEO, Tesla & SpaceX', min(tag_u, 1))
    if kind != 'title' or t < t0 + .25: captions(c, t)

def main():
    t_start = time.time(); L = build(); cast = make_cast(); out = HERE / 'previews'
    s = skia.Surface(W, H); c = s.getCanvas()
    if sys.argv[1:2] == ['still']:
        for a in sys.argv[2:]:
            t = float(a); frame(c, t, L, cast); p = out / f'bank30_{t:05.2f}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
        return
    path = out / 'flat_trial_bank30_v4.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', str(FULL / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-t', str(DUR),
                           '-c:v', 'libx264', '-preset', 'medium', '-b:v', '24M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', str(path)], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        frame(c, f / FPS, L, cast); ff.stdin.write(s.toarray(colorType=skia.kBGRA_8888_ColorType).data)   # native pixel order: no conversion
    ff.stdin.close(); ff.wait(); print(path, f'{int(DUR * FPS)} frames in {time.time() - t_start:.1f} s')

if __name__ == '__main__': main()
