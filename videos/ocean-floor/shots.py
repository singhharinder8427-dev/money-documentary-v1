"""Shot list - "Why China and the US Are Racing to Mine the Ocean Floor" (~6:45, END SCREEN on, no wallet chapter).
Built from beats.md (owner OK 30 Nov 2026). Only LOCKED assets (ASSET_LIBRARY.md): props_ocean, the night/* ocean sets
(seabed, seabed_low, seabed_top, seabed_close, midwater, ship_sea, ship_deck, control_room, isa_hall, isa_hq, nauru_air, refinery,
marine_lab), day/showroom + day/nickel_mine, locked Washington / newsroom / study / office sets, cast incl. sweetman + new roles.
Owner rules: one continuous film (chapter_fade over the moving first scene), a new element about every 3 s ('beats'), text stages
never repeat within 60 s, date tags on time jumps, name tags on first appearance, foreground drift on wide shots, gold = money,
orange = losses. Real people: Trump (no speech), Sweetman (no speech). QA: make_video.py qa before any render (CLAUDE.md 4b)."""
import math, skia, json as _json, pathlib as _pl
from engine import shots, widgets as Wd, anim as A, kit, props_dc as PD, props_ipo as PI, props_ocean as P, logos, ambience
from engine.actor import Actor
from engine.core import W, H, GOLD, ORANGE, WHITE, NAVY, PAPER, F_LABEL, F_TYPE, F_TITLE
from engine.kit import rect, fp, ease, ease_out, K, lerp, circ, poly

_SCRIPT = _json.load(open(_pl.Path(__file__).resolve().parent / 'script.json', encoding='utf-8'))
SHOT_BREAKS = tuple(l['id'] for l in _SCRIPT['lines'])          # every line starts its own picture
NR = '#9FB8F0'; DR = '#FFE3A6'; SOFT = '#9DB0DA'

# ---------- living backgrounds (marine snow = slow dust) ----------
ambience.enable()
SNOW = ('dust', dict(rect=(0, 0, 1920, 1080), n=40))
ambience.AMBIENCE.update({
    'night/seabed': [SNOW], 'night/seabed_low': [SNOW], 'night/seabed_top': [('dust', dict(rect=(0, 0, 1920, 1080), n=24))],
    'night/seabed_close': [SNOW], 'night/midwater': [('dust', dict(rect=(0, 0, 1920, 1080), n=60))],
    'night/ship_sea': [('stars', dict(region=(0, 0, 1920, 300), n=20))],
    'night/control_room': [('screen', dict(rect=(180, 460, 520, 640), kind='chart', v=WHITE))],
    'night/refinery': [('steam', dict(x=215, y=230, s=1.2)), ('steam', dict(x=1540, y=190, s=1.3))],
    'night/isa_hq': [('cars', dict(y=1010, n=2, period=8, s=.9)), ('flag', dict(x=1266, y=520, w=160, h=100, colors=('#1F3F7A',)))],
    'night/marine_lab': [('screen', dict(rect=(1256, 556, 1624, 744), kind='chart', v=WHITE))],
    'night/newsroom': [('screen', dict(rect=(160, 110, 414, 272), kind='chart', v=WHITE))],
})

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
        """One line, several pictures: parts = [(fraction, mk)], mk(t0, d) -> dict(draw=..., **kw)."""
        d = D(lid); t = at(lid); tot = sum(f for f, _ in parts)
        for i, (f, m) in enumerate(parts):
            dd = d * f / tot; S.append(dict(name=lid if i == 0 else f'{lid}_{i + 1}', dur=dd, **m(t, dd))); t += dd
    def fade_in(n, title, draw, **kw):
        m = f'chapter:{n}'; d = tl.dur(m, nxt_ev(m)); hud0 = kw.pop('hud', None)
        def hud(c, t):
            if hud0: hud0(c, t)
            Wd.chapter_fade(c, n, title, t / d)
        S.append(dict(name=f'chapter{n}', dur=d, draw=draw, hud=hud, **kw))
    def say(a, lid): return a.say(tl, lid, mouths)
    def wide(set_name, back=(), front=(), overlay=None, t0=0.0, amb=(), drift=0, near=None):
        return shots.wide(set_name, back, front, overlay=overlay, t0=t0, amb=amb, drift=drift, near=near)
    def blurred(set_name, focus, overlay=None, t0=0.0, zoom=1.5): return shots.closeup(set_name, _Nobody(), focus=focus, overlay=overlay, t0=t0, zoom=zoom)
    def both(*fs): return lambda c, t: [f(c, t) for f in fs if f]
    LT = lambda name, role, t0=.3: (lambda c, t: Wd.lower_third(c, name, role, (t - t0) / .5))
    PT = lambda place, sub=None, t0=.2: (lambda c, t: Wd.place_tag(c, place, (t - t0) / .4, sub))
    DT = lambda s_, t0=.15: (lambda c, t: Wd.date_tag(c, s_, (t - t0) / .4))
    TAG = lambda s_, x, y, t0, hang=None, rot=-6: (lambda c, t: Wd.tag(c, s_, x, y, (t - t0) / .4, rot=rot, hang=hang))
    def dim(c, a=110): c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY, a))
    def act(who, x, y, s, face=.3, arms=('down', 'down'), rim=NR, hat=False, **e):
        return Actor(who, x, y, s, face=face, rim=rim, hat=hat, light=-1 if rim == NR else 1).pose(.15, arms).expression(0, **e)
    def talk(lid, who, set_name, focus, face, tag=None, role=None, expr=None, pose=('down', 'down'), zoom=(1.0, 1.06), overlay=None, hat=False, extra_hud=None):
        """Dialogue close-up with the name + role lower-third (standing rule: first appearance)."""
        a = Actor(who, 960, 1390, 2.15, face=face, rim=NR, hat=hat).pose(.2, pose).expression(0, **(expr or {})); say(a, lid)
        add(lid, shots.closeup(set_name, a, focus=focus, overlay=overlay, t0=at(lid)), zoom=zoom, hud=both(LT(tag, role) if tag else None, extra_hud))
        return a
    def card(lid, stage, gold, set_name=None):
        add(lid, shots.card('text', D(lid), text=tl.by_id[lid]['text'], gold_words=gold, stage=stage, set_name=set_name), zoom=(1.0, 1.03), sfx=[(.2, 'type_key')])
    shake = A.stamp_shake
    def hand_scene(overlay, t0, focus=(960, 620)):
        """The rock-in-your-hand composition: seabed_low blurred, warm lamp, the hand in front (metaphor 1)."""
        return blurred('night/seabed_low', focus, overlay=lambda c, t: (dim(c, 60), overlay(c, t)), t0=t0, zoom=1.4)
    def mini_gauge(c, depth, x=1700, y=560, s=.8): P.depth_gauge(c, x, y, s, depth=depth)
    def sonar_counter(c, t, t0=.9):
        rect(c, 1260, 120, 1840, 420, '#1E2026', 6, r=14); rect(c, 1278, 138, 1822, 402, '#0D1630', 3, r=8)
        for r_ in (50, 90, 130): c.drawCircle(1400, 270, r_, kit.ink(2, '#5B9BE8'))
        Wd.counter(c, 1640, 250, 0, 21.1, (t - t0) / 1.2, unit='', suffix=' B', decimals=1, size=70, panel=False)
        Wd.text(c, 'TONS OF NODULES (USGS)', 1550, 370, 30, SOFT, F_LABEL, 'center')

    # ===================================== HOOK =====================================
    # n001-002: the rock in your hand -> it cracks, a battery inside (opening image, metaphor 1)
    add('n001', hand_scene(lambda c, t: (P.hand_rock(c, 960, lerp(900, 560, ease_out(K(t, 0, .9))), 1.0, t=t)), at('n001')),
        zoom=(1.0, 1.06), hud=TAG('POTATO-SIZED', 1380, 300, 2.2, hang=(1060, 470)), beats=[2.2], sfx=[(0, 'amb:rumble', None), (.3, 'whoosh'), (2.2, 'pop')])
    add('n002', hand_scene(lambda c, t: P.hand_rock(c, 960, 560, 1.0, crack=K(t, 1.2, .5), glow=K(t, 2.4, .5), t=t), at('n002')),
        zoom=(1.06, 1.18), focus=((960, 560), (960, 520)), beats=[1.2, 2.4], shake=shake(1.2), sfx=[(1.2, 'stamp'), (2.4, 'ding')])
    # n003: metal chips land on the desk one per word, then the phone + car
    def n003(c, t):
        P.metal_chips(c, 960, 420, .9, u=K(t, .1, 2.0))
        if t > 2.4: P.products(c, 860, 820, .7, t=t, u=K(t, 2.4, .9))
    add('n003', shots.desk(n003, 'night/desk_clean'), zoom=(1.0, 1.05), beats=[.6, 1.1, 1.6, 2.4], sfx=[(.2 + i * .5, 'coin') for i in range(4)] + [(2.4, 'pop')])
    # n004: the rock carpet, sonar counter 21.1 B tons, depth gauge, PACIFIC tag
    def n004(c, t):
        sonar_counter(c, t)
        if t > 3.6: mini_gauge(c, 16000 * ease_out(K(t, 3.6, 1.2)), x=1700, y=720, s=.55)
    add('n004', wide('night/seabed', overlay=n004, t0=at('n004'), drift=1), zoom=(1.0, 1.08), hud=TAG('PACIFIC', 300, 260, 5.2), beats=[.9, 3.6, 5.2],
        sfx=[(0, 'amb:rumble', None), (.9, 'tick'), (2.1, 'ding'), (3.6, 'falling'), (5.2, 'pop')])
    # n005: Kunpeng sinks through the water column, gauge to 17,500 ft (metaphor 2)
    def n005(c, t):
        P.collector(c, 900, lerp(380, 760, ease(K(t, 0, D('n005')))), .5, t=t); mini_gauge(c, 17500 * ease_out(K(t, 2.6, 2.0)))
    add('n005', wide('night/midwater', overlay=n005, t0=at('n005')), zoom=(1.0, 1.1), hud=both(DT('NOV 2026'), TAG('KUNPENG COLLECTOR', 460, 300, 1.0), TAG('3.3 MILES DOWN', 460, 860, 4.8)), beats=[1.0, 2.6, 4.8], sfx=[(0, 'falling'), (1.0, 'pop'), (2.6, 'tick'), (4.4, 'low_tone'), (4.8, 'ding')])
    talk('n006', 'analyst', 'night/newsroom', (700, 400), .4, 'The Analyst', 'Dramatised', dict(mouth='flat', brow=.6), ('point', 'down'))
    dip = act('diplomat', 900, 880, .6, face=.3, arms=('shrug', 'shrug'), mouth='smile'); say(dip, 'n007')
    add('n007', wide('night/isa_hq', back=[dip], t0=at('n007'), drift=-1), zoom=(1.05, 1.15), focus=((900, 600), (900, 640)),
        hud=both(PT('Kingston, Jamaica'), LT('The Diplomat', 'Dramatised', .6)), sfx=[(0, 'whoosh')])
    talk('n008', 'analyst', 'night/newsroom', (720, 420), .2, expr=dict(mouth='flat', eyes='half', brow=-.3), zoom=(1.15, 1.3))
    def n009(c, t):
        if t > 2.0:
            k = ease_out(K(t, 2.0, .6)); P.rule_book(c, lerp(1400, 1600, k), 860, .6, 'UN RULES', '#5B92E5', rot=lerp(-6, 12, k))
            if t > 2.6: kit.line(c, 1480, 740, 1720, 980, 18, ORANGE)
    add('n009', wide('night/white_house', overlay=n009, t0=at('n009'), drift=1), zoom=(1.0, 1.08), hud=TAG('THE US PLAN', 320, 260, .6), beats=[.6, 2.0],
        sfx=[(0, 'whoosh'), (2.0, 'paper'), (2.6, 'stamp')])
    add('n010', wide('night/seabed_close', overlay=lambda c, t: (P.bubbles(c, 1090, 520, .7, t=max(0, t - 2.0), n=3, spark=K(t, 1.0, .4)) if t > 1.0 else None), t0=at('n010')),
        zoom=(1.0, 1.12), focus=((1000, 600), (1090, 560)), beats=[1.0, 2.2], sfx=[(1.0, 'chirp'), (2.2, 'low_tone')])
    card('n011', 'blur', ['pick'], 'night/seabed')

    # ===================================== TITLE =====================================
    def title_over(c, t):
        d = tl.dur('title', nxt_ev('title')); u = t / d; a = ease(K(u, .05, .3)) * (1 - ease(K(u, .88, .12)))
        dim(c, int(150 * a)); f = skia.Font(F_TITLE, 84); parts = [('THE RACE FOR THE ', WHITE), ('OCEAN FLOOR', GOLD)]
        tw = sum(f.measureText(s_) for s_, _ in parts); x = W / 2 - tw / 2
        for s_, col in parts: Wd.text(c, s_, x, H / 2 + 20, 84, col, F_TITLE, stroke=12, alpha=int(255 * a)); x += f.measureText(s_)
        Wd.text(c, 'WHO GETS THE ROCKS?', W / 2, H / 2 + 120, 46, SOFT, F_LABEL, 'center', stroke=8, alpha=int(255 * a * ease(K(u, .25, .25))))
    S.append(dict(name='title', dur=tl.dur('title', nxt_ev('title')), draw=wide('night/seabed', t0=at('title'), drift=-1), hud=title_over, zoom=(1.15, 1.0), sfx=[(0, 'logo')]))

    # ===================================== CH1 "Three Miles Down" =====================================
    fade_in(1, 'Three Miles Down', wide('night/midwater', t0=at('chapter:1'), overlay=lambda c, t: mini_gauge(c, 3000 + 2000 * t)), zoom=(1.0, 1.05))
    add('n012', shots.plain(lambda c, t: P.ccz_map(c, 960, 540, 1.1, u=K(t, .3, 1.2))), zoom=(1.0, 1.04), beats=[.3, 2.6], sfx=[(.3, 'whoosh'), (2.6, 'pop')])
    add('n013', shots.plain(lambda c, t: P.ccz_map(c, 960, 540, 1.3, u=1, overlay=K(t, .3, 1.0)), framed=False, bg='#0D1630'), zoom=(1.0, 1.06), sfx=[(.3, 'whoosh')])
    def n014(c, t):
        mini_gauge(c, 17000, x=600, y=540, s=.6)
        if t < 1.1: dim(c, int(200 * K(t, .2, .8)))
        if t > 1.2: P.thermometer(c, 1050, 600, .6)
        if t > 2.3: P.pressure_cup(c, 1500, 720, .55, crush=K(t, 2.4, .7))
    add('n014', shots.plain(n014, stage='desk'), zoom=(1.0, 1.04), beats=[1.2, 2.3], sfx=[(.2, 'low_tone'), (1.2, 'pop'), (2.4, 'falling')])
    add('n015', wide('night/seabed_close', t0=at('n015'), drift=1),
        zoom=(1.0, 1.08), hud=TAG('JUST LYING THERE', 1500, 300, 2.0, hang=(1560, 640)), beats=[2.0], sfx=[(0, 'amb:rumble', None), (2.0, 'pop')])
    geo = act('geologist', 720, 1010, 1.0, arms=('down', 'present'), hat=True, mouth='smile'); say(geo, 'n016')
    def geo_rock(c, t):
        hx, hy = kit.hand_pos(720, 1010, 1.0, ('down', 'present'), 1); P.nodule(c, hx, hy - 30, 46, seed=5)
    add('n016', wide('night/ship_deck', back=[geo], overlay=geo_rock, t0=at('n016')), zoom=(1.0, 1.08), hud=both(LT('The Geologist', 'Research ship, Pacific'), TAG('4 METALS', 1100, 420, .8, hang=(900, 560))), sfx=[(.8, 'pop')])
    talk('n017', 'clerk', 'night/ship_deck', (1300, 560), -.4, 'The Clerk', 'Dramatised', dict(mouth='o', eyes='wide', brow=.6))
    geo2 = act('geologist', 720, 1010, 1.0, face=.6, arms=('point', 'down'), hat=True, mouth='smirk'); say(geo2, 'n018')
    add('n018', wide('night/ship_deck', back=[geo2], t0=at('n018')), zoom=(1.1, 1.25), focus=((900, 600), (1000, 560)))
    multi('n019', [(.5, lambda t0, d: dict(draw=wide('night/seabed_top', overlay=lambda c, t: P.growth_ruler(c, lerp(-400, 960, ease_out(K(t, 0, .8))), 860, .8, u=K(t, .9, .4)), t0=t0),
                                           zoom=(1.0, 1.05), sfx=[(0, 'paper'), (.9, 'pop')])),
                   (.5, lambda t0, d: dict(draw=shots.card('text', d, text='Just millimeters every million years.', gold_words=['million'], stage='board'), zoom=(1.0, 1.03), sfx=[(.2, 'type_key')]))])
    multi('n020', [(.4, lambda t0, d: dict(draw=hand_scene(lambda c, t: P.hand_rock(c, 960, 560, 1.0, t=t), t0), zoom=(1.0, 1.06))),
                   (.6, lambda t0, d: dict(draw=blurred('night/seabed_top', (960, 540), overlay=lambda c, t: (dim(c, 120), P.age_bar(c, 960, 520, 1.0, u=K(t, .2, 1.2)))), zoom=(1.0, 1.04), sfx=[(.2, 'whoosh')]))])
    def n021(c, t):
        if t > 1.2: mini_gauge(c, 18000, x=1500, y=560, s=.55)
        if t > 2.2: PI.price_tag(c, 600, 380, 1.4, price='$$$', u=K(t, 2.2, .4))
    add('n021', shots.sepia(wide('night/ship_sea', overlay=n021, t0=at('n021'))), zoom=(1.0, 1.06), beats=[1.2, 2.2], sfx=[(1.2, 'pop'), (2.2, 'cash')])
    def n022(c, t):
        c.save(); c.translate(940, 400); c.scale(.55, .55); P.products(c, -150, 0, 1.0, t=t, u=K(t, 0, .4) * 2 / 3 + .34); c.restore()   # the EV on the phone screen
        if t > 2.2: P.chessboard(c, 940, 545, .22, red=K(t, 2.2, .8), blue=K(t, 2.4, .8))
    add('n022', shots.plain(n022, stage='phone'), zoom=(1.0, 1.05), beats=[2.2], sfx=[(.2, 'pop'), (2.2, 'pop'), (2.6, 'pop')])
    add('n023', wide('night/ship_sea', overlay=lambda c, t: A.flag(c, 'china', 780, 70, 70 * ease_out(K(t, .2, .8)) + 1, 46, t=t), t0=at('n023')),
        zoom=(1.6, 1.8), focus=((780, 300), (780, 200)), sfx=[(.2, 'whoosh'), (1.0, 'low_tone')])

    # ===================================== CH2 "China Got There First" =====================================
    fade_in(2, 'China Got There First', wide('night/ship_sea', t0=at('chapter:2'), overlay=lambda c, t: A.flag(c, 'china', 780, 70, 70, 46, t=t)), zoom=(1.2, 1.05))
    multi('n024', [(.4, lambda t0, d: dict(draw=wide('night/ship_sea', overlay=lambda c, t: A.flag(c, 'china', 780, 70, 70, 46, t=t), t0=t0, drift=1), zoom=(1.0, 1.06), hud=both(DT('NOV 2026'), TAG('CHINA MINMETALS', 480, 260, 1.6)), beats=[1.6], sfx=[(1.6, 'pop')])),
                   (.35, lambda t0, d: dict(draw=wide('night/newsroom', overlay=lambda c, t: A.newspaper(c, 960, 560, t, 'NEWS REPORT', 'FIRST BIG DEEP-SEA MINING TEST', 'International waters, Pacific (paraphrase)'), t0=t0),
                                            zoom=(1.0, 1.08), sfx=[(.1, 'paper')])),
                   (.25, lambda t0, d: dict(draw=wide('night/ship_sea', overlay=lambda c, t: A.flag(c, 'china', 780, 70, 70, 46, t=t), t0=t0), zoom=(1.3, 1.35), focus=((1200, 560), (1250, 560)),
                                            hud=TAG('INTERNATIONAL WATERS', 1300, 300, .2, hang=(1250, 520)), sfx=[(.2, 'pop')]))])
    multi('n025', [(.5, lambda t0, d: dict(draw=blurred('night/ship_deck', (960, 600), overlay=lambda c, t: (dim(c, 80), P.winch(c, 860, 520, 1.0, t=t, pay=1, cable=420))), zoom=(1.0, 1.06), hud=both(TAG('HAIWEI GD11000 WINCH', 1500, 230, .3, hang=(1290, 340)), TAG('LOWERS TO 17,500 FT', 1500, 820, 1.9)), sfx=[(0, 'amb:hum', None), (1.9, 'pop')])),
                   (.5, lambda t0, d: dict(draw=shots.sepia(shots.plain(lambda c, t: P.legend_ink(c, 960, 520, 1.2, u=K(t, .4, .8)))), zoom=(1.0, 1.05), hud=TAG('KUNPENG', 1450, 860, .6), sfx=[(.4, 'whoosh')]))])
    talk('n026', 'engineer', 'night/control_room', (640, 520), .3, 'The Engineer', 'Mining test ship', dict(mouth='flat', brow=.3), ('point', 'down'))
    talk('n027', 'engineer2', 'night/control_room', (1280, 520), -.4, 'The Second Engineer', 'Dramatised', dict(mouth='o', eyes='wide', brow=.6))
    def pos_screen(c, t):
        rect(c, 300, 160, 1620, 920, '#1C2028', 8, r=12); c.drawRect(skia.Rect(330, 190, 1590, 890), fp('#5B9BE8'))
        for gx in range(360, 1590, 80): c.drawLine(gx, 196, gx, 884, kit.ink(2, '#9CC8F2'))
        for gy in range(220, 890, 80): c.drawLine(336, gy, 1584, gy, kit.ink(2, '#9CC8F2'))
        r_ = lerp(320, 50, ease_out(K(t, .2, .7))); c.drawCircle(1000, 540, r_, kit.ink(6, WHITE)); c.drawCircle(1000, 540, 12, fp(WHITE))
        if t > .9: Wd.pop_label(c, 'WITHIN 3 FT', 1000, 760, (t - .9) / .3, GOLD, 70)
    add('n028', shots.plain(pos_screen, framed=False), zoom=(1.0, 1.05), sfx=[(.2, 'tick'), (.9, 'ding')])
    def n029(c, t):
        P.collector(c, 1600, lerp(380, 460, math.sin(t * 3) * .5 + .5), .25, t=t, lamps=False)
        if t > 2.0: Wd.pop_label(c, 'DAMAGED', 1600, 300, (t - 2.0) / .3, ORANGE, 60)
    add('n029', wide('night/ship_sea', overlay=n029, t0=at('n029'), amb=[('rain', dict(a=80, n=200))]), zoom=(1.0, 1.08), rot=(-2, 2), shake=shake(.5), hud=DT('OCT 2025'),
        beats=[2.0], sfx=[(0, 'amb:rumble', None), (.5, 'boom'), (2.0, 'stamp')])
    def n030(c, t):
        P.document(c, lerp(-300, 760, ease_out(K(t, 0, .6))), 540, .7, 'letter', rot=-3)
        if t > .9: PD.prop_stamp(c, 'POSTPONED', 760, 420, t - .9, rot=-10, size=70)
        if t > 2.0: A.calendar(c, 1460, 520, t - 2.0, 2025, 2026, dur=.8, label='YEAR', s=1.1)
    add('n030', shots.desk(n030, 'night/desk_clean'), zoom=(1.0, 1.05), beats=[.9, 2.0], shake=shake(.9), sfx=[(0, 'paper'), (.9, 'stamp'), (2.0, 'page')])
    def n031(c, t):
        P.chessboard(c, 960, 1000, 1.0, red=K(t, .2, 2.2))
        Wd.counter(c, 1480, 190, 0, 5, (t - .2) / 2.2, unit='', size=90, label='ISA contracts held by China')
    add('n031', wide('night/seabed_low', overlay=n031, t0=at('n031'), drift=1), zoom=(1.0, 1.06), hud=TAG('MOST OF ANY COUNTRY', 360, 280, 3.0), beats=[.8, 1.6, 3.0],
        sfx=[(.2 + i * .44, 'pop') for i in range(5)] + [(3.0, 'ding')])
    def coins(c, t):
        for i, h in enumerate((3, 5, 4, 8, 4)):
            for k in range(min(h, int(K(t, .2 + i * .2, .8) * h + .999))): circ(c, 520 + i * 220, 760 - k * 34, 60, GOLD, 4)
        if t > 1.6: rect(c, 1150, 760 - 8 * 34 - 40, 1270, 760 - 8 * 34 - 10, '#C8102E', 3)
    add('n032', wide('night/isa_hall', overlay=coins, t0=at('n032')), zoom=(1.0, 1.06), hud=TAG('BIGGEST FUNDER, 2026', 1450, 220, 1.6), beats=[1.6], sfx=[(.2 + i * .2, 'coin') for i in range(5)])
    talk('n033', 'reporter2', 'night/newsroom', (1300, 460), -.3, 'The Reporter', 'Dramatised', dict(mouth='o', brow=.4), ('down', 'gesture'))
    talk('n034', 'analyst', 'night/newsroom', (700, 400), .4, 'The Analyst', 'Dramatised', expr=dict(mouth='flat', eyes='half'), zoom=(1.1, 1.22))
    def refscreen(c, t):
        rect(c, 1140, 140, 1740, 470, '#1E2026', 6, r=14); rect(c, 1158, 158, 1722, 452, '#0D1630', 3, r=8)
        Wd.counter(c, 1440, 270, 0, 75, (t - 1.0) / 1.2, unit='', suffix='%', size=110, panel=False, label='world cobalt refining (IEA)')
    add('n035', wide('night/refinery', overlay=refscreen, t0=at('n035'), drift=-1), zoom=(1.0, 1.06), hud=PT('China'), beats=[1.0], sfx=[(0, 'amb:hum', None), (1.0, 'tick'), (2.2, 'ding')])
    def n036(c, t):
        P.products(c, 900, 560, 1.4, t=t, u=.34)
        PI.price_tag(c, 1260, 420 - 80 * ease(K(t, 1.2, 1.5)), 1.1, price='$$$', u=K(t, .3, .4))
        if t > 3.6: Wd.pop_label(c, 'YOUR NEXT PHONE', 900, 860, (t - 3.6) / .3, GOLD, 64)
    add('n036', blurred('night/newsroom', (960, 500), overlay=lambda c, t: (dim(c, 90), n036(c, t))), zoom=(1.0, 1.05), beats=[1.2, 3.6], sfx=[(.3, 'pop'), (1.2, 'cash'), (3.6, 'pop')])
    multi('n037', [(.45, lambda t0, d: dict(draw=wide('night/ship_sea', t0=t0, drift=1), zoom=(1.0, 1.3), focus=((960, 540), (1600, 640)), sfx=[(0, 'whoosh')])),
                   (.55, lambda t0, d: dict(draw=wide('night/nauru_air', t0=t0), zoom=(1.6, 1.0), hud=TAG('12,000 PEOPLE', 1450, 300, .8, hang=(1250, 420)), sfx=[(.8, 'pop')]))])

    # ===================================== CH3 "The Island Loophole" =====================================
    fade_in(3, 'The Island Loophole', wide('night/nauru_air', t0=at('chapter:3'), overlay=lambda c, t: A.flag(c, 'nauru', 1700, 140, 200, 120, t=t)), zoom=(1.1, 1.0))
    add('n038', wide('night/seabed_low', overlay=lambda c, t: P.chessboard(c, 960, 1000, 1.0), t0=at('n038')), zoom=(1.0, 1.06), hud=TAG('NO COUNTRY', 960, 300, .6), sfx=[(.6, 'pop')])
    card('n039', 'desk', ['heritage', 'mankind'])
    add('n040', shots.plain(lambda c, t: P.sponsor_chain(c, 960, 520, .85, u=K(t, .2, D('n040') * .8))), zoom=(1.0, 1.04), beats=[1.4, 2.8], sfx=[(.3, 'pop'), (1.4, 'pop'), (2.8, 'pop')])
    add('n041', wide('night/nauru_air', overlay=lambda c, t: A.flag(c, 'nauru', 1560, 170, 200, 120, t=t), t0=at('n041')), zoom=(1.0, 1.15), hud=PT('Nauru', 'Pacific Ocean'), sfx=[(.1, 'whoosh')])
    def n042(c, t):
        k = ease_out(K(t, .2, .8)); c.save(); c.translate(960, 560); c.scale(.9 + .1 * k, .9 + .1 * k)
        logos.tmc_wordmark(c, -380, 0, 110, WHITE); c.restore()
    add('n042', shots.plain(n042, stage='blur', set_name='night/nauru_air'), zoom=(1.0, 1.04), hud=TAG('THE METALS COMPANY (TMC)', 960, 860, 1.6), beats=[1.6], sfx=[(.2, 'whoosh'), (1.6, 'pop')])
    def n043(c, t):
        P.lever(c, 560, 760, .7, pull=K(t, .5, .5))
        if t > 2.0: P.timer(c, 1400, 520, .8, u=0.0)
    add('n043', wide('night/isa_hall', overlay=n043, t0=at('n043')), zoom=(1.0, 1.06), hud=DT('JUNE 2021'), beats=[.5, 2.0], sfx=[(.5, 'stamp'), (2.0, 'tick')])
    dl = act('delegate', 1650, 620, .62, face=-.4, arms=('down', 'point'), mouth='flat', brow=.3); say(dl, 'n044')
    dl.pose(2.4, ('down', 'present'))
    add('n044', wide('night/isa_hall', back=[dl], overlay=lambda c, t: P.timer(c, 1200, 300, .4, u=0) if t > 2.4 else None, t0=at('n044')), zoom=(1.3, 1.5), focus=((1500, 420), (1600, 400)), hud=LT('The Delegate', 'Nauru (paraphrase of its 2021 letter)'), beats=[2.4], sfx=[(2.4, 'tick')])
    clk = act('clerk', 700, 1060, 1.0, face=.3, mouth='o', eyes='wide', brow=.7); say(clk, 'n045')
    add('n045', wide('night/isa_hall', back=[clk], overlay=lambda c, t: P.book_tower(c, 1080, 990, .8, t=t), t0=at('n045')), zoom=(1.0, 1.08), sfx=[(.4, 'paper')])
    multi('n046', [(.5, lambda t0, d: dict(draw=blurred('night/isa_hall', (960, 400), overlay=lambda c, t: (dim(c, 80), P.timer(c, 960, 540, 1.2, u=K(t, 0, d * .8)))), zoom=(1.0, 1.05), hud=DT('JULY 2023', d * .6), sfx=[(d * .8, 'low_tone')])),
                   (.5, lambda t0, d: dict(draw=shots.desk(lambda c, t: P.rule_book(c, 960, 560, 1.3, open_k=1, blank=True), 'night/desk_clean'), zoom=(1.0, 1.08), sfx=[(.1, 'page')]))])
    def n047(c, t):
        P.rule_book(c, 520, 760, .7, 'UN TREATY', '#5B92E5', rot=-4)
        if t > .4: PD.prop_stamp(c, 'NEVER APPROVED', 520, 760, t - .4, rot=-12, size=44)
        if t > 1.6: P.door(c, 1360, 1010, .9, open_k=K(t, 1.6, .8), behind='usa', t=t)
    add('n047', wide('night/isa_hall', overlay=n047, t0=at('n047')), zoom=(1.0, 1.06), beats=[.4, 1.6], shake=shake(.4), sfx=[(.4, 'stamp'), (1.6, 'whoosh')])
    tr = act('trump', 960, 900, .98, face=0, arms=('hold', 'down'), mouth='flat');
    multi('n048', [(.3, lambda t0, d: dict(draw=wide('night/white_house', t0=t0, drift=-1), zoom=(1.0, 1.06), hud=DT('APRIL 2025'))),
                   (.4, lambda t0, d: dict(draw=wide('night/oval_office', back=[tr], t0=t0), zoom=(1.0, 1.1), hud=both(LT('Donald Trump', 'President of the United States'), TAG('EXECUTIVE ORDER 14285', 1420, 380, 2.0)), sfx=[(2.0, 'pop')])),
                   (.3, lambda t0, d: dict(draw=shots.desk(lambda c, t: P.document(c, 960, 540, 1.1, 'order', rot=-2), 'night/desk_clean'), zoom=(1.05, 1.15),
                                           hud=TAG('INTERNATIONAL WATERS', 1450, 300, .3), sfx=[(.1, 'paper'), (.3, 'pop')]))])
    def n049(c, t):
        P.document(c, 960, 540, 1.1, 'order', rot=-2); PD.prop_stamp(c, 'ILLEGAL?', 960, 640, t - .3, rot=-10, size=110); A.flag(c, 'china', 1560, 260, 240, 150, t=t)
    add('n049', shots.desk(n049, 'night/desk_clean'), zoom=(1.12, 1.18), hud=TAG("CHINA'S VIEW", 1560, 420, .8), shake=shake(.3), sfx=[(.3, 'stamp'), (.8, 'pop')])
    an = act('analyst', 760, 1010, 1.0, face=.3, arms=('present', 'present'), mouth='flat', brow=.4); say(an, 'n050')
    def books2(c, t):
        for side, (title, col) in ((-1, ('UN', '#5B92E5')), (1, ('US', NAVY))):
            hx, hy = kit.hand_pos(760, 1010, 1.0, ('present', 'present'), side)
            if t > (.0 if side < 0 else 1.5): P.rule_book(c, hx, hy - 60, .3, title, col)
    add('n050', wide('night/study', back=[an], overlay=books2, t0=at('n050')), zoom=(1.0, 1.08), hud=LT('The Analyst', 'Dramatised'), beats=[1.5], sfx=[(1.5, 'pop')])
    dp2 = act('diplomat', 1180, 1010, 1.0, face=-.3, arms=('present', 'present'), mouth='smirk'); say(dp2, 'n051')
    def books3(c, t):
        for side, (title, col) in ((-1, ('UN', '#5B92E5')), (1, ('US', NAVY))):
            hx, hy = kit.hand_pos(1180, 1010, 1.0, ('present', 'present'), side); P.rule_book(c, hx, hy - 60, .3, title, col)
    add('n051', wide('night/study', back=[dp2], overlay=books3, t0=at('n051')), zoom=(1.1, 1.2), focus=((1180, 600), (1180, 560)))
    multi('n052', [(.45, lambda t0, d: dict(draw=wide('night/commerce_hq', overlay=lambda c, t: logos.badge(c, 'noaa', 1700, 160, 70), t0=t0, drift=1), zoom=(1.0, 1.06),
                                            hud=both(DT('JAN 2026'), PT('NOAA', 'US Commerce Department')))),
                   (.55, lambda t0, d: dict(draw=shots.desk(lambda c, t: P.document(c, 960, lerp(-500, 540, ease_out(K(t, 0, .5))), 1.0, 'application'), 'night/desk_clean'), zoom=(1.0, 1.06),
                                            shake=shake(.5), sfx=[(.5, 'stamp')]))])
    def n053(c, t):
        A.calendar(c, 760, 560, t, 15, 15, dur=1.0, label='DECEMBER', s=1.1)
        if t > 1.1: c.drawOval(skia.Rect(600, 520, 920, 800), kit.ink(10, GOLD))
        if t > 2.2: A.calendar(c, 1360, 560, t - 2.2, 2026, 2027, dur=.8, label='FINAL PERMIT?', s=1.1)
    add('n053', blurred('night/commerce_room', (960, 500), overlay=lambda c, t: (dim(c, 90), n053(c, t))), zoom=(1.0, 1.04), beats=[1.1, 2.2], sfx=[(1.1, 'pop'), (2.2, 'page')])
    add('n054', hand_scene(lambda c, t: (P.hand_rock(c, 960, 560, 1.0, t=t), P.bubbles(c, 960, 430, 1.2, t=max(0, t - 1.4), n=3, spark=.6) if t > 1.4 else None), at('n054')),
        zoom=(1.0, 1.1), beats=[1.4], sfx=[(1.4, 'chirp')])

    # ===================================== MIDPOINT TWIST =====================================
    add('n055', wide('night/seabed', overlay=lambda c, t: P.lander(c, 1150, lerp(400, 930, ease_out(K(t, 0, 1.0))), .8, t=t, sensor=K(t, 1.6, 1.5)), t0=at('n055'), drift=-1),
        zoom=(1.0, 1.08), hud=DT('2024'), beats=[1.6], sfx=[(0, 'falling'), (1.0, 'stamp'), (1.6, 'tick')])
    multi('n056', [(.5, lambda t0, d: dict(draw=wide('night/seabed_close', overlay=lambda c, t: P.bubbles(c, 1090, 560, 1.0, t=t, spark=1), t0=t0), zoom=(1.0, 1.15), focus=((1090, 560), (1090, 420)),
                                           sfx=[(0, 'low_tone'), (.3, 'chirp')])),
                   (.5, lambda t0, d: dict(draw=shots.plain(lambda c, t: (Wd.text_card(c, 'No sunlight. No plants.', t, dur=d), P.no_icons(c, 960, 820, .6, u=K(t, .2, d * .8))), framed=False, bg='#000000'),
                                           zoom=(1.0, 1.02), sfx=[(.3, 'type_key')]))])
    sw = act('sweetman', 640, 900, 1.0, face=.3, arms=('down', 'present'), mouth='open', brow=.3)
    add('n057', wide('night/marine_lab', back=[sw], t0=at('n057'), drift=1), zoom=(1.0, 1.08), hud=LT('Andrew Sweetman', 'Marine scientist'), beats=[2.0], sfx=[(2.0, 'tick')])
    def n058(c, t):
        P.nodule(c, 960, 560, 200, seed=5, crack=K(t, 0, .4), glow=1); P.bubbles(c, 960, 400, 1.0, t=t, spark=K(t, .8, .3)) if t > .8 else None
    add('n058', blurred('night/seabed_close', (1000, 600), overlay=lambda c, t: (dim(c, 70), n058(c, t))), zoom=(1.0, 1.08), hud=TAG('DARK OXYGEN', 1450, 300, 2.0), beats=[.8, 2.0],
        sfx=[(0, 'stamp'), (.8, 'chirp'), (2.0, 'pop')])
    add('n059', shots.card('text', D('n059'), text=tl.by_id['n059']['text'], gold_words=['Metals', 'Company.'], stage='cork', lead=.5), zoom=(1.0, 1.03), sfx=[(0, 'low_tone'), (.5, 'type_key')])
    sci = act('scientist', 1350, 950, 1.0, face=-.4, arms=('present', 'down'), mouth='smile'); say(sci, 'n060')
    add('n060', wide('night/office', back=[sci], overlay=lambda c, t: P.document(c, *kit.hand_pos(1350, 950, 1.0, ('present', 'down'), -1), .25, 'report'), t0=at('n060')),
        zoom=(1.0, 1.08), hud=LT('The Scientist', 'Dramatised'))
    talk('n061', 'executive', 'night/office', (930, 500), .2, 'The Executive', 'Dramatised (TMC disputed the findings)', dict(mouth='flat', eyes='half', brow=-.3), ('push', 'down'))
    def n062(c, t):
        for i in range(3):
            if t > i * .4: P.document(c, 520 + i * 440, lerp(-400, 540, ease_out(K(t, i * .4, .4))), .7, 'report', rot=(-4, 2, -2)[i])
        for i in range(3):
            if t > 1.4 + i * .3: PD.prop_stamp(c, 'DISPUTED', 520 + i * 440, 600, t - 1.4 - i * .3, rot=-10, size=56)
    add('n062', shots.desk(n062, 'night/desk_clean'), zoom=(1.0, 1.05), hud=TAG('CALLS TO RETRACT', 1400, 400, 3.3), beats=[1.4, 3.2], sfx=[(0, 'paper'), (1.4, 'stamp'), (1.7, 'stamp'), (2.0, 'stamp'), (3.2, 'pop')])
    def n063(c, t):
        P.lander(c, 760, lerp(300, 900, ease(K(t, 0, D('n063')))), .5, t=t)
        if t > 1.4: P.hourglass(c, 1500, 540, .6, u=K(t, 1.4, 4))
    add('n063', wide('night/midwater', overlay=n063, t0=at('n063')), zoom=(1.0, 1.06), hud=DT('2026'), beats=[1.4], sfx=[(0, 'falling'), (1.4, 'tick')])
    def n064(c, t):
        P.bubbles(c, 960, 860, 1.0, t=min(t, 1.2), n=4)
        if t > 1.6: PD.prop_stamp(c, 'PERMIT', 960, lerp(160, 260, math.sin(t * 2) * .5 + .5), 1.0, rot=-6, size=80)
    add('n064', wide('night/seabed_low', overlay=n064, t0=at('n064')), zoom=(1.0, 1.06), beats=[1.6], sfx=[(1.2, 'low_tone'), (1.6, 'whoosh')])

    # ===================================== CH4 "Who Pays" =====================================
    fade_in(4, 'Who Pays', wide('night/seabed', t0=at('chapter:4'), drift=1), zoom=(1.0, 1.04))
    add('n065', wide('night/seabed', overlay=lambda c, t: P.collector(c, lerp(2300, 1200, ease_out(K(t, 0, 2.0))), 900, .8, t=t, livery='generic'), t0=at('n065'), drift=1),
        zoom=(1.0, 1.06), sfx=[(0, 'amb:rumble', None), (.2, 'car_pass')])
    add('n066', wide('night/seabed_close', overlay=lambda c, t: P.collector(c, 1700, 980, .9, t=t, livery='generic', intake=K(t, 2.2, .3)), t0=at('n066')), zoom=(1.0, 1.08), hud=TAG('ANIMALS LIVE HERE', 1260, 380, .8, hang=(1100, 560)), beats=[.8, 2.2], sfx=[(.8, 'pop'), (2.2, 'whoosh')])
    add('n067', wide('night/seabed_low', overlay=lambda c, t: P.collector(c, 1100, 900, .8, t=t, livery='generic', intake=1, plume=K(t, 0, .6), noise=K(t, 1.3, .3)), t0=at('n067')),
        zoom=(1.0, 1.06), beats=[1.3], sfx=[(0, 'low_tone'), (1.3, 'boom')])
    def n068(c, t):
        Wd.counter(c, 960, 430, 0, 90, (t - .3) / 1.4, unit='', suffix='%', size=150, panel=False, label='of species here never named')
        for i in range(4):
            if t > 2.2 + i * .2: rect(c, 420 + i * 290, 720, 640 + i * 290, 800, PAPER, 4, r=6); Wd.text(c, 'NAME: ______', 530 + i * 290, 772, 30, NAVY, F_LABEL, 'center')
    add('n068', shots.plain(n068, stage='monitor'), zoom=(1.0, 1.04), beats=[.3, 2.2], sfx=[(.3, 'tick'), (1.7, 'ding'), (2.2, 'paper')])
    sc2 = act('scientist', 1240, 900, 1.0, face=-.3, arms=('down', 'present'), mouth='o', brow=.4); say(sc2, 'n069')
    add('n069', wide('night/marine_lab', back=[sc2], overlay=lambda c, t: P.specimen_jar(c, *kit.hand_pos(1240, 900, 1.0, ('down', 'present'), 1), .35, t=t), t0=at('n069')), zoom=(1.0, 1.1),
        focus=((1100, 560), (1200, 540)))
    talk('n070', 'scientist2', 'night/marine_lab', (640, 520), .3, 'The Second Scientist', 'Dramatised', dict(mouth='flat', eyes='half', brow=-.4))
    add('n071', wide('night/seabed_top', overlay=lambda c, t: P.growth_ruler(c, 960, 860, .8, u=K(t, .2, .4)), t0=at('n071')), zoom=(1.1, 1.0), sfx=[(.2, 'pop')])
    add('n072', shots.card('text', D('n072'), text=tl.by_id['n072']['text'], gold_words=['seconds.'], stage='blur', set_name='night/seabed_low'), zoom=(1.0, 1.03), sfx=[(.2, 'type_key')])
    add('n073', wide('day/nickel_mine', t0=at('n073')), zoom=(1.0, 1.1), hud=both(TAG("TMC'S VIEW", 320, 240, .3), TAG('RAINFOREST', 1500, 220, 2.4)), beats=[.3, 2.4],
        sfx=[(0, 'amb:hum', None), (.3, 'pop'), (2.4, 'pop')])
    def n074(c, t):
        c.save(); c.clipRect(skia.Rect(960, 0, W, H)); c.drawImage(shots.get_set('night/seabed').base, 0, 0); P.collector(c, 1440, 900, .55, t=t, livery='generic') if t > .8 else None; c.restore()
        c.drawLine(960, 0, 960, H, kit.ink(10, NAVY))
        if t > 1.4: Wd.pop_label(c, '+', 960, 560, (t - 1.4) / .3, GOLD, 220, rot=0)
    def n074_draw(c, t): c.drawImage(shots.get_set('day/nickel_mine').base, 0, 0); n074(c, t)
    add('n074', n074_draw, zoom=(1.0, 1.04), beats=[.8, 1.4], sfx=[(.8, 'whoosh'), (1.4, 'pop')])
    add('n075', shots.plain(lambda c, t: (P.nodule(c, 360, 560, 80), P.products(c, 1000, 560, 1.2, t=t, u=K(t, .2, 1.2), streams=1, src=(-640, 0)))), zoom=(1.0, 1.05), beats=[.6, 1.0],
        sfx=[(.2, 'pop'), (.6, 'pop'), (1.0, 'pop')])
    by = act('saver', 420, 1040, 1.0, face=.4, rim=DR, mouth='o', brow=.3); say(by, 'n076')
    add('n076', wide('day/showroom', back=[by], t0=at('n076')), zoom=(1.0, 1.08), hud=LT('The Buyer', 'Dramatised'))
    dlr = act('manager', 1600, 1040, 1.0, face=-.4, rim=DR, arms=('down', 'point'), mouth='smile'); say(dlr, 'n077')
    def nod_icon(c, t):
        if t > .6: c.drawCircle(1100, 800, 70, fp(GOLD, 80, blur=20)); P.nodule(c, 1100, 800, 40, seed=5)
    add('n077', wide('day/showroom', back=[dlr], overlay=nod_icon, t0=at('n077')), zoom=(1.0, 1.1), focus=((1300, 700), (1300, 680)), hud=LT('The Dealer', 'Dramatised'), sfx=[(.6, 'ding')])
    def n078(c, t):
        P.chessboard(c, 960, 1000, 1.0, red=K(t, 0, .6), blue=K(t, .8, .6))
        if t > 2.4: PI.price_tag(c, 1450, 560, 1.0, price='$?', u=K(t, 2.4, .4))
    add('n078', wide('night/seabed_low', overlay=n078, t0=at('n078'), drift=-1), zoom=(1.05, 1.15), beats=[.8, 2.4], sfx=[(.2, 'low_tone'), (2.4, 'cash')])
    add('n079', wide('night/isa_hall', overlay=lambda c, t: P.rule_book(c, 960, 560, .32, open_k=1, blank=True) if t > 1.5 else None, t0=at('n079')), zoom=(1.0, 1.08), hud=PT('Kingston'), beats=[1.5], sfx=[(0, 'whoosh'), (1.5, 'page')])
    def n080(c, t):
        P.document(c, 960, 560, .6, 'application')
        if t > 1.5: PD.prop_stamp(c, 'DECISION', 960, lerp(240, 300, math.sin(t * 2) * .5 + .5), .9, rot=-6, size=60)
    add('n080', wide('night/commerce_room', overlay=n080, t0=at('n080')), zoom=(1.0, 1.08), hud=PT('Washington'), beats=[1.5], sfx=[(0, 'whoosh'), (1.5, 'pop')])
    add('n081', wide('night/midwater', overlay=lambda c, t: (P.collector(c, 900, lerp(500, 680, ease(K(t, 0, 4))), .5, t=t), mini_gauge(c, 17500 * ease_out(K(t, 1.8, 1.2)))), t0=at('n081')), zoom=(1.0, 1.08), beats=[1.8], sfx=[(0, 'low_tone'), (1.8, 'tick')])

    # ===================================== ENDING =====================================
    add('n082', hand_scene(lambda c, t: P.hand_rock(c, 960, lerp(900, 560, ease_out(K(t, 0, .9))), 1.0, t=t), at('n082')), zoom=(1.0, 1.06), hud=TAG('THE SAME ROCK', 1380, 300, 2.0, hang=(1060, 470)), beats=[2.0], sfx=[(.2, 'whoosh'), (2.0, 'pop')])
    def n083(c, t):
        P.hand_rock(c, 960, 560, 1.0, crack=K(t, 1.2, .4), glow=K(t, 1.2, .4), t=t)
        if t > .2: Wd.tag(c, 'MILLIONS OF YEARS', 1400, 300, (t - .2) / .4)
        if t > 2.6: P.bubbles(c, 960, 420, .7, t=t - 2.6, n=2)
    add('n083', hand_scene(n083, at('n083')), zoom=(1.06, 1.18), beats=[1.2, 2.6], sfx=[(.2, 'pop'), (1.2, 'ding'), (2.6, 'chirp')])
    add('n084', blurred('night/seabed_low', (960, 600), overlay=lambda c, t: (dim(c, 70), P.hands_pass(c, 960, 640, 1.0, u=K(t, .2, D('n084') * .8), t=t))), zoom=(1.0, 1.04), sfx=[(.4, 'whoosh'), (1.4, 'whoosh')])
    def n085(c, t):
        P.chessboard(c, 960, 1000, 1.0, red=K(t, 0, .4), blue=K(t, 1.0, .4), nauru=K(t, 2.0, .4), door=K(t, 2.6, .6))
    add('n085', wide('night/seabed_low', overlay=n085, t0=at('n085')), zoom=(1.0, 1.1), beats=[1.0, 2.0, 2.6], sfx=[(0, 'pop'), (1.0, 'pop'), (2.0, 'pop'), (2.6, 'whoosh')])
    card('n086', None, ['pick'])
    add('n087', wide('night/seabed_close', overlay=lambda c, t: dim(c, int(140 * K(t, 2.0, 1.5))), t0=at('n087')), zoom=(1.0, 1.12), focus=((960, 600), (1090, 640)), beats=[2.0], sfx=[(0, 'low_tone'), (2.0, 'falling')])
    S.append(dict(name='outro', dur=tl.dur('outro', 'endscreen'), draw=wide('night/seabed_close', t0=at('outro')),
                  hud=lambda c, t: PI.subscribe_button(c, 960, 720, 1.25, u=K(t, .3, .5), click=K(t, 1.6, .8)), zoom=(1.12, 1.14), sfx=[(.3, 'pop'), (1.7, 'pickup'), (1.8, 'ding')]))
    S.append(dict(name='endscreen', dur=tl.dur('endscreen', 'end'), draw=lambda c, t: A.end_screen(c, t), zoom=(1, 1)))
    return S
