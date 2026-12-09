"""THE GTA 6 HACKER - 30 s hook test (owner, 8 Dec 2026). THE DIRTY DOLLAR FILES, brand colours, flat-vector 2.5D, the detective.
Every shot is timed on WORDS (estimate at 155 wpm until the owner's ElevenLabs narration arrives -> timing.json re-times everything).
   python3 hk_video.py check            # draws every shot at many points (code errors only, no files)
   python3 hk_video.py qa               # QA stills: first / middle / last frame of every shot + every 1 s strip -> previews/qa/
   python3 hk_video.py still 3.2 ...    # single stills -> previews/still_<t>.png
   python3 hk_video.py render           # THE VIDEO - only with the owner's OK (needs audio/mix.wav) -> out/gta6_hacker_test.mp4
Shot plan (watch on mute, CLAUDE.md 4c):
 S1  office wide: the detective at his desk, eyes narrow                       -> muted: a detective is on a case
 S1b top-down desk: case file slides in, CASE FILE No. 002 stamp, opens: GTA VI box photo, $3.79B counter ON the photo, TAKE-TWO tag
 S2  Woolwich Crown Court: doors open, the hacker walks out, press flashes; date tag NOV 23, 2026; name tag ARION KURTAJ
 S3  the sentence paper: 7 YEARS stamp, then RELEASED stamp; the judge's hand puts the pen down   -> muted: 7 years, but released
 S4  2022 forum thread on a screen: 90 video tiles fill the page, '90 VIDEOS', GTA VI mark; date tag SEPT 2022
 S5  hotel room at night (reverse angle from the TV): the hacker on the bed with a keyboard; camera to the streaming stick in the TV,
     the detective's magnifier swings over it; tag TV STREAMING STICK
 S6  evidence board close-up: Rockstar's cost sheet pinned, the total types to $5,000,000 (orange = a loss), tag ROCKSTAR SAYS
 S7  pull back: the detective at the board pins the hotel photo, red string to a gold '?'"""
import sys, json, math, re, random, time, pathlib, subprocess
import skia
from hk_lib import *                                             # noqa: F401,F403
import office25d as OF
from hk_places import COURT, HOTEL, court_doors, press, stick, forum, STICK
from hk_props import case_folder, game_photo, court_paper, judge_hand, cost_sheet, keyboard, board_extra, FG
from engine.cast import CAST
sys.path.insert(0, str(REPO / 'characters')); from detective_emotions import EMOTIONS as EMO

DET, KUR = CAST['detective'], CAST['kurtaj']
OF.EXHIBITS = False                                              # clean board: this case pins its own exhibits
S = json.loads((HERE / 'script.json').read_text(encoding='utf-8')); LINES = S['lines']; TEXT = {l['id']: l['text'] for l in LINES}
FPS = 30

# ------------------------------------------------------------------ word times (estimate, or timing.json from the real voice)
def _estimate(wpm=155, gap=.1, t0=.4):
    def wl(w): return .55 + .1 * len(re.sub(r'[^A-Za-z0-9]', '', w))
    def br(w): return .55 if w[-1] in '.?!' else (.3 if w[-1] in ',:;' else 0.0)
    allw = [w for l in LINES for w in l['text'].split()]; unit = (len(allw) / wpm * 60) / sum(wl(w) + br(w) for w in allw)
    lines, words, t = {}, [], t0
    for l in LINES:
        ws = l['text'].split(); a = t
        for i, w in enumerate(ws):
            d = wl(w) * unit; words.append([w, round(t, 3), round(t + d * .92, 3)]); t += d
            if i < len(ws) - 1: t += br(w) * unit
        lines[l['id']] = dict(t0=round(a, 3), dur=round(t - a, 3)); t += gap + br(ws[-1]) * unit * .5
    return dict(lines=lines, words=words, estimate=True)
TIM = json.loads((HERE / 'timing.json').read_text()) if (HERE / 'timing.json').exists() else _estimate()
WORDS = TIM['words']; _START = {}; _n = 0
for l in LINES: _START[l['id']] = _n; _n += len(l['text'].split())
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def L0(lid): return TIM['lines'][lid]['t0']
def L1(lid): return TIM['lines'][lid]['t0'] + TIM['lines'][lid]['dur']
def K(lid, word=None, dt=0.0, n=1):
    """Start time of `word` (n-th match) in line lid (or the line start)."""
    if word is None: return L0(lid) + dt
    ws = WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]; k = 0
    for w in ws:
        if _norm(w[0]).startswith(_norm(word)):
            k += 1
            if k == n: return w[1] + dt
    raise KeyError(f'{word} not in {lid}')
T_END = round(L1('n007') + 1.4, 2)

def talking(t, lids):
    """Detective mouth from the word times (he is the narrator): open on word onsets, closed between words / lines."""
    for lid in lids:
        for w in WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]:
            if w[1] <= t < w[2]: p = (t - w[1]) / max(.05, w[2] - w[1]); return 'mid' if p < .35 else ('open' if p < .6 else 'flat')
    return None

# ------------------------------------------------------------------ captions (brand: white Barlow, ink stroke, spoken word gold)
def _caps():
    out = []
    for l in LINES:
        ws = WORDS[_START[l['id']]:_START[l['id']] + len(l['text'].split())]; cur = []
        for w in ws:
            cur.append(w)
            if w[0][-1] in ',.?!' or len(cur) >= 6: out.append(cur); cur = []
        if cur: out.append(cur)
    return out
CAPS = _caps()
def captions(c, t):
    for i, grp in enumerate(CAPS):
        t1 = CAPS[i + 1][0][1] if i + 1 < len(CAPS) else grp[-1][2] + .6
        if grp[0][1] - .05 <= t < min(t1, grp[-1][2] + .6):
            f = skia.Font(F_LABEL, 58); s = ' '.join(w[0] for w in grp); x = 960 - f.measureText(s) / 2
            st = kit.ink(12, '#07091A'); st.setStrokeJoin(skia.Paint.kRound_Join)
            for w in grp:
                colr = GOLD if w[1] <= t < w[2] + .05 else WHITE
                c.drawString(w[0] + ' ', x, 1030, f, st); c.drawString(w[0] + ' ', x, 1030, f, fp(colr)); x += f.measureText(w[0] + ' ')
            return

# ------------------------------------------------------------------ HUD helpers
def dtag(c, t, t0, s, t1=1e9):
    if t0 <= t < t1 + .3: a = clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * a)); WG.date_tag(c, s, clamp((t - t0) / .6)); c.restore()
def name_tag(c, t, t0, name, role, t1=1e9):
    if t0 <= t < t1 + .3: a = clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * a)); WG.lower_third(c, name, role, clamp((t - t0) / .6), y=760); c.restore()

# ------------------------------------------------------------------ shots
SHOTS = []
def shot(name, t0, trans='cut', beats=()):
    def deco(fn): SHOTS.append(dict(name=name, t0=t0, trans=trans, draw=fn, beats=beats)); return fn
    return deco

def desk_top(c, t, light=1.0):
    """Top-down view of the detective's desk: wood grain, the lamp's warm light pool, a coffee ring, a pen, the magnifier."""
    g(c, 0, 0, W, H, '#7A4E30', '#5A3620'); rnd = random.Random(9)
    for k in range(60):
        y = rnd.uniform(0, H); p = skia.Path(); p.moveTo(-50, y)
        p.cubicTo(500, y + rnd.uniform(-30, 30), 1300, y + rnd.uniform(-30, 30), 1980, y + rnd.uniform(-20, 20)); c.drawPath(p, kit.ink(rnd.uniform(1, 3), '#4A2C18', 70))
    glow(c, 1500, 180, 700 * light, '#FFD58A', 70)
    c.drawCircle(1620, 820, 70, kit.ink(6, '#3A2212', 90)); c.drawCircle(1620, 820, 54, fp('#3A2212', 30))
    c.save(); c.translate(260, 900); c.rotate(-20); g(c, -150, -9, 150, 9, '#1B2340', '#0B1230', r=8); c.drawRect(skia.Rect(-40, -10, -20, 10), fp(GOLD)); c.restore()

# S1: office wide (0 -> 1.0 s)
T_S1B = max(.9, K('n001', 'days', -.05))
@shot('S1 office', 0.0, beats=(0.0, .45))
def s1(c, t):
    cam = cam_lerp(t, [(0, dict(x=-40, y=-10, zoom=1.0)), (1.2, dict(x=20, y=10, zoom=1.12))])
    def act(c):
        c.drawOval(skia.Rect(870, 1000, 1050, 1028), fp('#000000', 110, blur=8))
        kit.draw_char(c, 960, 1015, 1.0, DET, hat=True, light=-1, rim=RIM_WARM, arms=('count', 'hold'), mouth=talking(t, ['n001']) or 'flat',
                      **{k: v for k, v in EMO['suspicious'].items() if k not in ('arms', 'mouth')})
    OF.frame(c, t, cam, actors=act)

# S1b: top-down desk - the case file (T_S1B -> n002)
@shot('S1b case file', T_S1B, beats=(lambda: T_S1B, lambda: T_S1B + .3, lambda: K('n001', 'made', -.15), lambda: K('n001', 'billion', -.2)))
def s1b(c, t):
    tt = t - T_S1B; desk_top(c, t)
    t_open = K('n001', 'made', .05); t_tag = K('n001', 'billion', .0)
    cz = 1 + .06 * ease(clamp(tt / 2.5)); c.save(); c.translate(960, 540); c.scale(cz, cz); c.translate(-960, -540)
    slide = ease(clamp(tt / .35)); fx = 960 + 700 * (1 - slide)
    def inner(k, w, h):
        r_ = game_photo(k, w * .32, h * .5, w * .44, rot=-4)
        v = 3.79e9 * ease_out(clamp((t - t_open - .15) / 1.1)) if t > t_open else 0
        WG.counter(k, 0, 0, 0, v, 1.0, unit='$', size=70, panel=True, box=(w * .56, h * .3, w * .96, h * .62))
        if t >= t_tag: WG.tag(k, 'TAKE-TWO', w * .76, h * .74, clamp((t - t_tag) / .5), rot=-4, size=30)
        WG.tag(k, 'DAY ONE SALES', w * .76, h * .2, 1.0 if t > t_open + .2 else 0, rot=3, size=28)
    case_folder(c, fx, 540, 1180, rot=-3 * slide, open_k=ease(clamp((t - t_open) / .35)), stamp_t=(tt - .3) if tt > .3 else -1, inner=inner)
    c.restore()

# S2: the court (n002)
T_S2 = K('n002', dt=-.1)
@shot('S2 court', T_S2, trans='whip', beats=(lambda: T_S2, lambda: K('n002', 'leaked', -.1), lambda: K('n002', 'walked'), lambda: K('n002', 'court')))
def s2(c, t):
    t_open = K('n002', 'leaked', -.2); t_walk = K('n002', 'walked', -.3); t_end = L1('n002') + .4
    cam = cam_lerp(t, [(T_S2, dict(x=0, y=200, zoom=2.6)), (t_walk, dict(x=0, y=190, zoom=2.7)), (t_end, dict(x=0, y=175, zoom=2.25))])
    k_open = ease(clamp((t - t_open) / .5)); wk = clamp((t - t_walk) / 1.6)
    fy, s_ = 760 + 40 * wk, .2 + .05 * wk
    def act(c):
        if t < t_open + .2: return
        a = clamp((t - t_open - .2) / .25); c.saveLayerAlpha(None, int(255 * a)); contact(c, 960, fy, 22 + 6 * wk)
        kit.draw_char(c, 960, fy, s_, KUR, hat=True, rim=RIM_WARM, legs=walk_legs(t - t_walk) if wk > 0 and wk < 1 else None,
                      eyes='dot', mouth='flat', brow=-.1, face=.15 * math.sin(t * 2), pupil=.5 * math.sin(t * 2.5)); c.restore()
    COURT.frame(c, t, cam, lives={'building': lambda k, tt: court_doors(k, tt, k_open), 'fore': lambda k, tt: press(k, tt, (K('n002', 'walked'), K('n002', 'court', -.1)))}, actors=act)
    dtag(c, t, T_S2 + .1, 'NOV 23, 2026', K('n002', 'walked', -.4))
    name_tag(c, t, K('n002', 'walked', -.2), 'ARION KURTAJ', 'GTA 6 HACKER, 21')

# S3: the sentence paper (n003)
T_S3 = K('n003', dt=-.12)
@shot('S3 sentence', T_S3, beats=(lambda: T_S3, lambda: K('n003', 'seven'), lambda: K('n003', 'same', -.1), lambda: K('n003', 'day', .25)))
def s3(c, t):
    g(c, 0, 0, W, H, '#4A2C18', '#2E1A0E')                                   # the judge's bench (dark wood)
    for k in range(30): c.drawLine(0, k * 38, W, k * 38 + 12, kit.ink(2, '#3A2212', 80))
    glow(c, 900, 400, 800, '#FFD58A', 40)
    z = 1.0 + .08 * ease(clamp((t - T_S3) / 2.6)); c.save(); c.translate(960, 520); c.scale(z, z); c.translate(-960, -520)
    s7 = t - K('n003', 'seven', -.05); sr = t - K('n003', 'same', -.1)
    court_paper(c, 900, 540, 860, rot=-2, s7=s7 if s7 >= 0 else -1, srel=sr if sr >= 0 else -1)
    pd = ease(clamp((t - K('n003', 'day', .15)) / .4)); judge_hand(c, 1560 - 40 * pd, 930 - 30 * pd, .9, pd)
    c.restore()

# S4: the 2022 forum (n004)
T_S4 = K('n004', dt=-.1)
SCREEN = (150, 70, 1770, 980)
@shot('S4 forum', T_S4, trans='dissolve', beats=(lambda: T_S4, lambda: K('n004', '2022'), lambda: K('n004', 'stole'), lambda: K('n004', 'ninety'), lambda: K('n004', 'most')))
def s4(c, t):
    t_end = L1('n004') + .3
    cam = cam_lerp(t, [(T_S4, dict(zoom=1.08)), (K('n004', 'most'), dict(zoom=1.0)), (t_end, dict(zoom=.82))])
    c.save(); c.translate(960, 540); c.scale(cam['zoom'], cam['zoom']); c.translate(-960, -540)
    g(c, -400, -300, W + 400, H + 300, '#2E3770', '#222A5A')                  # the hotel wall around the TV (revealed on the pull-back)
    for x in range(-400, W + 400, 60): c.drawRect(skia.Rect(x, -300, x + 2, H + 300), fp('#39448A', 70))
    glow(c, 960, 520, 1100, '#BFE4FF', 50)
    g(c, SCREEN[0] - 26, SCREEN[1] - 26, SCREEN[2] + 26, SCREEN[3] + 40, '#16181E', '#0B0C10', r=14)   # TV bezel
    forum(c, SCREEN, t, t0=K('n004', 'stole', -.1), title='GTA 6 footage  -  leaked')
    if t >= K('n004', 'most', -.1):
        k = pop_k2(t, K('n004', 'most', -.1)); c.save(); c.translate(1560, 300); c.scale(k * .4, k * .4); FG.gta6_logo(c, 0, 0, 1.0); c.restore()
    c.restore()
    dtag(c, t, K('n004', '2022', -.1), 'SEPT 2022')
def pop_k2(t, t0, d=.25):
    u = clamp((t - t0) / d); return 0 if u <= 0 else (1 + .14 * math.sin(u * math.pi) * (1 - u) if u < 1 else 1.0)

# S5: the hotel room (n005)
T_S5 = K('n005', dt=-.1)
@shot('S5 hotel', T_S5, trans='through', beats=(lambda: T_S5, lambda: K('n005', 'hotel'), lambda: K('n005', 'tv', -.2), lambda: K('n005', 'stick')))
def s5(c, t):
    t_push = K('n005', 'with', -.15); t_mag = K('n005', 'stick', -.35)
    sx_, sy_ = STICK
    cam = cam_lerp(t, [(T_S5, dict(x=40, y=0, zoom=1.0)), (t_push - .1, dict(x=10, y=0, zoom=1.05)), (t_push + .7, dict(x=-(960 - sx_ - 70) / 1.35, y=(sy_ - 540) / 1.35, zoom=2.4))])
    flick = .75 + .25 * math.sin(t * 17) * math.sin(t * 5.3)
    def act(c):
        glow(c, 900, 700, 420, '#BFE4FF', int(70 * flick))
        kit.draw_char(c, 980, 845, .6, KUR, hat=True, rim='#BFE4FF', face=-.55, pupil=-.9, eyes='half', mouth='flat', brow=.05, arms=('hold', 'hold'))
        keyboard(c, 980, 845 - 270 * .6, 150)
    HOTEL.frame(c, t, cam, actors=act, lives={'tv': lambda k, tt: stick(k, tt), 'bed': lambda k, tt: glow(k, 940, 698, 40, '#BFE4FF', 120)})
    if t >= t_mag:                                                           # the detective's magnifier rises from the bottom onto the stick
        k = ease(clamp((t - t_mag) / .45)); lx, ly = to_screen(STICK[0] + 80, STICK[1], cam, 1.35); ly += 700 * (1 - k)
        c.save(); c.translate(lx, ly)
        g(c, -14, 150, 14, 420, '#6A4126', '#3E2414', r=10); c.drawRect(skia.Rect(-18, 140, 18, 160), fp(GOLD))
        c.drawCircle(0, 0, 150, fp('#BFE4FF', 45)); c.drawCircle(0, 0, 150, kit.ink(20, GOLD)); c.drawCircle(-50, -60, 30, fp('#FFFFFF', 80))
        c.restore()
    if t >= K('n005', 'stick', .1): WG.tag(c, 'TV STREAMING STICK', 960, 300, clamp((t - K('n005', 'stick', .1)) / .5), rot=-4, size=36)

# S6 + S7: the evidence board (n006 -> n007), one continuous office shot
T_S6 = K('n006', dt=-.1)
BOARD_CAM = dict(x=-470, y=-215, zoom=2.25)
@shot('S6 cost sheet', T_S6, trans='whip', beats=(lambda: T_S6, lambda: K('n006', 'cost', -.1), lambda: K('n006', 'million', -.2)))
def s6(c, t): board_shot(c, t)
T_S7 = K('n007', dt=-.1)
@shot('S7 follow the money', T_S7, trans='cut-in', beats=(lambda: T_S7, lambda: K('n007', 'paid'), lambda: K('n007', 'follow'), lambda: K('n007', 'money')))
def s7(c, t): board_shot(c, t)
def board_shot(c, t):
    t_val = K('n006', 'cost', -.1); t_tag = K('n006', 'million', .05)
    cam = cam_lerp(t, [(T_S6, dict(BOARD_CAM)), (T_S7 - .2, dict(x=-430, y=-205, zoom=2.1)), (T_S7 + .7, dict(x=-170, y=-40, zoom=1.35)), (T_END, dict(x=-150, y=-50, zoom=1.42))])
    def act(c):
        if t < T_S7 + .45: return                                         # only once the camera has pulled back (no giant cropped head)
        a = clamp((t - T_S7 - .45) / .3); c.saveLayerAlpha(None, int(255 * a))
        c.drawOval(skia.Rect(890, 1000, 1070, 1028), fp('#000000', 110, blur=8))
        emo = dict(EMO['suspicious'] if t < K('n007', 'follow', -.1) else EMO['case closed']); emo.pop('arms', None); emo.pop('mouth', None)
        kit.draw_char(c, 980, 1015, 1.0, DET, hat=True, light=-1, rim=RIM_WARM, arms=('point', 'hold'), mouth=talking(t, ['n007']) or 'smirk', **emo)
        c.restore()
    def board(k, tt):
        v = 5e6 * ease_out(clamp((t - t_val) / 1.0)) if t > t_val else 0
        k.save(); k.translate(0, 0); cost_sheet(k, 560, 380, 300, rot=3, val=v, tag_u=clamp((t - t_tag) / .5) if t >= t_tag else -1); k.restore()
        OF.pin(k, 560, 222)
        k.save(); k.translate(0, 0); game_photo(k, 240, 250, 140, rot=-5); k.restore(); OF.pin(k, 240, 176)
        board_extra(k, t, K('n007', 'paid', -.3), K('n007', 'follow', -.2), K('n007', 'paid', .15))
    OF.frame(c, t, cam, actors=act, mid_live=board)

# ------------------------------------------------------------------ assemble
def finish():
    for s in SHOTS: s['t0'] = s['t0']() if callable(s['t0']) else s['t0']
    SHOTS.sort(key=lambda s: s['t0'])
    for a, b in zip(SHOTS, SHOTS[1:]): a['t1'] = b['t0']
    SHOTS[-1]['t1'] = T_END
    for s in SHOTS: s['beats'] = sorted(b() if callable(b) else b for b in s['beats'])
    return SHOTS
finish()
TR_LEN = {'dissolve': .35, 'through': .3, 'whip': .3, 'flash': .2}
def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s['t0'] <= t < s['t1']: return i
    return len(SHOTS) - 1 if t >= SHOTS[-1]['t0'] else None
def _blend(c, t, prev, cur, k, kind):
    if kind == 'whip':
        e = ease(k); bl = 40 * math.sin(math.pi * k); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl + .01, .01)))
        c.save(); c.translate(-W * e, 0); prev['draw'](c, min(t, prev['t1'] - 1e-3)); c.restore()
        c.save(); c.translate(W * (1 - e), 0); cur['draw'](c, t); c.restore(); c.restore()
    else:
        prev['draw'](c, min(t, prev['t1'] - 1e-3)); c.saveLayerAlpha(None, int(255 * ease(k))); cur['draw'](c, t); c.restore()
def frame(c, t):
    c.clear(skia.ColorBLACK); i = shot_at(t)
    if i is None: return
    s = SHOTS[i]; L = TR_LEN.get(s['trans'], 0)
    if i > 0 and L and t - s['t0'] < L: _blend(c, t, SHOTS[i - 1], s, (t - s['t0']) / L, s['trans'])
    else: s['draw'](c, t)
    if t >= T_END - .5: c.drawRect(skia.Rect(0, 0, W, H), fp('#000000', int(255 * clamp((t - T_END + .5) / .5))))
    captions(c, t)

def check():
    s = skia.Surface(W, H); c = s.getCanvas(); errs = []
    for i in range(int(T_END * 4)):
        t = i / 4
        try: frame(c, t)
        except Exception as e:
            import traceback; errs.append((t, repr(e), traceback.format_exc().splitlines()[-3]))
    print(f'{int(T_END * 4)} frames, {len(errs)} errors'); [print(e) for e in errs[:10]]
def qa():
    out = HERE / 'previews' / 'qa'; out.mkdir(parents=True, exist_ok=True)
    ts = []
    for s in SHOTS: ts += [(s['name'], x) for x in (s['t0'] + .02, (s['t0'] + s['t1']) / 2, s['t1'] - .04)]
    cols = 3; tw, th = 640, 360; sheet = skia.Surface(cols * tw, ((len(ts) + cols - 1) // cols) * (th + 30)); k = sheet.getCanvas(); k.clear(col('#111111'))
    f = skia.Font(F_LABEL, 22); big = skia.Surface(W, H)
    for i, (nm, t) in enumerate(ts):
        frame(big.getCanvas(), t); x, y = (i % cols) * tw, (i // cols) * (th + 30)
        k.save(); k.translate(x, y + 30); k.scale(tw / W, th / H); k.drawImage(big.makeImageSnapshot(), 0, 0); k.restore()
        k.drawString(f'{nm}  t={t:.2f}', x + 8, y + 22, f, fp('#FFFFFF'))
    p = out / 'qa_sheet.jpg'; sheet.makeImageSnapshot().save(str(p), skia.kJPEG); print(p, 'T_END', T_END, 'estimate' if TIM.get('estimate') else 'real voice')
    for s in SHOTS: print(f"{s['name']:24s} {s['t0']:6.2f} -> {s['t1']:6.2f}  ({s['t1'] - s['t0']:.2f}s) {s['trans']:8s} beats {['%.2f' % b for b in s['beats']]}")
def still(ts):
    s = skia.Surface(W, H)
    for t in ts: frame(s.getCanvas(), float(t)); p = HERE / 'previews' / f'still_{float(t):.2f}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
def render():
    out = HERE / 'out'; out.mkdir(exist_ok=True); mix = HERE / 'audio' / 'mix.wav'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    if mix.exists(): cmd += ['-i', str(mix), '-c:a', 'aac', '-b:a', '320k', '-shortest']
    cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-b:v', '24M', '-preset', 'medium', str(out / 'gta6_hacker_test.mp4')]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); s = skia.Surface(W, H); a = time.time()
    for i in range(int(T_END * FPS)):
        frame(s.getCanvas(), i / FPS); p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait(); print('rendered', out / 'gta6_hacker_test.mp4', f'{time.time() - a:.0f}s')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    {'check': check, 'qa': qa, 'render': render}.get(cmd, lambda: still(sys.argv[2:]))() if cmd != 'still' else still(sys.argv[2:])
