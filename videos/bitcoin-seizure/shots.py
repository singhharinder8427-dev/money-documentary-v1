"""Shot list - "How the US Seized $15 Billion in Bitcoin From a Scam Empire" (~5:20, NO end screen, NO wallet chapter).
Follows shot_plan.md (84 pictures). Only LOCKED assets (ASSET_LIBRARY.md): cast chen / judge + roles, the night/* Bitcoin Seizure sets,
props_btc (wallet, address match, gold coins, golden key, watch, yacht, jet, painting, gavel), logos.prince_crown, anim flags.
Owner rules: one continuous film - chapter changes are widgets.chapter_fade OVER the moving first scene; the title fades in over the
moving mining farm; every set runs its living background; subscribe ending (n073) runs to the last frame. Chen Zhi speaks only his
documented quote (n045). Stamps gold, bitcoin coins gold, orange = losses only. No violence on screen.
QA: make_video.py qa (3 frames per shot) before any render (CLAUDE.md 4b). Sounds are tuned after the owner approves the shots."""
import math, skia, json as _json, pathlib as _pl
from engine import shots, widgets as Wd, anim as A, kit, props, props_dc as PD, props_ipo as P, props_btc as B, logos, ambience
from engine.actor import Actor
from engine.core import W, H, GOLD, ORANGE, WHITE, NAVY, PAPER, F_LABEL, F_TYPE, F_TITLE
from engine.kit import rect, fp, ease, ease_out, K, lerp, circ, poly

_SCRIPT = _json.load(open(_pl.Path(__file__).resolve().parent / 'script.json', encoding='utf-8'))
SHOT_BREAKS = tuple(l['id'] for l in _SCRIPT['lines'])          # every line starts its own picture
NR = '#9FB8F0'                                                  # night rim light
INKN = ambience.NIGHT_INK
SOFT = '#9DB0DA'

# ---------- living backgrounds, placed once per set ----------
ambience.enable()
ambience.AMBIENCE.update({
    'night/mining_farm': [('leds', dict(rect=(40, 260, 560, 800), cols=6, rows=10)), ('leds', dict(rect=(1360, 260, 1880, 800), cols=6, rows=10)),
                          ('fan', dict(x=960, y=420, r=70)), ('dust', dict(rect=(700, 120, 1220, 700), n=20))],
    'night/prince_hq': [('birds', dict(y=60, n=4, period=9)), ('cars', dict(y=1010, n=2, period=7, s=.9)),
                        ('window_lights', dict(rects=[(1006, 360, 1554, 398), (540, 466, 980, 520)], period=7))],
    'night/compound': [('moths', dict(x=1140, y=740, n=4)), ('dust', dict(rect=(900, 600, 1500, 900), n=14))],
    'night/scam_floor': [('leds', dict(rect=(60, 600, 1860, 640), cols=24, rows=1)), ('dust', dict(rect=(200, 60, 1700, 500), n=16))],
    'night/phone_farm': [('leds', dict(rect=(74, 140, 1850, 800), cols=48, rows=10))],
    'night/brooklyn_court': [('cars', dict(y=1010, n=2, period=7, d=-1, s=.9)), ('silhouettes', dict(y=900, n=4, s=.6, speed=50)),
                             ('birds', dict(y=60, n=4, period=10))],
    'night/courtroom': [('dust', dict(rect=(400, 40, 1500, 600), n=18))],
    'night/courtroom_bench': [('dust', dict(rect=(400, 40, 1500, 600), n=18))],
    'night/auction': [('flashes', dict(region=(0, 760, 1920, 1000), rate=1.2))],
    'night/gala': [('gold_dust', dict(n=30, region=(0, 0, 1920, 700))), ('flashes', dict(region=(0, 600, 1920, 900), rate=1.0))],
    'night/kitchen': [('clock', dict(x=1500, y=200, r=50))],
    'night/desk_clean': [('dust', dict(rect=(1000, 480, 1900, 1060), n=18))],
    'night/investigation_room': [('dust', dict(rect=(500, 200, 1400, 800), n=16))],
    'night/newsroom': [('screen', dict(rect=(160, 110, 414, 272), kind='chart', v=WHITE)), ('screen', dict(rect=(760, 310, 1016, 476), kind='chart', v=WHITE))],
})

def build(tl):
    S = []; at = tl.at; mouths = tl.mouths()
    order = [l['id'] for l in tl.lines]
    def mk(ev): return f"chapter:{ev['n']}" if ev['kind'] == 'chapter' else ev['kind']
    def nxt(lid):
        i = order.index(lid); cands = [e for e in tl.events if e['t0'] > tl.start(lid) + .01]
        nl = order[i + 1] if i + 1 < len(order) else None
        ev = min(cands, key=lambda e: e['t0']) if cands else None
        if ev and (nl is None or ev['t0'] < at(nl)): return mk(ev)
        return nl
    def add(lid, draw, **kw): S.append(dict(name=lid, dur=tl.dur(lid, nxt(lid)), draw=draw, **kw))
    def multi(lid, parts):
        """One line, several pictures: parts = [(fraction, mk), ...]; mk(t0) -> dict(draw=..., **shot kwargs)."""
        d = tl.dur(lid, nxt(lid)); t = at(lid); tot = sum(f for f, _ in parts)
        for i, (f, m) in enumerate(parts):
            dd = d * f / tot; S.append(dict(name=lid if i == 0 else f'{lid}_{i + 1}', dur=dd, **m(t))); t += dd
    def nxt_ev(marker):
        t0 = at(marker); later = [l for l in order if at(l) > t0 + .01]; ev = [e for e in tl.events if e['t0'] > t0 + .01]
        c1 = at(later[0]) if later else 1e9; c2 = min((e['t0'] for e in ev), default=1e9)
        if c2 < c1: return mk(min(ev, key=lambda e: e['t0']))
        return later[0] if later else 'end'
    def fade_in(n, title, draw, **kw):
        """Chapter change: the chapter's first scene is already moving, the chapter_fade card dims over it."""
        m = f'chapter:{n}'; d = tl.dur(m, nxt_ev(m)); hud0 = kw.pop('hud', None)
        def hud(c, t):
            if hud0: hud0(c, t)
            Wd.chapter_fade(c, n, title, t / d)
        S.append(dict(name=f'chapter{n}', dur=d, draw=draw, hud=hud, **kw))
    def say(a, lid): return a.say(tl, lid, mouths)
    D = lambda lid: tl.dur(lid, nxt(lid))
    shake = lambda hit: A.stamp_shake(hit)
    plain = shots.plain
    HUDPOP = lambda txt, x, y, t0, col=GOLD, size=96, rot=-4: (lambda c, t: Wd.pop_label(c, txt, x, y, (t - t0) / .4, col, size, rot=rot))
    LT = lambda name, role, t0=.3, **kw: (lambda c, t: Wd.lower_third(c, name, role, (t - t0) / .5, **kw))
    PT = lambda place, sub=None, t0=.2, y=120: (lambda c, t: Wd.place_tag(c, place, (t - t0) / .4, sub, y))
    SRC = lambda s_: (lambda c, t: Wd.text(c, s_, 1820, 112, 34, SOFT, F_LABEL, 'right', stroke=6))
    def both(*fs): return lambda c, t: [f(c, t) for f in fs if f]
    def desk(overlay): return shots.desk(overlay, 'night/desk_clean')
    def wide(set_name, back=(), front=(), overlay=None, t0=0.0, amb=()): return shots.wide(set_name, back, front, overlay=overlay, t0=t0, amb=amb)
    class _Nobody:
        def draw(self, c, t, abs_t=None): pass
    def blurred(set_name, focus, overlay=None, t0=0.0, zoom=1.5): return shots.closeup(set_name, _Nobody(), focus=focus, overlay=overlay, t0=t0, zoom=zoom)
    def talk(lid, who, set_name, focus, face, tag=None, role=None, expr=None, pose=('down', 'down'), zoom=(1.0, 1.06), overlay=None, extra_hud=None):
        """Dialogue close-up with the name + role lower-third (standing rule)."""
        a = Actor(who, 960, 1390, 2.15, face=face, rim=NR).pose(.2, pose).expression(0, **(expr or {}))
        say(a, lid)
        def hud(c, t):
            if tag: Wd.lower_third(c, tag, role, (t - .3) / .5)
            if extra_hud: extra_hud(c, t)
        add(lid, shots.closeup(set_name, a, focus=focus, overlay=overlay, t0=at(lid)), zoom=zoom, hud=hud)
        return a
    def card(lid, gold): add(lid, shots.card('text', D(lid), text=tl.by_id[lid]['text'], gold_words=gold), zoom=(1.0, 1.02))

    # ---------- small shared drawings (shot-specific, built on locked props) ----------
    def dim(c, a=110): c.drawRect(skia.Rect(0, 0, W, H), fp(NAVY, a))
    def clock2h(c, t, x=960, y=520, s=1.0, dur=1.6):
        """Framed clock: the minute hand runs two full turns (two hours) in `dur` seconds."""
        c.save(); c.translate(x, y); c.scale(s, s)
        circ(c, 0, 0, 230, PAPER, 10); circ(c, 0, 0, 200, None, 4, v='#B8B0A0')
        for k in range(12): a_ = math.radians(k * 30); c.drawLine(170 * math.cos(a_), 170 * math.sin(a_), 192 * math.cos(a_), 192 * math.sin(a_), kit.ink(6, NAVY))
        k = ease(K(t, .1, dur)); am = math.radians(-90 + 720 * k); ah = math.radians(-90 + 60 * k)
        c.drawLine(0, 0, 150 * math.cos(am), 150 * math.sin(am), kit.ink(10, NAVY)); c.drawLine(0, 0, 100 * math.cos(ah), 100 * math.sin(ah), kit.ink(14, NAVY))
        circ(c, 0, 0, 14, GOLD, 4); c.restore()
        if k > .2: Wd.pop_label(c, f'{int(round(2 * k * 60)) // 60}h {int(round(120 * k)) % 60:02d}m', x, y + 330 * s, 1, GOLD, 80, rot=-3)
    def chain_screen(c, t, q=False):
        """Monitor with scrolling bitcoin addresses (or '???')."""
        rect(c, 1180, 140, 1820, 560, '#1E2026', 6, r=14); rect(c, 1200, 160, 1800, 540, '#0D1630', 3, r=8)
        if q: Wd.text(c, '? ? ?', 1500, 400, 140, GOLD, F_TITLE, 'center'); return
        c.save(); c.clipRect(skia.Rect(1200, 166, 1800, 534))
        for i in range(7):                                              # 7 rows over a 378 px loop: rows never overlap (owner QA, 30 Nov)
            y = 200 + ((i * 54 + t * 60) % 378); Wd.text(c, f'bc1q{(i * 7919) % 99991:05d}...{(i * 31) % 97:02d}x  -> ?', 1230, y, 30, SOFT, F_TYPE)
        c.restore()
    def giant_vault(c, t, drain=0.0):
        B.wallet(c, 960, 380, 1.15, t=t, drain=drain, addr='LUBIAN WALLETS')
    def icons3(c, t):
        """House / bank / casino chip pop in over the HQ (Prince Group's businesses)."""
        for i, (x, kind) in enumerate(((560, 'house'), (960, 'bank'), (1360, 'chip'))):
            k = kit.pop(K(t, .2 + i * .3, .35))
            if k <= 0: continue
            c.save(); c.translate(x, 330); c.scale(k, k); circ(c, 0, 0, 120, NAVY, 6); circ(c, 0, 0, 104, None, 4, v=GOLD)
            if kind == 'house': poly(c, [(-60, 10), (0, -50), (60, 10)], GOLD, 5); rect(c, -44, 10, 44, 60, GOLD, 5)
            elif kind == 'bank':
                poly(c, [(-66, -20), (0, -60), (66, -20)], GOLD, 5)
                for xx in (-44, -14, 16, 46): rect(c, xx - 8, -16, xx + 8, 44, GOLD, 3)
                rect(c, -66, 44, 66, 58, GOLD, 4)
            else:
                circ(c, 0, 0, 64, GOLD, 6); circ(c, 0, 0, 40, '#7A2E2E', 4)
                for a_ in range(0, 360, 60): c.save(); c.rotate(a_); rect(c, -8, -64, 8, -48, WHITE, 2); c.restore()
            c.restore()
            Wd.text(c, ('PROPERTY', 'A BANK', 'A CASINO HOTEL')[i], x, 500, 40, WHITE, F_LABEL, 'center', stroke=8)
    WORLD = [  # rough continent outlines (lon, lat), drawn fresh in our flat style (owner QA, 30 Nov: a real map, not ovals)
        [(-168, 66), (-162, 70), (-140, 70), (-125, 70), (-95, 72), (-80, 73), (-62, 67), (-55, 52), (-66, 45), (-70, 42), (-76, 35), (-81, 31), (-80, 25), (-82, 29),
         (-90, 30), (-97, 27), (-97, 21), (-92, 18), (-87, 21), (-88, 15), (-83, 9), (-78, 8), (-85, 11), (-92, 14), (-105, 20), (-112, 29), (-110, 23), (-117, 32),
         (-124, 40), (-124, 48), (-130, 55), (-140, 60), (-152, 60), (-165, 62)],
        [(-55, 60), (-44, 60), (-20, 70), (-20, 82), (-60, 82), (-70, 77), (-55, 70)],
        [(-78, 8), (-60, 10), (-50, 0), (-35, -6), (-39, -15), (-48, -28), (-58, -38), (-65, -42), (-68, -52), (-72, -53), (-75, -45), (-71, -30), (-70, -18), (-76, -14), (-81, -5), (-80, 1)],
        [(-17, 21), (-10, 30), (-6, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 12), (40, -2), (40, -15), (35, -25), (28, -33), (20, -35), (17, -29), (12, -17), (13, -6), (9, 4), (-8, 4), (-15, 11)],
        [(-9, 37), (-9, 43), (-2, 44), (-5, 48), (2, 51), (8, 54), (5, 60), (12, 66), (25, 71), (40, 68), (60, 70), (80, 73), (100, 77), (140, 72), (180, 68), (170, 60), (160, 58),
         (142, 52), (135, 43), (129, 35), (122, 40), (121, 31), (118, 24), (108, 21), (106, 10), (103, 11), (100, 13), (104, 1), (100, 4), (98, 8), (98, 16), (94, 17), (91, 22),
         (86, 20), (80, 15), (77, 8), (73, 17), (67, 25), (57, 25), (56, 27), (50, 30), (48, 29), (56, 24), (59, 22), (52, 16), (43, 13), (39, 21), (34, 29), (34, 31), (36, 36),
         (28, 37), (26, 40), (23, 36), (20, 40), (13, 45), (16, 40), (12, 38), (8, 44), (3, 43), (-1, 37)],
        [(-5, 50), (1, 51), (-2, 56), (-3, 58), (-6, 57)], [(130, 31), (141, 36), (142, 41), (141, 45), (139, 40), (132, 34)],
        [(95, 5), (106, -6), (103, -5)], [(109, 1), (117, 7), (119, 1), (116, -4), (110, -3)], [(118, -9), (141, -3), (147, -8), (138, -8)],
        [(114, -22), (122, -17), (130, -12), (137, -12), (142, -11), (146, -19), (153, -26), (150, -37), (141, -38), (131, -31), (116, -35), (114, -26)]]
    PINS = [(116, 40), (114, 22), (113.5, 22.2), (121, 25), (139, 36), (127, 37), (106, 21), (102, 18), (100, 14), (96, 17), (101, 3), (104, 1.3), (107, -6), (121, 14), (77, 28),
            (55, 25), (51, 25), (-0.1, 51.5), (33, 35), (7.4, 46.9), (13, 52), (2, 49), (134, 7.5), (149, -35), (-77, 39), (-75, 45), (-81, 19), (-64.6, 18.4), (57.5, -20), (32.8, 39.9), (-46, -23)]
    def lonlat(lon, lat): return 960 + lon * 4.6, 500 - lat * 4.6
    def globe_pins(c, t):
        """Flat world map with 30+ gold pins popping out from Cambodia."""
        Wd.framed_bg(c)
        for poly_ in WORLD:
            pth = skia.Path(); pth.addPoly([skia.Point(*lonlat(*q)) for q in poly_], True); c.drawPath(pth, fp('#3D5A8A')); c.drawPath(pth, kit.ink(4, '#1B2A52'))
        home = lonlat(105, 12)
        for i, (lo, la) in enumerate(PINS):
            px, py = lonlat(lo, la); k = kit.pop(K(t, .2 + i * .05, .25))
            if k > 0: c.drawLine(*home, px, py, kit.ink(2, GOLD, 120)); circ(c, px, py, 11 * k, GOLD, 3)
        circ(c, *home, 22, '#E00025', 5)
        Wd.counter(c, 1500, 800, 0, 30, (t - .2) / 1.4, unit='', suffix='+ COUNTRIES', size=80, label='per the Justice Department')
    def us_map(c, t, fill=0.0):
        """Rough flat US outline that fills orange (losses)."""
        Wd.framed_bg(c)
        LL = [(-124.7, 48.4), (-123, 49), (-95.2, 49), (-95.2, 49.4), (-89.6, 48), (-84.8, 46.5), (-82.4, 45.3), (-82.5, 43), (-79, 43.3), (-76.3, 44.2), (-74.7, 45),
              (-71.5, 45), (-70, 46.7), (-69.2, 47.4), (-67.8, 47.1), (-67, 44.9), (-70.2, 43.6), (-70.6, 42.6), (-70, 41.7), (-71.9, 41.3), (-74, 40.6), (-74, 39),
              (-75.5, 38.5), (-76, 37), (-75.5, 35.2), (-77.9, 33.9), (-79.2, 33.2), (-81, 32), (-81.4, 30.4), (-80, 26.8), (-80.4, 25.2), (-81.1, 25.1), (-81.8, 26.5),
              (-82.8, 28), (-83, 29.2), (-84.3, 30), (-86.5, 30.4), (-88, 30.4), (-89.6, 30.2), (-89.2, 29.2), (-90.5, 29.1), (-93.8, 29.7), (-94.8, 29.3), (-97.2, 27.6),
              (-97.2, 25.9), (-99.2, 26.5), (-101.4, 29.8), (-103, 29), (-104.5, 29.6), (-106.5, 31.8), (-108.2, 31.8), (-108.2, 31.3), (-111.1, 31.3), (-114.8, 32.5),
              (-117.1, 32.5), (-118.4, 33.8), (-120.6, 34.6), (-121.9, 36.6), (-122.5, 37.8), (-123.8, 39.8), (-124.4, 40.4), (-124.2, 42), (-124, 46.2)]
        pts = [(960 + (lo + 95.85) * 16, 510 - (la - 37) * 20) for lo, la in LL]          # real outline, lon/lat -> frame (owner QA, 30 Nov)
        p = skia.Path(); p.addPoly([skia.Point(*q) for q in pts], True)
        c.drawPath(p, fp('#2B3F70')); c.save(); c.clipPath(p, doAntiAlias=True)
        c.drawRect(skia.Rect(0, 770 - 520 * ease(fill), W, 790), fp(ORANGE, 200)); c.restore(); c.drawPath(p, kit.ink(8))
        Wd.text(c, 'UNITED STATES', 960, 530, 64, WHITE, F_TITLE, 'center', stroke=10)
    def ledger_rows(c, t):
        A.ledger(c, 960, 540, t, [('ROOM 4', 'FAKE CRYPTO APP'), ('ROOM 5', 'FAKE CRYPTO APP'), ('ROOM 6', 'FAKE ROMANCE'), ('ROOM 7', 'FAKE CRYPTO APP')], title='PROFITS BY ROOM')
        Wd.text(c, 'PROFITS BY ROOM', 420, 280, 54, NAVY, F_LABEL)                                       # left page filled too
        for i, (a_, b_) in enumerate((('ROOM 1', 'FAKE CRYPTO APP'), ('ROOM 2', 'FAKE ROMANCE'), ('ROOM 3', 'FAKE CRYPTO APP'))):
            if t > 1.0 + i * .3: Wd.text(c, a_, 420, 370 + i * 70, 40, NAVY, F_TYPE); Wd.text(c, b_, 920, 370 + i * 70, 40, NAVY, F_TYPE, 'right')
    def luxury(kind):
        """Watch on the desk, yacht over the gala, jet over the night sky (owner QA, 30 Nov: no plain frames in a row)."""
        def item(c, t):
            k = kit.pop(K(t, .05, .3)); c.save(); c.translate(960, 520); c.scale(k, k)
            {'watch': lambda: B.watch(c, 0, 0, 2.0, t=t), 'yacht': lambda: B.yacht(c, 0, 0, 1.4, t=t), 'jet': lambda: B.jet(c, 0, 0, 1.4)}[kind](); c.restore()
        if kind == 'watch': return desk(item)
        return blurred('night/gala' if kind == 'yacht' else 'night/prince_hq', (960, 500) if kind == 'yacht' else (960, 300), overlay=lambda c, t: (dim(c, 70), item(c, t)))
    def two_addresses(u): return lambda c, t: (Wd.framed_bg(c), B.address_match(c, 960, 480, 1.3, u=min(1, max(0, (t - .2) / u))))
    def year_flip(c, x, y, t, y0, y1, dur, s=1.3):
        k = K(t, .15, dur); yr = int(round(lerp(y0, y1, ease(k)))); c.save(); c.translate(x, y); c.scale(s, s)
        rect(c, -180, -200, 180, 220, PAPER, 6, r=10); rect(c, -180, -200, 180, -110, NAVY, 6, r=10)
        Wd.text(c, 'YEAR', 0, -140, 42, WHITE, F_LABEL, 'center'); Wd.text(c, str(yr), 0, 100, 112, NAVY, F_TITLE, 'center')
        ph = (t * 5) % 1.0
        if 0 < k < 1 and ph > .08: c.save(); c.translate(ph * 520, -60 - ph * 380); c.rotate(ph * 60); rect(c, -150, -120, 150, 150, PAPER, 4); c.restore()
        c.restore()
    def claimants(c, t, n_cards):
        """Name cards on the claimant tables, appearing one by one."""
        names = ['VICTIMS', 'PRINCE GROUP', 'LUBIAN', 'CHEN ZHI', '9/11 FAMILIES']
        spots = [(340, 815), (620, 815), (1220, 815), (1500, 815), (960, 640)]
        for i in range(min(n_cards, len(names))):
            k = kit.pop(K(t, .2 + i * .45, .3))
            if k <= 0: continue
            x, y = spots[i]; c.save(); c.translate(x, y); c.scale(k, k); rect(c, -130, -40, 130, 30, PAPER, 5, r=4)
            Wd.text(c, names[i], 0, 6, 34 if len(names[i]) < 12 else 28, NAVY, F_LABEL, 'center'); c.restore()
    def searchlight(c, t, x=1520, y=270):
        a_ = math.radians(110 + 35 * math.sin(t * .9)); L_ = 1300
        p = skia.Path(); p.moveTo(x, y); p.lineTo(x + L_ * math.cos(a_ - .08), y + L_ * math.sin(a_ - .08)); p.lineTo(x + L_ * math.cos(a_ + .08), y + L_ * math.sin(a_ + .08)); p.close()
        c.drawPath(p, fp('#FFF4D6', 60, blur=10, blend=skia.BlendMode.kPlus))
    def grip(c, x=960, y=560, s=.9):
        """Hand holding a phone (centre x, y, scale s) from the bottom right, so the phone never floats."""
        x1, y1, x0, y0 = x + 170 * s, y + 380 * s, x + 520 * s, y + 900 * s
        f = max(1.0, (H + 160 - y1) / (y0 - y1))                        # arm starts below the frame edge, never mid-air (owner QA, 30 Nov)
        A.sleeve(c, x1 + (x0 - x1) * f, y1 + (y0 - y1) * f, x1, y1, w=150 * s)
    def hand_gavel(c, hx, hy, s, slam, down=0.0, skin='#E9C09A'):
        """Gavel gripped at a character's hand (hx, hy): raised at slam 0, strikes the sound block at slam 1 (angle `down`)."""
        a = lerp(-60, down, ease_out(min(max(slam, 0), 1))); bx, by = hx + 125 * s * math.cos(math.radians(down)), hy + 125 * s * math.sin(math.radians(down))
        rect(c, bx - 60 * s, by + 38 * s, bx + 60 * s, by + 62 * s, '#7A4E2E', 4, r=6)                  # sound block under the strike point
        c.save(); c.translate(hx, hy); c.rotate(a); c.scale(s, s)
        rect(c, -10, -9, 130, 9, '#9A6A3E', 5, r=6); rect(c, 100, -38, 150, 38, '#7A4E2E', 6, r=12); rect(c, 118, -38, 130, 38, GOLD, 0); c.restore()
        circ(c, hx, hy, 15 * s * 2.0, skin, 5)                                                          # fist over the handle
        if slam >= 1:
            for k in range(5): a_ = math.radians(200 + k * 35); c.drawLine(bx + 60 * s * math.cos(a_), by + 50 * s + 40 * s * math.sin(a_), bx + 95 * s * math.cos(a_), by + 50 * s + 75 * s * math.sin(a_), kit.ink(5, GOLD))
    def saver_phone(msgs, title='Messages', every=.6):
        return lambda c, t: (dim(c, 80), A.phone_screen(c, 960, 560, t, msgs, s=.9, every=every, title=title), grip(c))
    def fake_app(c, t, crash=False, stamp_t=None):
        """Phone with a fake crypto app: the balance only goes up; crash=True greys WITHDRAW out."""
        c.save(); c.translate(960, 560); c.scale(.9, .9)
        rect(c, -260, -480, 260, 480, '#1B1D26', 8, r=56); rect(c, -232, -420, 232, 420, '#0F1A38', 4, r=20)
        Wd.text(c, 'CRYPTO PROFIT PRO', 0, -350, 38, GOLD, F_LABEL, 'center'); Wd.text(c, 'BALANCE', 0, -270, 30, SOFT, F_LABEL, 'center')
        bal = 12000 + 48000 * ease(K(t, .2, 1.6)); Wd.text(c, f'${bal:,.0f}', 0, -200, 76, WHITE, F_TITLE, 'center')
        pts = [(-190 + i * 40, 120 - 12 * i - 16 * math.sin(i * 1.3) * (i % 2)) for i in range(11)]
        n = 1 + int(10 * min(1, K(t, .2, 1.6)))
        for i in range(n - 1): c.drawLine(*pts[i], *pts[i + 1], kit.ink(8, GOLD))
        rect(c, -180, 260, 180, 360, '#3A3E48' if crash else GOLD, 5, r=20)
        Wd.text(c, 'WITHDRAW', 0, 326, 46, '#7A7F8C' if crash else NAVY, F_LABEL, 'center'); c.restore()
        grip(c)
        if stamp_t is not None: PD.prop_stamp(c, 'FAKE', 960, 640, t - stamp_t, rot=-10, size=150)

    # ===================================== HOOK =====================================
    # 1-2  n001: close on a miner pulling back -> the giant LuBian vault over a tiny analyst (thesis object)
    def n001a(t0): return dict(draw=wide('night/mining_farm', t0=t0), zoom=(2.2, 1.3), focus=((420, 420), (700, 480)), hud=PT('LuBian mining pool', 'Dec 2020'), sfx=[(0, 'amb:hum', None)])
    tiny = Actor('analyst', 960, 1000, .45, face=.2, rim=NR).expression(0, mouth='o', eyes='wide', brow=.6).pose(.2, ('down', 'down'))
    def n001b(t0): return dict(draw=wide('night/mining_farm', front=[tiny], overlay=lambda c, t: giant_vault(c, t), t0=t0), zoom=(1.0, 1.08), focus=((960, 520), (960, 500)), sfx=[(0, 'amb:hum', None)])
    multi('n001', [(.5, n001a), (.5, n001b)])
    # 3-4  n002 (a) the two-hour clock; (b) the vault drains, coins pour out, BTC counter (orange = loss)
    def n002a(t0): return dict(draw=blurred('night/mining_farm', (960, 500), overlay=lambda c, t: (dim(c, 90), clock2h(c, t, dur=max(.8, D('n002') * .35)))), zoom=(1.0, 1.15),
                               sfx=[(.1 + i * .12, 'tick') for i in range(8)])
    def n002b(t0): return dict(draw=wide('night/mining_farm', overlay=lambda c, t: (giant_vault(c, t, drain=K(t, .1, 1.6)), Wd.counter(c, 960, 790, 0, 127_271, (t - .2) / 1.2, unit='', suffix=' BTC', loss=True, size=84)),
                               t0=t0), zoom=(1.08, 1.2), focus=((960, 480), (1100, 520)), sfx=[(.2, 'cash'), (.7, 'coin'), (1.1, 'coin'), (1.5, 'low_tone')])
    multi('n002', [(.4, n002a), (.6, n002b)])
    # 5-6  analysts at a blockchain screen
    talk('n003', 'analyst', 'night/investigation_room', (700, 520), .4, 'The Analyst', 'Dramatised', dict(mouth='flat', brow=.6), ('point', 'down'), overlay=lambda c, t: chain_screen(c, t))
    talk('n004', 'grad', 'night/investigation_room', (1250, 520), -.4, 'The Second Analyst', 'Dramatised', dict(mouth='flat', eyes='half', brow=.3), ('shrug', 'shrug'), zoom=(1.0, 1.2),
         overlay=lambda c, t: (rect(c, 100, 140, 740, 560, '#1E2026', 6, r=14), rect(c, 120, 160, 720, 540, '#0D1630', 3, r=8), Wd.text(c, '? ? ?', 420, 400, 140, GOLD, F_TITLE, 'center')))
    # 7-8  n005 (a) the Brooklyn courthouse; (b) the wallet on an evidence easel, $15B counter
    def n005a(t0): return dict(draw=wide('night/brooklyn_court', t0=t0), zoom=(1.0, 1.25), focus=((960, 560), (960, 760)), whip_in=True, hud=PT('Brooklyn, New York', 'Oct 2025'), sfx=[(0, 'whoosh'), (0, 'amb:murmur', None)])
    def easel_wallet(c, t, cnt=True):
        c.drawLine(820, 420, 760, 900, kit.ink(10, '#6A4A30')); c.drawLine(1100, 420, 1160, 900, kit.ink(10, '#6A4A30'))
        B.wallet(c, 960, 520, .75, addr='EVIDENCE: 127,271 BTC')
        if cnt: Wd.counter(c, 960, 790, 0, 15_000_000_000, (t - .2) / 1.2, size=90, label='worth about, Oct 2025')
    def n005b(t0): return dict(draw=wide('night/courtroom', overlay=easel_wallet, t0=t0), zoom=(1.0, 1.1), focus=((960, 560), (960, 600)), sfx=[(.2, 'tick'), (1.4, 'ding')])
    multi('n005', [(.5, n005a), (.5, n005b)])
    # 9  n006 the giant evidence folder slams down next to a tiny figure on the desk
    def folder_slam(c, t):
        k = ease_out(K(t, .1, .3)); c.save(); c.translate(0, -(1 - k) * 600); PD.memo_folder(c, 900, 520, 1.6, rot=-4, label_text='UNITED STATES v. CHEN ZHI'); c.restore()
        c.save(); c.translate(1560, 860); c.scale(.6, .6); circ(c, 0, -176, 26, INKN); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -150, 34, -10), 26, 26), fp(INKN)); c.restore()
        PD.prop_stamp(c, 'EVIDENCE', 900, 560, t - .6, rot=-8, size=120)
    add('n006', desk(folder_slam), zoom=(1.0, 1.08), shake=shake(.4), sfx=[(.35, 'stamp'), (.6, 'stamp')])
    # 10  n007 typed card, the golden key glints under it
    add('n007', lambda c, t: (shots.card('text', D('n007'), text=tl.by_id['n007']['text'], gold_words=['keys.'])(c, t), B.golden_key(c, 960, 860, .7, glint=K(t, D('n007') * .6, .6))), zoom=(1.0, 1.02))
    # 11-12  n008 (a) the key spins in the dark; (b) whip to the Prince crown sign
    def keyspin(c, t): c.clear(kit.hx('#0D1630')); ambience.gold_dust(c, t, 30); B.golden_key(c, 960, 540, 1.6, rot=-20 + 40 * math.sin(t * 1.2), glint=(t * .8) % 1)
    def n008a(t0): return dict(draw=keyspin, zoom=(1.0, 1.1))
    def n008b(t0): return dict(draw=wide('night/prince_hq', t0=t0), zoom=(2.4, 1.6), focus=((1280, 90), (1280, 300)), whip_in=True, sfx=[(0, 'whoosh')])
    multi('n008', [(.45, n008a), (.55, n008b)])

    # ===================================== TITLE (over the moving mining farm) =====================================
    def title_over(c, t):
        d = tl.dur('title', nxt_ev('title')); u = t / d; a = ease(K(u, .05, .3)) * (1 - ease(K(u, .88, .12)))
        dim(c, int(150 * a)); k = .9 + .1 * kit.pop(K(u, .05, .3)); c.save(); c.translate(W / 2, H / 2 + 20); c.scale(k, k)
        f = skia.Font(F_TITLE, 80); parts = [('THE ', WHITE), ('$15 BILLION', GOLD), (' BITCOIN SEIZURE', WHITE)]
        tw = sum(f.measureText(s_) for s_, _ in parts); x = -tw / 2
        for s_, col in parts: Wd.text(c, s_, x, 0, 80, col, F_TITLE, stroke=12, alpha=int(255 * a)); x += f.measureText(s_)
        c.restore()
        Wd.text(c, 'WHO REALLY OWNS IT?', W / 2, H / 2 + 120, 46, SOFT, F_LABEL, 'center', stroke=8, alpha=int(255 * a * ease(K(u, .25, .25))))
    S.append(dict(name='title', dur=tl.dur('title', nxt_ev('title')), draw=wide('night/mining_farm', t0=at('title')), hud=title_over, zoom=(1.18, 1.0), focus=((960, 460), (960, 540)),
                  sfx=[(0, 'amb:hum', None)]))

    # ===================================== CH1 "The Prince" =====================================
    fade_in(1, 'The Prince', wide('night/prince_hq', t0=at('chapter:1')), zoom=(1.2, 1.05), focus=((960, 300), (960, 540)))
    def n009a(t0): return dict(draw=wide('night/prince_hq', t0=t0), zoom=(1.05, 1.0), focus=((960, 540), (960, 540)), hud=PT('Phnom Penh, Cambodia'), sfx=[(0, 'amb:murmur', None)])
    def n009b(t0): return dict(draw=wide('night/prince_hq', overlay=lambda c, t: (dim(c, 90), icons3(c, t)), t0=t0), zoom=(1.0, 1.06), sfx=[(.2, 'pop'), (.5, 'pop'), (.8, 'pop')])
    multi('n009', [(.4, n009a), (.6, n009b)])
    chen_walk = Actor('chen', 1280, 900, .6, face=-.2, rim=NR).expression(0, mouth='flat').walk_to(.1, 1.6, 960).pose(1.7, ('down', 'down'))
    add('n010', wide('night/prince_hq', front=[chen_walk], t0=at('n010')), zoom=(1.3, 1.7), focus=((1150, 640), (960, 660)), hud=LT('Chen Zhi', 'Chairman, Prince Group', .8), sfx=[(.1, 'steps', 1.5)])
    add('n011', plain(globe_pins), zoom=(1.0, 1.06), sfx=[(.2 + i * .05, 'pop') for i in range(0, 31, 5)] + [(1.6, 'ding')])
    # 18-20  gala: investor / banker / investor (Chen in the background)
    talk('n012', 'investor', 'night/gala', (600, 600), .4, 'The Investor', 'Dramatised', dict(mouth='flat', brow=.5), ('hold', 'down'))
    talk('n013', 'banker', 'night/gala', (1300, 600), -.4, 'The Banker', 'Dramatised', dict(mouth='smirk', eyes='half', brow=.1), ('point', 'down'))
    talk('n014', 'investor', 'night/gala', (600, 600), .4, None, None, dict(mouth='flat', eyes='half', brow=-.3), ('hold', 'down'), zoom=(1.0, 1.22))
    # 21-23  back to the mining farm with the crown; push on LuBian; tilt down to the dark road
    def crown_racks(c, t):
        for x in (300, 1620): rect(c, x - 90, 150, x + 90, 230, PAPER, 4, r=8); logos.prince_crown(c, x, 190, 50)
    add('n015', wide('night/mining_farm', overlay=crown_racks, t0=at('n015')), zoom=(1.0, 1.12), focus=((960, 480), (960, 460)), hud=PT('LuBian', 'Prince Group mining'), sfx=[(0, 'amb:hum', None)])
    add('n016', wide('night/mining_farm', overlay=lambda c, t: B.wallet(c, 960, 380, 1.15, t=t, addr='LUBIAN'), t0=at('n016')), zoom=(1.2, 2.0), focus=((960, 300), (960, 260)), sfx=[(.1, 'low_tone')])
    add('n017', wide('night/prince_hq', t0=at('n017')), zoom=(1.5, 1.5), focus=((1280, 300), (400, 900)), sfx=[(0, 'amb:murmur', None)])

    # ===================================== CH2 "Behind the Wire" =====================================
    fade_in(2, 'Behind the Wire', wide('night/compound', overlay=searchlight, t0=at('chapter:2')), zoom=(1.0, 1.05))
    add('n018', wide('night/compound', overlay=searchlight, t0=at('n018')), zoom=(1.05, 1.18), focus=((960, 540), (960, 600)), hud=PT('Cambodia'), sfx=[(0, 'amb:static', None)])
    card('n019', ['walls', 'wire.'])
    workers = [Actor(w, x, 1040, 1.0, face=.0, light=-1, rim=NR).expression(0, mouth='flat', eyes='half').pose(0, ('hold', 'hold')) for w, x in (('worker', 380), ('grad', 1540))]
    def n020a(t0): return dict(draw=wide('night/scam_floor', front=workers, t0=t0), zoom=(1.05, 1.1), focus=((700, 600), (1200, 600)), sfx=[(0, 'amb:murmur', None)])
    def guard(c, t):
        x = lerp(-200, 2100, K(t, 0, 3.0)); c.save(); c.translate(x, 1040); c.scale(1.3, 1.3)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -150, 34, -10), 26, 26), fp(INKN, 230)); c.drawCircle(0, -176, 26, fp(INKN, 230)); c.restore()
    def n020b(t0): return dict(draw=blurred('night/scam_floor', (960, 600), overlay=lambda c, t: (guard(c, t), A.phone_screen(c, 960, 560, t, [('Hi! Is this Linda?', 'out')], s=.8, title='Chat'), grip(c, s=.8))), zoom=(1.0, 1.1),
                               sfx=[(.2, 'pop'), (0, 'steps', 2.0)])
    multi('n020', [(.5, n020a), (.5, n020b)])
    add('n021', blurred('night/kitchen', (960, 600), overlay=lambda c, t: (dim(c, 60), A.phone_screen(c, 960, 560, t, [('New message', 'in')], s=.9, every=.4, title='Messages'), grip(c))),
        zoom=(1.0, 1.08), sfx=[(.4, 'pop')])
    talk('n022', 'scammer', 'night/scam_floor', (700, 600), .4, 'The Scammer', 'Dramatised', dict(mouth='smile', brow=.1), ('hold', 'down'))
    talk('n023', 'saver', 'night/kitchen', (1200, 600), -.4, 'The Saver', 'Dramatised', dict(mouth='flat', eyes='half', brow=-.2), ('phone', 'down'))
    add('n024', blurred('night/kitchen', (960, 600), overlay=saver_phone([('Hi, is this Linda?', 'in'), ('Wrong number.', 'out'), ('So sorry! You seem kind. Can we be friends?', 'in')], every=.5)),
        zoom=(1.0, 1.08), sfx=[(.2, 'pop'), (.7, 'pop'), (1.2, 'pop')])
    def n025a(t0): return dict(draw=blurred('night/kitchen', (960, 600), overlay=lambda c, t: (dim(c, 90), A.calendar(c, 960, 520, t, 1, 42, D('n025') * .45 * .55, label='DAYS CHATTING', s=1.4))), zoom=(1.0, 1.06), sfx=[(.15, 'flips', 1.2)])
    def n025b(t0): return dict(draw=blurred('night/kitchen', (960, 600), overlay=lambda c, t: (dim(c, 90), fake_app(c, t))), zoom=(1.0, 1.12), sfx=[(.2, 'tick'), (.8, 'tick'), (1.4, 'ding')])
    multi('n025', [(.45, n025a), (.55, n025b)])
    card('n026', ['fake.', 'real.'])
    add('n027', blurred('night/kitchen', (960, 600), overlay=lambda c, t: (dim(c, 100), fake_app(c, 9, crash=True, stamp_t=D('n027') * .55))), zoom=(1.0, 1.06),
        shake=shake(D('n027') * .55), hud=HUDPOP('WITHDRAWAL UNAVAILABLE', 960, 82, .4, ORANGE, 52, 0), sfx=[(.4, 'low_tone'), (D('n027') * .55, 'stamp')])
    add('n028', plain(lambda c, t: (us_map(c, t, K(t, .2, 1.4)), Wd.counter(c, 960, 800, 0, 5_800_000_000, (t - .2) / 1.3, loss=True, size=84, label='reported crypto investment fraud, 2024'))),
        zoom=(1.0, 1.05), hud=SRC('FBI IC3 2024 REPORT'), sfx=[(.2, 'tick'), (1.5, 'low_tone')])
    add('n029', blurred('night/kitchen', (960, 600), overlay=saver_phone([('Wrong number.', 'out')], every=.3)), zoom=(1.0, 1.08))
    def gate_shut(c, t):
        """Compound gate (night/compound steel gate 820-1100 x 700-860): light from inside, then the gate slides shut."""
        k = ease(K(t, .4, .6)); xe = 820 + 280 * (1 - k)
        if k < 1:
            rect(c, 820, 700, xe + 1, 860, '#FFE2A0', 0)
            sp = skia.Path(); sp.moveTo(820, 860); sp.lineTo(xe, 860); sp.lineTo(xe + 160 * (1 - k), 1080); sp.lineTo(700, 1080); sp.close(); c.drawPath(sp, fp('#FFE2A0', int(110 * (1 - k)), blur=8))
        rect(c, xe, 700, 1100, 860, '#4A4E58', 5)
        for xx in range(int(xe) + 30, 1100, 46): c.drawLine(xx, 708, xx, 852, kit.ink(3, '#2F3238'))
        searchlight(c, t)
    add('n030', wide('night/compound', overlay=gate_shut, t0=at('n030')), zoom=(1.15, 1.45), focus=((960, 760), (960, 790)), sfx=[(0, 'amb:static', None), (.9, 'stamp')])
    def pen_ledger(c, t):
        A.ledger(c, 960, 540, t + 2, [('', '')], title='LEDGER', flips=0); x = 1080 + 300 * K(t, .2, .8)
        c.drawLine(1060, 380, x, 380 + 6 * math.sin(t * 20), kit.ink(4, NAVY))
        A.sleeve(c, x + 500, 1100, x + 40, 420); c.save(); c.translate(x, 380); c.rotate(-30); rect(c, -12, -170, 12, 0, GOLD, 4, r=6); poly(c, [(-12, 0), (12, 0), (0, 26)], '#2E2E38', 3); c.restore()
    add('n031', desk(pen_ledger), zoom=(1.0, 1.15), focus=((1100, 420), (1150, 420)), sfx=[(.2, 'paper')])

    # ===================================== CH3 "The Ledger" =====================================
    fade_in(3, 'The Ledger', wide('night/investigation_room', t0=at('chapter:3')), zoom=(1.0, 1.06))   # not a 3rd ledger shot in a row (owner QA, 30 Nov)
    add('n032', desk(ledger_rows), zoom=(1.0, 1.08), rot=(-2, 0), sfx=[(.0 + i * .25, 'page') for i in range(4)])
    paper = lambda who_pose: (lambda c, t: props.paper_in_hand(c, *kit.hand_pos(960, 1390, 2.15, who_pose, -1), 1.15, title='LEDGER', lines=('ROOM 4  FAKE APP', 'ROOM 5  FAKE APP')))
    talk('n033', 'agent', 'night/investigation_room', (700, 520), .4, 'The Agent', 'Dramatised', dict(mouth='flat', brow=.2), ('hold', 'down'), overlay=paper(('hold', 'down')))
    talk('n034', 'analyst', 'night/investigation_room', (1250, 520), -.4, None, None, dict(mouth='flat', brow=.6), ('down', 'down'))
    talk('n035', 'agent', 'night/investigation_room', (700, 520), .4, None, None, dict(mouth='flat', eyes='half', brow=-.3), ('hold', 'down'), zoom=(1.0, 1.2), overlay=paper(('hold', 'down')))
    add('n036', wide('night/phone_farm', t0=at('n036')), zoom=(1.6, 1.0), focus=((960, 460), (960, 540)), sfx=[(0, 'amb:hum', None)])
    def brooklyn_net(c, t):
        Wd.framed_bg(c); circ(c, 480, 520, 120, '#2B3F70', 8); circ(c, 480, 520, 30, GOLD, 5); Wd.text(c, 'BROOKLYN', 480, 700, 52, GOLD, F_TITLE, 'center')
        for i in range(25):
            x, y = 1050 + (i % 5) * 150, 250 + (i // 5) * 105; k = K(t, .3 + i * .05, .3)
            if k > 0:
                c.drawLine(x - 20, y - 40, lerp(x - 20, 600, k), lerp(y - 40, 520, k), kit.ink(4, GOLD, 200))
                c.save(); c.translate(x, y); c.scale(.4, .4); c.drawCircle(0, -176, 26, fp(WHITE)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -150, 34, -10), 26, 26), fp(WHITE)); c.restore()
        Wd.counter(c, 1350, 830, 0, 250, (t - .3) / 1.4, unit='', suffix='+ AMERICAN VICTIMS', size=64, panel=False)
    add('n037', plain(brooklyn_net), zoom=(1.0, 1.05), hud=SRC('PER THE JUSTICE DEPARTMENT'), sfx=[(.3, 'whoosh'), (1.7, 'ding')])
    add('n038', desk(lambda c, t: (A.envelope(c, 960, 720, t, 'PAYMENT', ('for advance notice', 'of raids')), A.sleeve(c, 1700, 1100, lerp(1500, 1180, ease(K(t, 1.0, .5))), 700))),
        zoom=(1.0, 1.1), sfx=[(.1, 'paper'), (.5, 'paper')])
    def coins_roll(c, t):
        for i in range(8):
            k = K(t, i * .12, .9); x = lerp(500 + i * 60, 1900, ease(k)); y = 560 + (i % 3) * 60 + (k > .85) * 300 * (k - .85) / .15
            B.btc_coin(c, x, y, 50, rot=t * 6 + i)
    def n039a(t0): return dict(draw=desk(coins_roll), zoom=(1.0, 1.1), sfx=[(.1 + i * .12, 'coin') for i in range(8)])
    def n039b(t0): return dict(draw=luxury('watch'), zoom=(1.0, 1.08), sfx=[(.05, 'pop')])
    def n039c(t0): return dict(draw=luxury('yacht'), zoom=(1.0, 1.08), sfx=[(.05, 'pop')])
    def n039d(t0): return dict(draw=luxury('jet'), zoom=(1.0, 1.08), sfx=[(.05, 'whoosh')])
    multi('n039', [(.44, n039a), (.15, n039b), (.15, n039c), (.26, n039d)])   # cut on each word of the owner's narration (Watches 2.4 s, yachts 3.2 s, jets 4.0 s)
    def n040a(t0): return dict(draw=shots.card('text', D('n040') * .5, text=tl.by_id['n040']['text'], gold_words=['Picasso,']), zoom=(1.0, 1.02))
    def n040b(t0): return dict(draw=wide('night/auction', overlay=lambda c, t: B.painting(c, 960, 380, .76), t0=t0), zoom=(1.3, 1.1), focus=((960, 400), (960, 480)), hud=PT('New York'), sfx=[(0, 'amb:murmur', None)])
    multi('n040', [(.5, n040a), (.5, n040b)])
    auc = Actor('banker', 1440, 640, .6, face=-.3, rim=NR).expression(0, mouth='smile').pose(.1, ('point', 'wave'))   # gavel in the raised right hand
    say(auc, 'n041')
    add('n041', wide('night/auction', front=[auc], overlay=lambda c, t: (B.painting(c, 960, 380, .76),
                                                                      hand_gavel(c, *kit.hand_pos(auc.x, auc.y, auc.s, ('point', 'wave'), 1), .6, K(t, D('n041') * .55, .2), down=35, skin=auc.spec['skin'])), t0=at('n041')),
        zoom=(1.5, 1.7), focus=((1300, 480), (1450, 480)), shake=shake(D('n041') * .55 + .2), hud=LT('The Auctioneer', 'Dramatised', .3), sfx=[(D('n041') * .55 + .2, 'stamp')])
    talk('n042', 'grad', 'night/auction', (360, 640), .4, 'The Clerk', 'Dramatised', dict(mouth='flat', brow=.5), ('phone', 'down'))
    talk('n043', 'banker', 'night/auction', (1480, 520), -.4, None, None, dict(mouth='smile', eyes='half'), ('down', 'down'), zoom=(1.0, 1.22))
    def wash(c, t):
        for i in range(6):
            p = (t * .5 + i / 6) % 1; x = lerp(200, 1720, p); col_k = 1 if p > .5 else 0
            c.save(); c.translate(x, 900)
            if col_k: B.btc_coin(c, 0, 0, 44, rot=t * 3)
            else: circ(c, 0, 0, 44, '#7A7F8C', 4)
            c.restore()
    add('n044', wide('night/mining_farm', overlay=wash, t0=at('n044')), zoom=(1.0, 1.1), focus=((960, 600), (960, 640)), sfx=[(0, 'amb:hum', None)])
    chen_q = Actor('chen', 960, 1390, 2.15, face=.25, rim=NR).expression(0, mouth='smirk', eyes='half').pose(.2, ('down', 'down'))
    say(chen_q, 'n045')
    add('n045', shots.closeup('night/prince_hq', chen_q, focus=(1280, 400), t0=at('n045')), zoom=(1.0, 1.08), hud=LT('Chen Zhi', 'Quote per DOJ release (translated)', .3))
    def drip(c, t):
        A.phone_screen(c, 520, 600, 9, [], s=.45, title='Crypto app'); grip(c, 520, 600, .45)
        for i in range(5):
            p = (t * .7 + i / 5) % 1; B.btc_coin(c, lerp(700, 1400, p), 560 + math.sin(p * math.pi) * -200 + p * 300, 34, rot=t * 5 + i)
        B.wallet(c, 1500, 760, .45, addr='MINING')
    add('n046', blurred('night/mining_farm', (960, 600), overlay=lambda c, t: (dim(c, 90), drip(c, t))), zoom=(1.0, 1.1))
    add('n047', wide('night/mining_farm', overlay=lambda c, t: (B.wallet(c, 960, 380, 1.15, t=t, addr='LUBIAN'), dim(c, int(80 * (int(t * 8) % 2))))), zoom=(1.8, 2.1), focus=((960, 260), (960, 260)),
        sfx=[(.1, 'low_tone')])

    # ===================================== TWIST =====================================
    add('n048', keyspin, zoom=(1.0, 1.04), sfx=[(0, 'low_tone')])
    add('n049', plain(two_addresses(max(.6, D('n049') * .55))), zoom=(1.0, 1.04), hud=SRC('BLOCKCHAIN TRACKERS: ELLIPTIC, ARKHAM'), sfx=[(D('n049') * .55, 'ding')])
    def dusty(c, t):
        dim(c, 60); B.wallet(c, 700, 520, .9, addr='LUBIAN WALLETS')
        for i in range(6): c.drawLine(400 + i * 40, 230, 520 + i * 30, 330, kit.ink(2, '#C8CDD8', 140))
        year_flip(c, 1440, 500, t, 2021, 2025, max(.8, D('n050') * .55))
        Wd.counter(c, 700, 800, 0, 3_500_000_000, (t - .1) / 1.2, size=78, label='worth back then (Arkham)')
    add('n050', blurred('night/mining_farm', (960, 500), overlay=dusty), zoom=(1.0, 1.08), sfx=[(.1, 'tick'), (.3, 'flips', 1.3)])
    add('n051', lambda c, t: (shots.card('text', D('n051'), text=tl.by_id['n051']['text'], gold_words=['keys,', 'Unexplained.'])(c, t), B.golden_key(c, 960, 880, .6, rot=-20 + 360 * K(t, D('n051') * .6, 1.0))), zoom=(1.0, 1.02))
    def faceoff(c, t):
        Wd.framed_bg(c); A.flag(c, 'china', 520, 480, 520, 340, t); A.flag(c, 'usa', 1400, 480, 520, 340, t)
        B.golden_key(c, 960, 520, .8, rot=-20, glint=(t * .7) % 1); PD.prop_stamp(c, 'UNPROVEN', 960, 820, t - D('n052') * .6, rot=-6, size=120)
    add('n052', plain(faceoff), zoom=(1.0, 1.08), shake=shake(D('n052') * .6), hud=SRC("CLAIM BY CHINA'S CVERC, NOV 2025"), sfx=[(D('n052') * .6, 'stamp')])
    talk('n053', 'analyst', 'night/investigation_room', (700, 520), .4, None, None, dict(mouth='flat', eyes='half', brow=.7), ('down', 'down'), overlay=lambda c, t: chain_screen(c, t))
    talk('n054', 'grad', 'night/investigation_room', (1250, 520), -.4, None, None, dict(mouth='flat', eyes='half'), ('down', 'down'), zoom=(1.0, 1.22))

    # ===================================== CH4 "Who Gets It?" =====================================
    fade_in(4, 'Who Gets It?', wide('night/brooklyn_court', t0=at('chapter:4')), zoom=(1.0, 1.05))
    def board(c, t):
        rect(c, 640, 180, 1280, 700, '#C9B48A', 6); rect(c, 820, 230, 1100, 560, PAPER, 5, r=6)
        A_ = Actor('chen', 960, 640, .55, face=.1).expression(0, mouth='flat'); c.save(); c.clipRect(skia.Rect(820, 230, 1100, 560)); A_.draw(c, 0); c.restore()
        Wd.text(c, 'CHARGED: WIRE FRAUD + MONEY LAUNDERING CONSPIRACY', 960, 640, 26, NAVY, F_LABEL, 'center')
    add('n055', wide('night/brooklyn_court', overlay=lambda c, t: (dim(c, 90), board(c, t)), t0=at('n055')), zoom=(1.0, 1.1), hud=LT('Chen Zhi', 'Charged, not convicted - denies wrongdoing', .4))
    def empty_chair(c, t):
        rect(c, 880, 840, 1040, 1000, '#2E3340', 5, r=12); rect(c, 870, 760, 1050, 850, '#2E3340', 5, r=12); Wd.text(c, 'DEFENDANT', 960, 820, 30, SOFT, F_LABEL, 'center')
    def n056a(t0): return dict(draw=wide('night/courtroom', overlay=empty_chair, t0=t0), zoom=(1.2, 1.5), focus=((960, 760), (960, 840)))
    def n056b(t0): return dict(draw=plain(lambda c, t: (A.map_route(c, t, dur=1.4, a=(520, 600), b=(1400, 380), label_a='CAMBODIA', label_b='CHINA', icon='JAN 2026', flag_a='cambodia', flag_b='china'),
                                                       props.handcuffs(c, 1500, 840, .9, close_k=K(t, 1.5, .3)))), zoom=(1.0, 1.05), sfx=[(.1, 'whoosh'), (1.6, 'tick')])
    multi('n056', [(.4, n056a), (.6, n056b)])
    def sanctions(c, t):
        Wd.document(c, 960, 540, 'DESIGNATION', ['PRINCE GROUP', 'Transnational', 'Criminal Organization', 'Chen Zhi + associates'], 1, rot=-2)
        logos.prince_crown(c, 960, 300, 40)
        PD.prop_stamp(c, 'SANCTIONED', 760, 640, t - .5, rot=-8, size=100); PD.prop_stamp(c, 'SANCTIONED', 1180, 760, t - 1.2, rot=6, size=90)
        A.flag(c, 'usa', 420, 300, 220, 140, t); A.flag(c, 'uk', 1500, 300, 220, 140, t)
    add('n057', desk(sanctions), zoom=(1.0, 1.06), shake=shake(.5), sfx=[(.5, 'stamp'), (1.2, 'stamp')])
    talk('n058', 'clerk', 'night/investigation_room', (700, 520), .4, 'The Clerk', 'Dramatised', dict(mouth='flat', brow=.4), ('hold', 'down'),
         overlay=lambda c, t: props.paper_in_hand(c, *kit.hand_pos(960, 1390, 2.15, ('hold', 'down'), -1), 1.15, title='SANCTIONS LIST', lines=('...', '...')))
    def scroll(c, t):
        Wd.counter(c, 1530, 250, 0, 226, (t - .3) / 1.0, unit='', suffix=' NAMES', size=80)
    talk('n059', 'intel', 'night/investigation_room', (1250, 520), -.4, 'The Official', 'Dramatised', dict(mouth='flat', eyes='half'), ('hold', 'down'), zoom=(1.0, 1.15), extra_hud=scroll)
    talk('n060', 'reporter2', 'night/brooklyn_court', (700, 600), .4, 'The Reporter', 'Dramatised', dict(mouth='flat', brow=.4), ('hold', 'down'),
         overlay=lambda c, t: PD.hand_mic(c, *kit.hand_pos(960, 1390, 2.15, ('hold', 'down'), -1), 2.0))
    talk('n061', 'analyst', 'night/brooklyn_court', (1250, 600), -.4, None, None, dict(mouth='flat', eyes='half', brow=-.2), ('cross', 'cross'), zoom=(1.0, 1.2))
    add('n062', wide('night/courtroom', overlay=lambda c, t: claimants(c, t, 4), t0=at('n062')), zoom=(1.05, 1.15), focus=((700, 700), (1000, 700)), sfx=[(.2 + i * .45, 'pop') for i in range(4)])
    def judgments(c, t):
        claimants(c, 9, 4)
        k = kit.pop(K(t, .2, .3))
        if k > 0: c.save(); c.translate(960, 640); c.scale(k, k); rect(c, -150, -40, 150, 30, PAPER, 5, r=4); Wd.text(c, '9/11 FAMILIES', 0, 6, 32, NAVY, F_LABEL, 'center'); c.restore()
        u = ease_out(K(t, .8, .5)); fx, fy = lerp(2200, 1480, u), 470                                 # a lawyer's hand brings the folder in (never floating)
        if u > 0: A.sleeve(c, fx + 760, fy + 420, fx + 60, fy + 40, w=120); PD.memo_folder(c, fx, fy, .7, rot=6, label_text='$671M JUDGMENTS'); circ(c, fx + 60, fy + 40, 34, '#E9C09A', 5)
    add('n063', wide('night/courtroom', overlay=judgments, t0=at('n063')), zoom=(1.05, 1.18), focus=((960, 640), (1000, 580)), sfx=[(.2, 'pop'), (.8, 'paper')])
    jdg = Actor('judge', 960, 640, .85, face=0, rim=NR).expression(0, mouth='flat', brow=-.2).pose(.1, ('down', 'wave'))   # gavel in the raised right hand
    def denied(c, t):
        hand_gavel(c, *kit.hand_pos(jdg.x, jdg.y, jdg.s, ('down', 'wave'), 1), .85, K(t, .4, .2), down=17, skin=jdg.spec['skin'])
    add('n064', wide('night/courtroom_bench', back=[jdg], overlay=denied, t0=at('n064')), zoom=(1.3, 1.6), focus=((960, 360), (960, 420)), shake=shake(.6),
        hud=both(LT('The Judge', 'Dramatised - no real judge shown', .3), lambda c, t: [PD.prop_stamp(c, 'CLAIM DENIED', (330, 1650)[i % 2], 170 + (i // 2) * 120, t - 1.0 - i * .12, rot=-8 + i * 2, size=40) for i in range(9) if t > 1.0 + i * .12]), sfx=[(.6, 'stamp')] + [(1.0 + i * .12, 'stamp') for i in range(0, 9, 3)])
    def shrink(c, t):
        rect(c, 300, 140, 1620, 940, '#1E2026', 6, r=18); rect(c, 322, 162, 1598, 918, '#0F1A38', 3, r=8)
        Wd.line_chart(c, 400, 260, 1520, 640, [115, 110, 95, 102, 88, 80, 70, 64, 59.5], K(t, .1, 1.2), color=ORANGE, labels=None)
        Wd.counter(c, 960, 820, 15_000_000_000, 7_500_000_000, (t - .3) / 1.4, loss=True, size=84, label='127,271 BTC at ~$59,500 (Nov 28, 2026)', panel=False)
    add('n065', blurred('night/courtroom', (960, 500), overlay=shrink), zoom=(1.0, 1.08), sfx=[(.3, 'tick'), (1.7, 'low_tone')])
    talk('n066', 'clerk', 'night/courtroom', (700, 560), .4, 'The Clerk', 'Dramatised', dict(mouth='o', eyes='wide', brow=.7), ('down', 'down'))
    talk('n067', 'lawyer', 'night/courtroom', (1250, 560), -.4, 'The Lawyer', 'Dramatised', dict(mouth='flat', eyes='half'), ('shrug', 'shrug'), zoom=(1.0, 1.2))
    add('n068', wide('night/newsroom', overlay=lambda c, t: A.newspaper(c, 960, 560, t, 'THE DAILY LEDGER', 'LARGEST SCAM CRACKDOWN EVER', '800+ charged - Nov 24, 2026'), t0=at('n068')),
        zoom=(1.0, 1.12), hud=PT('Washington', 'Nov 24, 2026'), sfx=[(0, 'amb:murmur', None), (.1, 'paper')])

    # ===================================== ENDING =====================================
    def n069a(t0): return dict(draw=wide('night/mining_farm', t0=t0), zoom=(2.2, 1.3), focus=((420, 420), (700, 480)), sfx=[(0, 'amb:hum', None)])
    def n069b(t0): return dict(draw=blurred('night/mining_farm', (960, 500), overlay=lambda c, t: (dim(c, 90), clock2h(c, t, dur=1.0))), zoom=(1.0, 1.1), sfx=[(.1 + i * .12, 'tick') for i in range(6)])
    multi('n069', [(.5, n069a), (.5, n069b)])
    def n070a(t0): return dict(draw=blurred('night/courtroom', (960, 500), overlay=lambda c, t: (dim(c, 80), B.wallet(c, 960, 500, 1.1, lock=K(t, .4, .5), addr='U.S. GOVERNMENT CUSTODY'))), zoom=(1.0, 1.1), sfx=[(.9, 'stamp')])
    def drawer(c, t):
        Wd.framed_bg(c); rect(c, 560, 560, 1360, 900, '#6A4A30', 6); k = ease(K(t, .7, .3)); rect(c, 600, 600 - 120 * (1 - k), 1320, 760, '#7E5A3A', 5)
        Wd.text(c, 'CHINA', 960, 850, 64, GOLD, F_TITLE, 'center'); B.golden_key(c, 960, lerp(200, 640, ease(K(t, .1, .5))), .7, rot=-80)
    def n070b(t0): return dict(draw=plain(drawer), zoom=(1.0, 1.15), sfx=[(1.0, 'stamp')])
    multi('n070', [(.5, n070a), (.5, n070b)])
    q = A.queue(phones=True, n=8, x0=900, step=108, s=.55, y=900)                                      # a single-file line to the courthouse door (owner QA, 30 Nov)
    q[-1] = Actor('saver', 900 - 7 * 108, 900, .55, face=.7, rim=NR).pose(0, ('phone', 'down')).expression(0, mouth='flat', eyes='half')   # the victim, last in line
    add('n071', wide('night/brooklyn_court', back=q, t0=at('n071')), zoom=(1.3, 1.4), focus=((1000, 700), (420, 720)), sfx=[(0, 'amb:murmur', None)])
    card('n072', ['bitcoin?'])
    dend = tl.dur('n073', 'end')
    def sub(c, t): P.subscribe_button(c, 960, 720, 1.25, u=K(t, .5, .5), click=K(t, dend - 3.0, 1.0))
    S.append(dict(name='n073', dur=dend, draw=wide('night/brooklyn_court', t0=at('n073'), amb=[('gold_dust', dict(n=40, region=(0, 0, 1920, 760)))]), hud=sub, zoom=(1.0, 1.12),
                  focus=((960, 540), (960, 480)), sfx=[(.5, 'pop'), (dend - 2.5, 'pickup'), (dend - 2.4, 'ding')]))
    return S
