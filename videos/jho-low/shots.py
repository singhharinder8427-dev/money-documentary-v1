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
from engine.kit import ease, ease_out, K, lerp, back
from detailed import R as _R                 # flat-vector renderer (vehicles from the flat library)
import jl_sets, jl_props as J, jl_props2 as J2          # flat/jl_* sets register on import
from engine.core import GOLD, GOLD_DEEP, RIM_WARM  # theme colours (owner, 4 Dec 2026)
# Layout-probe findings that are the design, not a mistake (make_video.py qa skips them; each needs a reason)
QA_OK = {'n052': ['CUT AT EDGE'],      # the money pipe enters from off-screen on purpose
         'n079': ['CUT AT EDGE'],      # full-bleed world map behind the route
         'n085': ['CUT AT EDGE'],      # police tape runs across the whole frame
         'n015': ['PROPS OVERLAP'],    # the bet chips are pushed onto the chip tower
         'n063': ['PROPS OVERLAP']}    # each gift (painting, Oscar) rises out of its gift box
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

def E(at, fn, sfx=None, end=None, enter='rise'):
    """Event: appears `at` s into the (estimated) line; fn(c, s) with s = seconds since; end = it leaves (with an exit move).
    enter (owner note 6, 4 Dec 2026 - nothing just switches on): 'rise' = rises 50 px + fades in with ease-out over 0.38 s (default),
    'fade' = light change only (full-frame dims / washes), None = the drawing animates itself (tags, counters, stamps, slides)."""
    try: fn.enter = enter
    except AttributeError: pass
    return (at, fn, sfx, end)
XO = .32                                                            # exit move length (s)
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
                if s < 0 or (e_ is not None and t >= e_ * k + XO): continue
                xo = ease((t - e_ * k) / XO) if e_ is not None and t >= e_ * k else 0.0   # exit: sinks + fades (no hard switch-off)
                mode = getattr(fn, 'enter', 'rise'); ki = 1.0 if mode is None else ease_out(K(s, 0, .38))
                if ki >= 1 and not xo: fn(c, s); continue
                c.saveLayerAlpha(None, int(255 * ki * (1 - xo)))
                if mode == 'rise' or xo: c.translate(0, 50 * (1 - ki) + 60 * xo)
                fn(c, s); c.restore()
        return ov, [round(a_ * k, 2) for a_, _, _, _ in evs if a_ > 0], [(round(a_ * k, 2), x) for a_, _, x, _ in evs if x]
    def hudf(lid, hs, d=None, est=None):
        d = d or D(lid); k = d / (est or EST.get(lid, d))
        def h(c, t):
            for a_, fn, _, e_ in hs:
                s = t - a_ * k
                if s >= 0 and (e_ is None or t < e_ * k): fn(c, s)
        return h, [round(a_ * k, 2) for a_, _, _, _ in hs if a_ > .3]
    def rel(lid, first): return tl.start(lid) - at(first)       # real seconds of a line inside a multi-line shot
    def both(*fs): return lambda c, t: [f(c, t) for f in fs if f]
    def dim(c, a=110): c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(11, 18, 48, a)))
    TAGGED = {}                                                         # name -> last time its lower-third showed (LT rule: again after > 60 s)
    DT = lambda s_, at_=.15: Hd(at_, lambda c, s: Wd.date_tag(c, s_, s / .4))
    def LT(name, role, at_=.3, lid=None, x=80):
        if lid: TAGGED[name] = at(lid)
        return Hd(at_, lambda c, s: Wd.lower_third(c, name, role, s / .5, x=x))
    PT = lambda place, sub=None, at_=.2: Hd(at_, lambda c, s: Wd.place_tag(c, place, s / .4, sub))
    TG = lambda s_, x, y, at_, hang=None, rot=-6, size=40: Hd(at_, lambda c, s: Wd.tag(c, s_, x, y, s / .4, rot=rot, hang=hang, size=size))
    def tg(s_, x, y, at_, hang=None, rot=-6, size=40, sfx='flick'): return E(at_, lambda c, s: Wd.tag(c, s_, x, y, s / .4, rot=rot, hang=hang, size=size), sfx, enter=None)   # tag that lives in the world (on a prop); swings in by itself
    def CNT(x, y, v0, v1, box, at_, loss=False, suffix='', decimals=0, unit='$', size=64, dur=1.6, sfx='tick'):
        return E(at_, lambda c, s: Wd.counter(c, x, y, v0, v1, K(s, 0, dur), unit=unit, loss=loss, size=size, panel=False, suffix=suffix, decimals=decimals, box=box), sfx, enter=None)
    def STAMP(txt, x, y, at_, rot=-8, size=90, col=GOLD): return E(at_, lambda c, s: Wd.stamp(c, txt, x, y, s, color=col, rot=rot, size=size), 'stamp', enter=None)
    def PR(fn, at_, sfx='paper', end=None, **kw): return E(at_, lambda c, s: fn(c, s), sfx, end)   # generic prop event: fn(c, s)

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
              sfx=(), shake=None, beats=(), name=None, sepia=False, callback=False, subject=None, cfloat=0, calm=False, span=None, trans='auto', through_pt=None):
        """calm=True: information shot - the room goes soft behind it (owner note 4). span=(f0, f1): this picture covers only that part
        of the line (event times are then seconds inside the part). trans = an explicit transition in (else the budgeted auto pick)."""
        if span:
            dfull = D(lid); d = dfull * (span[1] - span[0]); est = d; tz = at(lid) + dfull * span[0]
        else: d = D(lid); est = None; tz = at(lid)
        ov, bt, sx = seq(lid, evs, d, est=est); h, hb = hudf(lid, hs, d, est=est)
        extra = fillb(d, bt + hb + list(beats)); beats = list(beats) + extra
        if extra and not cam: cam = Cam(1.0, (960, 540)).hold(.01); [cam.push(m, 1.0 + .04 * (i + 1), focus) for i, m in enumerate(extra)]; cam = cam.keys
        w = shots.wide(set_name, back, front, overlay=ov, t0=tz, amb=amb, near=near, fore=fore, depth=depth, rack=rack, subject=subject, calm=calm)
        if sepia: w = shots.sepia(w)
        kw = dict(name=name or (lid if not span or span[0] == 0 else f'{lid}_b'), dur=d, draw=w, zoom=zoom, focus=focus, hud=h, beats=sorted(set(bt + hb + list(beats))), sfx=sx + list(sfx))
        if cam: kw['cam'] = cam
        if cfloat: kw['cam_float'] = cfloat
        if shake: kw['shake'] = shake
        if callback: kw['callback'] = True
        if trans != 'auto': kw['trans'] = trans
        if through_pt: kw['through_pt'] = through_pt
        S.append(kw)
    def drift_cam(d, beats, pts=None):
        """Camera for stage / card shots (owner note 6: no fixed frame while elements switch on): a slow push from the start, then a
        re-frame onto each new element (pts[i] = where it is, else alternating left / right drifts) so every beat is a camera move."""
        cm = Cam(1.0, (960, 540)); bs = sorted(b for b in beats if .4 < b < d - .3)
        for i, b in enumerate(bs):
            at_ = pts[i] if pts and i < len(pts) else (960 + (70 if i % 2 else -70), 540 + (20 if i % 3 == 1 else -10))
            cm.push(b + .45, 1.06 + .04 * min(i, 3), at_, .9)
        if not bs: cm.push(d * .9, 1.07, (960, 540), d * .8)
        return cm.keys
    def stage(lid, st, evs=(), hs=(), set_name=None, zoom=(1.0, 1.04), sfx=(), shake=None, beats=(), through=None, pts=None):
        """Graphic beats drawn on a plain stage: st = 'framed' | 'black'-free stage name from engine/stages.py (needs set_name for 'blur')."""
        d = tl.dur(lid, nxt(through or lid)); ov, bt, sx = seq(lid, evs, d, est=sum(EST[x] for x in order[order.index(lid):order.index(through or lid) + 1])); h, hb = hudf(lid, hs, d, est=sum(EST[x] for x in order[order.index(lid):order.index(through or lid) + 1])); beats = list(beats) + fillb(d, bt + hb + list(beats))
        w = shots.plain(ov, stage=None if st == 'framed' else st, set_name=set_name, framed=(st == 'framed'))
        allb = sorted(set(bt + hb + list(beats)))
        kw = dict(name=lid, dur=d, draw=w, zoom=zoom, hud=h, beats=allb, sfx=sx + list(sfx), cam=drift_cam(d, allb, pts))
        if shake: kw['shake'] = shake
        S.append(kw)
    def card(lid, st, gold, set_name=None, evs=(), hs=(), sfx=(), trans='auto'):
        d = D(lid); st_ = None if st == 'black' else st
        h, hb = hudf(lid, hs, d); ov, bt, sx = seq(lid, evs, d)
        base = shots.card('text', d, text=tl.by_id[lid]['text'], gold_words=gold, stage=st_, set_name=set_name)
        def draw(c, t): base(c, t); ov(c, t)
        draw.stage = base.stage
        bts = sorted(set([.3, d * .4, d * .75] + bt + hb))
        S.append(dict(name=lid, dur=d, draw=draw, hud=h, zoom=(1.0, 1.03), sfx=[(.2, 'type_key')] + sx + list(sfx), beats=bts,
                      cam=Cam(1.0, (960, 540)).push(d * .45, 1.05, (960, 520), d * .4).push(d * .95, 1.09, (960, 540), d * .45).keys, **({'trans': trans} if trans != 'auto' else {})))
    def dialogue(lids, set_name, cast, says, evs=(), hs=(), sfx=(), react=None, lexpr=None, two=None, trans='auto', rim=NR, callback=False):
        """Owner note 3 (4 Dec 2026): a conversation is ONE continuous shot in ONE shared set - both characters on screen, same room,
        same light. The camera opens on a wide two-shot, pushes in over the listener's shoulder onto whoever talks, and pans / tracks
        to the other speaker for the reply (shot / reverse-shot inside one space). No slide, swipe or wipe between speakers.
        The listener keeps reacting (turns to the speaker, nods, blinks, brow / mouth change). Name tags on first appearance and
        again when a character returns after more than 60 s.
        cast = {key: dict(who, x, y=1010, s=.95, face, pose, expr, lt=(name, role))}; says = [cast key per line in lids].
        Event and tag times are REAL seconds into the shot."""
        first, last = lids[0], lids[-1]; d = tl.dur(first, nxt(last)); t0 = at(first)
        A_ = {k: Actor(cf['who'], cf['x'], cf.get('y', 1010), cf.get('s', .95), face=cf.get('face', .3), rim=cf.get('rim', rim))
                 .pose(.1, cf.get('pose', ('down', 'down'))).expression(0, **cf.get('expr', {})) for k, cf in cast.items()}
        for k_, a_ in A_.items(): a_.listen_to(*[o for o2, o in A_.items() if o2 != k_])
        mid = two or (sum(a_.x for a_ in A_.values()) / len(A_), min(a_.y - 330 * a_.s for a_ in A_.values()))
        cm = Cam(1.0, mid); hl = list(hs); bt = []
        for i, lid in enumerate(lids):
            sp = says[i]; a_ = A_[sp]; say(a_, lid); st_ = tl.start(lid) - t0
            o = [A_[k] for k in A_ if k != sp][0]
            land = st_ + (.95 if i == 0 else .35)                                   # line 1: the two-shot sets the room first
            land = min(land, d - .5); cm.push(land, 1.40 if i % 2 == 0 else 1.34, (a_.x + .33 * (o.x - a_.x), a_.y - 380 * a_.s), .8 if i == 0 else .6); bt.append(round(land, 2))
            if lexpr and lid in lexpr: a_.expression(st_, **lexpr[lid])
            rx = (react or {}).get(lid, dict(brow=.4) if tl.by_id[lid]['text'].rstrip().endswith('?') else dict(brow=.2, mouth='flat'))
            rt = min(st_ + .45, d - .5); o.expression(rt, **rx); o.gesture_at(min(st_ + .8, d - .3), 'nod'); bt.append(round(rt, 2))
            cf = cast[sp]; nm = cf.get('lt')
            if nm and (nm[0] not in TAGGED or t0 + st_ - TAGGED[nm[0]] > 60):
                TAGGED[nm[0]] = t0 + st_; xx = 80 if a_.x < 960 else 1100
                hl.append(Hd(st_ + .25, lambda c, s, nm=nm, xx=xx: Wd.lower_third(c, nm[0], nm[1], min(s / .5, max(0.0, (3.6 - s) / .5)), x=xx), st_ + 3.85))   # tag slides out after 3.6 s (sheet check: two tags + bodies covered)
        ov, b2, sx = seq(first, evs, d, est=d); h, hb = hudf(first, hl, d, est=d)
        S.append(dict(name=first, dur=d, draw=shots.wide(set_name, list(A_.values()), overlay=ov, t0=t0, subject=mid), cam=cm.keys, hud=h,
                      beats=sorted(set(bt + b2 + hb)), sfx=sx + list(sfx), dialogue=True, **({'trans': trans} if trans != 'auto' else {}), **({'callback': True} if callback else {})))
    def chapter(marker, n, title, draw, **kw):
        d = tl.dur(marker, nxt_ev(marker))
        def hud(c, t): Wd.chapter_fade(c, n, title, t / d)
        S.append(dict(name=marker.replace(':', ''), dur=d, draw=draw, hud=hud, **kw))
    def mset(set_name, t0, **kw): return shots.wide(set_name, t0=t0, **kw)

    # ------------------------------------------------------------------ prop shorthands (centred or base-placed, drawn in world coordinates)
    # (owner note 1, 4 Dec 2026: the old `flash` helper - 4 white circles pulsing in the lower-left corner - is deleted; the premiere's
    #  camera flashes now come from the photographers in the set's press pen, jl_sets.L_premiere)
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
            x_ = dict(name=lid if i == 0 else f'{lid}_{i + 1}', dur=dd, draw=shots.wide(sn, kw.get('back', ()), kw.get('front', ()), overlay=ov, t0=t_, **{k: v for k, v in kw.items() if k in ('amb', 'fore')}), zoom=kw.get('zoom', (1.0, 1.07)), hud=h,
                      beats=sorted(set(bt + hb)) or [round(dd * .5, 2)], sfx=sx)
            for k in ('trans', 'through_pt', 'cam'):
                if k in kw: x_[k] = kw[k]
            S.append(x_); t_ += dd
    # n001  premiere night (2 places) - DEC 2013, flashes, marquee, then the New York skyline
    multi('n001', [(.5, 'flat/jl_premiere', [tg('WORLD PREMIERE', 960, 520, .9, size=36)], [DT('DEC 2013', .1), PT('New York', None, .5)],
                    dict(cam=Cam(1.0, (960, 600)).push(1.6, 1.12, (960, 430), 1.4).keys)),
                   (.5, 'flat/jl_goldman', [E(.25, lambda c, s: J.goldman_logo(c, 960, 340, back(K(s, 0, .5))), 'whoosh', enter=None), tg('WALL STREET', 960, 560, 1.0, size=36)], [],
                    dict(trans='flash', cam=Cam(1.08, (960, 520)).push(1.8, 1.0, (960, 540), 1.6).keys))])
    # n002  3 places (<3 s each): reel on the marquee -> a broker grabbing cash -> people who trust him
    multi('n002', [(.34, 'flat/jl_premiere', [E(.15, lambda c, s: J.film_reel(c, 1130, 640, .9 * back(K(s, 0, .45)), spin=s * .6, k=0), 'whoosh', enter=None), tg('THE MOVIE', 1130, 380, .9, hang=(1130, 520))], [],
                    dict(trans=('whip', -1), cam=Cam(1.0, (960, 560)).push(1.9, 1.3, (1130, 620), 1.5).keys)),
                   (.33, 'flat/trading', [E(.15, lambda c, s: J.film_reel(c, lerp(1130, 520, ease_out(K(s, 0, .7))), 620, .55, spin=s * .6, k=K(s, 0, 1.0)), 'paper', enter=None), E(.5, lambda c, s: Wd.cash_stack(c, 1290, 800 - 30 * ease_out(K(s, 0, .4)), 5, .7), 'cash', enter=None), tg('A BROKER GRABBING CASH', 1180, 320, .9, size=34)], [],
                    dict(back=[act('trader', 1180, 1010, .9, face=-.3, arms=('down', 'hold'), mouth='smirk', brow=-.3)], trans=('through', (1130, 640)), cam=Cam(1.0, (900, 560)).pan(1.9, (1060, 540), 1.6).keys)),
                   (.33, 'flat/street_day', [E(.15, lambda c, s: J.film_reel(c, lerp(-150, 420, ease_out(K(s, 0, .6))), 520, .5, spin=s * .5, k=K(s, 0, 1.0)), 'paper', enter=None), tg('PEOPLE WHO TRUST HIM', 1180, 300, .9, size=34)], [],
                    dict(trans=('objwipe', 1), cam=Cam(1.06, (1000, 540)).pan(1.9, (900, 560), 1.6).keys))])
    # n003  ticket + text card (blur stage on the premiere)
    card('n003', 'blur', ['stolen.'], 'flat/jl_premiere', evs=[], hs=[], trans=('wipe', 1))      # the gold wipe into the typed card (owner: keep, quality reference)
    # n004  card on phone stage, then KL
    card('n004', 'phone', ['country.'], None, trans=('whip', -1))
    # n005..n007  FBI agent + analyst, the red string, then the fund
    PS = lambda w=7: skia.Paint(Color=skia.Color(224, 89, 42), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    dialogue(['n005', 'n006', 'n007'], 'flat/jl_fbi',
             dict(agent=dict(who='agent', x=600, face=.35, pose=('hold', 'point'), expr=dict(mouth='flat', brow=-.2), lt=('THE AGENT', 'Dramatised')),
                  analyst=dict(who='analyst', x=1330, face=-.35, pose=('down', 'hold'), expr=dict(mouth='flat', brow=.2), lt=('THE ANALYST', 'Dramatised'))),
             ['agent', 'analyst', 'agent'],
             evs=[E(.6, lambda c, s: J.film_reel(c, 640, 330, .26 * back(K(s, 0, .35))), 'pop', enter=None),
                  E(1.2, lambda c, s: c.drawLine(640, 330, lerp(640, 1000, ease_out(K(s, 0, 1.3))), 330, PS(8)), 'whoosh', enter=None),
                  E(5.0, lambda c, s: (J.mdb_logo(c, 1080, 340, .9 * back(K(s, 0, .4))), J.my_flag(c, 1020, 420, 110)), 'pop', enter=None),
                  tg('A FUND IN MALAYSIA', 1000, 500, 5.6, size=36)],
             lexpr={'n006': dict(mouth='o', brow=.6)}, trans=('through', (940, 405)))
    # n008  vault opens -> empty -> counter
    scene('n008', 'flat/jl_fund', [E(0.4, lambda c, s: (c.drawRect(skia.Rect(700, 120, 1550, 700), skia.Paint(Color=skia.Color(0, 0, 0, int(110 * ease_out(K(s, 0, .8))))))), 'boom', enter='fade'),
                                   E(1.4, lambda c, s: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(840, 700, 1420, 780), 10, 10), skia.Paint(Color=skia.Color(11, 14, 28, 235))), None),
                                   CNT(1130, 740, 0, 4.5, (850, 706, 1410, 774), 1.6, loss=True, suffix=' BILLION', decimals=1, unit='$', size=60, dur=1.8)],
          hs=[TG('MISSING', 1500, 560, 3.4)], cam=Cam(1.0, (960, 540)).push(1.4, 1.25, (1130, 520)).keys, beats=[1.4, 3.4])
    # n009  two NFL stadiums fit in the missing-money outline
    def outline(c, s):
        k_ = ease_out(K(s, 0, .8)); p = skia.Paint(Color=skia.Color(243, 91, 4, 180), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8); p.setPathEffect(skia.DashPathEffect.Make([26, 16], -s * 60))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(960 - 760 * k_, 560 - 280 * k_, 960 + 760 * k_, 560 + 280 * k_), 30, 30), p)
    stage('n009', 'parchment', [E(0, outline, 'pop', enter=None), E(1.4, lambda c, s: J2.stadium(c, 640, lerp(300, 560, ease_out(K(s, 0, .4))), 1.1), 'boom', enter=None),
                                E(2.4, lambda c, s: J2.stadium(c, 1280, lerp(300, 560, ease_out(K(s, 0, .4))), 1.1), 'boom', enter=None), tg('2 NEW NFL STADIUMS', 960, 820, 3.2, size=40)],
          beats=[1.4, 2.4], pts=[(760, 540), (1160, 540), (960, 640)])
    # n010  kitchen: 401(k) statement, the saver
    SAVER = dict(x=620, y=1030, s=.95)                                  # SCALE_REFERENCE.md: kitchen table top at her hip, feet behind the table
    sv = act('saver', SAVER['x'], SAVER['y'], SAVER['s'], face=.35, arms=('hold', 'hold'), rim=DR, mouth='flat')
    def k401_small(c, s):                                               # real size on the table: ~ forearm long (0.16 x her height)
        c.save(); c.translate(lerp(980, 900, ease_out(K(s, 0, .5))), 858); c.scale(.13, .075); J2.k401(c, 0, 0, 0, 0, 0); c.restore()
    scene('n010', 'flat/kitchen', [E(.2, k401_small, 'paper', enter=None), tg('YOUR 401(k)', 900, 700, 1.0, size=36)], front=[sv], span=(0, .42), trans=('whip', 1), hs=[LT('THE SAVER', 'Dramatised', .3)],
          cam=Cam(1.0, (800, 640)).push(1.6, 1.45, (900, 800), 1.2).keys, beats=[.2, 1.0])
    scene('n010', 'flat/kitchen', [E(.1, lambda c, s: (c.save(), c.translate(1180, 510), c.scale(.76, .76), J2.k401(c, 0, 0, 3, K(s, .5, .6), 0), c.restore()), None, enter=None), tg('ONE OF THE BANKS', 1700, 700, .9, size=34)],
          span=(.42, 1), calm=True, trans=('through', (900, 858)), cam=Cam(1.0, (1180, 560)).push(2.0, 1.12, (1180, 520), 1.6).keys, beats=[.5, .9])

    # n011-n012  one man: silhouettes on ONE framed stage (two lines, one continuous graphic)
    def walker(x0, x1, x2, t_in, t_out, **kw):                          # a silhouette walks in (x0 -> x1), later walks out (-> x2)
        return lambda c, s: J2.silhouette(c, lerp(x0, x1, ease_out(K(s, 0, .7))) if s < t_out else lerp(x1, x2, ease(K(s, t_out, .7))), 960, 1.1, **{k: (v(s) if callable(v) else v) for k, v in kw.items()})
    scene('n011', 'flat/jl_doj', [E(.3, lambda c, s: J2.silhouette(c, 960, 960, 1.5, lit=0), 'pop'),
                                  E(2.0, walker(-200, 430, -260, 0, 3.0, lit=1, suit='#2E3A5A', cross=lambda s: K(s, .6, .4)), 'footstep', enter=None),
                                  E(3.4, walker(2120, 1490, 2180, 0, 1.6, lit=1, suit='#5A2E3A', skin='#D8A87E', cross=lambda s: K(s, .6, .4)), 'footstep', enter=None)],
          hs=[TG('NOT A BANKER', 430, 300, 2.4, size=34), TG('NOT A POLITICIAN', 1490, 300, 3.8, size=34)], calm=True,
          cam=Cam(1.06, (960, 560)).pan(2.3, (620, 580), .8).pan(3.7, (1300, 580), .8).pull(4.9, 1.0, (960, 560), .7).keys, beats=[.3, 2.0, 3.4])
    def lounge_table(c, x, base):                                      # low lounge table (n022): chips sit on it, not on the floor
        c.drawOval(skia.Rect(x - 300, base - 14, x + 300, base + 14), skia.Paint(AntiAlias=True, Color=skia.Color(5, 8, 26, 90), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
        for lx in (x - 240, x + 230): c.drawRect(skia.Rect(lx, base - 110, lx + 14, base), skia.Paint(AntiAlias=True, Color=skia.Color(58, 34, 18)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 280, base - 125, x + 280, base - 100), 8, 8), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, base - 125), (0, base - 100)], [skia.Color(138, 94, 58), skia.Color(90, 58, 36)])))
    def id_card(c, s):                                                  # his fund ID card: job title NONE (slides up onto his chest)
        c.save(); c.translate(960, 790 + 40 * (1 - ease_out(K(s, 0, .45)))); c.scale(1.0, 1.0); r_ = skia.RRect.MakeRectXY(skia.Rect(-56, -40, 56, 40), 6, 6)
        c.drawRRect(r_, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255))); c.drawRRect(r_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=skia.Color(24, 22, 27)))
        Wd.text(c, 'JOB TITLE', 0, -8, 20, '#6B7280', align='center'); Wd.text(c, 'NONE', 0, 26, 30, ORANGE, align='center'); c.restore()
    scene('n012', 'flat/jl_doj', [E(2.4, id_card, 'paper', enter='fade')], back=[act('jholow', 960, 1040, 1.0, face=0, arms=('down', 'down'), mouth='flat', rim=RIM_WARM)],
          hs=[LT('JHO LOW', 'Malaysian financier, accused', .6, lid='n012'), TG('NO OFFICIAL JOB', 1500, 380, 2.0, size=36)], calm=True,
          cam=Cam(1.0, (960, 560)).push(1.2, 1.28, (960, 600), 1.0).keys, beats=[.3, .6, 2.0, 2.4])
    card('n013', 'black', ['nobody', 'can', 'find', 'him.'], None, evs=[E(.2, lambda c, s: (c.save(), c.translate(1600, 830), c.scale(.55, .55), J.wanted_poster(c, 0, 0, -3, math.sin(s * 3)), c.restore()), 'paper')])
    # title card
    d = tl.dur('title', nxt_ev('title'))
    S.append(dict(name='title', dur=d, draw=shots.wide('flat/jl_kl', t0=at('title')), hud=lambda c, t: Wd.title_card(c, 'WHO IS JHO LOW?', t / d, 'JHO LOW?', None), zoom=(1.15, 1.0), sfx=[(0, 'logo')]))

    # ================================================================= CH1 - The Kid From Penang
    chapter('chapter:1', 1, 'The Kid From Penang', shots.wide('flat/jl_casino', t0=at('chapter:1')), zoom=(1.0, 1.04))
    scene('n014', 'flat/jl_casino', [E(.3, lambda c, s: [J.chip_stack(c, lerp(1500, 760 + 150 * i, ease_out(K(s, i * .25, .6))), 980, 9, '#C8102E') for i in range(3)], 'coin', enter=None)],
          amb=[('flatlife', dict(fn=lambda c, t: J2.whale_shadow(c, t, 330, 1.2)))], hs=[TG('WHALES', 960, 300, 2.0)], beats=[.3, 2.0], sfx=[(.3, 'amb:crowd')],
          cam=Cam(1.0, (960, 560)).push(2.2, 1.15, (1000, 760), 1.4).keys)
    jl_low_casino = act('jholow', 1500, 1040, 1.0, face=-.4, arms=('down', 'hold'), mouth='flat', rim=RIM_WARM)
    scene('n015', 'flat/jl_casino', [E(.1, lambda c, s: lounge_table(c, 960, 1005), None, enter=None), E(.2, lambda c, s: J.chip_tower(c, 960, 885, 1.0 + .1 * K(s, 0, 2)), 'coin'), E(2.0, lambda c, s: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(720, 560, 1200, 640), 10, 10), skia.Paint(Color=skia.Color(120, 90, 30, 255))), None),
                                    CNT(960, 600, 0, 87, (730, 566, 1190, 634), 2.0, loss=True, suffix=' MILLION', unit='$', size=60, dur=2.2),
                                    E(5.0, lambda c, s: [J.chip_stack(c, 1200 - 60 * K(s, 0, .6) * 4, 885, 8, '#C8102E', 1.0)], 'coin', enter=None)],
          hs=[LT('JHO LOW', 'Malaysian financier, accused', .4, lid='n015')], back=[jl_low_casino], cam=Cam(1.0, (960, 560)).push(2.0, 1.15, (960, 720)).keys, beats=[2.0, 5.0], calm=True)
    dialogue(['n016', 'n017'], 'flat/jl_casino',
             dict(pit=dict(who='pitboss', x=620, face=.35, pose=('hold', 'down'), expr=dict(mouth='flat', brow=.2), lt=('THE PIT BOSS', 'Dramatised'), rim=RIM_WARM),
                  dealer=dict(who='dealer', x=1320, face=-.35, pose=('down', 'present'), expr=dict(mouth='smirk', brow=-.2), lt=('THE DEALER', 'Dramatised'), rim=RIM_WARM)),
             ['pit', 'dealer'], evs=[E(.5, lambda c, s: J.chip_tower(c, 960, 890, .55), 'coin')], react={'n017': dict(mouth='o', brow=.5)})
    low = act('jholow', 960, 980, 1.05, face=.1, arms=('down', 'down'), mouth='smile', rim=RIM_WARM)
    scene('n018', 'flat/jl_casino', [], back=[low], cam=Cam(1.0, (960, 560)).push(1.0, 1.3, (960, 700)).keys, beats=[1.0, 2.3])
    # n019 Penang (day) - family car, modest money bag
    scene('n019', 'flat/jl_penang', [E(1.0, lambda c, s: J2.money_bag(c, lerp(2100, 1300, ease_out(K(s, 0, .6))), 1000, 1.0), 'coin'), tg('FAMILY MONEY', 1300, 740, 2.2)], hs=[DT('1980s PENANG')], depth=True, beats=[1.0, 2.2])
    # n020 passport (desk top-down, flat/jl_fbi desk used as wood desk) - UK stamp, US stamp
    scene('n020', 'flat/jl_fbi', [E(0.2, lambda c, s: (dim(c, 150), J2.passport(c, 960, 600, -4, K(s, 1.5, .4), K(s, 3.6, .4))), 'paper'), E(1.5, lambda c, s: None, 'stamp'), E(3.6, lambda c, s: None, 'stamp')],
          hs=[Hd(1.5, lambda c, s: Wd.date_tag(c, 'LONDON', min(s, 2.05 - s) / .4), 3.55), DT('PHILADELPHIA', 3.7)], beats=[1.5, 3.6])
    # n021 lounge: Low pays, guests look
    lw = act('jholow', 640, 1000, .95, face=.4, arms=('hold', 'present'), mouth='smile', rim=RIM_WARM)
    scene('n021', 'flat/jl_lounge', [E(.4, lambda c, s: (c.save(), c.translate(lerp(640, 1100, ease_out(K(s, 0, .6))), 760), c.drawRect(skia.Rect(-30, -15, 30, 15), skia.Paint(Color=skia.Color(127, 183, 126, 255))), c.restore()), 'pop')],
          back=[lw, act('worker', 1180, 990, .9, face=-.5, mouth='smile', rim=RIM_WARM), act('saver', 1500, 1000, .9, face=-.4, arms=('down', 'present'), mouth='smile', rim=RIM_WARM)], beats=[.4, 3.0, 4.6], cam=Cam(1.0, (800, 560)).push(3.0, 1.12, (1100, 600)).keys)
    scene('n022', 'flat/jl_lounge', [E(.2, lambda c, s: J.film_frame_border(c, 160, 60, 1760, 1020, int(230 * K(s, 0, .5))), 'whoosh'), E(.6, lambda c, s: lounge_table(c, 820, 1020), None, enter=None), E(1.0, lambda c, s: [J.chip_stack(c, 680 + 90 * i, 905, 6, ('#C8102E', '#1B1B22', '#F2E6D0', '#2E5AA8')[i]) for i in range(int(K(s, 0, 1.2) * 4))], 'coin')],
          callback=True, back=[lw], beats=[.2, 1.0])
    dialogue(['n023', 'n024'], 'flat/jl_lounge',
             dict(guest=dict(who='saver', x=620, face=.4, pose=('hold', 'down'), expr=dict(mouth='o', brow=.4), lt=('THE GUEST', 'Dramatised'), rim=RIM_WARM),
                  friend=dict(who='grad', x=1320, face=-.35, pose=('down', 'shrug'), expr=dict(mouth='smirk'), lt=('THE FRIEND', 'Dramatised'), rim=RIM_WARM)),
             ['guest', 'friend'], react={'n024': dict(mouth='o', brow=.6)})
    scene('n025', 'flat/open_house', [E(2.0, lambda c, s: (c.save(), c.translate(1500, 420), c.scale(ease_out(K(s, 0, .5)), ease_out(K(s, 0, .5))), c.drawRect(skia.Rect(-100, -130, 100, 130), skia.Paint(Color=skia.Color(120, 80, 40, 255))), c.drawRect(skia.Rect(-84, -114, 84, 114), skia.Paint(Color=skia.Color(226, 214, 190, 255))), c.drawOval(skia.Rect(-40, -80, 40, 0), skia.Paint(Color=skia.Color(60, 50, 60, 255))), c.drawRect(skia.Rect(-60, 0, 60, 110), skia.Paint(Color=skia.Color(30, 36, 60, 255))), c.restore()), 'pop'),
                                      tg('A POWERFUL FAMILY', 1500, 220, 3.0)],
          hs=[LT('THE FAMILY MEMBER', 'Dramatised', 1.0, x=1250)], back=[act('jholow', 700, 980, .95, face=.3, arms=('down', 'present'), mouth='smile', rim=DR), act('ceo', 980, 985, .95, face=-.4, arms=('present', 'down'), mouth='smile', rim=DR)], beats=[1.0, 2.0, 3.0])
    # n026 Najib at the podium: 2009
    nj = act('najib', 960, 1000, 1.0, face=0, arms=('present', 'down'), mouth='mid', rim=RIM_WARM, hat=True)
    scene('n026', 'flat/jl_kl', [E(3.0, lambda c, s: J.mdb_sign(c, 1500, 360, 1.0, K(s, 0, .6)), 'whoosh')], hs=[DT('2009'), LT('NAJIB RAZAK', 'Prime Minister of Malaysia, 2009-2018', .6)], back=[nj], beats=[.6, 3.0], callback=True)
    # n027 blueprint of plants + jobs
    scene('n027', 'flat/jl_fund', [E(.3, lambda c, s: J.blueprint(c, 960, 640, -2, ease_out(K(s, 0, 1.0)), 0), 'paper'), tg('POWER PLANTS', 640, 380, 1.4), tg('JOBS', 1280, 380, 2.4)], beats=[.3, 1.4, 2.4], cam=Cam(1.0, (960, 540)).push(1.0, 1.25, (960, 640)).keys, calm=True)
    # n028 big IOU, ordinary Malaysians grab a corner
    scene('n028', 'flat/jl_street_close', [E(.4, lambda c, s: J.big_iou(c, 960, lerp(1500, 270, ease_out(K(s, 0, .6))), 2), 'paper'), tg('EVERY TAXPAYER', 250, 470, 3.0)],
          back=[act('worker', 520, 1000, .8, face=.5, arms=('down', 'hold'), rim=DR), act('grad', 960, 1010, .8, face=0, arms=('hold', 'hold'), rim=DR), act('retiree', 1400, 1000, .8, face=-.5, arms=('hold', 'down'), rim=DR)], beats=[.4, 3.0])
    # n029 org chart: no Low, strings
    scene('n029', 'flat/jl_fund', [E(.2, lambda c, s: J2.org_chart(c, 960, 520, K(s, 0, 2.0), K(s, 3.2, 1.0)), 'pop', enter='fade')], hs=[TG('LOW: NO JOB TITLE', 1560, 900, 2.6, size=38)],
          calm=True, beats=[.2, 2.0, 2.6, 3.2], cam=Cam(1.0, (760, 400)).pan(2.0, (960, 560), 1.6).push(3.4, 1.18, (1300, 520), 1.0).keys)
    dialogue(['n030', 'n031', 'n032', 'n033'], 'flat/jl_fund',
             dict(banker=dict(who='banker', x=600, face=.35, pose=('hold', 'down'), expr=dict(mouth='flat', brow=.2), lt=('THE BANKER', 'Dramatised')),
                  clerk=dict(who='grad', x=1320, face=-.35, pose=('down', 'hold'), expr=dict(mouth='flat', eyes='half'), lt=('THE CLERK', 'Dramatised'))),
             ['banker', 'clerk', 'banker', 'clerk'],
             evs=[E(rel('n032', 'n030') + .8, lambda c, s: (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1490, 925, 1670, 945), 6, 6), skia.Paint(Color=skia.Color(120, 84, 52), AntiAlias=True)), c.drawRect(skia.Rect(1505, 945, 1520, 1030), skia.Paint(Color=skia.Color(92, 64, 40))), c.drawRect(skia.Rect(1640, 945, 1655, 1030), skia.Paint(Color=skia.Color(92, 64, 40))), A.phone_ring(c, 1580, 885, s, .6)), 'buzz', enter=None), tg("'JHO'", 1580, 760, rel('n033', 'n030') - .15, size=36)],   # the phone rings under "unofficially?", the caller ID lands on "Jho." 
             lexpr={'n032': dict(mouth='o', brow=.5), 'n033': dict(mouth='smirk', brow=-.3)})
    # n034 PetroSaudi, desert
    scene('n034', 'flat/jl_desert', [E(.3, lambda c, s: J.oil_rig(c, 1300, 900 + 300 * (1 - ease_out(K(s, 0, .8))), 1.2), 'whoosh'), E(2.2, lambda c, s: J.petrosaudi_sign(c, lerp(-200, 520, ease_out(K(s, 0, .5))), 520, 1.1), 'paper')], hs=[DT('2009')], beats=[.3, 2.2])
    scene('n035', 'flat/jl_desert', [E(.2, lambda c, s: J2.wire_check(c, lerp(300, 1000, ease_out(K(s, 0, .5))), 640, 0, 'PETROSAUDI', '', 'JOINT VENTURE'), 'paper'), CNT(1000, 675, 0, 1, (780, 620, 1220, 730), 1.0, suffix=' BILLION', unit='$', size=60, dur=1.2)],
          beats=[.2, 1.0], calm=True)
    scene('n036', 'flat/jl_desert', [E(.3, lambda c, s: J.money_pipe(c, 560, 700, 560 + 800 * ease_out(K(s, 0, 1.0)), 700, K(s, 0, 4)), 'cash'), E(2.2, lambda c, s: (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1040, 440, 1480, 560), 12, 12), skia.Paint(Color=skia.Color(11, 14, 28, 235), AntiAlias=True)), c.drawLine(1260, 560, 1360, 690, skia.Paint(Color=skia.Color(11, 14, 28, 235), StrokeWidth=6, AntiAlias=True))), None, enter='fade'), CNT(1260, 500, 0, 700, (1040, 440, 1480, 560), 2.4, loss=True, suffix=' MILLION', size=56, dur=1.4),
                                    tg('A COMPANY JHO LOW CONTROLLED', 1400, 860, 4.0, size=30)], beats=[.3, 2.4, 4.0], calm=True)
    card('n037', 'desk', ['Good', 'Star.'], None, evs=[E(.3, lambda c, s: J.shell_mailbox(c, 1580, 880, 1.0), 'pop')])
    card('n038', 'board', ['How', 'much', 'more'], None)

    # ================================================================= CH2 - Borrowed Billions
    chapter('chapter:2', 2, 'Borrowed Billions', shots.wide('flat/jl_goldman', t0=at('chapter:2')), zoom=(1.0, 1.04))
    card('n039', 'monitor', ['blinked.', 'bigger.'], None)
    scene('n040', 'flat/jl_goldman', [E(.5, lambda c, s: J.goldman_logo(c, 960, 340, 1.4 * ease_out(K(s, 0, .4))), 'pop')], hs=[LT('GOLDMAN SACHS', 'Wall Street bank', 1.0)], cam=Cam(1.0, (960, 540)).push(1.4, 1.14, (960, 470)).keys, beats=[.5, 1.0])
    scene('n041', 'flat/jl_fbi', [E(.4, lambda c, s: (J.bond_stack(c, 960, 900 - 60 * (1 - ease_out(K(s, 0, .3))), 8, '', False)), 'stamp'),
                                  CNT(960, 630, 0, 6.5, (760, 570, 1160, 680), 2.6, suffix=' BILLION', decimals=1, size=56, dur=1.6)], hs=[DT('2012-2013', .3)], shake=A.stamp_shake(.4), beats=[.4, 2.6], calm=True)
    def exchange(c, s):
        c.save(); [J2.iou_card(c, lerp(560, 1360, ease_out(K(s, 0, 1.2))), 460, 3)]; c.restore()
        if s > 2.4: Wd.cash_stack(c, lerp(1360, 560, ease_out(K(s, 2.4, 1.2))), 660, 4, 1.4)
        if s > 5.0: Wd.arrow(c, 1360, 840, 560, 840, K(s, 5.0, .6))
    stage('n042', 'blur', set_name='flat/jl_goldman', evs=[E(.3, exchange, 'paper'), tg('IOU', 1540, 250, .8, size=40), tg('CASH', 585, 480, 2.6, size=40), tg('WITH INTEREST', 960, 760, 5.2, size=36)], beats=[.3, 2.6, 5.2])
    scene('n043', 'flat/jl_fbi', [E(.3, lambda c, s: J2.wire_check(c, 960, lerp(1400, 600, ease_out(K(s, 0, .6))), 0, 'GOLDMAN SACHS', '$600 MILLION', 'FEES'), 'paper'), tg('FEES', 960, 420, 2.0)], hs=[], beats=[.3, 2.0], calm=True)
    dialogue(['n044', 'n045'], 'flat/jl_goldman',
             dict(inv=dict(who='investor', x=600, face=.35, pose=('present', 'hold'), expr=dict(mouth='o', brow=.5), lt=('THE INVESTOR', 'Dramatised')),
                  bank=dict(who='banker', x=1320, face=-.35, pose=('hold', 'hip'), expr=dict(mouth='smirk', brow=-.3), lt=('THE BANKER', 'Dramatised'))),
             ['inv', 'bank'], callback=True)
    scene('n046', 'flat/jl_goldman', [], back=[act('leissner', 700, 990, .95, face=.3, arms=('down', 'hold'), mouth='flat'), act('rogerng', 1250, 990, .95, face=-.3, arms=('down', 'down'), mouth='flat')],
          hs=[LT('TIM LEISSNER', 'ex-Goldman banker, pleaded guilty', .8), Hd(3.4, lambda c, s: Wd.lower_third(c, 'ROGER NG', 'ex-Goldman banker, convicted', s / .5, x=1100))], beats=[.8, 3.4])
    def onpaper(fn):                                                    # owner note 4: maps / diagrams drawn INTO the parchment sheet (fits its box 300,190-1620,880)
        def f(c, s): c.save(); c.clipRect(skia.Rect(310, 200, 1610, 870)); c.translate(192, 100); c.scale(.8, .8); fn(c, s); c.restore()   # sheet check: .64 made city labels unreadable
        return f
    stage('n047', 'parchment', [E(0, onpaper(lambda c, s: (J.world_map(c, [('new_york', 'kuala_lumpur')], K(s, .2, 2.0), [('kuala_lumpur', 'KUALA LUMPUR', 'malaysia', 'below')], s, bg=False), (J.world_map(c, [('new_york', 'abu_dhabi')], K(s, 2.2, 1.6), [('abu_dhabi', 'ABU DHABI', 'uae')], s, bg=False, land=False) if s > 2.2 else None))), 'paper', enter='fade')], beats=[.2, 2.2], pts=[(700, 520), (1250, 560)])
    scene('n048', 'flat/trading', [E(.3, lambda c, s: J.bank_tray(c, 960, 780, 1.4, K(s, 2.4, .6)), 'cash'), tg('MONEY LANDED', 960, 500, 1.0), E(2.6, lambda c, s: J.money_pipe(c, 1150, 800, 1150 + 500 * ease_out(K(s, 0, .8)), 800, K(s, 0, 4)), 'whoosh')], beats=[.3, 2.6])
    stage('n049', 'cork', [E(.3, lambda c, s: (J.name_plate(c, 600, 540, 1.1, 'AABAR INVESTMENTS', 0), J.name_plate(c, 1320, 540, 1.1, 'AABAR INVESTMENTS', K(s, 3.6, .8), 'NOT THE FUND')), 'paper'), tg('THE REAL ONE', 600, 720, .8, size=34), tg('THE LOOK-ALIKE', 1320, 720, 2.0, size=34)], beats=[.3, 2.0, 3.6])
    dialogue(['n050', 'n051'], 'flat/jl_fbi',
             dict(agent=dict(who='agent', x=600, face=.35, pose=('point', 'down'), expr=dict(mouth='flat', brow=-.2), lt=('THE AGENT', 'Dramatised')),
                  analyst=dict(who='analyst', x=1330, face=-.35, pose=('down', 'point'), expr=dict(mouth='o', brow=.5), lt=('THE ANALYST', 'Dramatised'))),
             ['analyst', 'agent'], callback=True)
    scene('n052', 'flat/jl_strip', [E(.3, lambda c, s: J.money_pipe(c, -100, 820, -100 + 1500 * ease_out(K(s, 0, 2.4)), 820, K(s, 0, 4)), 'cash'), tg('LAS VEGAS', 1400, 280, 3.0)], beats=[.3, 3.0], cam=Cam(1.0, (600, 560)).pan(3.0, (1300, 540)).keys)

    # ================================================================= CH3 - Party Money
    chapter('chapter:3', 3, 'Party Money', shots.wide('flat/jl_strip', t0=at('chapter:3')), zoom=(1.0, 1.04))
    card('n053', 'desk', ['spend', 'it.'], None, evs=[E(.3, lambda c, s: (c.save(), c.translate(370, 870), c.scale(.5, .5), J.bond_1mdb(c, 0, 0, 3, '$6.5 BILLION'), c.restore()), 'paper'), E(2.5, lambda c, s: (c.save(), c.translate(1610, 900 - 40 * K(s, 0, .5)), c.scale(.6, .6), J.party_invite(c, 0, 0), c.restore()), 'pop')])
    scene('n054', 'flat/jl_strip', [E(.1, lambda c, s: FL.life.vehicle(_R(c, 'vector'), lerp(-300, 2200, K(s, 0, 2.6)), 1000, 1.0), None, enter=None)], hs=[DT('NOV 2012'), PT('Las Vegas', 'The Palazzo', .6)], beats=[.3, 1.6], sfx=[(.2, 'car_pass')], cam=Cam(1.0, (960, 540)).push(2.5, 1.1, (960, 560)).keys)
    scene('n055', 'flat/jl_ballroom', [E(.3, lambda c, s: J2.banner(c, 960, 205, 880, 'HAPPY BIRTHDAY JHO', ease_out(K(s, 0, .6))), 'whoosh')], beats=[.3, 1.6])
    card('n056', 'blur', ['Britney', 'Spears'], 'flat/jl_ballroom', evs=[E(.2, lambda c, s: (J.cake(c, lerp(2200, 1560, ease_out(K(s, 0, .8))), 1000, .5, K(s, 2.0, .5), s), J2.silhouette(c, 1560, 1000 - 220 * ease_out(K(s, 2.1, .5)), .5, lit=0) if s > 2.1 else None), 'whoosh'), E(2.0, lambda c, s: None, 'pop')])
    scene('n057', 'flat/jl_ballroom', [E(.2, lambda c, s: J.film_reel(c, 960, 560, .8, spin=s * .6), 'whoosh'), E(2.6, lambda c, s: None, 'whoosh'),
                                       tg('A COUNTRY\'S MONEY', 960, 400, 4.6)], hs=[Hd(2.6, lambda c, s: J.film_frame_border(c, 160, 60, 1760, 1020, int(230 * K(s, 0, .5))))], callback=True, beats=[.2, 2.6, 4.6])
    scene('n058', 'flat/jl_ballroom', [E(1.2, lambda c, s: J2.silhouette(c, 640, 790, 1.0, lit=0), 'pop'), tg('KANYE WEST', 640, 290, 1.2, size=38), E(1.8, lambda c, s: J2.silhouette(c, 1000, 790, 1.0, lit=0), 'pop'), tg('JAMIE FOXX', 1000, 290, 1.8, size=38), E(3.0, lambda c, s: J2.silhouette(c, 1420, 800, .9, lit=0), 'pop'), tg('LEONARDO DICAPRIO', 1420, 330, 3.0, size=38)], amb=[('sweep', dict(rect=(300, 120, 1620, 700), period=3.0, a=44))], beats=[1.2, 1.8, 3.0])
    dialogue(['n059', 'n060'], 'flat/jl_ballroom',
             dict(guest=dict(who='saver', x=620, face=.4, pose=('hold', 'down'), expr=dict(mouth='o', brow=.5), lt=('THE GUEST', 'Dramatised'), rim=RIM_WARM),
                  bar=dict(who='bartender', x=1320, face=-.35, pose=('present', 'down'), expr=dict(mouth='smirk', brow=-.2), lt=('THE BARTENDER', 'Dramatised'), rim=RIM_WARM)),
             ['guest', 'bar'])
    scene('n061', 'flat/jl_fbi', [E(1.0, lambda c, s: J2.mansion_photo(c, 700, 330, -5, 1.4 * ease_out(K(s, 0, .3))), 'pop'), E(3.0, lambda c, s: PB.jet(c, 1000, 380, .7 * ease_out(K(s, 0, .3)), -6), 'pop'),
                                  E(5.4, lambda c, s: (PB.painting(c, 1230, 340, .5 * ease_out(K(s, 0, .3)), -4), PB.painting(c, 1520, 360, .5 * ease_out(K(s, 0, .3)), 5)), 'pop'),
                                  tg('MANSIONS', 700, 560, 1.4), tg('PRIVATE JET', 1000, 560, 3.4), tg('MONET + VAN GOGH', 1330, 600, 5.8)], beats=[1.0, 3.0, 5.4], callback=True, calm=True)
    scene('n062', 'flat/jl_sea', [tg('EQUANIMITY = CALM', 960, 360, 2.6, size=44)], amb=[('flatlife', dict(fn=lambda c, t: None))], cam=Cam(1.0, (700, 560)).pan(2.0, (1000, 600)).push(2.6, 1.2, (900, 640)).keys, beats=[.3, 2.6], sfx=[(.2, 'whoosh')])
    scene('n063', 'flat/living', [E(.3, lambda c, s: J.gift_box(c, 560, 900, 1.0, '#C8102E', K(s, 0, .8)), 'pop'), E(1.5, lambda c, s: PB.painting(c, 560, 540, .6, -3), 'pop'),
                                  E(2.8, lambda c, s: (J.gift_box(c, 960, 900, 1.0, '#1E5AA8', K(s, 0, .8)), PB.painting(c, 960, 540, .6, 3)), 'pop'),
                                  E(4.6, lambda c, s: (J.gift_box(c, 1360, 900, 1.0, GOLD, K(s, 0, .8)), J.gold_statuette(c, 1360, 740, 1.1)), 'pop'),
                                  tg('PICASSO', 560, 420, 1.8, size=34), tg('BASQUIAT', 960, 420, 3.1, size=34), tg('AN OSCAR', 1360, 420, 4.9, size=34)], beats=[.3, 2.8, 4.6])
    scene('n064', 'flat/jl_fbi', [E(.3, lambda c, s: J.evidence_cart(c, lerp(1700, 1100, ease_out(K(s, 0, .7))), 930, 1.2), 'whoosh'), tg('HANDED OVER', 1100, 500, 1.8)], beats=[.3, 1.8])
    scene('n065', 'flat/jl_fbi', [E(.4, lambda c, s: J.jewelry_case(c, 800, 900, 1.1, K(s, 0, .6), s), 'pop'),                                   CNT(800, 700, 0, 8, (600, 640, 1000, 760), 1.8, suffix=' MILLION', size=56, dur=1.4), E(4.2, lambda c, s: J.jewelry_case(c, lerp(800, 1420, ease_out(K(s, 0, .8))), 900, 1.1, 1, s), 'whoosh')], beats=[.4, 1.8, 4.2], calm=True)
    scene('n066', 'flat/jl_studio', [E(.3, lambda c, s: J.film_reel(c, lerp(-200, 560, ease_out(K(s, 0, .7))), 800, .7, spin=s * .6), 'whoosh'), E(2.8, lambda c, s: J.red_granite_logo(c, 960, 330, 1.0 * ease_out(K(s, 0, .4))), 'pop')], callback=True, beats=[.3, 2.8])
    stage('n067', 'parchment', [E(.2, lambda c, s: J2.family_tree(c, 960, 540, K(s, 0, 2.4), K(s, 3.4, 1.8)), 'pop', enter='fade')], hs=[TG('PROSECUTORS SAY', 1540, 220, .6, size=38)], beats=[.2, 3.4], pts=[(760, 540), (1160, 540)])
    dialogue(['n068', 'n069'], 'flat/jl_fbi',
             dict(agent=dict(who='agent', x=600, face=.35, pose=('point', 'down'), expr=dict(mouth='flat', brow=-.3), lt=('THE AGENT', 'Dramatised')),
                  analyst=dict(who='analyst', x=1330, face=-.35, pose=('down', 'hold'), expr=dict(mouth='o', brow=.5), lt=('THE ANALYST', 'Dramatised'))),
             ['analyst', 'agent'], evs=[E(rel('n069', 'n068') + .8, lambda c, s: J.film_reel(c, 960, 720, .3 * back(K(s, 0, .35)), spin=s * .5), 'pop', enter=None)])
    scene('n070', 'flat/jl_kl', [E(.3, lambda c, s: J.money_pipe(c, 300, 640, 300 + 1000 * ease_out(K(s, 0, 1.6)), 640, K(s, 0, 6)), 'cash'), E(1.8, lambda c, s: J2.money_bag(c, 1560, 760, 1.2 * ease_out(K(s, 0, .4))), 'pop'), tg('THE LAST PLACE ANYONE EXPECTED', 1380, 440, 3.0, size=34)], beats=[.3, 1.8, 3.0], calm=True)
    scene('n071', 'flat/street_day', [E(0, lambda c, s: (A.newspaper(c, 960, 540, s, 'THE WALL STREET JOURNAL', 'MONEY TRAIL LEADS TO', 'PM\'S ACCOUNT')), 'whoosh')], hs=[DT('JUL 2015', .3)], beats=[.3], calm=True)
    scene('n072', 'flat/jl_fund', [E(.3, lambda c, s: (J2.pm_statement(c, 960, 500, 0)), 'paper'), CNT(960, 720, 0, 681, (760, 650, 1160, 780), 2.4, loss=True, suffix=' MILLION', size=52, dur=1.6)], beats=[.3, 2.4], calm=True)
    card('n073', 'monitor', ['Prime', 'Minister', 'of', 'Malaysia.'], None, evs=[E(3.0, lambda c, s: None, 'boom')], hs=[LT('NAJIB RAZAK', 'Prime Minister of Malaysia', 3.0)])
    scene('n074', 'flat/jl_klcourt', [E(.4, lambda c, s: J.gift_box(c, 960, 900, 1.2, '#C8102E', K(s, 0, .8)), 'pop'), E(3.2, lambda c, s: J.gift_box(c, lerp(1250, 1560, ease_out(K(s, 0, .8))), 900, .6, '#C8102E', 1), 'whoosh'), tg('A GIFT', 960, 480, 1.0), tg('MOST SENT BACK', 1560, 560, 3.6)], beats=[.4, 3.2])
    dialogue(['n075', 'n076'], 'flat/jl_klcourt',
             dict(rep=dict(who='reporter', x=620, face=.4, pose=('hold', 'point'), expr=dict(mouth='o'), lt=('THE REPORTER', 'Dramatised'), rim=DR),
                  spk=dict(who='spokesman', x=1320, face=-.3, pose=('present', 'down'), expr=dict(mouth='flat'), lt=('THE SPOKESMAN', 'Dramatised'), rim=DR)),
             ['rep', 'spk'])
    card('n077', 'desk', ['cleared', 'closed.'], None, evs=[E(.3, lambda c, s: J.my_flag(c, 230, 830, 150), 'paper'), STAMP('CLOSED', 1450, 820, 1.6, size=80)])
    scene('n078', 'flat/jl_fbi', [E(.3, lambda c, s: PP.contract(c, lerp(2100, 960, ease_out(K(s, 0, .6))), 620, -3), 'paper'), tg('FBI', 1400, 400, 1.6)], beats=[.3, 1.6], callback=True, cam=Cam(1.18, (1250, 560)).pan(2.0, (980, 600), 1.6).keys)

    # ================================================================= CH4 - Nobody Can Find Him
    chapter('chapter:4', 4, 'Nobody Can Find Him', shots.wide('flat/jl_doj', t0=at('chapter:4')), zoom=(1.0, 1.04))
    scene('n079', 'flat/jl_goldman', [E(0, lambda c, s: (J.world_map(c, [('kuala_lumpur', 'new_york')], K(s, .2, 2.0), [('new_york', 'NEW YORK', None)], s, bg=False)), 'paper'), tg('IN US DOLLARS', 520, 520, 6.0)], beats=[.2, 3.0, 6.0], calm=True, cam=Cam(1.0, (900, 520)).pan(2.2, (1200, 480), 1.8).push(6.0, 1.15, (600, 540), 1.2).keys)
    card('n080', 'cork', ['America\'s', 'case.'], None, evs=[STAMP('US', 1500, 820, 1.4, size=90)])
    scene('n081', 'flat/jl_court', [E(.8, lambda c, s: PP.contract(c, 960, 600 - 200 * (1 - ease_out(K(s, 0, .4))), 3), 'stamp')], hs=[DT('2016', .2)], cam=Cam(1.0, (960, 560)).push(2.4, 1.15, (960, 600)).keys, beats=[.8, 3.6])
    scene('n082', 'flat/jl_fbi', [E(.4, lambda c, s: (J2.mansion_photo(c, 380, 420, -5, 1.1), J.evidence_tag(c, 300, 600, 6, 'SEIZED')), 'stamp'), E(2.0, lambda c, s: (PB.painting(c, 780, 420, .55, -4), J.evidence_tag(c, 690, 600, -5, 'SEIZED')), 'stamp'),
                                  E(3.2, lambda c, s: (PB.jet(c, 1180, 420, .5, -6), J.evidence_tag(c, 1090, 600, 5, 'SEIZED')), 'stamp'), E(4.4, lambda c, s: (J.film_reel(c, 1580, 420, .35), J.evidence_tag(c, 1490, 600, -4, 'SEIZED')), 'stamp')], callback=True, beats=[.4, 2.0, 3.2, 4.4], calm=True)
    scene('n083', 'flat/jl_studio', [E(.6, lambda c, s: J2.wire_check(c, lerp(300, 960, ease_out(K(s, 0, .6))), 760, 0, 'US GOVERNMENT', '', 'SETTLEMENT', 'RED GRANITE'), 'paper'), CNT(960, 795, 0, 60, (760, 740, 1160, 850), 1.4, suffix=' MILLION', size=50, dur=1.4), tg('NO ADMISSION', 960, 560, 3.6)], hs=[DT('2018')], beats=[.6, 1.4, 3.6], calm=True)
    scene('n084', 'flat/jl_bali', [], hs=[DT('FEB 2018'), PT('Bali', 'Indonesia', .6)], cam=Cam(1.0, (960, 560)).push(2.6, 1.25, (1100, 700)).keys, beats=[.3, 1.8], callback=True, sfx=[(.2, 'amb:harbor')])
    card('n085', 'blur', ['bad', 'name.'], 'flat/jl_bali', evs=[E(1.2, lambda c, s: J2.police_tape(c, 300, 300 + 400 * ease_out(K(s, 0, .6)), 1700, 700 - 100 * ease_out(K(s, 0, .6)), s), 'whoosh')])
    scene('n086', 'flat/jl_bali', [E(.6, lambda c, s: PP.price_tag(c, 1000, 380, -6, '$250M', '$126M'), 'pop'), tg('ABOUT HALF PRICE', 1000, 600, 4.6, size=44)], beats=[.6, 3.0, 4.6], callback=True)
    scene('n087', 'flat/jl_polling', [E(.4, lambda c, s: J.ballot_box(c, 1100, 930, 1.2), 'pop', end=3.8), E(4.0, lambda c, s: J2.results_board(c, 960, 520, K(s, .6, 1.4)), 'pop')], hs=[DT('MAY 2018', .2)], beats=[.4, 4.0])
    scene('n088', 'flat/jl_raid', [E(.4, lambda c, s: J.handbag_row(c, 140, 330, int(1 + K(s, 0, 1.4) * 5), 230, 1.0), 'pop'), E(2.4, lambda c, s: [J.jewelry_case(c, 600 + 340 * i, 720, .6, 1, s) for i in range(2)], 'pop'),
                                  E(4.6, lambda c, s: Wd.cash_stack(c, 1450, 880, 12, 1.3), 'cash')], beats=[.4, 2.4, 4.6])
    dialogue(['n089', 'n090'], 'flat/jl_raid',
             dict(o1=dict(who='mypolice', x=600, face=.35, pose=('hold', 'down'), expr=dict(mouth='o', brow=.4), lt=('THE OFFICER', 'Dramatised')),
                  o2=dict(who='mypolice', x=1330, face=-.35, pose=('down', 'hold'), expr=dict(mouth='flat', eyes='half'), lt=('THE PARTNER', 'Dramatised'))),
             ['o1', 'o2'], evs=[E(rel('n090', 'n089') + .1, lambda c, s: [J.handbag(c, 840 + 120 * i, 950, .8) for i in range(3)], 'pop')])
    scene('n091', 'flat/jl_fbi', [E(.3, lambda c, s: PP.contract(c, 960, 640, -2), 'stamp'), E(5.0, lambda c, s: (c.save(), c.translate(1420, 760), c.scale(.5, .5), J2.passport(c, 0, 0, -6, 1, 1), c.restore()), 'whoosh'), STAMP('CANCELLED', 1420, 760, 5.4, size=56), tg('PASSPORT GONE', 1420, 560, 5.4, size=36)],
          hs=[DT('NOV 2018', .2)], beats=[.3, 5.0], callback=True, calm=True)
    scene('n092', 'flat/jl_doj', [E(.3, lambda c, s: (c.save(), c.translate(960, 500 + 40 * (1 - ease_out(K(s, 0, .5)))), c.scale(.82, .82), J.asset_list(c, 0, 0, 2), c.restore()), 'paper'), tg('$700M+ ASSETS', 1400, 460, 3.0, size=44), tg('NO ADMISSION', 560, 760, 5.0, size=40)], hs=[DT('2019', .2)], beats=[.3, 3.0, 5.0], calm=True)
    scene('n093', 'flat/jl_goldman', [E(.4, lambda c, s: J2.wire_check(c, 960, lerp(1300, 560, ease_out(K(s, 0, 1.2))), 0, 'MALAYSIA', '', 'SETTLEMENT', 'GOLDMAN SACHS'), 'paper'), CNT(960, 605, 0, 2.9, (680, 570, 1240, 640), 3.2, loss=True, suffix=' BILLION', decimals=1, size=50, dur=1.6)], hs=[DT('2020', .2)], beats=[.4, 3.2], calm=True)
    scene('n094', 'flat/jl_goldman', [STAMP('GUILTY PLEA', 960, 400, 1.2, size=80), E(3.2, lambda c, s: J2.wire_check(c, 960, 720, 0, 'MALAYSIA', '', 'SETTLEMENT', 'GOLDMAN SACHS'), 'paper'), CNT(960, 765, 0, 3.9, (680, 730, 1240, 800), 3.8, loss=True, suffix=' BILLION', decimals=1, size=48, dur=1.4)], beats=[1.2, 3.2], shake=A.stamp_shake(1.2), calm=True)
    dialogue(['n095', 'n096'], 'flat/jl_goldman',
             dict(inv=dict(who='investor', x=600, face=.35, pose=('point', 'down'), expr=dict(mouth='smirk', brow=-.3), lt=('THE INVESTOR', 'Dramatised')),
                  bank=dict(who='banker', x=1320, face=-.35, pose=('hold', 'down'), expr=dict(mouth='flat', brow=.2), lt=('THE BANKER', 'Dramatised'))),
             ['bank', 'inv'],
             evs=[E(.2, lambda c, s: (c.save(), c.translate(960, 640), c.scale(.55, .55), J2.wire_check(c, 0, 0, 0, 'GOLDMAN SACHS', '$600 MILLION', 'FEES', '1MDB'), c.restore()), 'paper', end=rel('n096', 'n095') + .6),
                  E(rel('n096', 'n095') + .6, lambda c, s: J.shredder(c, 790, 955, .65, K(s, 0, 1.4)), 'whoosh')])
    scene('n097', 'flat/jl_cell', [E(.4, lambda c, s: J2.cell_door(c, 460, 780, 1.2, K(s, 0, .6), '10 YRS', 'ROGER NG'), 'boom'), E(2.8, lambda c, s: J2.cell_door(c, 1460, 780, 1.2, K(s, 0, .6), '2 YRS', 'TIM LEISSNER'), 'boom')], beats=[.4, 2.8])
    scene('n098', 'flat/capitol', [], back=[act('pras', 960, 1000, .95, face=-.3, arms=('down', 'down'), mouth='flat', rim=DR)], hs=[LT('PRAS MICHEL', 'rapper, Fugees - convicted', .6), DT('NOV 2025', 3.8)], beats=[.6, 3.8])
    scene('n099', 'flat/jl_court', [E(.6, lambda c, s: J2.gavel(c, 700, 282, .55, K(s, 0, .3)), 'stamp')], back=[act('najib', 1500, 1060, .95, face=.3, arms=('down', 'down'), mouth='flat', rim=RIM_WARM)], hs=[DT('DEC 2025', .2), LT('NAJIB RAZAK', 'ex-Prime Minister, convicted', 1.2)], beats=[.6, 1.2])
    scene('n100', 'flat/jl_court', [E(.4, lambda c, s: PP.final_notice(c, lerp(300, 960, ease_out(K(s, 0, .5))), 620, -3), 'paper'), CNT(940, 540, 0, 2.8, (760, 490, 1120, 600), 2.2, loss=True, suffix=' BILLION', decimals=1, size=50, dur=1.6), tg('15 MORE YEARS', 960, 340, 1.0, size=44)], beats=[.4, 2.2], calm=True)
    scene('n101', 'flat/jl_cell', [E(.2, lambda c, s: J2.prison_calendar(c, 960, 540, K(s, 0, .8), K(s, 2.0, 1.4)), 'pop', enter='fade')], calm=True, beats=[.2, 2.0], cam=Cam(1.0, (960, 540)).push(2.0, 1.12, (1200, 540), 1.2).keys)
    scene('n102', 'flat/kitchen', [E(.4, lambda c, s: [(c.save(), c.translate(400 + 370 * i, 320), c.scale(.64, .64), J.bond_1mdb(c, 0, 0, 3 * (i - 1), '$1.75 BILLION', due=s > 2.4 + i * .8), c.restore()) for i in range(3)], 'paper')] + [E(2.4 + i * .8, lambda c, s: None, 'stamp') for i in range(3)], front=[act('saver', 1640, 1030, .95, face=-.3, arms=('down', 'hold'), rim=DR, mouth='flat')], beats=[.4, 2.4, 3.2, 4.0], callback=True)
    scene('n103', 'flat/kitchen', [E(.3, lambda c, s: J2.wire_check(c, lerp(300, 640, ease_out(K(s, 0, 1.0))), 650, 0, 'MALAYSIA', '$2.9 BILLION', 'GOLDMAN FINE', 'GOLDMAN SACHS'), 'paper'), E(3.6, lambda c, s: (c.save(), c.translate(1380, 540), c.scale(.8, .8), J2.k401(c, 0, 0, 3, 1, K(s, .4, 1.2)), c.restore()), 'paper'), tg('GOLDMAN SHAREHOLDERS', 640, 420, 1.8, size=34)], beats=[.3, 3.6], calm=True)
    def coin(c, s):                                                     # one gold coin rolls onto the table (what the saver gets back)
        x = lerp(1180, 980, ease_out(K(s, 0, .7))); c.save(); c.translate(x, 960); c.rotate(-200 * ease_out(K(s, 0, .7)))
        c.drawCircle(0, 0, 26, skia.Paint(Color=skia.Color(*bytes.fromhex(GOLD[1:])), AntiAlias=True)); c.drawCircle(0, 0, 26, skia.Paint(Color=skia.Color(*bytes.fromhex(GOLD_DEEP[1:])), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5))
        c.drawCircle(0, 0, 15, skia.Paint(Color=skia.Color(*bytes.fromhex(GOLD_DEEP[1:])), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2)); c.restore()
    dialogue(['n104', 'n105'], 'flat/kitchen',
             dict(saver=dict(who='saver', x=620, y=1030, s=.95, face=.35, pose=('hold', 'shrug'), expr=dict(mouth='o', brow=.7, eyes='wide'), lt=('THE SAVER', 'Dramatised'), rim=DR),
                  ana=dict(who='analyst', x=1320, face=-.3, pose=('down', 'hold'), expr=dict(mouth='smirk', brow=-.2), lt=('THE ANALYST', 'Dramatised'), rim=DR)),
             ['saver', 'ana'], evs=[E(rel('n105', 'n104') + .6, coin, 'coin')], callback=True)
    card('n106', 'board', ['Except', 'one', 'guy.'], None, evs=[E(.4, lambda c, s: [J2.silhouette(c, 520 + 220 * i, 900, .5, lit=1, hold=True) for i in range(5) if i != 3], 'pop')])

    # ================================================================= END - callback ending
    card('n107', 'cork', ['a', 'movie,', 'a', 'yacht,'], None, evs=[E(.4, lambda c, s: (c.save(), c.translate(1560, 880), c.scale(.45, .45), J.blueprint(c, 0, 0, -2, 1.0, K(s, 3.6, 2.0)), c.restore()), 'paper')])
    scene('n108', 'flat/jl_premiere', [E(.3, lambda c, s: J.wanted_poster(c, 420, 640, -3, math.sin(s * 3)), 'paper')], callback=True, beats=[.3])
    stage('n109', 'parchment', [E(0, onpaper(lambda c, s: J.world_map(c, [], 0, [('shanghai', 'SHANGHAI', 'china'), ('macau', 'MACAU', 'china', 'below')], s, ['shanghai', 'macau'], bg=False)), 'paper', enter='fade'), STAMP('DENIED', 960, 540, 3.6, size=100, col=GOLD)], beats=[.3, 3.6], shake=A.stamp_shake(3.6))
    scene('n110', 'flat/jl_fbi', [E(.3, lambda c, s: (c.save(), c.translate(lerp(2200, 960, ease_out(K(s, 0, .6))), 520), c.scale(.85, .85), J.pardon_form(c, 0, 0, -2, s), c.restore()), 'paper')], hs=[DT('NOV 2026', 2.6)], beats=[.3, 2.6], calm=True)
    scene('n111', 'flat/jl_fund', [E(.3, lambda c, s: dim(c, int(120 * K(s, 0, .6))), None), tg('DENIES WRONGDOING', 1250, 360, 1.0, size=44)], back=[act('jholow', 1250, 1040, 1.0, face=-.2, arms=('present', 'present'), mouth='flat', brow=.3, rim=RIM_WARM)], beats=[.3, 1.0])
    scene('n112', 'flat/jl_court', [E(.3, lambda c, s: (c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(8, 10, 20, 255))), J2.reel_last_frame(c, 260, 120, 1660, 940, K(s, 1.4, 1.6))), 'boom')], callback=True, beats=[.3, 1.4])
    card('n113', 'black', ['never', 'spent', 'a', 'day', 'in', 'court.'], None, evs=[E(.2, lambda c, s: J.film_reel(c, 1560, 800, .4), None)])
    # outro + end screen (style A "The Coin", LOCKED)
    S.append(dict(name='outro', dur=tl.dur('outro', 'endscreen'), draw=shots.wide('flat/jl_kl', t0=at('outro'), overlay=lambda c, t: dim(c, 120)), zoom=(1.08, 1.08), sfx=[(.3, 'pop')], beats=[1.0, 2.0]))
    import importlib.util as _ilu; _sp = _ilu.spec_from_file_location('channel_end_screens', HERE.parents[1] / 'branding' / 'end_screens.py')
    CH_ES = _ilu.module_from_spec(_sp); sys.path.insert(0, str(HERE.parents[1] / 'branding')); _sp.loader.exec_module(CH_ES)
    S.append(dict(name='endscreen', dur=tl.dur('endscreen', 'end'), draw=lambda c, t: CH_ES.draw_a(c, t), zoom=(1, 1), beats=[3.0, 5.2, 7.4]))

    # ---------------------------------------------------------------- owner note 6 + Part C (4 Dec 2026): nothing on screen is ever static
    def steady(S, limit=2.2):
        """Every stretch longer than `limit` s with no new element and no camera move gets a slow camera drift (push / re-frame),
        and a place that comes back later starts on a NEW framing (never the same wide twice). Checked by scripts/qa_check.py A5 / A6."""
        last = {}
        for x in S:
            if x['name'].startswith(('chapter', 'title', 'endscreen', 'outro')): continue
            d = x['dur']; keys = list(x.get('cam') or [(0.0, x.get('zoom', (1.0, 1.0))[0], (960, 540))])
            st = getattr(x['draw'], 'set_name', None) or getattr(x['draw'], 'stage', None)
            f0 = (round(keys[0][1], 2), tuple(keys[0][2]))
            if st in last and last[st] == f0:
                n = len(last); keys[0] = (0.0, keys[0][1] + .06, (keys[0][2][0] + (90 if n % 2 else -90), keys[0][2][1] + 20))
            if st: last[st] = (round(keys[0][1], 2), tuple(keys[0][2]))
            for _ in range(12):
                moves = [(max(0.0, k[0] - k[3]), k[0]) for k in keys[1:] if k[3] > .05]
                pts = sorted({0.0, d} | {b for b in x.get('beats', ()) if 0 < b < d} | {a for a, *_ in x.get('sfx', ()) if 0 < a < d})
                gap = None
                for a, b in zip(pts, pts[1:]):
                    cur = a
                    for s0, e0 in sorted(moves):
                        if e0 <= cur or s0 >= b: continue
                        if s0 - cur > limit: break
                        cur = max(cur, e0)
                    if b - cur > limit: gap = (cur, b); break
                if not gap: break
                a, b = gap; t_ = min(b - .05, a + 1.9); prev = max((k for k in keys if k[0] <= t_), key=lambda k: k[0])
                z = prev[1] + (.035 if prev[1] < 1.3 else -.05); at_ = (prev[2][0] + (28 if len(keys) % 2 else -28), prev[2][1] - 10)
                keys.append((round(t_, 2), round(z, 3), at_, round(min(1.8, t_ - a), 2))); keys.sort(key=lambda k: k[0])
            if len(keys) > 1 or x.get('cam') or (keys[0][1], tuple(keys[0][2])) != (x.get('zoom', (1.0, 1.0))[0], (960, 540)): x['cam'] = keys
        return S
    steady(S)
    return S
