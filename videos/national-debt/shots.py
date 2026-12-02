"""Shot list - "Who's Still Lending America $40 Trillion?" (~10:30, flat-vector TEST video, branch style/flat-vector).
Built from beats.md (owner OK 1 Dec 2026). Sets: flat_sets.py (25 LOCKED flat-vector places, moving background life);
props: nd_props.py + assets_preview1 metaphor props (debt water tower, revolving door, envelopes, receipt, tug rope).
Owner rules: a new element about every 3 s, text stages never repeat within 60 s, date tags on time jumps, name + role tag on
first appearance, foreground drift on wide shots, gold = money, orange = losses, President always with a flag.
Real people: Trump (2 verbatim quotes), Bessent / Warsh / Truss (no speech). End screen A: ONE video left + subscribe right (10 s).
QA: VOICES_DIR=voices_estimate python make_video.py qa (estimated timing) before the narration; never render without the owner's OK."""
import sys, math, pathlib, json as _json
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from engine import shots, widgets as Wd, anim as A, ambience, props_ipo as PI
from engine.actor import Actor
from engine.core import W, H, GOLD, ORANGE, WHITE, NAVY
from engine.kit import ease, ease_out, K, lerp
import flat_sets as FS
import nd_props as N
import assets_preview1 as A1
import bglife as B
from assets_preview1 import ROLES, GUARD, R as Rd, text as T_, font as F_
import end_screens as ES

_SCRIPT = _json.load(open(HERE / 'script.json', encoding='utf-8'))
SHOT_BREAKS = tuple(l['id'] for l in _SCRIPT['lines'])          # every line starts its own picture
NR = '#9FB8F0'; DAYR = '#FFFFFF'

class _Nobody:
    def draw(self, c, t, abs_t=None): pass

def build(tl):
    S = []; at = tl.at; mouths = tl.mouths(); order = [l['id'] for l in tl.lines]
    def mk(ev): return f"chapter:{ev['n']}" if ev['kind'] == 'chapter' else ev['kind']
    def nxt(lid):
        i = order.index(lid); cands = [e for e in tl.events if e['t0'] > tl.start(lid) + .01]
        nl = order[i + 1] if i + 1 < len(order) else None; ev = min(cands, key=lambda e: e['t0']) if cands else None
        if ev and (nl is None or ev['t0'] < at(nl)): return mk(ev)
        return nl
    def nxt_ev(marker):
        t0 = at(marker); later = [l for l in order if at(l) > t0 + .01]; ev = [e for e in tl.events if e['t0'] > t0 + .01]
        c1 = at(later[0]) if later else 1e9; c2 = min((e['t0'] for e in ev), default=1e9)
        if c2 < c1: return mk(min(ev, key=lambda e: e['t0']))
        return later[0] if later else 'end'
    D = lambda lid: tl.dur(lid, nxt(lid))
    def add(lid, draw, **kw): S.append(dict(name=lid, dur=D(lid), draw=draw, **kw))
    def multi(lid, parts):
        d = D(lid); t = at(lid); tot = sum(f for f, _ in parts)
        for i, (f, m) in enumerate(parts):
            dd = d * f / tot; S.append(dict(name=lid if i == 0 else f'{lid}_{i + 1}', dur=dd, **m(t, dd))); t += dd
    def chapter(marker, n, title, draw, **kw):
        d = tl.dur(marker, nxt_ev(marker)); hud0 = kw.pop('hud', None)
        def hud(c, t):
            if hud0: hud0(c, t)
            Wd.chapter_fade(c, n, title, t / d)
        S.append(dict(name=marker.replace(':', ''), dur=d, draw=draw, hud=hud, **kw))
    def say(a, lid): a.say(tl, lid, mouths); return a
    def wide(set_name, back=(), front=(), overlay=None, t0=0.0, amb=(), drift=0, near=None):
        d_ = shots.wide(set_name, back, front, overlay=overlay, t0=t0, amb=amb, drift=0, near=near); d_.kind = 'scene'; return d_   # no side drift: it doubled the picture at scene joins (camera moves stay)
    def treasury(t0, back=(), front=(), overlay=None, tower=.86, door=None, drift=0, near=None, label='$40T'):
        door = door if door is not None else (lambda T: T * .9)
        return wide('flat/treasury', back, front, overlay=overlay, t0=t0, amb=[('flatlife', dict(fn=FS.L_treasury, tower=tower, door=door, label=label))], drift=drift, near=near)
    def blurred(set_name, focus, overlay=None, t0=0.0, zoom=1.5):
        d_ = shots.closeup(set_name, _Nobody(), focus=focus, overlay=overlay, t0=t0, zoom=zoom); d_.kind = 'scene'; return d_
    def both(*fs): return lambda c, t: [f(c, t) for f in fs if f]
    LT = lambda name, role, t0=.3: (lambda c, t: Wd.lower_third(c, name, role, (t - t0) / .5))
    PT = lambda place, sub=None, t0=.2: (lambda c, t: Wd.place_tag(c, place, (t - t0) / .4, sub))
    DT = lambda s_, t0=.15: (lambda c, t: Wd.date_tag(c, s_, (t - t0) / .4))
    TAG = lambda s_, x, y, t0, hang=None, rot=-6: (lambda c, t: Wd.tag(c, s_, x, y, (t - t0) / .4, rot=rot, hang=hang))
    def dim(c, a=110): c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(11, 18, 48, a)))
    def act(who, x, y, s, face=.3, arms=('down', 'down'), rim=NR, hat=False, spec=None, **e):
        return Actor(who, x, y, s, face=face, rim=rim, hat=hat, spec=spec).pose(.15, arms).expression(0, **e)
    def talk(lid, who, set_name, focus, face, tag=None, role='Dramatised', expr=None, pose=('down', 'down'), zoom=(1.0, 1.06), overlay=None, hat=False, spec=None, extra_hud=None, rim=NR, beats=None, sfx=None, shake=None, react=None):
        a = Actor(who, 960, 1390, 2.15, face=face, rim=rim, hat=hat, spec=spec).pose(.2, pose).expression(0, **(expr or {})); say(a, lid)
        if react:   # timed reaction mid-line (owner rule: faces / body follow the line) = one more visual beat
            rt, rexpr, rpose = react; a.expression(rt, **rexpr); a.pose(rt, rpose) if rpose else None; beats = (beats or []) + [rt]
        add(lid, shots.closeup(set_name, a, focus=focus, overlay=overlay, t0=at(lid)), zoom=zoom, hud=both(LT(tag, role) if tag else None, extra_hud), beats=beats or [], sfx=sfx or [], **({'shake': shake} if shake else {}))
    def card(lid, stage, gold, set_name=None):
        d_ = D(lid); st = None if stage == 'black' else stage
        add(lid, shots.card('text', d_, text=tl.by_id[lid]['text'], gold_words=gold, stage=st, set_name=set_name), zoom=(1.0, 1.03), sfx=[(.2, 'type_key')], beats=[.3, d_ * .4, d_ * .75])
    def R_(c): return Rd(c, 'vector')
    shake_ = A.stamp_shake
    SP = lambda k: ROLES[k][0]

    # ===================================== HOOK =====================================
    add('n001', treasury(at('n001'), tower=lambda T: .1 + .76 * ease_out(K(T - at('n001'), 1.2, 2.4))),
        zoom=(1.0, 1.06), focus=((1100, 520), (1300, 520)), hud=both(DT('AUG 18, 2026'), lambda c, t: Wd.counter(c, 1450, 250, 0, 40, K(t, 1.2, 2.4), suffix=' TRILLION', loss=True, size=56, panel=True)),
        beats=[.2, 1.2], sfx=[(0, 'amb:rumble', None), (.2, 'pop'), (1.2, 'tick'), (3.4, 'low_tone')])
    def n002(c, t):
        for k, x in enumerate((180, 460, 760, 1060, 1360, 1660)):
            if t > .6 + k * .5: Wd.tag(c, '$117K', x, 640, (t - .6 - k * .5) / .3, rot=-4, size=34)
    add('n002', wide('flat/street_day', overlay=n002, t0=at('n002'), drift=1), zoom=(1.0, 1.05), beats=[.6, 1.6, 2.6, 3.6], sfx=[(.6 + k * .5, 'pop') for k in range(6)])
    add('n003', treasury(at('n003'), door=lambda T: (T - at('n003')) * 1.6), zoom=(1.2, 1.3), focus=(900, 600), hud=TAG('ROLLOVER', 1240, 380, 2.4, hang=(1000, 560)),
        beats=[.4, 2.4, 5.0], sfx=[(.4, 'whoosh'), (2.4, 'pop')])
    def n004(c, t):
        r = R_(c); r.fill(N.rr(1180, 140, 1780, 460, 16), '#14183A', depth=1.2)
        Wd.counter(c, 1480, 280, 0, 10, K(t, .4, 1.6), suffix=' TRILLION', loss=True, size=70, panel=False)
        if t > 2.6: Wd.tag(c, 'DUE WITHIN 12 MONTHS', 1480, 420, (t - 2.6) / .4, size=34)
    add('n004', wide('flat/cash_room', overlay=n004, t0=at('n004')), zoom=(1.0, 1.06), beats=[.4, 2.6], sfx=[(.4, 'tick'), (2.0, 'low_tone'), (2.6, 'pop')])
    def n005_near(c, t):
        r = R_(c)
        for k in range(4):
            tk = t - k * 1.2
            if tk > 0: x = lerp(380, 860, min(tk / 1.2, 1)); A1.envelope(r, x + 60, 820 - 40 * min(tk / 1.2, 1), 70, ['BILLS', 'NOTES', 'BONDS', 'BILLS'][k])
    lenders = [act(w, x, 960, .5, face=.5, arms=('down', 'hold'), mouth='flat') for w, x in (('analyst', 380), ('investor', 250), ('banker', 120))]
    for k, a in enumerate(lenders): a.walk_to(.2 + k * 1.2, 1.4 + k * 1.2, 760)
    add('n005', treasury(at('n005'), front=lenders, near=n005_near, drift=-1), zoom=(1.0, 1.05), beats=[.2, 1.4, 2.6, 3.8], sfx=[(.2 + k * 1.2, 'footstep') for k in range(3)] + [(1.4, 'paper')])
    def n006(c, t):
        r = R_(c); r.fill(N.rr(560, 120, 1360, 470, 12), '#0E1A2E', depth=0)
        k = K(t, .3, 2.6); pts = [(600 + i * 36, 440 - (i ** 1.25) * 6.5 * k) for i in range(21)]
        c.save(); c.clipRect(skia.Rect(566, 126, 1354, 464)); p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, N.P('#F37A2B', stroke=6)); c.restore()
        T_(c, '30-YEAR RATE', 600, 170, F_('BarlowCondensed-Bold.ttf', 40), '#BFD7FF')
    add('n006', wide('flat/trading', overlay=n006, t0=at('n006')), zoom=(1.0, 1.08), focus=(960, 400), hud=both(DT('MAY 2026', 2.8), TAG('HIGHEST SINCE 2007', 1200, 520, 3.4)), beats=[.3, 2.8, 3.4], sfx=[(.3, 'tick'), (2.8, 'pop'), (3.4, 'pop')])
    reps = [act(w, x, 1040, .62, face=.5 if x < 1400 else -.5, arms=('down', 'point') if x < 1400 else ('point', 'down'), rim='#FFB86A', mouth='o',
                spec=dict(FS.A1.CAST[w], lanyard='#C0392B')) for w, x in (('reporter2', 980), ('grad', 860), ('analyst', 1760), ('investor', 1640))]
    for a, x0 in zip(reps, (520, 400, 2200, 2100)): a.x = x0
    for a, x1 in zip(reps, (980, 860, 1760, 1640)): a.walk_to(0, 1.6, x1)
    trump1 = act('trump', 1400, 960, .78, face=-.25, arms=('present', 'down'), rim='#FFB86A', mouth='flat')
    add('n007', wide('flat/tarmac', back=[trump1], front=reps, t0=at('n007')), zoom=(1.0, 1.05), hud=LT('Donald Trump', 'President', 2.0), beats=[.2, 1.6, 2.0], sfx=[(0, 'jet'), (.2, 'footstep'), (2.0, 'pop')])
    talk('n008', 'trump', 'flat/tarmac', (1400, 620), -.2, expr=dict(mouth='flat', brow=-.3), pose=('push', 'down'), zoom=(1.0, 1.1), rim='#FFB86A',
         overlay=lambda c, t: N.flag(c, 'us', 300, 260, 260, t), beats=[1.6], sfx=[(1.6, 'stamp')])
    S[-1]['shake'] = shake_(1.6)
    talk('n009', 'grad', 'flat/trading', (700, 500), .4, 'The Trader', spec=SP('TRADER'), expr=dict(mouth='o', brow=.5), pose=('down', 'point'))
    talk('n010', 'analyst', 'flat/trading', (1200, 500), -.3, 'The Analyst', spec=SP('ANALYST'), expr=dict(mouth='flat', eyes='half'), pose=('down', 'hold'), zoom=(1.1, 1.18))
    add('n011', treasury(at('n011'), door=lambda T: (at('n011') + 1.6) * .9 if T > at('n011') + 1.6 else T * .9, overlay=lambda c, t: dim(c, int(60 * K(t, 1.5, 2)))), zoom=(1.05, 1.12), focus=(900, 620), beats=[1.6], sfx=[(1.6, 'low_tone')])
    card('n012', 'blur', ['lend', 'America'], 'flat/treasury')
    d = tl.dur('title', nxt_ev('title'))
    S.append(dict(name='title', dur=d, draw=treasury(at('title'), drift=-1), hud=lambda c, t: Wd.title_card(c, "WHO'S STILL LENDING?", t / d, 'LENDING?', None),
                  zoom=(1.15, 1.0), sfx=[(0, 'logo')]))

    # ===================================== CH1 - The Revolving Door =====================================
    chapter('chapter:1', 1, 'The Revolving Door', wide('flat/cash_room', t0=at('chapter:1')), zoom=(1.0, 1.04))
    add('n013', wide('flat/cash_room', t0=at('n013'), overlay=lambda c, t: dim(c, int(80 * (1 - K(t, .2, .8))))), zoom=(1.0, 1.05), hud=DT('THU JUNE 1, 2023', .5), beats=[.5, 2.6], sfx=[(.2, 'page'), (.5, 'pop')])
    add('n014', wide('flat/cash_room', t0=at('n014'), overlay=lambda c, t: Wd.tag(c, 'CHECKING ACCOUNT', 1080, 250, (t - 3.0) / .4) if t > 3.0 else None), zoom=(1.0, 1.25), focus=((960, 540), (1080, 430)), beats=[.5, 3.0], sfx=[(.5, 'whoosh'), (3.0, 'pop')])
    def n015(c, t):
        for k, (x, lbl, col) in enumerate(((300, 'TAXES IN', '#3E9A5E'), (1100, 'PAYCHECKS OUT', '#C0392B'), (1400, 'SOCIAL SECURITY OUT', '#C0392B'), (1700, 'INTEREST OUT', '#C0392B'))):
            if t > .3 + k * .8: Wd.tag(c, lbl, x, 880, (t - .3 - k * .8) / .3, rot=0, size=30)
    add('n015', wide('flat/cash_room', overlay=n015, t0=at('n015'), drift=1), zoom=(1.0, 1.04), beats=[.3, 1.1, 1.9, 2.7], sfx=[(.3 + k * .8, 'pop') for k in range(4)])
    def n016(c, t):
        if t > 1.4: k = ease_out(K(t, 1.4, .4)); r = R_(c); r.fill(N.rr(lerp(-1300, 330, k), 600, lerp(-40, 1590, k), 650, 10), '#C0392B', '#8E2A20', 1); T_(c, 'DEBT LIMIT  $31.4 TRILLION', lerp(-670, 960, k), 637, F_('AlfaSlabOne-Regular.ttf', 34), '#FFFFFF', 'center')
    add('n016', wide('flat/capitol', overlay=n016, t0=at('n016'), drift=-1), zoom=(1.0, 1.06), beats=[.3, 1.4, 3.6], sfx=[(1.4, 'stamp')], shake=shake_(1.4))
    def n017(c, t):
        r = R_(c); r.fill(N.rr(820, 220, 1340, 600, 12), '#FBF8EE', '#E6E0CC', 1); T_(c, 'TREASURY CHECKING ACCOUNT', 1080, 290, F_('BarlowCondensed-Bold.ttf', 36), '#3A3A48', 'center')
        Wd.counter(c, 1080, 430, 300, 22.9, K(t, .3, 2.6), suffix=' BILLION', loss=True, size=64, panel=False, decimals=1)
    add('n017', blurred('flat/cash_room', (1080, 420), overlay=n017, t0=at('n017'), zoom=1.3), zoom=(1.0, 1.06), beats=[.3, 2.9], sfx=[(.3, 'tick'), (2.9, 'low_tone')])
    talk('n018', 'grad', 'flat/cash_room', (700, 500), .3, 'The Clerk', spec=SP('CLERK'), expr=dict(mouth='smile', brow=.2), pose=('present', 'down'), react=(1.8, dict(mouth='open', brow=.5), ('cheer', 'down')))
    talk('n019', 'professor', 'flat/cash_room', (1300, 500), -.3, 'The Accountant', spec=SP('ACCOUNTANT'), expr=dict(mouth='flat', eyes='half'), pose=('down', 'count'),
         overlay=lambda c, t: Wd.tag(c, '1 DAY LEFT', 1500, 360, (t - 2.6) / .4) if t > 2.6 else None, beats=[2.6], sfx=[(2.6, 'pop')])
    add('n020', wide('flat/capitol', t0=at('n020'), overlay=lambda c, t: (dim(c, 0), Wd.stamp(c, 'DEAL', 960, 520, t - 1.4)) if t > 1.4 else None), zoom=(1.0, 1.08), beats=[1.4, 3.0], shake=shake_(1.4), sfx=[(1.4, 'stamp'), (3.0, 'ding')])
    card('n021', 'desk', ['borrowed', 'Every', 'single', 'week.'])
    def n022(c, t):
        Wd.counter(c, 1180, 440, 0, 444, K(t, .4, 2.2), unit='', size=40, panel=False)
        if t > 2.8: Wd.tag(c, 'AUCTIONS IN 2025', 1480, 560, (t - 2.8) / .4, size=34)
    add('n022', wide('flat/auction', back=[act('banker', 960, 760, .5, face=0, arms=('down', 'count'), spec=SP('OFFICIAL'), mouth='mid')], overlay=n022, t0=at('n022')), zoom=(1.0, 1.05), beats=[.4, 1.4, 2.8], sfx=[(.4, 'stamp'), (1.0, 'stamp'), (.4, 'tick'), (2.8, 'pop')])
    def n023(c, t):
        N.stack(c, 600, 900, min(3, int(K(t, .2, .8) * 3) + (1 if t > .2 else 0)), 'BILLS', 1.6); Wd.tag(c, 'NEW: $1.9T', 600, 600, (t - .6) / .4) if t > .6 else None
        if t > 2.8: N.stack(c, 1300, 920, min(14, 1 + int(K(t, 2.8, 2.0) * 13)), 'BONDS', 1.6); Wd.tag(c, 'OLD LOANS: $9.1T', 1600, 240, (t - 4.2) / .4) if t > 4.2 else None
    add('n023', blurred('flat/auction', (960, 600), overlay=n023, t0=at('n023'), zoom=1.2), zoom=(1.0, 1.05), beats=[.2, 2.8, 4.2], sfx=[(.2, 'paper'), (2.8, 'paper'), (4.2, 'pop')])
    talk('n024', 'reporter2', 'flat/auction', (300, 500), .4, 'The Trainee', spec=dict(FS.A1.CAST['reporter2'], lanyard='#2B4A7A'), expr=dict(mouth='o', brow=.4), pose=('hold', 'down'), react=(2.2, dict(mouth='o', brow=.7, eyes='wide'), ('hold', 'shrug')))
    talk('n025', 'banker', 'flat/auction', (960, 520), -.2, 'The Official', spec=SP('OFFICIAL'), expr=dict(mouth='smile'), pose=('down', 'present'), react=(1.8, dict(mouth='smirk'), ('hip', 'present')))
    talk('n026', 'reporter2', 'flat/auction', (300, 520), .5, spec=dict(FS.A1.CAST['reporter2'], lanyard='#2B4A7A'), expr=dict(mouth='flat', brow=.5), pose=('hold', 'down'), zoom=(1.08, 1.15))
    talk('n027', 'banker', 'flat/auction', (960, 520), 0, spec=SP('OFFICIAL'), expr=dict(mouth='smirk', brow=-.3), pose=('hip', 'present'), zoom=(1.12, 1.22))
    def n028(c, t):
        N.desk_top(c); r = R_(c)
        for k, (kind, x) in enumerate((('BILLS', 520), ('NOTES', 960), ('BONDS', 1400))):
            tk = t - (.3 + k * 2.3)
            if tk > 0: kk = ease_out(K(tk, 0, .5)); A1.envelope(r, x, lerp(-200, 520, kk), 300, kind); Wd.tag(c, ['< 1 YEAR', '2-10 YEARS', '20-30 YEARS'][k], x, 760, (tk - .5) / .4, rot=0, size=36) if tk > .5 else None
    add('n028', shots.desk(n028, 'flat/cash_room'), zoom=(1.0, 1.05), rot=(-1.5, 1.0), beats=[.3, 2.6, 4.9], sfx=[(.3 + k * 2.3, 'paper') for k in range(3)])
    add('n029', treasury(at('n029'), door=lambda T: (T - at('n029')) * 2.4, near=lambda c, t: A1.envelope(R_(c), 900 + 260 * math.sin((t) * 2.4), 700, 80, 'BILLS')), zoom=(1.3, 1.4), focus=(900, 620), beats=[.4, 2.2], sfx=[(.4, 'whoosh'), (2.2, 'whoosh')])
    def n030(c, t):
        for k, lbl in enumerate(('FED', 'BANKS', 'CHINA', 'TRUST FUND')):
            if t > .2 + k * .6: Wd.tag(c, lbl, 300 + k * 140, 640 - k * 6, (t - .2 - k * .6) / .3, rot=0, size=28)
    q = [act(w, x, 960, .5, face=.5, arms=('down', 'hold'), mouth='flat') for w, x in (('agent', 300), ('banker', 440), ('investor', 580), ('retiree', 720))]
    add('n030', treasury(at('n030'), back=q, overlay=n030), zoom=(1.0, 1.05), beats=[.2, .8, 1.4, 2.0], sfx=[(.2 + k * .6, 'pop') for k in range(4)])
    card('n031', 'board', ['walking', 'out.'])

    # ===================================== CH2 - The First to Leave =====================================
    chapter('chapter:2', 2, 'The First to Leave', wide('flat/fed', t0=at('chapter:2'), drift=1), zoom=(1.0, 1.04))
    jog = act('grad', 300, 1000, .55, face=.6, arms=('push', 'push'), rim=DAYR, mouth='smile'); jog.walk_to(0, 6, 1600)
    add('n032', wide('flat/fed', back=[jog], t0=at('n032'), drift=-1), zoom=(1.0, 1.06), hud=both(PT('Washington, DC'), TAG('LENDER #1: THE FED', 960, 270, 2.0)), beats=[.2, 2.0], sfx=[(0, 'chirp'), (2.0, 'pop')])
    def vault(fill):
        def f(c, t):
            r = R_(c); n = fill(t)
            for k in range(5):
                x0 = 80 + k * 360
                for i, sy in enumerate((300, 450, 600, 750)):
                    for j in range(6):
                        if (k * 24 + i * 6 + j) / 120 < n: A1.envelope(r, x0 + 40 + j * 48, sy - 40, 60, ['BILLS', 'NOTES', 'BONDS'][(j + k) % 3])
        return f
    add('n033', wide('flat/fed_vault', overlay=vault(lambda t: .3 + .7 * K(t, .4, 3.4)), t0=at('n033')), zoom=(1.0, 1.06), hud=DT('2020'), beats=[.15, .4, 2.2], sfx=[(.4, 'cash'), (2.2, 'cash')])
    add('n034', wide('flat/fed_vault', overlay=vault(lambda t: 1 - .75 * K(t, 1.2, 5.0)), t0=at('n034')), zoom=(1.06, 1.0), hud=DT('JUNE 2022'), beats=[.15, 1.2, 4.0], sfx=[(1.2, 'falling'), (4.0, 'low_tone')])
    card('n035', 'monitor', ['out', 'the', 'door.'])
    add('n036', wide('flat/svb', t0=at('n036'), drift=1), zoom=(1.0, 1.06), hud=both(PT('Santa Clara, California'), DT('MARCH 2023', 2.6)), beats=[.2, 2.6, 5.0], sfx=[(0, 'chirp'), (2.6, 'pop')])
    def n037(c, t):
        r = R_(c)
        for k in range(5):
            x = 620 + k * 170; kk = K(t, .4 + k * .5, .5)
            if kk < 1: N.piggy(c, x, 820, .9) if kk == 0 else None
            if kk > 0: A1.envelope(r, x, 820, lerp(80, 150, kk), 'BONDS')
        if t > 3.6: Wd.tag(c, 'LONG-TERM GOVERNMENT BONDS', 960, 600, (t - 3.6) / .4)
    add('n037', blurred('flat/svb', (1040, 500), overlay=n037, t0=at('n037'), zoom=1.3), zoom=(1.0, 1.05), beats=[.4, 1.4, 2.4, 3.6], sfx=[(.4 + k * .5, 'paper') for k in range(5)] + [(3.6, 'pop')])
    def n038(c, t):
        N.desk_top(c); r = R_(c); A1.envelope(r, 960, 520, 420, 'BONDS')
        Wd.tag(c, 'SAFE', 1260, 330, (t - .3) / .4)
        if t > 2.2: kk = K(t, 2.2, .3); c.drawLine(900, 390, lerp(900, 1010, kk), lerp(390, 520, kk), N.P('#1A1A22', stroke=6)); c.drawLine(1010, 520, lerp(1010, 960, kk), lerp(520, 650, kk), N.P('#1A1A22', stroke=6))
    add('n038', shots.desk(n038, 'flat/cash_room'), zoom=(1.0, 1.06), beats=[.3, 2.2], sfx=[(.3, 'pop'), (2.2, 'stamp')], shake=shake_(2.2))
    add('n039', blurred('flat/trading', (960, 500), overlay=lambda c, t: (dim(c, 80), N.price_scale(c, 960, 440, 1.0, tilt=K(t, 3.4, 1.0), new=K(t, 2.8, .5))), t0=at('n039'), zoom=1.2),
        zoom=(1.0, 1.05), beats=[.3, 2.8, 3.4], sfx=[(.3, 'pop'), (2.8, 'pop'), (3.4, 'falling')])
    talk('n040', 'investor', 'flat/trading', (600, 500), .3, 'The Buyer', spec=SP('BUYER'), expr=dict(mouth='flat', brow=-.3), pose=('cross', 'cross'), react=(1.2, dict(mouth='smirk', brow=-.5), ('cross', 'shrug')))
    talk('n041', 'scammer', 'flat/trading', (1300, 500), -.3, 'The Seller', spec=SP('SELLER'), expr=dict(mouth='smile'), pose=('present', 'down'), react=(1.8, dict(mouth='smile', brow=.3), ('present', 'count')))
    talk('n042', 'investor', 'flat/trading', (600, 500), .3, spec=SP('BUYER'), expr=dict(mouth='flat', brow=.5, brow_tilt=.3), pose=('cross', 'cross'), zoom=(1.1, 1.16))
    talk('n043', 'scammer', 'flat/trading', (1300, 500), -.3, spec=SP('SELLER'), expr=dict(mouth='flat', eyes='half', sweat=0), pose=('down', 'chin'), zoom=(1.12, 1.2))
    def n044(c, t):
        r = R_(c); r.fill(N.rr(700, 120, 1220, 960, 40), '#15151C', depth=1); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(730, 160, 1190, 920), 24, 24), N.P('#0E1A36'))
        N.svb_logo(c, 800, 230, .45)
        T_(c, 'ANNOUNCEMENT', 1060, 240, F_('BarlowCondensed-Bold.ttf', 40), '#BFD7FF', 'center'); T_(c, 'MARCH 8, 2023', 960, 290, F_('BarlowCondensed-Bold.ttf', 32), '#8EA4C8', 'center')
        if t > 1.0: T_(c, 'BONDS SOLD: $21 BILLION', 960, 420, F_('BarlowCondensed-Bold.ttf', 46), '#FFFFFF', 'center')
        if t > 3.4: T_(c, 'LOSS', 960, 560, F_('BarlowCondensed-Bold.ttf', 40), '#F37A2B', 'center'); Wd.counter(c, 960, 660, 0, 1.8, K(t, 3.4, 2.4), suffix=' BILLION', loss=True, size=60, panel=False, decimals=1)
    add('n044', blurred('flat/svb', (1040, 600), overlay=n044, t0=at('n044'), zoom=1.4), zoom=(1.0, 1.06), beats=[.2, 1.0, 3.4, 6.0], sfx=[(.2, 'buzz'), (1.0, 'pop'), (3.4, 'tick'), (5.8, 'low_tone')])
    line_ = [act(w, x, 905, .44, face=.5, arms=a, rim=DAYR, mouth='o', brow=.5) for w, x, a in (('grad', 850, ('phone', 'down')), ('investor', 735, ('down', 'down')), ('analyst', 620, ('phone', 'down')),
             ('saver', 505, ('down', 'facepalm')), ('worker', 390, ('phone', 'down')), ('reporter2', 275, ('down', 'down')))]
    for k, a in enumerate(line_): a.x -= 600; a.walk_to(k * .3, 1.4 + k * .3, a.x + 600)
    add('n045', wide('flat/svb', back=line_, t0=at('n045'), drift=1), zoom=(1.0, 1.05), beats=[.2, 1.4, 2.6], sfx=[(.2, 'buzz'), (.8, 'buzz'), (1.4, 'footstep')])
    guard = act('guard', 1500, 900, .5, face=-.4, arms=('down', 'down'), rim=DAYR, hat=True, mouth='flat'); guard.walk_to(1.4, 2.4, 1380)
    def n046(c, t):
        if t > .4: c.save(); c.rotate(-10, 1040, 750); Wd.stamp(c, 'CLOSED', 1040, 760, t - .4, rot=0, size=56); c.restore()
    add('n046', wide('flat/svb', back=[guard], overlay=n046, t0=at('n046')), zoom=(1.1, 1.2), focus=(1100, 700), hud=DT('MARCH 10, 2023', 1.0), beats=[.4, 1.4], shake=shake_(.4), sfx=[(.4, 'stamp'), (1.4, 'footstep')])
    card('n047', 'cork', ['died.'])
    def n048(c, t):
        wins = [(x0 + 30 + j * 95, wy) for x0, x1 in ((0, 420), (430, 830), (1320, 1920)) for j in range(int((x1 - x0 - 90) / 95) + 1) for wy in (370, 450)]
        for k, (x, wy) in enumerate(wins):
            kk = ease_out(K(t, .4 + (k % 8) * .7, .5))
            if kk > 0:
                c.drawRect(skia.Rect(x, wy, x + 60, wy + 56 * kk), N.P('#E6DCC4'))
                for j in range(int(6 * kk)): c.drawLine(x, wy + j * 9 + 4, x + 60, wy + j * 9 + 4, N.P('#B8AE96', stroke=2))
        if t > 3.0: Wd.tag(c, 'BANKS PULL BACK', 960, 300, (t - 3.0) / .4)
    add('n048', wide('flat/street_day', overlay=n048, t0=at('n048')), zoom=(1.0, 1.06), beats=[.5, 2.3, 4.1, 5.9], sfx=[(.5 + k * .9, 'paper') for k in range(6)])
    hes = act('investor', 600, 960, .5, face=.5, arms=('chin', 'down'), mouth='flat', brow=.5); hes.walk_to(.2, 1.6, 720)
    add('n049', treasury(at('n049'), back=[hes], door=lambda T: at('n049') * .9), zoom=(1.1, 1.18), focus=(860, 640), hud=TAG('LENDER #2: BANKS', 600, 400, 1.6), beats=[.2, 1.6], sfx=[(1.6, 'pop')])
    card('n050', 'phone', ['exit.'])

    # ===================================== CH3 - Walking Out =====================================
    chapter('chapter:3', 3, 'Walking Out', wide('flat/beijing', t0=at('chapter:3')), zoom=(1.0, 1.04))
    add('n051', wide('flat/beijing', near=lambda c, t: N.stack(c, 960, 900, 12, 'BONDS', .8, 'china'), t0=at('n051')), zoom=(1.0, 1.06), hud=both(PT('Beijing'), TAG('LENDER #3: FOREIGN BUYERS', 960, 240, 1.4)), beats=[.2, 1.4], sfx=[(.2, 'pop'), (1.4, 'pop')])
    def n052(c, t):
        r = R_(c); r.fill(N.rr(1160, 140, 1780, 400, 14), '#0E0E1A', depth=1)
        Wd.counter(c, 1470, 260, 1300, 563.9, K(t, .6, 3.6), suffix=' BILLION', loss=True, size=58, panel=False, decimals=0)
        T_(c, "CHINA'S US TREASURIES", 1470, 360, F_('BarlowCondensed-Bold.ttf', 32), '#BFD7FF', 'center')
        N.stack(c, 700, 980, max(4, 12 - int(K(t, .6, 3.6) * 8)), 'BONDS', .9, 'china')
    add('n052', wide('flat/beijing', overlay=n052, t0=at('n052')), zoom=(1.0, 1.05), hud=both(DT('SEPT 2026'), TAG('LOWEST SINCE 2008', 1470, 470, 4.4)), beats=[.15, .6, 4.4], sfx=[(.6, 'tick'), (4.0, 'low_tone'), (4.4, 'pop')])
    add('n053', blurred('flat/fed_vault', (960, 540), overlay=lambda c, t: (dim(c, 90), N.vault_door(c, 960, 600, 1.0, lock=K(t, 2.6, .5), t=t)), t0=at('n053'), zoom=1.2),
        zoom=(1.0, 1.05), hud=both(DT('FEB 2022'), TAG('~$300 BILLION FROZEN', 1440, 300, 3.4)), beats=[.15, 2.6, 3.4], shake=shake_(3.1), sfx=[(2.6, 'falling'), (3.1, 'stamp'), (3.4, 'pop')])
    talk('n054', 'agent', 'flat/beijing', (700, 500), .3, 'The Diplomat', spec=SP('DIPLOMAT'), expr=dict(mouth='o', brow=.6), pose=('down', 'chin'), react=(2.2, dict(mouth='flat', brow=.8, eyes='wide'), ('shrug', 'shrug')))
    talk('n055', 'analyst', 'flat/beijing', (1220, 500), -.3, 'The Adviser', spec=SP('ANALYST'), expr=dict(mouth='flat'), pose=('present', 'down'),
         overlay=lambda c, t: Wd.tag(c, 'RESERVES FROZEN', 1500, 360, (t - .8) / .4) if t > .8 else None, beats=[.8], sfx=[(.8, 'paper')])
    talk('n056', 'agent', 'flat/beijing', (700, 520), .2, spec=SP('DIPLOMAT'), expr=dict(mouth='smirk', brow=-.2), pose=('down', 'point'), zoom=(1.1, 1.18),
         overlay=lambda c, t: [Wd.gold_bar(c, 1400 + k * 70, 860 - k * 20, 1.4) for k in range(3) if t > .6 + k * .4], beats=[.6, 1.0, 1.4], sfx=[(.6 + k * .4, 'coin') for k in range(3)])
    def n057(c, t):
        N.stack(c, 640, 960, max(3, 10 - int(K(t, .3, 3.4) * 7)), 'BONDS', .9, 'china')
        for k in range(min(12, int(K(t, .3, 3.4) * 12))): Wd.gold_bar(c, 1200 + (k % 4) * 110, 940 - (k // 4) * 50, 1.6)
    add('n057', blurred('flat/fed_vault', (960, 540), overlay=lambda c, t: (dim(c, 70), n057(c, t)), t0=at('n057'), zoom=1.15), zoom=(1.0, 1.05), hud=TAG('GOLD', 1400, 560, 1.4), beats=[.3, 1.4, 2.6], sfx=[(.3 + k * .3, 'coin') for k in range(8)])
    add('n058', wide('flat/tokyo', near=lambda c, t: N.stack(c, 960, 1000, 11, 'BONDS', .8, 'japan'), t0=at('n058'), drift=1), zoom=(1.0, 1.06), hud=both(PT('Tokyo'), TAG('JAPAN: $1.06 TRILLION', 960, 300, 2.4)), beats=[.2, 2.4, 4.4], sfx=[(2.4, 'pop')])
    def n059(c, t):
        N.stack(c, 960, 960, 11 - min(5, int(K(t, 1.2, 3.2) * 5)), 'BONDS', .8, 'japan')
        for k in range(5):
            if t > 1.2 + k * .65: Wd.tag(c, ['MAY', 'JUN', 'JUL', 'AUG', 'SEP'][k], 300 + k * 330, 560, (t - 1.2 - k * .65) / .3, rot=0, size=30)
    add('n059', wide('flat/tokyo', near=n059, t0=at('n059')), zoom=(1.0, 1.1), focus=(960, 500), beats=[.4, 1.2, 2.5, 3.8], sfx=[(1.2 + k * .65, 'pop') for k in range(5)])
    def jar(level):
        def f(c, t):
            r = R_(c); v = level(t); c.save(); c.clipPath(N.rr(240, 300, 520, 640, 30), True); top = lerp(640, 330, v)
            r.fill(N.rect(240, top, 520, 640), '#E2C28A', '#B8964E', 0)
            for k in range(int(5 * v + .5)): A1.envelope(r, 300 + (k % 5) * 50, 600 - (k // 5) * 40 - (k % 2) * 20, 60, 'BONDS')
            c.restore()
        return f
    add('n060', wide('flat/ss_office', overlay=jar(lambda t: .9), t0=at('n060')), zoom=(1.0, 1.06), hud=both(PT('Social Security'), TAG('LENDER #4: TRUST FUND', 380, 260, 2.6)), beats=[.2, 2.6, 4.6], sfx=[(2.6, 'pop')])
    add('n061', wide('flat/ss_office', overlay=jar(lambda t: .9 - .8 * K(t, .8, 5.0)), t0=at('n061')), zoom=(1.0, 1.12), focus=((960, 540), (380, 470)), hud=TAG('RUNS DRY: LATE 2032', 700, 300, 6.0), beats=[.8, 3.4, 6.0], sfx=[(.8, 'falling'), (6.0, 'pop')])
    talk('n062', 'retiree', 'flat/kitchen', (900, 600), .3, 'The Retiree', spec=SP('RETIREE'), expr=dict(mouth='o', brow=.6), pose=('down', 'hold'), react=(1.8, dict(mouth='flat', brow=.8, sweat=0), ('down', 'chin')))
    talk('n063', 'analyst', 'flat/ss_office', (1300, 500), -.2, spec=SP('ANALYST'), expr=dict(mouth='flat'), pose=('down', 'present'),
         overlay=lambda c, t: N.check_cut(c, 1450, 420, .8, K(t, 1.6, .6)), beats=[.4, 1.6], sfx=[(1.6, 'paper')])
    add('n064', wide('flat/datacenter', t0=at('n064')), zoom=(1.0, 1.1), hud=TAG('THE NEW BORROWER: BIG TECH', 960, 300, 2.4), beats=[.3, 2.4, 4.0], sfx=[(.3, 'whoosh'), (2.4, 'pop')])
    def n065(c, t):
        for k in range(8):
            if t > .3 + k * .4: Wd.cash_stack(c, 300 + (k % 4) * 120 + (0 if k < 4 else 1000), 900 - (k // 4) * 10, 4, 1.0)
        r = R_(c); r.fill(N.rr(700, 160, 1220, 400, 14), '#0E1A2E', depth=1); Wd.counter(c, 960, 260, 0, 400, K(t, 2.2, 3.0), suffix=' BILLION', size=64, panel=False)
        T_(c, 'AI BORROWING, 2026 (MORGAN STANLEY EST.)', 960, 360, F_('BarlowCondensed-Bold.ttf', 30), '#BFD7FF', 'center')
    add('n065', wide('flat/datacenter', overlay=n065, t0=at('n065')), zoom=(1.0, 1.05), beats=[.3, 1.5, 2.2, 5.2], sfx=[(.3 + k * .4, 'cash') for k in range(8)] + [(2.2, 'tick'), (5.2, 'ding')])
    card('n066', 'black', ['hundred', 'years.']); S[-1]['hud'] = lambda c, t, d_=S[-1]['dur']: N.certificate(c, 1560, 880, .55, K(t, d_ * .55, .4)) if t > d_ * .55 else None
    add('n067', treasury(at('n067'), door=lambda T: T * .3), zoom=(1.2, 1.3), focus=(900, 640), hud=TAG('EMPTY', 1200, 420, 2.0, hang=(960, 560)), beats=[.3, 2.0], sfx=[(2.0, 'low_tone')])
    add('n068', shots.plain(lambda c, t: Wd.big_label(c, 'So who did?', 960, 560, K(t, .1, .4), color=GOLD, size=150, maxw=1400), framed=True), zoom=(1.0, 1.05), beats=[.1], sfx=[(.1, 'boom')])

    # ===================================== TWIST - The Last Lender =====================================
    def n069(c, t):
        if t > 2.0: kk = K(t, 2.0, 2.4); c.drawRect(skia.Rect(560, 735, lerp(560, 760, kk), 746), N.P('#FFE14A', a=200))
    add('n069', wide('flat/paris', overlay=lambda c, t: (R_(c).fill(N.rr(170, 300, 740, 420, 12), '#F3EEE2', '#DCD5C4', .8), N.bnp_logo(c, 200, 360, .9), n069(c, t)), t0=at('n069')), zoom=(1.0, 1.15), focus=((960, 540), (660, 700)), hud=both(PT('Paris'), LT('BNP Paribas economists', 'Research on Fed data', 3.0)), beats=[.2, 2.0, 3.0], sfx=[(2.0, 'paper'), (3.0, 'pop')])
    add('n070', blurred('flat/paris', (660, 700), overlay=lambda c, t: (dim(c, 60), N.name_card(c, 640, 640, 1.0, '', K(t, .4, .4)), N.name_card(c, 1280, 640, 1.0, '', K(t, 1.4, .4))), t0=at('n070'), zoom=1.3),
        zoom=(1.0, 1.05), beats=[.4, 1.4, 3.2], sfx=[(.4, 'pop'), (1.4, 'pop')])
    card('n071', 'blur', ['Money', 'market', 'funds.', 'American', 'households.'], 'flat/paris')
    add('n072', wide('flat/auction', back=[act('banker', 960, 760, .5, face=0, arms=('hip', 'present'), spec=SP('OFFICIAL'), mouth='smirk')], t0=at('n072')), zoom=(1.1, 1.2), focus=(960, 470), sfx=[(.2, 'whoosh')])
    saver_door = act('saver', 500, 960, .55, face=.5, arms=('down', 'hold'), spec=SP('SAVER'), mouth='smile'); saver_door.walk_to(.4, 2.6, 860)
    add('n073', treasury(at('n073'), front=[saver_door], near=lambda c, t: N.piggy(c, saver_door.x + 60 if t < .4 else lerp(560, 920, K(t, .4, 2.2)), 830, .7), overlay=lambda c, t: dim(c, int(40 * (1 - K(t, 0, .6))))),
        zoom=(1.0, 1.12), focus=(860, 620), hud=lambda c, t: Wd.text(c, 'that somebody is your savings', 470, 150, 54, GOLD, align='center', stroke=10) if t > .3 else None, beats=[.3, .4, 2.6], sfx=[(0, 'boom'), (.4, 'footstep'), (2.6, 'whoosh')])
    talk('n074', 'saver', 'flat/living', (980, 640), .3, 'The Saver', spec=SP('SAVER'), expr=dict(mouth='o', brow=.4), pose=('down', 'present'), rim=DAYR, react=(1.5, dict(mouth='smile', brow=-.2), ('shrug', 'shrug')))
    talk('n075', 'analyst', 'flat/living', (1300, 600), -.3, 'The Adviser', spec=SP('ANALYST'), expr=dict(mouth='mid'), pose=('down', 'count'), rim=DAYR,
         overlay=lambda c, t: [Wd.tag(c, lbl, 1520, 300 + k * 110, (t - .4 - k * 1.1) / .3, rot=0, size=36) for k, lbl in enumerate(('MONEY MARKET FUND', '401(k)', 'BANK ACCOUNT')) if t > .4 + k * 1.1],
         beats=[.4, 1.5, 2.6], sfx=[(.4 + k * 1.1, 'pop') for k in range(3)])
    talk('n076', 'saver', 'flat/living', (980, 640), .3, spec=SP('SAVER'), expr=dict(mouth='flat', eyes='wide'), pose=('down', 'down'), zoom=(1.15, 1.2), rim=DAYR)
    def n077(c, t):
        r = R_(c); r.fill(N.rr(560, 200, 1360, 700, 24), '#2B2E3A', depth=1); c.drawRect(skia.Rect(590, 230, 1330, 670), N.P('#EEF2F8'))
        T_(c, 'MY MONEY MARKET FUND', 620, 290, F_('BarlowCondensed-Bold.ttf', 42), '#14213D')
        for k, (nm, pc) in enumerate((('US TREASURY BILLS', '61%'), ('REPO (TREASURY-BACKED)', '27%'), ('OTHER', '12%'))):
            y = 370 + k * 90; c.drawRect(skia.Rect(620, y - 40, 1300, y + 30), N.P('#FFF3D6' if k == 0 and t > 1.0 else '#FFFFFF')); T_(c, nm, 640, y + 10, F_('BarlowCondensed-Bold.ttf', 38), '#3A3A48'); T_(c, pc, 1280, y + 10, F_('BarlowCondensed-Bold.ttf', 38), '#14213D', 'right')
    add('n077', blurred('flat/living', (960, 700), overlay=n077, t0=at('n077'), zoom=1.3), zoom=(1.0, 1.08), hud=TAG('ILLUSTRATIVE', 1500, 820, .2), beats=[.3, 1.0], sfx=[(1.0, 'ding')])
    side = act('agent', 1500, 960, .5, face=-.5, arms=('down', 'hold'), mouth='smirk'); side.walk_to(.4, 2.6, 1180)
    add('n078', wide('flat/fed_vault', back=[side], overlay=vault(lambda t: .25 + .1 * K(t, 2.6, 2)), t0=at('n078')), zoom=(1.0, 1.06), hud=both(DT('DEC 2025'), TAG('$40 BILLION A MONTH (T-BILLS)', 960, 300, 3.0)), beats=[.15, .4, 3.0], sfx=[(.4, 'footstep'), (3.0, 'pop')])

    # ===================================== CH4 - Bidding on Itself =====================================
    chapter('chapter:4', 4, 'Bidding on Itself', treasury(at('chapter:4')), zoom=(1.0, 1.04))
    add('n079', treasury(at('n079'), overlay=lambda c, t: N.gauge(c, 300, 300, 1.0, lerp(.3, .9, ease_out(K(t, .4, 2.0))), '10-YR RATE')), zoom=(1.0, 1.05), hud=DT('AUG 2026', 3.0), beats=[.4, 3.0], sfx=[(.4, 'tick'), (2.4, 'low_tone'), (3.0, 'pop')])
    bes = act('bessent', 760, 1000, .72, face=.4, arms=('down', 'present'), rim='#FFB86A', mouth='smirk')
    def levers(p1, p2):
        return lambda c, t: (N.lever(c, 1080, 780, .9, p1(t), '#FCA311', 'BUYBACKS'), N.lever(c, 1360, 780, .9, p2(t), '#C0392B', 'YEN'))
    add('n080', wide('flat/bessent', back=[bes], near=levers(lambda t: 0, lambda t: 0), t0=at('n080')), zoom=(1.0, 1.05), hud=LT('Scott Bessent', 'Treasury Secretary'), beats=[.3, 1.6], sfx=[(.3, 'pop')])
    bes2 = act('bessent', 760, 1000, .72, face=.4, arms=('down', 'push'), rim='#FFB86A', mouth='smirk')
    def n081(c, t): N.crane_lift(c, 1420, 760, .6, K(t, 2.0, 3.0)) if t > 1.6 else None
    add('n081', wide('flat/bessent', back=[bes2], near=lambda c, t: (levers(lambda t: K(t, .4, .5), lambda t: 0)(c, t), n081(c, t)), t0=at('n081')), zoom=(1.0, 1.06),
        hud=TAG('BUYBACKS DOUBLED', 1000, 560, 1.0), beats=[.4, 1.0, 2.0], sfx=[(.4, 'stamp'), (1.0, 'pop'), (2.0, 'whoosh')])
    talk('n082', 'grad', 'flat/trading', (700, 500), .4, spec=SP('TRADER'), expr=dict(mouth='o', brow=.6), pose=('down', 'point'), react=(2.2, dict(mouth='o', brow=.8, eyes='wide'), ('shrug', 'shrug')))
    talk('n083', 'reporter2', 'flat/trading', (1200, 500), -.3, 'The Desk Head', spec=dict(FS.A1.CAST['reporter2'], watch='gold', lanyard=None), expr=dict(mouth='smirk'), pose=('count', 'count'))
    talk('n084', 'grad', 'flat/trading', (700, 520), .3, spec=SP('TRADER'), expr=dict(mouth='flat', brow=.3), pose=('down', 'chin'), zoom=(1.1, 1.16))
    talk('n085', 'reporter2', 'flat/trading', (1200, 520), -.3, spec=dict(FS.A1.CAST['reporter2'], watch='gold', lanyard=None), expr=dict(mouth='smile'), pose=('shrug', 'shrug'), zoom=(1.1, 1.18))
    def n086a(t0, dd): return dict(draw=wide('flat/bessent', back=[act('bessent', 760, 1000, .72, face=.4, arms=('down', 'push'), rim='#FFB86A', mouth='smirk')], near=levers(lambda t: 1.0, lambda t: K(t, .3, .5)), t0=t0), zoom=(1.0, 1.04), beats=[.3], sfx=[(.3, 'stamp')])
    def n086b(t0, dd):
        def ov(c, t):
            k = ease_out(K(t, .2, 1.2)); N.flag(c, 'us', 560, lerp(640, 420, k), 200, t); N.flag(c, 'japan', 1160, lerp(640, 420, k), 200, t)
            r = R_(c); r.fill(N.rr(720, lerp(760, 540, k), 1200, lerp(840, 620, k), 40), '#E6B54A', '#B8892E', 1); T_(c, '¥  YEN', 960, lerp(816, 596, k), F_('AlfaSlabOne-Regular.ttf', 50), '#5A3E14', 'center')
        return dict(draw=wide('flat/tokyo', overlay=ov, t0=t0), zoom=(1.0, 1.05), hud=both(DT('JULY-AUG 2026'), TAG('FIRST JOINT MOVE IN 15 YEARS', 960, 900, 1.6)), beats=[.2, 1.6], sfx=[(.2, 'whoosh'), (1.6, 'pop')])
    multi('n086', [(.4, n086a), (.6, n086b)])
    add('n087', wide('flat/tokyo', near=lambda c, t: N.stack(c, 960, 1000, 9, 'BONDS', .8, 'japan'), t0=at('n087')), zoom=(1.08, 1.0), hud=both(TAG('NO FORCED SELLING', 960, 360, 1.6), TAG("ANALYSTS' VIEW", 1600, 880, 3.6, rot=0)), beats=[.3, 1.6, 3.6], sfx=[(1.6, 'pop'), (3.6, 'pop')])
    card('n088', 'board', ['climbed', 'right', 'back.'])
    warsh = act('warsh', 960, 900, .72, face=0, arms=('down', 'cross'), mouth='flat', brow=-.2)
    def rope(c, t, k=0.0, y=300): A1.tug_rope(R_(c), 960, y, 1300, k); T_(c, 'TREASURY', 330, y - 30, F_('AlfaSlabOne-Regular.ttf', 34), '#14213D', 'center'); T_(c, 'THE FED', 1590, y - 30, F_('AlfaSlabOne-Regular.ttf', 34), '#14213D', 'center')
    add('n089', wide('flat/fed_board', back=[warsh], overlay=lambda c, t: rope(c, t, .3 * math.sin(t * 2)) if t > 2.4 else None, t0=at('n089')), zoom=(1.0, 1.06), hud=LT('Kevin Warsh', 'Fed Chair', .4), beats=[.4, 2.4], sfx=[(.4, 'pop'), (2.4, 'whoosh')])
    add('n090', wide('flat/fed_board', back=[act('warsh', 960, 900, .72, face=0, arms=('down', 'chin'), mouth='flat', brow=.2)], overlay=lambda c, t: N.thermometer(c, 1620, 760, 1.0, lerp(.3, .85, ease_out(K(t, .3, 2.4))), 'INFLATION'), t0=at('n090')),
        zoom=(1.0, 1.06), hud=TAG('RATE HIKE?', 1500, 260, 3.4), beats=[.3, 2.0, 3.4], sfx=[(.3, 'tick'), (3.4, 'pop')])
    talk('n091', 'banker', 'flat/fed_board', (500, 500), .3, spec=SP('OFFICIAL'), expr=dict(mouth='mid'), pose=('push', 'push'), overlay=lambda c, t: rope(c, t, -.6 * K(t, .2, .6), 110), beats=[.2], sfx=[(.2, 'whoosh')])
    talk('n092', 'reporter2', 'flat/fed_board', (1400, 500), -.3, 'The Economist', spec=SP('ECONOMIST'), expr=dict(mouth='flat', brow=.3), pose=('push', 'push'), overlay=lambda c, t: rope(c, t, .6 * K(t, .2, .6), 110), beats=[.2], sfx=[(.2, 'whoosh')])
    card('n093', 'monitor', ['stop', 'showing', 'up.'])
    add('n094', wide('flat/london', t0=at('n094'), drift=-1), zoom=(1.0, 1.05), hud=both(PT('London'), DT('SEPT 23, 2022', .3)), beats=[.2, .3], sfx=[(.2, 'whoosh')])
    def n095(c, t):
        N.lectern(c, 480, 860, 1.0); N.flag(c, 'uk', 640, 470, 170, t)
        if t > 2.6: Wd.tag(c, '£45 BILLION TAX CUTS', 1000, 300, (t - 2.6) / .4)
        if t > 4.6: Wd.stamp(c, 'NO PLAN TO PAY', 1100, 470, t - 4.6, size=70)
    truss = act('truss', 480, 860, .62, face=0, arms=('present', 'down'), mouth='smile')
    add('n095', wide('flat/london', back=[truss], overlay=n095, t0=at('n095')), zoom=(1.0, 1.06), hud=LT('Liz Truss', 'UK Prime Minister', .3), beats=[.3, 2.6, 4.6], shake=shake_(4.6), sfx=[(.3, 'pop'), (2.6, 'pop'), (4.6, 'stamp')])
    talk('n096', 'worker', 'flat/london', (500, 600), .3, 'The London Trader', spec=SP('SELLER') if False else dict(FS.A1.CAST['worker'], chain=True), expr=dict(mouth='o', brow=.5), pose=('down', 'present'))
    talk('n097', 'investor', 'flat/london', (1400, 600), -.3, spec=dict(FS.A1.CAST['investor'], chain=True), expr=dict(mouth='smirk'), pose=('down', 'push'),
         overlay=lambda c, t: Wd.stamp(c, 'SELL', 1500, 360, t - .8, size=80) if t > .8 else None, beats=[.8], shake=shake_(.8), sfx=[(.8, 'stamp')])
    def n098(c, t):
        r = R_(c); r.fill(N.rr(560, 160, 1360, 520, 12), '#0E1A2E', depth=1); k = K(t, .3, 2.2)
        pts = [(600 + i * 36, 490 - (2 if i < 14 else (i - 13) ** 2.2) * 3.6 * k) for i in range(21)]; c.save(); c.clipRect(skia.Rect(566, 166, 1354, 514)); p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, N.P('#F37A2B', stroke=6)); c.restore()
        T_(c, 'UK 30-YEAR RATE', 600, 210, F_('BarlowCondensed-Bold.ttf', 40), '#BFD7FF')
        if t > 3.4: Wd.tag(c, 'PENSION FUNDS HIT', 960, 640, (t - 3.4) / .4)
    add('n098', wide('flat/london', overlay=n098, t0=at('n098')), zoom=(1.0, 1.06), beats=[.3, 2.2, 3.4], sfx=[(.3, 'tick'), (2.2, 'low_tone'), (3.4, 'pop')])
    def n099(c, t):
        N.lectern(c, 480, 860, 1.0)
        Wd.stamp(c, 'BANK OF ENGLAND STEPS IN', 960, 380, t - .4, size=60)
    add('n099', wide('flat/london', overlay=n099, t0=at('n099')), zoom=(1.05, 1.1), hud=DT('OCT 20, 2022', 2.6), beats=[.4, 2.6], shake=shake_(.4), sfx=[(.4, 'stamp'), (2.6, 'pop')])
    def n100(c, t):
        for k, (x, pc) in enumerate(((300, '4%'), (520, '5%'), (740, '6%'))):
            if t > .6 + k * 1.4: Wd.tag(c, pc, x, 560, (t - .6 - k * 1.4) / .3, size=50)
    hands = [act(w, x, 960, .5, face=.5, arms=('present', 'down'), mouth='flat') for w, x in (('agent', 300), ('banker', 520), ('investor', 740))]
    add('n100', treasury(at('n100'), back=hands, overlay=n100), zoom=(1.0, 1.06), beats=[.6, 2.0, 3.4, 5.6], sfx=[(.6 + k * 1.4, 'pop') for k in range(3)])
    def mort(c, t, show_counter=False, rates=0):
        r = R_(c); r.fill(N.rr(1140, 220, 1700, 640, 10), '#FBF8EE', '#E6E0CC', 1); T_(c, 'MORTGAGE BILL', 1420, 290, F_('AlfaSlabOne-Regular.ttf', 40), '#14213D', 'center')
        T_(c, '$400,000 · 30-YEAR FIXED', 1420, 340, F_('BarlowCondensed-Bold.ttf', 32), '#5A5E70', 'center')
        if show_counter: T_(c, 'EXTRA EVERY MONTH', 1420, 420, F_('BarlowCondensed-Bold.ttf', 32), '#C0392B', 'center'); Wd.counter(c, 1420, 520, 0, 1265, K(t, .4, 2.6), loss=True, size=64, panel=False)
    add('n101', wide('flat/kitchen', overlay=lambda c, t: mort(c, t), t0=at('n101')), zoom=(1.0, 1.06), hud=TAG('TIED TO THE 10-YEAR TREASURY', 1420, 720, 2.4), beats=[.3, 2.4], sfx=[(.3, 'paper'), (2.4, 'pop')])
    def n102(c, t):
        mort(c, t)
        if t > .4: Wd.tag(c, 'JAN 2021: 2.65%', 1420, 460, (t - .4) / .4, rot=0, size=40)
        if t > 3.6: Wd.tag(c, 'OCT 2023: 7.79%', 1420, 560, (t - 3.6) / .4, rot=0, size=40)
    add('n102', blurred('flat/kitchen', (1300, 500), overlay=n102, t0=at('n102'), zoom=1.25), zoom=(1.0, 1.06), beats=[.4, 3.6], sfx=[(.4, 'pop'), (3.6, 'pop')])
    add('n103', blurred('flat/kitchen', (1300, 500), overlay=lambda c, t: mort(c, t, True), t0=at('n103'), zoom=1.25), zoom=(1.06, 1.14), beats=[.4, 3.0], sfx=[(.4, 'tick'), (3.0, 'low_tone')])
    talk('n104', 'saver', 'flat/open_house', (720, 600), .3, 'The Home Buyer', spec=SP('SAVER'), expr=dict(mouth='o', brow=.5), pose=('down', 'present'), rim=DAYR)
    talk('n105', 'ceo', 'flat/open_house', (1200, 600), -.3, 'The Realtor', spec=SP('REALTOR'), expr=dict(mouth='smile'), pose=('present', 'down'), rim=DAYR,
         overlay=lambda c, t: N.keys(c, lerp(1500, 1100, ease_out(K(t, .6, .6))), 760, 1.4) if t > .6 else None, beats=[.6], sfx=[(.6, 'coin')])
    def crowd(): return [act(w, x, y, sc, face=f, arms=a, mouth='open', rim=DAYR, hat=(w == 'worker')) for w, x, y, sc, f, a in (
        ('worker', 300, 1000, .55, .3, ('cheer', 'down')), ('saver', 560, 1020, .52, .3, ('wave', 'down')), ('retiree', 860, 1000, .55, -.2, ('cheer', 'cheer')),
        ('banker', 1140, 1020, .53, -.3, ('down', 'wave')), ('grad', 1420, 1000, .52, -.3, ('cheer', 'down')))]
    add('n106', shots.sepia(wide('flat/parade', back=crowd(), t0=at('n106'), overlay=lambda c, t: Wd.falling_money(c, t, seed=5, n=10) if False else None, drift=1)), zoom=(1.0, 1.06), hud=DT('1946'), beats=[.15, 2.4], sfx=[(.2, 'whoosh')])
    add('n107', shots.sepia(wide('flat/parade', back=crowd(), near=lambda c, t: A1.water_tower(R_(c), 1700, 640, .55, .95, '106%'), t0=at('n107'))), zoom=(1.0, 1.15), focus=((960, 540), (1600, 400)), hud=TAG('DEBT: 106% OF GDP', 1400, 760, 1.6), beats=[.3, 1.6], sfx=[(1.6, 'pop')])
    add('n108', shots.sepia(wide('flat/parade', back=crowd(), near=lambda c, t: A1.water_tower(R_(c), 1700, 640, .55, lerp(.95, .48, ease(K(t, .6, 3.0))), f'{int(lerp(106, 50, ease(K(t, .6, 3.0))))}%'), t0=at('n108'))),
        zoom=(1.15, 1.15), focus=(1600, 400), hud=both(TAG('1946', 1300, 300, .2, rot=0), TAG('1961', 1300, 380, 3.0, rot=0)), beats=[.2, .6, 3.0], sfx=[(.6, 'falling'), (3.0, 'ding')])
    add('n109', shots.sepia(blurred('flat/parade', (960, 540), overlay=lambda c, t: N.rate_dial(c, 960, 560, 1.4, 2.5, K(t, 2.6, .5)), t0=at('n109'), zoom=1.2)), zoom=(1.0, 1.06), hud=both(DT('1942-1951', 5.0), TAG('LONG-TERM RATES HELD AT ~2.5%', 1500, 300, 3.4)), beats=[.3, 2.6, 3.4, 5.0], shake=shake_(3.1), sfx=[(2.6, 'whoosh'), (3.1, 'stamp'), (3.4, 'pop'), (5.0, 'pop')])
    card('n110', 'cork', ['bought', 'less.'])
    add('n111', wide('flat/oval', back=[act('trump', 960, 880, .72, face=0, arms=('present', 'down'), rim=DAYR, mouth='flat')], t0=at('n111')), zoom=(1.0, 1.05), hud=DT('OCT 2026', .4), beats=[.4, 3.0], sfx=[(.4, 'pop')])
    talk('n112', 'trump', 'flat/oval', (960, 520), 0, 'Donald Trump', 'TIME interview, Oct 1, 2026', expr=dict(mouth='smile'), pose=('present', 'down'), rim=DAYR,
         overlay=lambda c, t: N.flag(c, 'us', 300, 300, 240, t), react=(2.6, dict(mouth='smirk', brow=-.2), ('count', 'down')))
    def n113(c, t):
        r = R_(c); kk = K(t, .4, 3.4)
        Wd.bill(c, 700, 600, 0, lerp(1.6, .9, kk)); A1.receipt(r, 1300, 220, lerp(260, 700, kk), .9)
    add('n113', shots.desk(n113, 'flat/cash_room'), zoom=(1.0, 1.05), beats=[.4, 2.0, 3.4], sfx=[(.4, 'paper'), (2.0, 'paper')])

    # ===================================== CALLBACK ENDING =====================================
    add('n114', treasury(at('n114'), door=lambda T: (T - at('n114')) * 1.6), zoom=(1.2, 1.3), focus=(900, 600), beats=[.4, 2.4], sfx=[(.4, 'whoosh')])
    def n115_near(c, t):
        r = R_(c)
        for k in range(min(8, int(K(t, .3, 2.6) * 8))): A1.envelope(r, 1060 + (k % 4) * 30, 880 - (k // 4) * 28 - (k % 4) * 6, 90, ['BILLS', 'NOTES', 'BONDS'][k % 3])
    add('n115', treasury(at('n115'), tower=lambda T: .86 + .1 * K(T - at('n115'), .4, 3.6), near=n115_near, label='$40T+'), zoom=(1.0, 1.08), focus=((960, 540), (1300, 560)), beats=[.3, 1.6, 2.9], sfx=[(.3 + k * .4, 'paper') for k in range(8)])
    walkers = [act(w, 760, 960, .5, face=-.5, arms=('down', 'down'), mouth='flat') for w in ('agent', 'banker', 'investor')]
    for k, a in enumerate(walkers): a.walk_to(.2 + k * 1.3, 1.6 + k * 1.3, -200)
    add('n116', treasury(at('n116'), back=walkers, overlay=lambda c, t: [Wd.tag(c, lbl, 700, 520, (t - .2 - k * 1.3) / .3) for k, lbl in enumerate(('FED', 'BANKS', 'CHINA')) if .2 + k * 1.3 < t < 1.5 + k * 1.3]),
        zoom=(1.0, 1.05), beats=[.2, 1.5, 2.8], sfx=[(.2 + k * 1.3, 'footstep') for k in range(3)])
    sv = act('saver', 400, 960, .55, face=.5, arms=('down', 'hold'), spec=SP('SAVER'), mouth='flat', brow=.3); sv.walk_to(.3, 3.4, 860)
    add('n117', treasury(at('n117'), front=[sv], near=lambda c, t: N.piggy(c, sv.x + 70 if t < .3 else lerp(470, 930, K(t, .3, 3.1)), 830, .7)), zoom=(1.0, 1.1), focus=(860, 640), beats=[.3, 2.0, 3.4], sfx=[(.3, 'footstep'), (3.4, 'whoosh')])
    def n118(c, t):
        if t < 1.2: N.piggy(c, 1300, 640, 1.2)
        elif t < 2.2:
            r = R_(c); r.fill(N.rr(1220, 420, 1460, 700, 10), '#FBF8EE', '#E6E0CC', 1); T_(c, '401(k)', 1340, 500, F_('AlfaSlabOne-Regular.ttf', 60), '#14213D', 'center')
        else: A1.receipt(R_(c), 1490, 640, lerp(100, 420, K(t, 2.2, 1.2)), .8)
    add('n118', wide('flat/checkout', back=[act('saver', 1000, 1060, .66, face=.3, arms=('down', 'facepalm'), rim=DAYR, spec=SP('SAVER'), mouth='o', brow=.6)], near=n118, t0=at('n118')),
        zoom=(1.0, 1.05), beats=[.1, 1.2, 2.2], sfx=[(.1, 'pop'), (1.2, 'pop'), (2.2, 'cash')])
    card('n119', 'black', ['what', 'a', 'dollar', 'will', 'still', 'buy.'])
    add('n120', treasury(at('n120'), overlay=lambda c, t: dim(c, int(160 * K(t, 2.0, 2.0)))), zoom=(1.0, 1.08), beats=[.3, 2.0], sfx=[(.3, 'whoosh'), (2.0, 'low_tone')])
    S.append(dict(name='outro', dur=tl.dur('outro', 'endscreen'), draw=treasury(at('outro'), overlay=lambda c, t: dim(c, 120)),
                  hud=lambda c, t: PI.subscribe_button(c, 1490, 570, 1.25, u=K(t, .3, .5), click=K(t, 1.6, .8)),
                  zoom=(1.08, 1.08), sfx=[(.3, 'pop'), (1.7, 'pickup'), (1.8, 'ding')]))
    import importlib.util as _ilu; _sp = _ilu.spec_from_file_location('channel_end_screens', HERE.parents[1] / 'branding' / 'end_screens.py')
    CH_ES = _ilu.module_from_spec(_sp); sys.path.insert(0, str(HERE.parents[1] / 'branding')); _sp.loader.exec_module(CH_ES)   # CHANNEL end screen A (LOCKED 2 Dec 2026)
    def endscreen(c, t): CH_ES.draw_a(c, t)
    S.append(dict(name='endscreen', dur=tl.dur('endscreen', 'end'), draw=endscreen, zoom=(1, 1)))
    return merge_scenes(S)


# ---------------- fewer, longer shots (owner, 2 Dec 2026): consecutive lines in the SAME place become one continuous scene.
# Each part keeps its own camera move, done inside the draw; at every join the next part dissolves in over XF s (no hard cut).
XF = 0.6
def _camv(x, u):
    from engine.kit import ease, lerp
    z0, z1 = x.get('zoom', (1.0, 1.07)); f = x.get('focus', (960, 540)); e = ease(min(max(u, 0), 1)); z = lerp(z0, z1, e)
    if isinstance(f[0], (tuple, list)): fx, fy = lerp(f[0][0], f[1][0], e), lerp(f[0][1], f[1][1], e)
    else: fx, fy = f
    return z, fx, fy
def _apply(c, z, fx, fy):
    hx, hy = W / (2 * z), H / (2 * z); fx, fy = min(max(fx, hx), W - hx), min(max(fy, hy), H - hy)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-fx, -fy)
def _cam(c, x, u): _apply(c, *_camv(x, u))
def merge_scenes(S):
    def key(x):
        d = x['draw']; a = getattr(d, 'amb_sound', None)
        if getattr(d, 'kind', None) != 'scene' or not a or 'rot' in x or x['name'] in ('title', 'outro') or x['name'].startswith('chapter'): return None
        return (a[0], getattr(d, 'grade', None))
    out = []
    for x in S:
        if out and key(x) is not None and key(out[-1]['parts'][-1] if 'parts' in out[-1] else out[-1]) == key(x):
            prev = out[-1]
            if 'parts' not in prev: prev = out[-1] = {'parts': [prev]}
            prev['parts'].append(x)
        else: out.append(x)
    res = []
    for g in out:
        if 'parts' not in g: res.append(g); continue
        P = g['parts']; starts = []; t = 0.0
        for x in P: starts.append(t); t += x['dur']
        tot = t
        def part(t, P=P, starts=starts):
            k = max([0] + [i for i, s0 in enumerate(starts) if t >= s0 - 1e-6]); return k, t - starts[k]
        def draw(c, t, P=P, starts=starts, part=part):
            k, lt = part(t)
            left = starts[k + 1] - t if k + 1 < len(P) else 1e9
            if left >= XF:
                c.save(); _cam(c, P[k], lt / P[k]['dur']); P[k]['draw'](c, lt); c.restore(); return
            # join: ONE camera glides from this part's end framing to the next part's start framing; both parts use it, so the
            # dissolve shows the same place at the same framing (no double image)
            w = ease(1 - left / XF); a = _camv(P[k], lt / P[k]['dur']); b = _camv(P[k + 1], 0.0); cam = [lerp(a[i], b[i], w) for i in range(3)]
            c.save(); _apply(c, *cam); P[k]['draw'](c, lt); c.restore()
            c.saveLayerAlpha(None, int(255 * w)); _apply(c, *cam); P[k + 1]['draw'](c, 0.0); c.restore()
        def hud(c, t, P=P, part=part):
            k, lt = part(t); h = P[k].get('hud')
            if h: h(c, lt)
        def shake(t, P=P, part=part):
            k, lt = part(t); sh = P[k].get('shake'); return sh(lt) if sh else (0, 0)
        d0 = P[0]['draw']
        for a in ('vignette', 'vignette_inner', 'grade', 'amb_sound'):
            if hasattr(d0, a): setattr(draw, a, getattr(d0, a))
        sfx = [(s0 + e[0],) + tuple(e[1:]) for x, s0 in zip(P, starts) for e in x.get('sfx', [])]
        beats = [s0 + b for x, s0 in zip(P, starts) for b in x.get('beats', [])] + starts[1:]
        res.append(dict(name=P[0]['name'], dur=tot, draw=draw, hud=hud, shake=shake, zoom=(1.0, 1.0), sfx=sfx, beats=beats, merged=[x['name'] for x in P]))
    return res
