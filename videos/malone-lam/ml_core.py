"""Core of the MALONE LAM video (THE DIRTY DOLLAR FILES, case 003): word times (timing.json from the real voice, else an estimate at 155 wpm),
captions, shot registry, case-file chapter tabs, transitions (hand-overs), acting helpers, end screen, check / qa / still / render.
Same machine as videos/gta6-hacker/hk_core.py (that file reads its own script.json at import, so this is its own copy).
Shots live in ml_ch0 (hook) .. ml_ch5 (verdict); run everything from ml_video.py."""
import json, re, time, subprocess, itertools
from ml_props2 import *                                          # noqa: F401,F403  (hk_lib + all locked places and props of this video)
import office25d as OF
from engine.core import TYPE_FONT, F_LABEL2, ORANGE, GOLD_D
from engine.cast import CAST
sys.path.insert(0, str(REPO / 'characters')); from detective_emotions import EMOTIONS as EMO
HERE = pathlib.Path(__file__).resolve().parent
OF.EXHIBITS = False
DET, LAM, LAM_C = CAST['detective'], CAST['lam'], CAST['lam_court']
S = json.loads((HERE / 'script.json').read_text(encoding='utf-8')); LINES = S['lines']; TEXT = {l['id']: l['text'] for l in LINES}
FPS = 30; CASE = '003'

# ------------------------------------------------------------------ word times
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
        lines[l['id']] = dict(t0=round(a, 3), dur=round(t - a, 3)); t += gap + br(ws[-1]) * unit * .5 + (.5 if l.get('hold') else 0)
    return dict(lines=lines, words=words, estimate=True)
TIM = json.loads((HERE / 'timing.json').read_text()) if (HERE / 'timing.json').exists() else _estimate()
WORDS = TIM['words']; _START = {}; _n = 0
for l in LINES: _START[l['id']] = _n; _n += len(l['text'].split())
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def L0(lid): return TIM['lines'][lid]['t0']
def L1(lid): return TIM['lines'][lid]['t0'] + TIM['lines'][lid]['dur']
def K(lid, word=None, dt=0.0, n=1):
    """start time of `word` (its n-th match) in line lid, or the line start"""
    if word is None: return L0(lid) + dt
    k = 0
    for w in WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]:
        if _norm(w[0]).startswith(_norm(word)):
            k += 1
            if k == n: return w[1] + dt
    raise KeyError(f'{word} not in {lid}')
T_VOICE = round(L1('n107') + .4, 2); T_ES = round(T_VOICE + 1.6, 2); T_END = round(T_ES + 10.0, 2)   # CASE CLOSED holds, then The Coin (10 s, LOCKED)
def talking(t, lids):
    """the detective's mouth from the word times (he is the narrator)"""
    for lid in lids:
        for w in WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]:
            if w[1] <= t < w[2]: p = (t - w[1]) / max(.05, w[2] - w[1]); return 'mid' if p < .35 else ('open' if p < .6 else 'flat')
    return None

# ------------------------------------------------------------------ captions (brand: white Barlow, ink stroke, spoken word gold)
def _caps():
    out = []
    for l in LINES:
        ws = WORDS[_START[l['id']]:_START[l['id']] + len(l['text'].split())]; cur = []; grp = []
        for w in ws:
            cur.append(w)
            if w[0][-1] in ',.?!' or len(cur) >= 6: grp.append(cur); cur = []
        if cur: grp.append(cur)
        i = 0                                                        # no caption flashes by: a chunk of 1-2 words joins its neighbour (QA_CHECKLIST 5)
        while i < len(grp):
            if len(grp) > 1 and len(grp[i]) <= 2 and grp[i][-1][2] - grp[i][0][1] < 1.0:
                j = i - 1 if i and (i == len(grp) - 1 or len(grp[i - 1]) <= len(grp[i + 1])) else i + 1
                if len(grp[i]) + len(grp[j]) <= 8: a, b = min(i, j), max(i, j); grp[a:b + 1] = [grp[a] + grp[b]]; i = max(0, a - 1); continue
            i += 1
        out += grp
    return out
CAPS = _caps(); CAPS_ON = [True]
def captions(c, t):
    for i, grp in enumerate(CAPS):
        t1 = CAPS[i + 1][0][1] if i + 1 < len(CAPS) else grp[-1][2] + .6
        if grp[0][1] - .05 <= t < min(t1, grp[-1][2] + .6):
            f = skia.Font(F_LABEL, 58); s = ' '.join(w[0] for w in grp); x = 960 - f.measureText(s) / 2; q = kit.ink(12, '#07091A'); q.setStrokeJoin(skia.Paint.kRound_Join)
            for w in grp: c.drawString(w[0] + ' ', x, 1034, f, q); c.drawString(w[0] + ' ', x, 1034, f, fp(GOLD if w[1] <= t < w[2] + .05 else WHITE)); x += f.measureText(w[0] + ' ')
            return

# ------------------------------------------------------------------ tag safety: a tag never sits on the captions or runs off the screen
_ORIG_TAG = WG.tag; TAG_SAFE = [True]
def _safe_tag(c, s, x, y, u, rot=-6, hang=None, size=40, color=NAVY):
    if TAG_SAFE[0]:
        m = c.getTotalMatrix(); inv = skia.Matrix()
        if m.invert(inv):
            f = skia.Font(F_LABEL, size); w = f.measureText(s.upper()) + 70; h = size * 1.5; r = m.mapRect(skia.Rect(x - w / 2 - 8, y - h / 2 - 12, x + w / 2 + 8, y + h / 2 + 14)); dx = dy = 0
            if r.bottom() > 962: dy = 962 - r.bottom()
            elif r.top() < 16: dy = 16 - r.top()
            if r.right() > 0 and r.left() < W:
                if r.left() < 24: dx = 24 - r.left()
                elif r.right() > W - 24: dx = W - 24 - r.right()
            if dx or dy: p = m.mapXY(x, y); q = inv.mapXY(p.x() + dx, p.y() + dy); x, y = q.x(), q.y()
    return _ORIG_TAG(c, s, x, y, u, rot, hang, size, color)
WG.tag = _safe_tag

# ------------------------------------------------------------------ small helpers
def ku(t, t0, d=.5): return ease(clamp((t - t0) / d))
def pk(t, t0, d=.3):
    """pop-in that grows from 0 with a small overshoot"""
    u = clamp((t - t0) / d); return 0 if u <= 0 else (1.0 if u >= 1 else 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2)
def zoom_c(c, z, cx=960, cy=540): c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)
def popped(c, t, t0, x, y, fn, d=.3):
    k = pk(t, t0, d)
    if k > .01: c.save(); c.translate(x, y); c.scale(k, k); fn(c); c.restore()
def fade(c, a): c.saveLayerAlpha(None, int(255 * clamp(a)))
def B(lid, *ws): return tuple(K(lid, *(w if isinstance(w, tuple) else (w,))) for w in ws)
def tag(c, t, t0, s, x, y, rot=-4, size=42, hang=None, t1=1e9):
    if t0 <= t < t1 + .25: fade(c, (t1 + .25 - t) / .25) if t > t1 else c.save(); WG.tag(c, s, x, y, clamp((t - t0) / .4), rot=rot, size=size, hang=hang); c.restore()
def dtag(c, t, t0, s, t1=1e9):
    if t0 <= t < t1 + .3: fade(c, (t1 + .3 - t) / .3); WG.date_tag(c, s, clamp((t - t0) / .6)); c.restore()
def name_tag(c, t, t0, role, t1=1e9, name='MALONE LAM'):
    if t0 <= t < t1 + .3: fade(c, (t1 + .3 - t) / .3); WG.lower_third(c, name, role, clamp((t - t0) / .6), y=790); c.restore()
def led(c, t, t0, v, box, dur=1.0, orange=True, unit='$', suffix='', panel=True, v0=0, size=96):
    """digital counter on the object it belongs to; orange = stolen / burned money, gold = money found. Lands and holds."""
    if t < t0: return
    old = WG.GOLD; WG.GOLD = ORANGE if orange else GOLD
    try: WG.counter(c, 0, 0, v0, v, clamp((t - t0) / dur), unit=unit, size=size, suffix=suffix, panel=panel, box=box)
    finally: WG.GOLD = old
def typed(c, s, t, t0, dur=1.2, y=150, size=64, gold_words=(), t1=1e9):
    """typed text card on a frosted navy strip (Special Elite, typewriter pace)"""
    if not (t0 <= t < t1 + .3): return
    fade(c, clamp((t - t0) / .2) * clamp((t1 + .3 - t) / .3)); f = skia.Font(TYPE_FONT, size); w = min(1700, f.measureText(s) + 130); h = size * 1.7; r = skia.RRect.MakeRectXY(skia.Rect(960 - w / 2, y - h / 2, 960 + w / 2, y + h / 2), 18, 18)
    c.drawRRect(r, fp('#000000', 110, blur=18)); c.drawRRect(r, fp('#0B1230', 225)); c.drawRRect(r, kit.ink(4, GOLD))
    WG.text_card(c, s, t - t0, gold_words, bg=None, size=size, color=WHITE, dur=dur, box=(960 - w / 2, y - h / 2, 960 + w / 2, y + h / 2), tf=TYPE_FONT); c.restore()

# ------------------------------------------------------------------ acting
def pose(t, *keys, d=.35):
    """keys = (t0, (left, right)) ... -> arm specs blended with a small overshoot at every change (gesture lands on its word)"""
    cur = keys[0][1]; prev = cur; t0 = -1e9
    for a, p in keys:
        if t >= a: prev, cur, t0 = cur, p, a
    k = clamp((t - t0) / d); return tuple(b if a == b or k >= 1 else (a, b, k) for a, b in zip(prev, cur))
def pick(t, *keys):
    out = {}
    for a, kw in keys:
        if t >= a or not out: out = kw
    return dict(out)
def murmur(t, seed=0):
    """silent talking mouth of the crew (never words, CLAUDE.md 2)"""
    k = int(t * 7.5) + seed * 5; return ('flat', 'mid', 'open', 'mid', 'flat', 'mid', 'open', 'flat', 'flat', 'mid', 'flat')[(k * 7 + k // 5) % 11]
def person(c, t, who, x, feet, s, seed=0, shade=True, breathe=True, **kw):
    """a cast member standing on the floor: contact shadow under the feet, breathing, blinking"""
    spec = CAST[who] if isinstance(who, str) else who
    if shade: contact(c, x, feet, 92 * s)
    if kw.get('eyes', 'dot') in ('dot', 'half', 'wide') and kit.blink(t, 2.9, seed * .77 + .4): kw['eyes'] = 'closed'
    if breathe and 'bob' not in kw: kw['bob'] = 2.2 * math.sin(t * 2.1 + seed)
    kw.setdefault('rim', RIM_WARM); kit.draw_char(c, x, feet, s, spec, **kw)
def emo(name, **over): e = dict(EMO[name]); e.pop('arms', None); e.pop('mouth', None); e.update(over); return e
def det(c, t, x, feet, s, lids, emotion='suspicious', arms=('point', 'hold'), rim=RIM_WARM, rest='flat', prop=None, side=-1, **over):
    person(c, t, DET, x, feet, s, hat=True, light=-1, rim=rim, arms=arms, mouth=talking(t, lids) or rest, **emo(emotion, **over))
    if prop == 'mag': kit.magnifier(c, x, feet, s, arms, side=side, angle=-25 * -side, skin=DET['skin'])
    if prop == 'book': kit.notebook(c, x, feet, s, arms, side=side, skin=DET['skin'])
def sit(c, t, who, x, seat_y, s, seed=0, **kw):
    """seated: head top 88 cm above the seat, legs hidden at the seat line"""
    feet = seat_y - 88 * 3.3 * s + 561 * s; c.save(); c.clipRect(skia.Rect(-4000, -4000, 8000, seat_y + 30 * s)); person(c, t, who, x, feet, s, seed, shade=False, **kw); c.restore()
def place(st_, c, t, cam=None, **kw):
    """Set25.frame with the camera clamped so no layer edge ever shows"""
    cam = dict(cam or {}); z = cam.get('zoom', 1.0); x, y = cam.get('x', 0), cam.get('y', 0)
    for _, k, _f in st_.layers:
        zk = 1 + (z - 1) * k; mx, my = max(0, 1196 - 960 / zk) / k, max(0, 626 - 540 / zk) / k; x = min(max(x, -mx), mx); y = min(max(y, -my), my)
    cam['x'], cam['y'], cam['zoom'] = x, y, z; st_.frame(c, t, cam, **kw); return cam
def cam2(t, a, b, t0, t1): return cam_lerp(t, [(t0, dict(zip(('x', 'y', 'zoom'), a))), (t1, dict(zip(('x', 'y', 'zoom'), b)))])
def hand_xy(x, feet, s, arms, side): return kit.hand_pos(x, feet, s, arms, side)

# ------------------------------------------------------------------ surfaces
def desk_top(c, t, light=1.0):
    """top-down view of the detective's desk: wood grain, warm light pool, a coffee ring, a pen"""
    g(c, 0, 0, W, H, '#7A4E30', '#5A3620'); r = random.Random(9)
    for k in range(60):
        y = r.uniform(0, H); p = skia.Path(); p.moveTo(-50, y); p.cubicTo(500, y + r.uniform(-30, 30), 1300, y + r.uniform(-30, 30), 1980, y + r.uniform(-20, 20)); c.drawPath(p, kit.ink(r.uniform(1, 3), '#4A2C18', 70))
    glow(c, 960, 380, 1000 * light, '#FFD58A', 70)
    c.drawCircle(1700, 860, 70, kit.ink(6, '#3A2212', 90)); c.save(); c.translate(220, 900); c.rotate(-20); g(c, -150, -9, 150, 9, '#1B2340', '#0B1230', r=8); c.drawRect(skia.Rect(-40, -10, -20, 10), fp(GOLD)); c.restore()
def string(c, a, b, u=1.0, sag=60, w=5):
    if u <= 0: return
    p = skia.Path(); p.moveTo(*a); p.quadTo((a[0] + b[0]) / 2, max(a[1], b[1]) + sag, *b); m = skia.PathMeasure(p, False); q = skia.Path(); m.getSegment(0, m.getLength() * u, q, True); c.drawPath(q, kit.ink(w, RED))
def split(c, t, left, right, u=1.0, slant=70, x=960):
    """split screen along the phone line: left(c) keeps its place, right(c) slides in from the right; both draw full frames shifted to their half"""
    left(c)
    if u <= 0: return
    e = ease(u); dx = (W - x + slant) * (1 - e); p = path([(x + slant + dx, -10), (W + 400, -10), (W + 400, H + 10), (x - slant + dx, H + 10)])
    c.save(); c.clipPath(p, doAntiAlias=True); c.translate(dx, 0); right(c); c.restore(); c.drawLine(x + slant + dx, -10, x - slant + dx, H + 10, kit.ink(12, '#0B1230')); c.drawLine(x + slant + dx, -10, x - slant + dx, H + 10, kit.ink(5, GOLD))

# ------------------------------------------------------------------ shots
SHOTS = []
def shot(name, t0, trans='cut', beats=(), pt=(960, 540)):
    def deco(fn): SHOTS.append(dict(name=name, t0=t0, trans=trans, draw=fn, beats=beats, pt=pt)); return fn
    return deco
def ln(lid, name, trans='cut', *words, pt=(960, 540), dt=-.1):
    """one shot for one script line; beats = the words something new lands on"""
    return shot(f'{lid} {name}', K(lid, dt=dt), trans, (K(lid, dt=dt),) + B(lid, *words), pt)

# ------------------------------------------------------------------ chapter tabs (CLAUDE.md 4a: 0.6 in + 2.5 s still + 0.4 out)
CHAPS = []; CH_IN, CH_HOLD, CH_OUT = .6, 2.6, .4
def chapter(lid, n, title): CHAPS.append((K(lid, dt=-.05), f'EXHIBIT {n}', title.upper()))
def chapter_overlay(c, t):
    for t0, ex, title in CHAPS:
        if not (t0 <= t < t0 + CH_IN + CH_HOLD + CH_OUT): continue
        u = t - t0; a_in = ease(clamp(u / CH_IN)); a_out = 1 - ease(clamp((u - CH_IN - CH_HOLD) / CH_OUT)); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', int(150 * a_in * a_out)))
        c.save(); c.translate(960, 500 + 660 * (1 - a_in) - 760 * (1 - a_out)); c.rotate(-2 * a_in); fw, fh = 1180, 470; ft = skia.Font(F_TITLE, 96); ts = min(96, 96 * 1040 / max(ft.measureText(title), 1)); ft = skia.Font(F_TITLE, ts)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-fw / 2 + 10, -fh / 2 + 22, fw / 2 + 10, fh / 2 + 22), 20, 20), fp('#000000', 120, blur=22))
        c.drawPath(path([(-fw / 2 + 40, -fh / 2), (-fw / 2 + 70, -fh / 2 - 80), (-fw / 2 + 470, -fh / 2 - 80), (-fw / 2 + 500, -fh / 2)]), fp('#C9A46A')); g(c, -fw / 2, -fh / 2, fw / 2, fh / 2, '#E3C48D', '#C9A46A', r=18)
        c.drawString(ex, -fw / 2 + 95, -fh / 2 - 22, skia.Font(TYPE_FONT, 50), fp('#0B1230')); c.drawRect(skia.Rect(-fw / 2 + 60, -90, fw / 2 - 60, -84), fp('#0B1230', 60)); c.drawString(title, -ft.measureText(title) / 2, 24, ft, fp('#0B1230')); c.drawRect(skia.Rect(-260, 70, 260, 78), fp(GOLD))
        s_ = f'THE DIRTY DOLLAR FILES  -  CASE No. {CASE}'; f2 = skia.Font(TYPE_FONT, 34); c.drawString(s_, -f2.measureText(s_) / 2, 160, f2, fp('#5A4426')); c.restore()

# ------------------------------------------------------------------ end screen (LOCKED style A "The Coin", branding/end_screens.py)
_ES = {}
def end_screen(c, t):
    if 'a' not in _ES: sys.path.insert(0, str(REPO / 'branding')); from end_screens import draw_a; _ES['a'] = draw_a
    _ES['a'](c, t)

# ------------------------------------------------------------------ assemble + transitions
TR_LEN = {'dissolve': .4, 'through': .45, 'whip': .3, 'flash': .24, 'objwipe': .5, 'match': .22}
_DONE = []
def finish():
    if _DONE: return SHOTS
    _DONE.append(1); SHOTS.sort(key=lambda s: s['t0'])
    for a, b in zip(SHOTS, SHOTS[1:]): a['t1'] = b['t0']
    SHOTS[-1]['t1'] = T_ES
    for s in SHOTS: s['beats'] = sorted(set(b for b in s['beats'] if b < s['t1']))
    prev = None                                                      # never the same transition twice in a row (cuts do not count)
    for i, s in enumerate(SHOTS):
        if i == 0 or s['trans'] == 'cut': continue
        if s['trans'] == prev:
            nxt = next((x['trans'] for x in SHOTS[i + 1:] if x['trans'] != 'cut'), None); s['trans'] = next(o for o in ('match', 'through', 'whip', 'objwipe') if o not in (prev, nxt))
        prev = s['trans']
    return SHOTS
def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s['t0'] <= t < s['t1']: return i
    return len(SHOTS) - 1 if t >= SHOTS[-1]['t0'] else None
def _blend(c, t, prev, cur, k, kind):
    tp = min(t, prev['t1'] - 1e-3); x, y = cur['pt']; TAG_SAFE[0] = kind in ('dissolve', 'match', 'flash')
    try:
        if kind == 'whip':
            e = ease(k); bl = 40 * math.sin(math.pi * k); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl + .01, .01)))
            c.save(); c.translate(-W * e, 0); prev['draw'](c, tp); c.restore(); c.save(); c.translate(W * (1 - e), 0); cur['draw'](c, t); c.restore(); c.restore()
        elif kind == 'through':                                      # the camera dives into a point of the old picture and comes out in the new one
            e = k * k; c.save(); zoom_c(c, 1 + 2.2 * e, x, y); prev['draw'](c, tp); c.restore(); a = ease(clamp((k - .3) / .6)); fade(c, a); zoom_c(c, 1.14 - .14 * ease_out(k)); cur['draw'](c, t); c.restore()
        elif kind == 'objwipe':                                      # a round object (lens, washer door, phone glow) opens onto the new picture
            prev['draw'](c, tp); r = 40 + 2150 * ease(k) ** 1.6; p = skia.Path(); p.addCircle(x, y, r); c.save(); c.clipPath(p, doAntiAlias=True); cur['draw'](c, t); c.restore(); c.drawCircle(x, y, r, kit.ink(18, GOLD, int(255 * (1 - k)))) if k < .98 else None
        elif kind == 'flash':
            (prev if k < .4 else cur)['draw'](c, tp if k < .4 else t); c.drawRect(skia.Rect(0, 0, W, H), fp('#FFF6E0', int(235 * (1 - abs(k - .4) / .6))))
        else: prev['draw'](c, tp); fade(c, ease(k)); cur['draw'](c, t); c.restore()
    finally: TAG_SAFE[0] = True
def frame(c, t, caps=True):
    c.clear(skia.ColorBLACK); i = shot_at(t)
    if i is None: return
    s = SHOTS[i]; L = TR_LEN.get(s['trans'], 0)
    if i > 0 and L and t - s['t0'] < L: _blend(c, t, SHOTS[i - 1], s, (t - s['t0']) / L, s['trans'])
    else: s['draw'](c, t)
    chapter_overlay(c, t)
    if t >= T_ES: end_screen(c, t - T_ES)
    elif t >= T_ES - .5: c.drawRect(skia.Rect(0, 0, W, H), fp('#000000', int(255 * clamp((t - T_ES + .5) / .5))))
    if caps and t < T_VOICE + .2: captions(c, t)

# ------------------------------------------------------------------ tools
def check(a=0.0, z=None, step=.25, sc=6):
    """draws every shot at many points at small size: code errors only, no files"""
    s = skia.Surface(W // sc, H // sc); c = s.getCanvas(); c.scale(1 / sc, 1 / sc); errs = []; z = z or T_END; n = 0; t = a
    while t < z:
        c.save()
        try: frame(c, t)
        except Exception as e:
            import traceback; errs.append((round(t, 2), repr(e), [q for q in traceback.format_exc().splitlines() if 'ml_' in q][-2:]))
        c.restoreToCount(1); c.resetMatrix(); c.scale(1 / sc, 1 / sc); n += 1; t += step
    print(f'{n} frames, {len(errs)} errors'); [print(e) for e in errs[:12]]; return errs
def sheet(times, path_, cols=4, tw=640, caps=True):
    """contact sheet of single frames (check stills, owner OK 26 Dec 2026)"""
    th = tw * 9 // 16; sf = skia.Surface(cols * tw, ((len(times) + cols - 1) // cols) * (th + 26)); k = sf.getCanvas(); k.clear(col('#111111')); f = skia.Font(F_LABEL, 20); b = skia.Surface(W, H)
    for i, (nm, t) in enumerate(times):
        b.getCanvas().restoreToCount(1); b.getCanvas().resetMatrix(); frame(b.getCanvas(), t, caps); x, y = (i % cols) * tw, (i // cols) * (th + 26); k.save(); k.translate(x, y + 26); k.scale(tw / W, th / H); k.drawImage(b.makeImageSnapshot(), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); k.restore(); k.drawString(f'{nm}  {t:.2f}', x + 6, y + 19, f, fp('#FFFFFF'))
    pathlib.Path(path_).parent.mkdir(parents=True, exist_ok=True); sf.makeImageSnapshot().save(str(path_), skia.kJPEG); print(path_)
def shot_times(a, z, pts=(.3, .62, .97)):
    """per shot: just after the hand-over, middle, just before the cut"""
    out = []
    for s in SHOTS:
        if a <= s['t0'] < z: d = s['t1'] - s['t0']; out += [(s['name'], max(s['t0'] + TR_LEN.get(s['trans'], 0) + .02, s['t0'] + d * pts[0]) if q == pts[0] else (s['t0'] + d * q if q < .95 else s['t1'] - .05)) for q in pts]
    return out
def still(ts):
    s = skia.Surface(W, H)
    for t in ts: s.getCanvas().restoreToCount(1); frame(s.getCanvas(), float(t)); p = HERE / 'previews' / f'still_{float(t):.2f}.png'; p.parent.mkdir(exist_ok=True); s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
def render():
    """THE VIDEO - only with the owner's OK (CLAUDE.md 5)"""
    out = HERE / 'out'; out.mkdir(exist_ok=True); mix = HERE / 'audio' / 'mix.wav'; cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    if mix.exists(): cmd += ['-i', str(mix), '-c:a', 'aac', '-b:a', '320k', '-shortest']
    p = subprocess.Popen(cmd + ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-b:v', '24M', '-preset', 'medium', str(out / 'malone_lam.mp4')], stdin=subprocess.PIPE); s = skia.Surface(W, H); a = time.time()
    for i in range(int(T_END * FPS)): frame(s.getCanvas(), i / FPS); p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait(); print('rendered', out / 'malone_lam.mp4', f'{time.time() - a:.0f}s')
