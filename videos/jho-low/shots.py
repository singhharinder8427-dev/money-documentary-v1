"""Shot list - "The $4.5 Billion Heist That Paid for The Wolf of Wall Street" (Jho Low, English, ~9:45 with cards + 10 s end screen).
Built from beats.md (every beat is an event at a time offset in the ESTIMATED line length; it is scaled to the real narration length).
Look: flat-vector places (videos/jho-low/jl_sets.py + the locked flat library via engine.flatlib), jl_props.py + jl_props2.py props,
engine upgrades 1-4 ON, CLAUDE.md 4c "watch on mute": every picture explains its line, every number sits on its own object.
Jho Low is ALWAYS tagged accused. Dialogue = generic dramatised roles (THE AGENT ...). No wallet chapter, one continuous story.
QA before the narration: python make_estimate_clips.py ; VOICES_DIR=voices_estimate python ../../.claude/skills/documentary-animator/make_video.py qa
Never render without the owner's OK."""
import sys, math, pathlib, re, json as _json
import skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from engine import shots, widgets as Wd, anim as A, actor as AC, paper as PP, props_btc as PB
from engine import flatlib as FL            # registers the locked flat/* library sets + background life
from engine.camera import Cam
from engine.actor import Actor
from engine.core import W, H, GOLD, ORANGE, WHITE, NAVY
from engine.kit import ease, ease_out, K, lerp
import jl_sets, jl_props as J, jl_props2 as J2          # flat/jl_* sets register on import
TRANSITIONS = 'auto'      # 1. smooth joins between shots
AC.MOTION = True          # 2. natural character motion
Wd.LIVE = True            # 4. live graphics
FL.living()

_SCRIPT = _json.load(open(HERE / 'script.json', encoding='utf-8'))
SHOT_BREAKS = tuple(l['id'] for l in _SCRIPT['lines'])          # every line starts its own picture
NR, DR = '#9FB8F0', '#FFFFFF'                                   # night rim, day rim
def _est(l): return len(re.findall(r"[A-Za-z0-9'\-]+", l['text'])) / 2.58 + .35 + .26     # estimated length of a line incl. gap (make_estimate_clips.py)
EST = {l['id']: _est(l) for l in _SCRIPT['lines']}

class _Nobody:
    def draw(self, c, t, abs_t=None): pass

def E(at, fn, sfx=None, end=None): return (at, fn, sfx, end)       # event: appears `at` s into the (estimated) line; fn(c, s) with s = seconds since; end = disappears
def Hd(at, fn, end=None): return (at, fn, None, end)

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
    def say(a, lid): a.say(tl, lid, mouths); return a

    # ------------------------------------------------------------------ small helpers
    def seq(lid, evs, d=None, est=None):
        """Overlay (world) + beats + sfx from events. Times scale from the estimated line length to the real shot length."""
        d = d or D(lid); k = d / (est or EST.get(lid, d))
        def ov(c, t):
            for a_, fn, _, e_ in evs:
                s = t - a_ * k
                if s >= 0 and (e_ is None or t < e_ * k): fn(c, s)
        return ov, [round(a_ * k, 2) for a_, _, _, _ in evs if a_ > 0], [(round(a_ * k, 2), x) for a_, _, x, _ in evs if x]
    def hudf(lid, hs, d=None, est=None):
        d = d or D(lid); k = d / (est or EST.get(lid, d))
        def h(c, t):
            for a_, fn, _, e_ in hs:
                s = t - a_ * k
                if s >= 0 and (e_ is None or t < e_ * k): fn(c, s)
        return h, [round(a_ * k, 2) for a_, _, _, _ in hs if a_ > .3]
    def both(*fs): return lambda c, t: [f(c, t) for f in fs if f]
    def dim(c, a=110): c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(11, 18, 48, a)))
    DT = lambda s_, at_=.15: Hd(at_, lambda c, s: Wd.date_tag(c, s_, s / .4))
    LT = lambda name, role, at_=.3: Hd(at_, lambda c, s: Wd.lower_third(c, name, role, s / .5))
    PT = lambda place, sub=None, at_=.2: Hd(at_, lambda c, s: Wd.place_tag(c, place, s / .4, sub))
    TG = lambda s_, x, y, at_, hang=None, rot=-6, size=40: Hd(at_, lambda c, s: Wd.tag(c, s_, x, y, s / .4, rot=rot, hang=hang, size=size))
    def tg(s_, x, y, at_, hang=None, rot=-6, size=40, sfx='pop'): return E(at_, lambda c, s: Wd.tag(c, s_, x, y, s / .4, rot=rot, hang=hang, size=size), sfx)   # tag that lives in the world (on a prop)
    def CNT(x, y, v0, v1, box, at_, loss=False, suffix='', decimals=0, unit='$', size=64, dur=1.6, sfx='tick'):
        return E(at_, lambda c, s: Wd.counter(c, x, y, v0, v1, K(s, 0, dur), unit=unit, loss=loss, size=size, panel=False, suffix=suffix, decimals=decimals, box=box), sfx)
    def STAMP(txt, x, y, at_, rot=-8, size=90, col=GOLD): return E(at_, lambda c, s: Wd.stamp(c, txt, x, y, s, color=col, rot=rot, size=size), 'stamp')
    def PR(fn, at_, sfx='paper', end=None, **kw): return E(at_, lambda c, s: fn(c, s=s, **kw) if False else fn(c, s), sfx, end)   # generic prop event: fn(c, s)

    def fillb(d, bt, every=3.2):
        """QA (3.5 s rule): insert extra beats where a stretch is longer than `every` s; scene() puts a small camera push on each."""
        pts = sorted(set([0.0] + [b for b in bt if 0 < b < d] + [d])); add = []
        while True:
            g, a_, b_ = max((b - a, a, b) for a, b in zip(pts, pts[1:]))
            if g <= every: break
            m = round((a_ + b_) / 2, 2); pts = sorted(pts + [m]); add.append(m)
        return add
    def act(who, x, y, s=.8, face=.3, arms=('down', 'down'), rim=NR, hat=False, **e):
        a = Actor(who, x, y, s, face=face, rim=rim, hat=hat).pose(.15, arms); a.expression(0, **e); return a
    def scene(lid, set_name, evs=(), hs=(), back=(), front=(), zoom=(1.0, 1.06), focus=(960, 540), cam=None, amb=(), near=None, fore=None, depth=None, rack=None,
              sfx=(), shake=None, beats=(), name=None, sepia=False, callback=False, subject=None, cfloat=0):
        d = D(lid); ov, bt, sx = seq(lid, evs, d); h, hb = hudf(lid, hs, d)
        extra = fillb(d, bt + hb + list(beats)); beats = list(beats) + extra
        if extra and not cam: cam = Cam(1.0, (960, 540)).hold(.01); [cam.push(m, 1.0 + .04 * (i + 1), focus) for i, m in enumerate(extra)]; cam = cam.keys
        w = shots.wide(set_name, back, front, overlay=ov, t0=at(lid), amb=amb, near=near, fore=fore, depth=depth, rack=rack, subject=subject)
        if sepia: w = shots.sepia(w)
        kw = dict(name=name or lid, dur=d, draw=w, zoom=zoom, focus=focus, hud=h, beats=sorted(set(bt + hb + list(beats))), sfx=sx + list(sfx))
        if cam: kw['cam'] = cam
        if cfloat: kw['cam_float'] = cfloat
        if shake: kw['shake'] = shake
        if callback: kw['callback'] = True
        S.append(kw)
    def stage(lid, st, evs=(), hs=(), set_name=None, zoom=(1.0, 1.04), sfx=(), shake=None, beats=(), through=None):
        """Graphic beats drawn on a plain stage: st = 'framed' | 'black'-free stage name from engine/stages.py (needs set_name for 'blur')."""
        d = D(through or lid) if False else (tl.dur(lid, nxt(through or lid))); ov, bt, sx = seq(lid, evs, d, est=sum(EST[x] for x in order[order.index(lid):order.index(through or lid) + 1])); h, hb = hudf(lid, hs, d, est=sum(EST[x] for x in order[order.index(lid):order.index(through or lid) + 1])); beats = list(beats) + fillb(d, bt + hb + list(beats))
        w = shots.plain(ov, stage=None if st == 'framed' else st, set_name=set_name, framed=(st == 'framed'))
        kw = dict(name=lid, dur=d, draw=w, zoom=zoom, hud=h, beats=sorted(set(bt + hb + list(beats))), sfx=sx + list(sfx))
        if shake: kw['shake'] = shake
        S.append(kw)
    def card(lid, st, gold, set_name=None, evs=(), hs=(), sfx=()):
        d = D(lid); st_ = None if st == 'black' else st
        h, hb = hudf(lid, hs, d); ov, bt, sx = seq(lid, evs, d)
        base = shots.card('text', d, text=tl.by_id[lid]['text'], gold_words=gold, stage=st_, set_name=set_name)
        def draw(c, t): base(c, t); ov(c, t)
        draw.stage = base.stage
        S.append(dict(name=lid, dur=d, draw=draw, hud=h, zoom=(1.0, 1.03), sfx=[(.2, 'type_key')] + sx + list(sfx), beats=sorted(set([.3, d * .4, d * .75] + bt + hb))))
    def talk(lid, who, set_name, focus, face, lt=None, expr=None, pose=('down', 'down'), zoom=(1.0, 1.06), evs=(), hs=(), rim=NR, react=None, sfx=(), callback=False):
        d = D(lid); a = Actor(who, 960, 1390, 2.15, face=face, rim=rim).pose(.2, pose).expression(0, **(expr or {})); say(a, lid)
        bt = []
        if react: rt, rexpr, rpose = react; a.expression(rt * d, **rexpr); a.pose(rt * d, rpose) if rpose else None; bt.append(rt * d)
        ov, bt2, sx = seq(lid, evs, d); hl = list(hs) + ([LT(*lt)] if lt else []); h, hb = hudf(lid, hl, d)
        for m in fillb(d, bt + bt2 + hb): a.expression(m, brow=.35); a.pose(m, ('hold', 'point')); bt.append(m)   # the face / hand moves = a real beat
        S.append(dict(name=lid, dur=d, draw=shots.closeup(set_name, a, focus=focus, overlay=ov, t0=at(lid)), zoom=zoom, hud=h, beats=sorted(set(bt + bt2 + hb)), sfx=sx + list(sfx), **({'callback': True} if callback else {})))
    def chapter(marker, n, title, draw, **kw):
        d = tl.dur(marker, nxt_ev(marker))
        def hud(c, t): Wd.chapter_fade(c, n, title, t / d)
        S.append(dict(name=marker.replace(':', ''), dur=d, draw=draw, hud=hud, **kw))
    def mset(set_name, t0, **kw): return shots.wide(set_name, t0=t0, **kw)

    # ------------------------------------------------------------------ prop shorthands (centred or base-placed, drawn in world coordinates)
    flash = lambda c, s: [c.drawCircle(300 + 60 * i, 880 - 30 * (i % 2), 70, skia.Paint(Color=skia.Color(255, 255, 255, int(150 * max(0, math.sin(s * 14 + i * 2) ** 8))), AntiAlias=True)) for i in range(4)]
    def reel(x, y, s_=1.0, k=0.0): return lambda c, s: J.film_reel(c, x, y, s_, spin=s * .5, k=min(1, s * k) if k else 0)
    def plain_eff(fn, *a, **kw): return lambda c, s: fn(c, *a, **kw)
    def slide(fn, x0, y0, x1, y1, dur=.5, **kw):   # prop slides in from (x0,y0) to (x1,y1)
        return lambda c, s: fn(c, lerp(x0, x1, ease_out(K(s, 0, dur))), lerp(y0, y1, ease_out(K(s, 0, dur))), **kw)

    # ================================================================= HOOK (fast opening: new element every 1-1.5 s, no place > 3 s)
    def multi(lid, parts):
        """One line, several places (each < 3 s in the opening). parts = [(fraction, set, evs, hs, kwargs)]; event times are seconds INSIDE the part."""
        d = D(lid); t_ = at(lid)
        for i, (f_, sn, evs_, hs_, kw) in enumerate(parts):
            dd = d * f_ / sum(p[0] for p in parts); ev2 = [(a_ / 1.0, fn, x, e_) for a_, fn, x, e_ in evs_]
            ov, bt, sx = seq(lid, ev2, dd, est=dd); h, hb = hudf(lid, hs_, dd, est=dd)
            S.append(dict(name=lid if i == 0 else f'{lid}_{i + 1}', dur=dd, draw=shots.wide(sn, overlay=ov, t0=t_, **{k: v for k, v in kw.items() if k in ('back', 'front', 'amb', 'fore')}), zoom=kw.get('zoom', (1.0, 1.07)), hud=h,
                          beats=sorted(set(bt + hb)) or [round(dd * .5, 2)], sfx=sx)); t_ += dd
    # n001  premiere night (2 places) - DEC 2013, flashes, marquee, then the New York skyline
    multi('n001', [(.5, 'flat/jl_premiere', [E(0, flash, 'shutter'), E(.9, lambda c, s: None, 'pop')], [DT('DEC 2013', .1), PT('New York', None, .8)], {}),
                   (.5, 'flat/jl_goldman', [E(.2, lambda c, s: J.goldman_logo(c, 960, 340, .0), 'whoosh'), E(.9, flash, 'shutter')], [], {})])
    # n002  3 places (<3 s each): reel on the marquee -> a broker grabbing cash -> people who trust him
    multi('n002', [(.34, 'flat/jl_premiere', [E(.2, lambda c, s: J.film_reel(c, 1130, 640, .9, spin=s * .6, k=0), 'whoosh'), E(1.0, lambda c, s: None, 'pop'), tg('THE MOVIE', 1130, 380, 1.2, hang=(1130, 520))], [], {}),
                   (.33, 'flat/trading', [E(.2, lambda c, s: J.film_reel(c, 520, 620, .55, spin=s * .6, k=K(s, 0, 1.0)), 'paper'), E(1.0, lambda c, s: None, 'pop'), tg('A BROKER GRABBING CASH', 1180, 320, 1.2, size=34)], [], {}),
                   (.33, 'flat/street_day', [E(.2, lambda c, s: J.film_reel(c, 420, 520, .5, spin=s * .5, k=K(s, 0, 1.0)), 'paper'), E(1.0, lambda c, s: None, 'pop'), tg('PEOPLE WHO TRUST HIM', 1180, 300, 1.2, size=34)], [], {})])
    # n003  ticket + text card (blur stage on the premiere)
    card('n003', 'blur', ['stolen.'], 'flat/jl_premiere', evs=[], hs=[])
    # n004  card on phone stage, then KL
    card('n004', 'phone', ['country.'], None)
    # n005..n007  FBI agent + analyst, the red string, then the fund
    talk('n005', 'agent', 'flat/jl_fbi', (960, 560), .3, ('THE AGENT', 'Dramatised'), dict(mouth='flat', brow=-.2), ('hold', 'point'),
         evs=[E(.5, lambda c, s: [c.drawLine(1100, 300, lerp(1100, 560, ease_out(K(s, 0, .9))), lerp(300, 540, ease_out(K(s, 0, .9))), skia.Paint(Color=skia.Color(224, 89, 42), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7)), J.film_reel(c, 1100, 300, .22, k=0)], 'whoosh')])
    talk('n006', 'analyst', 'flat/jl_fbi', (1100, 560), -.3, ('THE ANALYST', 'Dramatised'), dict(mouth='o', brow=.5), ('down', 'hold'), react=(.45, dict(mouth='o', brow=.7), None))
    scene('n007', 'flat/jl_fbi', [E(.2, lambda c, s: c.drawLine(1500, 340, 1500 - 900 * ease_out(K(s, 0, 1.4)), 340 + 80 * ease_out(K(s, 0, 1.4)), skia.Paint(Color=skia.Color(224, 89, 42), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7)), 'whoosh'),
                                   E(1.6, lambda c, s: J.mdb_logo(c, 1000, 760, .9 * ease_out(K(s, 0, .4))), 'pop')], cam=Cam(1.0, (1400, 400)).pan(1.8, (900, 500)).keys, beats=[1.6])
    # n008  vault opens -> empty -> counter
    scene('n008', 'flat/jl_fund', [E(0.4, lambda c, s: (c.drawRect(skia.Rect(700, 120, 1550, 700), skia.Paint(Color=skia.Color(0, 0, 0, int(110 * ease_out(K(s, 0, .8))))))), 'boom'),
                                   E(1.4, lambda c, s: c.drawRect(skia.Rect(840, 700, 1420, 780), skia.Paint(Color=skia.Color(11, 14, 28, 235))), None),
                                   CNT(1130, 740, 0, 4.5, (850, 706, 1410, 774), 1.6, loss=True, suffix=' BILLION', decimals=1, unit='$', size=60, dur=1.8)],
          hs=[TG('MISSING', 1500, 560, 3.4)], cam=Cam(1.0, (960, 540)).push(1.4, 1.25, (1130, 520)).keys, beats=[1.4, 3.4])
    # n009  two NFL stadiums fit in the missing-money outline
    def outline(c, s):
        k_ = ease_out(K(s, 0, .8)); p = skia.Paint(Color=skia.Color(243, 91, 4, 180), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8); p.setPathEffect(skia.DashPathEffect.Make([26, 16], -s * 60))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(960 - 760 * k_, 560 - 280 * k_, 960 + 760 * k_, 560 + 280 * k_), 30, 30), p)
    scene('n009', 'flat/jl_fund', [E(0, outline, 'pop'), E(1.4, lambda c, s: J2.stadium(c, 640, lerp(300, 560, ease_out(K(s, 0, .4))), 1.1), 'boom'), E(2.4, lambda c, s: J2.stadium(c, 1280, lerp(300, 560, ease_out(K(s, 0, .4))), 1.1), 'boom'),
                                   tg('2 NEW NFL STADIUMS', 960, 820, 3.2, size=40)], beats=[1.4, 2.4])
    # n010  kitchen: 401(k) statement, the saver
    sv = act('saver', 520, 1000, .7, face=.4, arms=('down', 'hold'), rim=DR, mouth='flat')
    scene('n010', 'flat/kitchen', [E(.2, slide(J2.k401, 1300, 1400, 1100, 560, .5, rot=3, glow=0, tiny=0).__call__ if False else (lambda c, s: J2.k401(c, lerp(1500, 1180, ease_out(K(s, 0, .5))), 580, 3, K(s, 2.0, .6), 0)), 'paper'),
                                   tg('YOUR 401(k)', 1180, 120, 3.4, size=42)], back=[sv], beats=[2.0, 3.4])

    # n011-n012  one man: silhouettes on ONE framed stage (two lines, one continuous graphic)
    stage('n011', 'framed', [E(.3, lambda c, s: J2.silhouette(c, 960, 960, 1.5, lit=0) if s < 5.6 else J2.silhouette(c, 960, 960, 1.5, lit=K(s, 6.0, .3), badge='NONE' if s > 8.4 else None), 'pop'),
                             E(2.0, lambda c, s: J2.silhouette(c, 420, 960, 1.1, lit=1, suit='#2E3A5A', cross=K(s, .3, .4)), 'pop', 5.6),
                             E(3.4, lambda c, s: J2.silhouette(c, 1500, 960, 1.1, lit=1, suit='#5A2E3A', skin='#D8A87E', cross=K(s, .3, .4)), 'pop', 5.6)],
          hs=[TG('NOT A BANKER', 420, 300, 2.4, size=34), TG('NOT A POLITICIAN', 1500, 300, 3.8, size=34), LT('JHO LOW', 'Malaysian financier, accused', 6.6), TG('NO OFFICIAL JOB', 1500, 380, 8.0, size=36)], through='n012')
    card('n013', 'black', ['nobody', 'can', 'find', 'him.'], None, evs=[E(.2, lambda c, s: (c.save(), c.translate(1700, 800), c.scale(.55, .55), J.wanted_poster(c, 0, 0, -3, math.sin(s * 3)), c.restore()), 'paper')])   # QA fix: poster smaller + lower so the typed line never runs under it
    # title card
    d = tl.dur('title', nxt_ev('title'))
    S.append(dict(name='title', dur=d, draw=shots.wide('flat/jl_kl', t0=at('title')), hud=lambda c, t: Wd.title_card(c, 'WHO IS JHO LOW?', t / d, 'JHO LOW?', None), zoom=(1.15, 1.0), sfx=[(0, 'logo')]))

    # ================================================================= CH1 - The Kid From Penang
    chapter('chapter:1', 1, 'The Kid From Penang', shots.wide('flat/jl_lounge', t0=at('chapter:1')), zoom=(1.0, 1.04))
    scene('n014', 'flat/jl_casino', [E(.3, lambda c, s: J.world_map and None, None)] , amb=[('flatlife', dict(fn=lambda c, t: J2.whale_shadow(c, t, 330, 1.2)))], hs=[TG('WHALES', 960, 300, 2.0)], beats=[.3, 2.0], sfx=[(.3, 'amb:crowd')])
    jl_low_casino = act('jholow', 1500, 1040, 1.0, face=-.4, arms=('down', 'hold'), mouth='flat', rim='#FFC06A')
    scene('n015', 'flat/jl_casino', [E(.2, lambda c, s: J.chip_tower(c, 960, 960, 1.0 + .1 * K(s, 0, 2)), 'coin'), E(2.0, lambda c, s: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(720, 620, 1200, 700), 10, 10), skia.Paint(Color=skia.Color(120, 90, 30, 255))), None),
                                    CNT(960, 660, 0, 87, (730, 626, 1190, 694), 2.0, loss=True, suffix=' MILLION', unit='$', size=60, dur=2.2),
                                    E(5.0, lambda c, s: [J.chip_stack(c, 1200 - 60 * K(s, 0, .6) * 4, 960, 8, '#C8102E', 1.0)], 'coin')],
          back=[jl_low_casino], cam=Cam(1.0, (960, 560)).push(2.0, 1.22, (960, 660)).keys, beats=[2.0, 5.0])
    talk('n016', 'pitboss', 'flat/jl_casino', (700, 600), .3, ('THE PIT BOSS', 'Dramatised'), dict(mouth='flat', brow=.2), ('hold', 'down'))
    talk('n017', 'dealer', 'flat/jl_casino', (1300, 700), -.3, ('THE DEALER', 'Dramatised'), dict(mouth='smirk', brow=-.2), ('down', 'present'), evs=[E(.4, lambda c, s: J.chip_tower(c, 1500, 1040, 1.0), 'coin')])
    low = act('jholow', 960, 980, 1.05, face=.1, arms=('down', 'down'), mouth='smile', rim='#FFC06A')
    scene('n018', 'flat/jl_casino', [], hs=[LT('JHO LOW', 'Malaysian financier, accused', 2.3)], back=[low], cam=Cam(1.0, (960, 560)).push(1.0, 1.3, (960, 700)).keys, beats=[1.0, 2.3])
    # n019 Penang (day) - family car, modest money bag
    scene('n019', 'flat/jl_penang', [E(1.0, lambda c, s: J2.money_bag(c, lerp(2100, 1300, ease_out(K(s, 0, .6))), 1000, 1.0), 'coin'), tg('FAMILY MONEY', 1300, 740, 2.2)], hs=[DT('1980s PENANG')], depth=True, beats=[1.0, 2.2])
    # n020 passport (desk top-down, flat/jl_fbi desk used as wood desk) - UK stamp, US stamp
    scene('n020', 'flat/jl_fbi', [E(0.2, lambda c, s: (dim(c, 120), J2.passport(c, 960, 600, -4, K(s, 1.5, .4), K(s, 3.6, .4))), 'paper'), STAMP('', 0, 0, 99)] if False else [E(0.2, lambda c, s: (dim(c, 150), J2.passport(c, 960, 600, -4, K(s, 1.5, .4), K(s, 3.6, .4))), 'paper'), E(1.5, lambda c, s: None, 'stamp'), E(3.6, lambda c, s: None, 'stamp')],
          hs=[DT('LONDON', 1.5), DT('PHILADELPHIA', 3.7)], beats=[1.5, 3.6])
    # n021 lounge: Low pays, guests look
    lw = act('jholow', 640, 1000, .95, face=.4, arms=('hold', 'present'), mouth='smile', rim='#FFC06A')
    scene('n021', 'flat/jl_lounge', [E(.4, lambda c, s: J.my_flag and PP.__dict__ and (c.save(), c.translate(lerp(640, 1100, ease_out(K(s, 0, .6))), 760), c.drawRect(skia.Rect(-30, -15, 30, 15), skia.Paint(Color=skia.Color(127, 183, 126, 255))), c.restore()), 'pop')],
          back=[lw, act('worker', 1180, 990, .9, face=-.5, mouth='smile', rim='#FFC06A'), act('saver', 1500, 1000, .9, face=-.4, arms=('down', 'present'), mouth='smile', rim='#FFC06A')], beats=[.4, 3.0, 4.6], cam=Cam(1.0, (800, 560)).push(3.0, 1.12, (1100, 600)).keys)
    scene('n022', 'flat/jl_lounge', [E(.2, lambda c, s: J.film_frame_border(c, 160, 60, 1760, 1020, int(230 * K(s, 0, .5))), 'whoosh'), E(1.0, lambda c, s: [J.chip_stack(c, 700 + 50 * i, 970, 6, '#C8102E') for i in range(int(K(s, 0, 1.2) * 4))], 'coin')],
          callback=True, back=[lw], beats=[.2, 1.0])
    talk('n023', 'saver', 'flat/jl_lounge', (900, 600), .4, ('THE GUEST', 'Dramatised'), dict(mouth='o', brow=.4), ('hold', 'down'))
    talk('n024', 'grad', 'flat/jl_lounge', (1100, 600), -.3, ('THE FRIEND', 'Dramatised'), dict(mouth='smirk'), ('down', 'shrug'))
    scene('n025', 'flat/open_house', [E(2.0, lambda c, s: (c.save(), c.translate(1500, 420), c.scale(ease_out(K(s, 0, .5)), ease_out(K(s, 0, .5))), c.drawRect(skia.Rect(-100, -130, 100, 130), skia.Paint(Color=skia.Color(120, 80, 40, 255))), c.drawRect(skia.Rect(-84, -114, 84, 114), skia.Paint(Color=skia.Color(226, 214, 190, 255))), c.drawOval(skia.Rect(-40, -80, 40, 0), skia.Paint(Color=skia.Color(60, 50, 60, 255))), c.drawRect(skia.Rect(-60, 0, 60, 110), skia.Paint(Color=skia.Color(30, 36, 60, 255))), c.restore()), 'pop'),
                                      tg('A POWERFUL FAMILY', 1500, 220, 3.0)],
          back=[act('jholow', 700, 980, .95, face=.3, arms=('down', 'present'), mouth='smile', rim=DR), act('ceo', 980, 985, .95, face=-.4, arms=('present', 'down'), mouth='smile', rim=DR)], beats=[1.0, 2.0, 3.0])
    # n026 Najib at the podium: 2009
    nj = act('najib', 960, 1000, 1.0, face=0, arms=('present', 'down'), mouth='mid', rim='#FFC06A', hat=True)
    scene('n026', 'flat/jl_kl', [E(3.0, lambda c, s: J.mdb_sign(c, 1500, 360, 1.0, K(s, 0, .6)), 'whoosh')], hs=[DT('2009'), LT('NAJIB RAZAK', 'Prime Minister of Malaysia, 2009-2018', .6)], back=[nj], beats=[.6, 3.0])
    # n027 blueprint of plants + jobs
    scene('n027', 'flat/jl_fund', [E(.3, lambda c, s: J.blueprint(c, 960, 640, -2, ease_out(K(s, 0, 1.0)), 0), 'paper'), tg('POWER PLANTS', 640, 380, 1.4), tg('JOBS', 1280, 380, 2.4)], beats=[.3, 1.4, 2.4], cam=Cam(1.0, (960, 540)).push(1.0, 1.25, (960, 640)).keys)
    # n028 big IOU, ordinary Malaysians grab a corner
    scene('n028', 'flat/street_day', [E(.4, lambda c, s: J.big_iou(c, 960, lerp(1500, 460, ease_out(K(s, 0, .6))), 2), 'paper'), tg('EVERY TAXPAYER', 960, 760, 3.0)],
          back=[act('worker', 520, 1000, .8, face=.5, arms=('down', 'hold'), rim=DR), act('grad', 960, 1010, .8, face=0, arms=('hold', 'hold'), rim=DR), act('retiree', 1400, 1000, .8, face=-.5, arms=('hold', 'down'), rim=DR)], beats=[.4, 3.0])
    # n029 org chart: no Low, strings
    stage('n029', 'framed', [E(.2, lambda c, s: J2.org_chart(c, 960, 520, K(s, 0, 2.0), K(s, 3.2, 1.0)), 'pop'), TG('NO JOB TITLE', 1500, 880, 2.6, size=40)[:0] and None or E(5, lambda c, s: None)], hs=[TG('LOW: NO JOB TITLE', 1560, 900, 2.6, size=38)], beats=[.2, 3.2])
    talk('n030', 'banker', 'flat/jl_fund', (800, 600), .3, ('THE BANKER', 'Dramatised'), dict(mouth='flat', brow=.2), ('hold', 'down'))
    talk('n031', 'grad', 'flat/jl_fund', (1200, 600), -.3, ('THE CLERK', 'Dramatised'), dict(mouth='flat', eyes='half'), ('down', 'hold'))
    talk('n032', 'banker', 'flat/jl_fund', (800, 600), .3, None, dict(mouth='o', brow=.5), ('hold', 'point'), zoom=(1.08, 1.14))
    talk('n033', 'grad', 'flat/jl_fund', (1200, 600), -.3, None, dict(mouth='smirk', brow=-.3), ('hip', 'present'), zoom=(1.12, 1.2), evs=[E(.1, lambda c, s: A.phone_ring(c, 1500, 1000, s, 1.4), 'buzz'), tg("'JHO'", 1500, 800, .2, size=36)])
    # n034 PetroSaudi, desert
    scene('n034', 'flat/jl_desert', [E(.3, lambda c, s: J.oil_rig(c, 1300, 900 + 300 * (1 - ease_out(K(s, 0, .8))), 1.2), 'whoosh'), E(2.2, lambda c, s: J.petrosaudi_sign(c, lerp(-200, 520, ease_out(K(s, 0, .5))), 520, 1.1), 'paper')], hs=[DT('2009')], beats=[.3, 2.2])
    scene('n035', 'flat/jl_desert', [E(.2, lambda c, s: PP.bank_check(c, lerp(300, 1000, ease_out(K(s, 0, .5))), 640, -4), 'paper'), CNT(1000, 660, 0, 1, (780, 600, 1220, 700), 1.0, suffix=' BILLION', unit='$', size=60, dur=1.2)],
          beats=[.2, 1.0])
    scene('n036', 'flat/jl_desert', [E(.3, lambda c, s: J.money_pipe(c, 560, 700, 560 + 800 * ease_out(K(s, 0, 1.0)), 700, K(s, 0, 4)), 'cash'), CNT(1260, 500, 0, 700, (1040, 440, 1480, 560), 2.4, loss=True, suffix=' MILLION', size=56, dur=1.4),
                                    E(4.0, lambda c, s: c.drawRect(skia.Rect(1500, 560, 1640, 840), skia.Paint(Color=skia.Color(120, 80, 40, 255))), 'pop'), tg('A COMPANY JHO LOW CONTROLLED', 1500, 480, 4.2, size=30)], beats=[.3, 2.4, 4.0])
    card('n037', 'desk', ['Good', 'Star.'], None, evs=[E(.3, lambda c, s: J.shell_mailbox(c, 1580, 880, 1.0), 'pop')])
    card('n038', 'board', ['How', 'much', 'more'], None)

    # ================================================================= CH2 - Borrowed Billions
    chapter('chapter:2', 2, 'Borrowed Billions', shots.wide('flat/jl_goldman', t0=at('chapter:2')), zoom=(1.0, 1.04))
    card('n039', 'monitor', ['blinked.', 'bigger.'], None)
    scene('n040', 'flat/jl_goldman', [E(.5, lambda c, s: J.goldman_logo(c, 960, 340, 1.4 * ease_out(K(s, 0, .4))), 'pop')], hs=[LT('GOLDMAN SACHS', 'Wall Street bank', 1.0)], cam=Cam(1.0, (960, 540)).push(1.4, 1.25, (960, 400)).keys, beats=[.5, 1.0])
    scene('n041', 'flat/jl_fbi', [E(.4, lambda c, s: (dim(c, 90), J.bond_stack(c, 960, 960 - 60 * (1 - ease_out(K(s, 0, .3))), 8, '$6.5 BILLION', False)), 'stamp'),
                                  CNT(960, 460, 0, 6.5, (760, 400, 1160, 520), 2.6, suffix=' BILLION', decimals=1, size=56, dur=1.6)], hs=[DT('2012-2013', .3)], shake=A.stamp_shake(.4), beats=[.4, 2.6])
    def exchange(c, s):
        c.save(); [PP.iou_note(c, lerp(560, 1360, ease_out(K(s, 0, 1.2))), 460, 3)]; PP.price_tag.__call__ if False else None; c.restore()
        if s > 2.4: Wd.cash_stack(c, lerp(1360, 560, ease_out(K(s, 2.4, 1.2))), 660, 4, 1.4)
        if s > 5.0: A.map_route.__call__ if False else Wd.arrow(c, 1360, 840, 560, 840, K(s, 5.0, .6))
    stage('n042', 'framed', [E(.3, exchange, 'paper'), tg('IOU', 960, 300, .8, size=40), tg('CASH', 960, 560, 2.6, size=40), tg('WITH INTEREST', 960, 960, 5.2, size=36)], beats=[.3, 2.6, 5.2])
    scene('n043', 'flat/jl_fbi', [E(.3, lambda c, s: PP.bank_check(c, 960, lerp(1400, 600, ease_out(K(s, 0, .6))), -4), 'paper'), tg('$600M FEES', 960, 420, 2.0)], hs=[], beats=[.3, 2.0])
    talk('n044', 'investor', 'flat/jl_goldman', (800, 600), .3, ('THE INVESTOR', 'Dramatised'), dict(mouth='o', brow=.5), ('present', 'hold'), callback=True)
    talk('n045', 'banker', 'flat/jl_goldman', (1200, 600), -.3, None, dict(mouth='smirk', brow=-.3), ('hold', 'hip'))
    scene('n046', 'flat/jl_goldman', [], back=[act('leissner', 700, 990, .95, face=.3, arms=('down', 'hold'), mouth='flat'), act('rogerng', 1250, 990, .95, face=-.3, arms=('down', 'down'), mouth='flat')],
          hs=[LT('TIM LEISSNER', 'ex-Goldman banker, pleaded guilty', .8), LT('ROGER NG', 'ex-Goldman banker, convicted', 3.4)], beats=[.8, 3.4])
    scene('n047', 'flat/jl_goldman', [E(0, lambda c, s: (c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(234, 242, 248, 255))), J.world_map(c, [('new_york', 'kuala_lumpur')], K(s, .2, 2.0), [('kuala_lumpur', 'KUALA LUMPUR', 'malaysia')], s), (J.world_map(c, [('new_york', 'abu_dhabi')], K(s, 2.2, 1.6), [('abu_dhabi', 'ABU DHABI', 'uae')], s) if s > 2.2 else None)), 'paper')], beats=[.2, 2.2])
    scene('n048', 'flat/trading', [E(.3, lambda c, s: J.bank_tray(c, 960, 840, 1.4, K(s, 2.4, .6)), 'cash'), tg('MONEY LANDED', 960, 500, 1.0), E(2.6, lambda c, s: J.money_pipe(c, 1150, 860, 1150 + 500 * ease_out(K(s, 0, .8)), 860, K(s, 0, 4)), 'whoosh')], beats=[.3, 2.6])
    stage('n049', 'monitor', [E(.3, lambda c, s: (J.name_plate(c, 560, 540, 1.0, 'AABAR INVESTMENTS', 0), J.name_plate(c, 1360, 540, 1.0, 'AABAR INVESTMENTS', K(s, 3.6, .8), 'NOT THE FUND')), 'paper')], beats=[.3, 3.6])
    talk('n050', 'analyst', 'flat/jl_fbi', (900, 600), .3, None, dict(mouth='o', brow=.5), ('down', 'point'), callback=True)
    talk('n051', 'agent', 'flat/jl_fbi', (1100, 600), -.3, None, dict(mouth='flat', brow=-.2), ('point', 'down'))
    scene('n052', 'flat/jl_strip', [E(.3, lambda c, s: J.money_pipe(c, -100, 820, -100 + 1500 * ease_out(K(s, 0, 2.4)), 820, K(s, 0, 4)), 'cash'), tg('LAS VEGAS', 1400, 280, 3.0)], beats=[.3, 3.0], cam=Cam(1.0, (600, 560)).pan(3.0, (1300, 540)).keys)

    # ================================================================= CH3 - Party Money
    chapter('chapter:3', 3, 'Party Money', shots.wide('flat/jl_strip', t0=at('chapter:3')), zoom=(1.0, 1.04))
    card('n053', 'desk', ['spend', 'it.'], None, evs=[E(.3, lambda c, s: J.bond_stack(c, 1500, 990, 6, '$6.5 BILLION', False), 'paper'), E(2.5, lambda c, s: J.party_invite(c, 1500, 560 - 40 * K(s, 0, .5)), 'pop')])
    scene('n054', 'flat/jl_strip', [], hs=[DT('NOV 2012'), PT('Las Vegas', 'The Palazzo', .6)], beats=[.3, 1.6], sfx=[(.2, 'car_pass')], cam=Cam(1.0, (960, 540)).push(2.5, 1.18, (960, 420)).keys)
    scene('n055', 'flat/jl_ballroom', [E(.3, lambda c, s: J2.banner(c, 960, 205, 880, 'HAPPY BIRTHDAY JHO', ease_out(K(s, 0, .6))), 'whoosh')], beats=[.3, 1.6])
    card('n056', 'blur', ['Britney', 'Spears'], 'flat/jl_ballroom', evs=[])
    scene('n057', 'flat/jl_ballroom', [E(.2, lambda c, s: J.film_reel(c, 960, 560, .8, spin=s * .6), 'whoosh'), E(2.6, lambda c, s: J.film_frame_border(c, 160, 60, 1760, 1020, int(230 * K(s, 0, .5))), 'whoosh'),
                                       tg('A COUNTRY\'S MONEY', 960, 260, 4.6)], callback=True, beats=[.2, 2.6, 4.6])
    scene('n058', 'flat/jl_ballroom', [tg('KANYE WEST', 600, 560, 1.2, size=38), tg('JAMIE FOXX', 1000, 560, 1.8, size=38), tg('LEONARDO DICAPRIO', 1450, 700, 3.0, size=38)], amb=[('sweep', dict(rect=(300, 120, 1620, 700), period=3.0, a=44))], beats=[1.2, 1.8, 3.0])
    talk('n059', 'saver', 'flat/jl_ballroom', (900, 700), .4, ('THE GUEST', 'Dramatised'), dict(mouth='o', brow=.5), ('hold', 'down'))
    talk('n060', 'bartender', 'flat/jl_ballroom', (1100, 700), -.3, ('THE BARTENDER', 'Dramatised'), dict(mouth='smirk', brow=-.2), ('present', 'down'), evs=[E(.6, lambda c, s: c.drawRect(skia.Rect(1500 - 80 * K(s, 0, .4), 1100, 1560, 1140), skia.Paint(Color=skia.Color(255, 200, 90, 255))), 'pop')])
    scene('n061', 'flat/jl_fbi', [E(1.0, lambda c, s: J2.mansion_photo(c, 700, 330, -5, 1.4 * ease_out(K(s, 0, .3))), 'pop'), E(3.0, lambda c, s: PB.jet(c, 1000, 380, .7 * ease_out(K(s, 0, .3)), -6), 'pop'),
                                  E(5.4, lambda c, s: (PB.painting(c, 1250, 340, .6 * ease_out(K(s, 0, .3)), -4), PB.painting(c, 1380, 440, .5 * ease_out(K(s, 0, .3)), 5)), 'pop'),
                                  tg('MANSIONS', 700, 560, 1.4), tg('PRIVATE JET', 1000, 560, 3.4), tg('MONET + VAN GOGH', 1330, 600, 5.8)], beats=[1.0, 3.0, 5.4], callback=True)
    scene('n062', 'flat/jl_sea', [tg('EQUANIMITY = CALM', 960, 360, 2.6, size=44)], amb=[('flatlife', dict(fn=lambda c, t: None))], cam=Cam(1.0, (700, 560)).pan(2.0, (1000, 600)).push(2.6, 1.2, (900, 640)).keys, beats=[.3, 2.6], sfx=[(.2, 'whoosh')])
    scene('n063', 'flat/living', [E(.3, lambda c, s: J.gift_box(c, 560, 960, 1.0, '#C8102E', K(s, 0, .8)), 'pop'), E(1.5, lambda c, s: PB.painting(c, 560, 600, .6, -3), 'pop'),
                                  E(2.8, lambda c, s: (J.gift_box(c, 960, 960, 1.0, '#1E5AA8', K(s, 0, .8)), PB.painting(c, 960, 600, .6, 3)), 'pop'),
                                  E(4.6, lambda c, s: (J.gift_box(c, 1360, 960, 1.0, '#FCA311', K(s, 0, .8)), J.gold_statuette(c, 1360, 800, 1.1)), 'pop'),
                                  tg('PICASSO', 560, 420, 1.8, size=34), tg('BASQUIAT', 960, 420, 3.1, size=34), tg('AN OSCAR', 1360, 420, 4.9, size=34)], beats=[.3, 2.8, 4.6])
    scene('n064', 'flat/jl_fbi', [E(.3, lambda c, s: J.evidence_cart(c, lerp(1700, 1100, ease_out(K(s, 0, .7))), 990, 1.2), 'whoosh'), tg('HANDED OVER', 1100, 560, 1.8)], beats=[.3, 1.8])
    scene('n065', 'flat/jl_fbi', [E(.4, lambda c, s: J.jewelry_case(c, 800, 960, 1.1, K(s, 0, .6), s), 'pop'), E(1.6, lambda c, s: PP.price_tag(c, 1220, 560, -8, '$0', '$8M') if False else None, None),
                                  CNT(1260, 560, 0, 8, (1080, 500, 1440, 620), 1.8, suffix=' MILLION', size=56, dur=1.4), E(4.2, lambda c, s: J.jewelry_case(c, lerp(800, 1700, ease_out(K(s, 0, .8))), 960, 1.1, 1, s), 'whoosh')], beats=[.4, 1.8, 4.2])
    scene('n066', 'flat/jl_studio', [E(.3, lambda c, s: J.film_reel(c, lerp(-200, 560, ease_out(K(s, 0, .7))), 800, .7, spin=s * .6), 'whoosh'), E(2.8, lambda c, s: J.red_granite_logo(c, 960, 330, .7 * ease_out(K(s, 0, .4))), 'pop')], callback=True, beats=[.3, 2.8])
    stage('n067', 'framed', [E(.2, lambda c, s: J2.family_tree(c, 960, 540, K(s, 0, 2.4), K(s, 3.4, 1.8)), 'pop')], hs=[TG('PROSECUTORS SAY', 1540, 220, .6, size=38)], beats=[.2, 3.4])
    talk('n068', 'analyst', 'flat/jl_fbi', (900, 600), .3, None, dict(mouth='o', brow=.5), ('down', 'hold'))
    talk('n069', 'agent', 'flat/jl_fbi', (1100, 600), -.3, None, dict(mouth='flat', brow=-.3), ('point', 'down'), evs=[E(.8, lambda c, s: J.film_reel(c, 1500, 1000, .3), 'pop')])
    scene('n070', 'flat/jl_fbi', [E(.3, lambda c, s: c.drawLine(1050, 330, 1050 + 900 * ease_out(K(s, 0, 1.4)), 330, skia.Paint(Color=skia.Color(224, 89, 42), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8)), 'whoosh'), tg('THE LAST PLACE ANYONE EXPECTED', 1500, 600, 3.0, size=34)], beats=[.3, 3.0])

    # ================================================================= TWIST - The Gift
    chapter('chapter:3', 3, 'x', shots.wide('flat/jl_fbi'), zoom=(1.0, 1.0)) if False else None
    S_tw = lambda: None
    scene('n071', 'flat/jl_fbi', [E(0, lambda c, s: (dim(c, 120), A.newspaper(c, 960, 540, s, 'THE WALL STREET JOURNAL', 'MONEY TRAIL LEADS TO', 'PM\'S ACCOUNT')), 'whoosh')], hs=[DT('JUL 2015', .3)], beats=[.3])
    scene('n072', 'flat/jl_fbi', [E(.3, lambda c, s: (dim(c, 90), PP.bank_statement(c, 960, 560, -2)), 'paper'), CNT(1200, 620, 0, 681, (1020, 570, 1380, 670), 2.4, loss=True, suffix=' MILLION', size=52, dur=1.6)], beats=[.3, 2.4])
    card('n073', 'monitor', ['Prime', 'Minister', 'of', 'Malaysia.'], None, evs=[E(3.0, lambda c, s: None, 'boom')], hs=[LT('NAJIB RAZAK', 'Prime Minister of Malaysia', 3.0)])
    scene('n074', 'flat/jl_klcourt', [E(.4, lambda c, s: J.gift_box(c, 960, 960, 1.2, '#C8102E', K(s, 0, .8)), 'pop'), E(3.2, lambda c, s: J.gift_box(c, 1500 - 400 * ease_out(K(s, 0, .6)), 960, .6, '#C8102E', 1), 'whoosh'), tg('A GIFT', 960, 540, 1.0), tg('MOST SENT BACK', 1300, 640, 3.6)], beats=[.4, 3.2])
    scene('n075', 'flat/jl_klcourt', [], back=[act('reporter', 640, 1000, .9, face=.4, arms=('hold', 'point'), mouth='o', rim=DR)], hs=[LT('THE REPORTER', 'Dramatised', .3)], beats=[.3])
    scene('n076', 'flat/jl_klcourt', [], back=[act('spokesman', 1200, 1000, .95, face=-.3, arms=('present', 'down'), mouth='flat', rim=DR)], hs=[LT('THE SPOKESMAN', 'Dramatised', .2)], beats=[.2])
    scene('n077', 'flat/jl_fbi', [E(.4, lambda c, s: PP.contract(c, 960, 620, -3), 'paper'), STAMP('CLOSED', 960, 600, 1.4, size=100)], beats=[.4, 1.4], shake=A.stamp_shake(1.4))
    scene('n078', 'flat/jl_fbi', [E(.3, lambda c, s: PP.contract(c, lerp(2100, 960, ease_out(K(s, 0, .6))), 620, -3), 'paper'), tg('FBI', 1400, 400, 1.6)], beats=[.3, 1.6])

    # ================================================================= CH4 - Nobody Can Find Him
    chapter('chapter:4', 4, 'Nobody Can Find Him', shots.wide('flat/jl_doj', t0=at('chapter:4')), zoom=(1.0, 1.04))
    scene('n079', 'flat/jl_goldman', [E(0, lambda c, s: (J.world_map(c, [('kuala_lumpur', 'new_york')], K(s, .2, 2.0), [('new_york', 'NEW YORK', None)], s)), 'paper'), tg('IN US DOLLARS', 520, 520, 6.0)], beats=[.2, 3.0, 6.0])
    card('n080', 'cork', ['America\'s', 'case.'], None, evs=[STAMP('US', 1500, 820, 1.4, size=90)])
    scene('n081', 'flat/jl_doj', [E(.8, lambda c, s: PP.contract(c, 960, 760 - 200 * (1 - ease_out(K(s, 0, .4))), 3), 'stamp')], hs=[DT('2016', .2)], cam=Cam(1.0, (960, 560)).push(2.4, 1.3, (960, 720)).keys, beats=[.8, 3.6])
    scene('n082', 'flat/jl_fbi', [E(.4, lambda c, s: (J2.mansion_photo(c, 700, 330, -5, 1.4), J.evidence_tag(c, 700, 330, 8, 'SEIZED')), 'stamp'), E(2.0, lambda c, s: (PB.painting(c, 1000, 340, .6, -4), J.evidence_tag(c, 1000, 340, -6, 'SEIZED')), 'stamp'),
                                  E(3.2, lambda c, s: (PB.jet(c, 1250, 360, .6, -6), J.evidence_tag(c, 1250, 360, 6, 'SEIZED')), 'stamp'), E(4.4, lambda c, s: (J.film_reel(c, 1400, 480, .3), J.evidence_tag(c, 1400, 480, -4, 'SEIZED')), 'stamp')], callback=True, beats=[.4, 2.0, 3.2, 4.4])
    scene('n083', 'flat/jl_studio', [E(.6, lambda c, s: PP.bank_check(c, lerp(300, 960, ease_out(K(s, 0, .6))), 760, -3), 'paper'), CNT(960, 780, 0, 60, (760, 720, 1160, 830), 1.4, suffix=' MILLION', size=50, dur=1.4), tg('NO ADMISSION', 960, 560, 3.6)], hs=[DT('2018')], beats=[.6, 1.4, 3.6])
    scene('n084', 'flat/jl_bali', [], hs=[DT('FEB 2018'), PT('Bali', 'Indonesia', .6)], cam=Cam(1.0, (960, 560)).push(2.6, 1.25, (1100, 700)).keys, beats=[.3, 1.8], callback=True, sfx=[(.2, 'amb:harbor')])
    card('n085', 'blur', ['bad', 'name.'], 'flat/jl_bali', evs=[E(1.2, lambda c, s: J2.police_tape(c, 300, 300 + 400 * ease_out(K(s, 0, .6)), 1700, 700 - 100 * ease_out(K(s, 0, .6)), s), 'whoosh')])
    scene('n086', 'flat/jl_bali', [E(.6, lambda c, s: PP.price_tag(c, 1000, 380, -6, '$250M', '$126M'), 'pop'), tg('ABOUT HALF PRICE', 1000, 600, 4.6, size=44)], beats=[.6, 3.0, 4.6], callback=True)
    scene('n087', 'flat/jl_polling', [E(.4, lambda c, s: J.ballot_box(c, 1100, 1000, 1.2), 'pop'), E(4.0, lambda c, s: J2.results_board(c, 960, 520, K(s, .6, 1.4)), 'pop')], hs=[DT('MAY 2018', .2)], beats=[.4, 4.0])
    scene('n088', 'flat/jl_raid', [E(.4, lambda c, s: J.handbag_row(c, 140, 330, int(1 + K(s, 0, 1.4) * 5), 230, 1.0), 'pop'), E(2.4, lambda c, s: [J.jewelry_case(c, 700 + 300 * i, 960, .7, 1, s) for i in range(2)], 'pop'),
                                  E(4.6, lambda c, s: Wd.cash_stack(c, 1100, 980, 12, 1.5), 'cash')], beats=[.4, 2.4, 4.6])
    talk('n089', 'mypolice', 'flat/jl_raid', (800, 600), .3, ('THE OFFICER', 'Dramatised'), dict(mouth='o', brow=.4), ('hold', 'down'), hat=False) if False else talk('n089', 'mypolice', 'flat/jl_raid', (800, 600), .3, ('THE OFFICER', 'Dramatised'), dict(mouth='o', brow=.4), ('hold', 'down'))
    talk('n090', 'mypolice', 'flat/jl_raid', (1100, 600), -.3, None, dict(mouth='flat', eyes='half'), ('down', 'hold'), evs=[E(.1, lambda c, s: [J.handbag(c, 1500 + 120 * i, 1100, 1.0) for i in range(3)], None)])
    scene('n091', 'flat/jl_fbi', [E(.3, lambda c, s: PP.contract(c, 960, 640, -2), 'stamp'), E(5.0, lambda c, s: c.drawRect(skia.Rect(1400, 600, 1700, 900), skia.Paint(Color=skia.Color(30, 30, 40, 150))), 'whoosh'), tg('PASSPORT GONE', 1550, 580, 5.4, size=36)],
          hs=[DT('NOV 2018', .2)], beats=[.3, 5.0], callback=True)
    scene('n092', 'flat/jl_fbi', [E(.3, lambda c, s: J.asset_list(c, 960, 560 + 40 * (1 - ease_out(K(s, 0, .5))), 2), 'paper'), tg('$700M+ ASSETS', 1400, 460, 3.0, size=44), tg('NO ADMISSION', 560, 760, 5.0, size=40)], hs=[DT('2019', .2)], beats=[.3, 3.0, 5.0])
    scene('n093', 'flat/jl_goldman', [E(.4, lambda c, s: PP.invoice(c, 960, 360 + 600 * ease_out(K(s, 0, 1.2)), 3), 'paper'), CNT(960, 700, 0, 2.9, (780, 650, 1140, 770), 3.2, loss=True, suffix=' BILLION', decimals=1, size=50, dur=1.6)], hs=[DT('2020', .2)], beats=[.4, 3.2])
    scene('n094', 'flat/jl_goldman', [STAMP('GUILTY PLEA', 960, 400, 1.2, size=80), E(3.2, lambda c, s: PP.invoice(c, 960, 700, -3), 'paper'), CNT(960, 780, 0, 3.9, (780, 730, 1140, 850), 3.8, loss=True, suffix=' BILLION', decimals=1, size=48, dur=1.4)], beats=[1.2, 3.2], shake=A.stamp_shake(1.2))
    talk('n095', 'banker', 'flat/jl_goldman', (800, 600), .3, None, dict(mouth='flat', brow=.2), ('hold', 'down'), evs=[E(.2, lambda c, s: PP.bank_check(c, 1500, 1000, -4), 'paper')])
    talk('n096', 'investor', 'flat/jl_goldman', (1100, 600), -.3, None, dict(mouth='smirk', brow=-.3), ('point', 'down'), evs=[E(.6, lambda c, s: J.shredder(c, 1500, 1200, 1.2, K(s, 0, 1.4)), 'whoosh')])
    scene('n097', 'flat/jl_cell', [E(.4, lambda c, s: J2.cell_door(c, 460, 780, 1.2, K(s, 0, .6), '10 YRS', 'ROGER NG'), 'boom'), E(2.8, lambda c, s: J2.cell_door(c, 1460, 780, 1.2, K(s, 0, .6), '2 YRS', 'TIM LEISSNER'), 'boom')], beats=[.4, 2.8])
    scene('n098', 'flat/capitol', [], back=[act('pras', 960, 1000, .95, face=-.3, arms=('down', 'down'), mouth='flat', rim=DR)], hs=[LT('PRAS MICHEL', 'rapper, Fugees - convicted', .6), DT('NOV 2025', 3.8)], beats=[.6, 3.8])
    scene('n099', 'flat/jl_court', [E(.6, lambda c, s: J2.gavel(c, 600, 960, 1.4, K(s, 0, .3)), 'stamp')], back=[act('najib', 1500, 1060, .95, face=.3, arms=('down', 'down'), mouth='flat', rim='#FFC06A')], hs=[DT('DEC 2025', .2), LT('NAJIB RAZAK', 'ex-Prime Minister, convicted', 1.2)], beats=[.6, 1.2])
    scene('n100', 'flat/jl_court', [E(.4, lambda c, s: PP.final_notice(c, lerp(300, 960, ease_out(K(s, 0, .5))), 620, -3), 'paper'), CNT(1180, 700, 0, 2.8, (980, 640, 1380, 760), 2.2, loss=True, suffix=' BILLION', decimals=1, size=50, dur=1.6), tg('15 MORE YEARS', 960, 340, 1.0, size=44)], beats=[.4, 2.2])
    stage('n101', 'framed', [E(.2, lambda c, s: J2.prison_calendar(c, 960, 540, K(s, 0, .8), K(s, 2.0, 1.4)), 'pop')], beats=[.2, 2.0])
    scene('n102', 'flat/kitchen', [E(.4, lambda c, s: [J.bond_1mdb(c, 560 + 400 * i, 560, 3 * (i - 1), '$1.75 BILLION', due=s > 2.4 + i * .8) for i in range(3)], 'paper'), STAMP('DUE', 960, 700, 2.4, size=70)], back=[act('saver', 1500, 1000, .8, face=-.3, arms=('down', 'hold'), rim=DR, mouth='flat')], beats=[.4, 2.4, 3.2, 4.0], callback=True)
    scene('n103', 'flat/kitchen', [E(.3, lambda c, s: PP.invoice(c, lerp(700, 1000, ease_out(K(s, 0, 1.4))), 600, 3), 'paper'), E(3.6, lambda c, s: J2.k401(c, 1360, 560, 3, 1, K(s, .4, 1.2)), 'paper'), tg('GOLDMAN SHAREHOLDERS', 700, 280, 1.8, size=34)], beats=[.3, 3.6])
    talk('n104', 'saver', 'flat/kitchen', (900, 600), .3, ('THE SAVER', 'Dramatised'), dict(mouth='o', brow=.7, eyes='wide'), ('hold', 'shrug'), rim=DR)
    talk('n105', 'analyst', 'flat/kitchen', (1100, 600), -.3, None, dict(mouth='smirk', brow=-.2), ('down', 'hold'), rim=DR, evs=[E(.6, lambda c, s: J.my_flag and (c.drawCircle(1500, 1100, 14, skia.Paint(Color=skia.Color(252, 163, 17, 255), AntiAlias=True))), 'coin')])
    card('n106', 'board', ['Except', 'one', 'guy.'], None, evs=[E(.4, lambda c, s: [J2.silhouette(c, 520 + 220 * i, 900, .5, lit=1, hold=True) for i in range(5) if i != 3], 'pop')])

    # ================================================================= END - callback ending
    card('n107', 'cork', ['a', 'movie,', 'a', 'yacht,'], None, evs=[E(.4, lambda c, s: J.blueprint(c, 960, 800, -2, 1.0, K(s, 3.6, 2.0)), 'paper')])
    scene('n108', 'flat/jl_premiere', [E(.3, lambda c, s: (c.save(), c.translate(330, 680), c.scale(.8, .8), J.wanted_poster(c, 0, 0, -3, math.sin(s * 3)), c.restore()), 'paper')], callback=True, beats=[.3])
    scene('n109', 'flat/jl_fbi', [E(0, lambda c, s: (J.world_map(c, [], 0, [('shanghai', 'SHANGHAI', 'china'), ('macau', 'MACAU', 'china')], s, ['shanghai', 'macau'])), 'paper'), STAMP('DENIED', 960, 540, 3.6, size=100, col=GOLD)], beats=[.3, 3.6], shake=A.stamp_shake(3.6))
    scene('n110', 'flat/jl_fbi', [E(.3, lambda c, s: (dim(c, 100), J.pardon_form(c, lerp(2200, 960, ease_out(K(s, 0, .6))), 560, -2, s)), 'paper')], hs=[DT('NOV 2026', 2.6)], beats=[.3, 2.6])
    scene('n111', 'flat/jl_fund', [E(.3, lambda c, s: dim(c, int(120 * K(s, 0, .6))), None), tg('DENIES WRONGDOING', 960, 820, 1.0, size=44)], back=[], beats=[.3, 1.0])
    scene('n112', 'flat/jl_court', [E(.3, lambda c, s: (c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(8, 10, 20, 255))), J2.reel_last_frame(c, 260, 120, 1660, 940, K(s, 1.4, 1.6))), 'boom')], callback=True, beats=[.3, 1.4])
    card('n113', 'black', ['never', 'spent', 'a', 'day', 'in', 'court.'], None, evs=[E(.2, lambda c, s: J.film_reel(c, 1560, 800, .4), None)])
    # outro + end screen (style A "The Coin", LOCKED)
    S.append(dict(name='outro', dur=tl.dur('outro', 'endscreen'), draw=shots.wide('flat/jl_kl', t0=at('outro'), overlay=lambda c, t: dim(c, 120)), zoom=(1.08, 1.08), sfx=[(.3, 'pop')], beats=[1.0, 2.0]))
    import importlib.util as _ilu; _sp = _ilu.spec_from_file_location('channel_end_screens', HERE.parents[1] / 'branding' / 'end_screens.py')
    CH_ES = _ilu.module_from_spec(_sp); sys.path.insert(0, str(HERE.parents[1] / 'branding')); _sp.loader.exec_module(CH_ES)
    S.append(dict(name='endscreen', dur=tl.dur('endscreen', 'end'), draw=lambda c, t: CH_ES.draw_a(c, t), zoom=(1, 1), beats=[3.0, 6.0]))
    return S
