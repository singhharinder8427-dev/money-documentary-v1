"""Actor = a character placed in a shot with the standard animation built in:
idle bob, blink every ~2.7 s, squash when the shot starts, poses that snap with overshoot, optional walk,
lip-sync from its voice lines. Use: a = Actor('ceo', x, y, s); a.pose(0, ('down','down')); a.pose(1.2, ('present','hip'))
a.say(tl, 'n014'); then in the shot's draw(c, t): a.draw(c, t, abs_t).

Engine upgrade 2 (Dec 2026) - natural character motion, opt-in: set actor.MOTION = True in a video's shots.py (or pass
motion=True). Off = exactly the old movement. On:
  - poses wind up, lean the body + nod the head with the move, then settle; big moves slower, small ones quicker
  - eyebrows blend into a new emotion; a surprise gets a blink + brow pop
  - look_at(t, target): head + eyes turn to a person / prop (eyes lead, head follows); listen_to(other): turns to whoever talks
  - gesture_on(lid, 'word', pose): the hand moves ON that word; 'nod' / 'shake' do head moves; talking hands are automatic
  - walk_to: speeds up, slows down, leans in, swings the arms, feet locked to the distance walked, settle step at the end
  - idle: breathing, slow weight shift, a different rhythm per character
"""
import math
from engine import kit, motion as M
from engine.cast import CAST

MOTION = False      # a video's shots.py sets engine.actor.MOTION = True to use the upgrade-2 motion for every Actor
SHADOW = True       # owner, 4 Dec 2026 (note 5): soft contact shadow under the feet of every character, so nobody floats.
                    # PENDING owner approval of the look; a video can set engine.actor.SHADOW = False.

def contact_shadow(c, x, y, s, k=1.0):
    """Soft oval shadow on the floor where the feet touch (x, y = feet). k shrinks it when the feet lift (walk bob)."""
    import skia
    p = skia.Paint(AntiAlias=True, Color=skia.Color(8, 10, 24, int(95 * k))); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9 * s + 2))
    c.drawOval(skia.Rect(x - 120 * s * k, y - 14 * s, x + 120 * s * k, y + 16 * s), p)

class Actor:
    def __init__(self, who, x, y, s=1.0, face=0.0, light=-1, rim='#9FB8F0', hat=False, spec=None, motion=None, **expr):
        self.spec = spec or CAST[who]; self.who = who; self.x, self.y, self.s = x, y, s; self.face = face; self.light, self.rim, self.hat = light, rim, hat
        self.expr = dict(eyes='dot', mouth='smile', brow=0.0, brow_tilt=0.0, sweat=-1.0); self.expr.update(expr)
        self.poses = [(0.0, ('down', 'down'))]; self.exprs = []; self.walk = None; self.lines = []; self.phase = (hash(who) % 100) / 37
        self.motion = motion; self.looks = []; self.listens = []; self.gestures = []; self.heads = []; self.auto_hands = True
        self.sd = M.seed(who)
    def pose(self, t, arms): self.poses.append((t, arms)); self.poses.sort(key=lambda p: p[0]); return self
    def expression(self, t, **kw): self.exprs.append((t, kw)); self.exprs.sort(key=lambda e: e[0]); return self
    def walk_to(self, t0, t1, x1, y1=None): self.walk = (t0, t1, self.x, self.y, x1, self.y if y1 is None else y1); return self
    def say(self, timeline, lid, mouths): self.lines.append((timeline, lid, mouths)); return self
    # ---------------- upgrade-2 controls (ignored when motion is off)
    def look_at(self, t, target, amount=.45):
        """From shot time t, turn head + eyes toward target: an Actor, a world x, or (x, y). amount = how far the head turns."""
        self.looks.append((t, target, amount)); self.looks.sort(key=lambda l: l[0]); return self
    def listen_to(self, *others):
        """While any of `others` is talking (their say() lines), turn to them, with a small nod now and then."""
        self.listens.extend(others); return self
    def gesture_on(self, lid, word, pose='point', side=1, hold=1.3, nth=0):
        """Move one arm into `pose` exactly when `word` is spoken in line `lid` (needs say() for that line first; for the
        narrator's lines use gesture_at). pose may also be 'nod' or 'shake' (head moves). side 1 = screen-right arm."""
        self.gestures.append(('word', lid, word, pose, side, hold, nth)); return self
    def gesture_at(self, t, pose='point', side=1, hold=1.3):
        """Same as gesture_on but at shot time t."""
        self.gestures.append(('time', t, pose, side, hold)); return self
    def step_times(self, every=1):
        """Shot times of each footstep of the walk (for footstep SFX in the shot's 'sfx')."""
        if not self.walk: return []
        t0, t1, x0, y0, x1, y1 = self.walk; out = []; n = 240; last = 0
        for i in range(n + 1):
            t = t0 + (t1 - t0) * i / n; d = abs(x1 - x0) * M.walk_k(i / n) + abs(y1 - y0) * M.walk_k(i / n)
            k = int(d / (60 * self.s) / math.pi)
            if k > last: last = k; out.append(round(t, 3))
        return out[::every]
    # ----------------
    def _arms(self, t):
        cur = self.poses[0][1]; prev = cur; tc = -1e9
        for tp, a in self.poses:
            if tp <= t: prev, cur, tc = cur, a, tp
        k = min(max((t - tc) / 0.28, 0), 1)
        if k >= 1 or prev == cur: return cur
        return tuple(((p if isinstance(p, str) else p[1]), (c_ if isinstance(c_, str) else c_[1]), k) for p, c_ in zip(prev, cur))
    def draw(self, c, t, abs_t=None):
        if self.motion if self.motion is not None else MOTION: return self._draw2(c, t, abs_t)
        abs_t = t if abs_t is None else abs_t; e = dict(self.expr)
        for te, kw in self.exprs:
            if te <= t: e.update(kw)
        x, y, legs, bob = self.x, self.y, None, 1.6 * math.sin(t * 2.2 + self.phase)
        if self.walk:
            t0, t1, x0, y0, x1, y1 = self.walk
            if t0 <= t <= t1:
                k = (t - t0) / max(t1 - t0, 1e-3); x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; ph = (t - t0) * 11
                legs = kit.walk_legs(ph); bob = 7 * abs(math.sin(ph))
            elif t > t1: x, y = x1, y1
        squash = 0.06 * max(0, 1 - t / 0.25) * math.sin(t / 0.25 * math.pi) if t < 0.25 else 0.0
        for tl, lid, mouths in self.lines:
            m = tl.mouth_at(mouths, lid, abs_t)
            if m:   # talking mouth follows the emotion (QA 22 Nov): the wide teeth 'open' mouth only on happy lines, else a neutral / shocked shape
                base = e['mouth']; happy = base in ('smile', 'smirk', 'open', 'grin')
                e['mouth'] = {'open': 'open' if happy else ('o' if base == 'o' else 'mid'), 'mid': 'mid' if happy or base != 'o' else 'o', 'closed': base if base in ('flat', 'smile', 'smirk', 'o') else 'flat'}[m]
        eyes = 'closed' if kit.blink(t, 2.7, self.phase) and e['eyes'] in ('dot', 'wide') else e['eyes']
        if SHADOW and getattr(self, 'shadow', True): contact_shadow(c, x, y, self.s)
        kit.draw_char(c, x, y, self.s, self.spec, face=self.face, eyes=eyes, mouth=e['mouth'], brow=e['brow'], brow_tilt=e['brow_tilt'],
                      arms=self._arms(t), bob=bob, squash=squash, sweat=(t % 1.0) if e['sweat'] >= 0 else -1.0, light=self.light, rim=self.rim,
                      hat=self.hat, legs=legs, sparkle=e.get('sparkle', 0.0))

    # ======================= upgrade-2 motion =======================
    def _talking(self, abs_t):
        """(timeline, lid, mouths, local clip time) of the line this actor is speaking at abs_t, else None."""
        for tl, lid, mouths in self.lines:
            st, d = tl.cues[lid]
            if st <= abs_t <= st + d: return tl, lid, mouths, abs_t - st
        return None
    def _pos(self, t):
        x, y, legs, walking, dirx, settle = self.x, self.y, None, 0.0, 0, 0.0
        if self.walk:
            t0, t1, x0, y0, x1, y1 = self.walk; dirx = 1 if x1 >= x0 else -1
            if t0 <= t <= t1:
                u = (t - t0) / max(t1 - t0, 1e-3); k = M.walk_k(u); x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
                dist = abs(x1 - x0) * k + abs(y1 - y0) * k; ph = dist / (60 * self.s)            # feet locked to the ground covered
                speed = (M.walk_k(min(u + .02, 1)) - M.walk_k(max(u - .02, 0))) / .04             # 0..~1.3
                legs = kit.walk_legs(ph, stride=46 * min(1, .35 + speed * .7)); walking = min(speed, 1.0)
                self._ph = ph
            elif t > t1: x, y = x1, y1; settle = t - t1
        return x, y, legs, walking, dirx, settle
    def _arm_state(self, t, talk_t):
        """Arms with wind-up / settle, plus word-timed gestures and automatic talking hands. Returns (arms, lean, nod)."""
        evs = list(self.poses)
        for g in self._gest_times():
            tg, pose, side, hold = g
            if pose in ('nod', 'shake'): continue
            base = self._pose_at(evs, tg - .01)
            new = (base[0], pose) if side > 0 else (pose, base[1])
            evs += [(tg - .15, new), (tg - .15 + hold, base)]
        evs.sort(key=lambda p: p[0])
        cur = evs[0][1]; prev = cur; tc = -1e9
        for tp, a in evs:
            if tp <= t: prev, cur, tc = cur, a, tp
        arms = []; lean = nod = 0.0
        for i in (0, 1):
            p = prev[i] if isinstance(prev[i], str) else prev[i][1]; q = cur[i] if isinstance(cur[i], str) else cur[i][1]
            if p == q or t - tc >= M.pose_time(p, q): arms.append(q); continue
            u = (t - tc) / M.pose_time(p, q); arms.append((p, q, M.antic(u), 'raw'))
            w = math.sin(math.pi * min(u, 1)); lean += (-1 if i == 0 else 1) * 2.2 * w; nod += 2.0 * w
        if talk_t is not None and self.auto_hands:                          # talking hands: small beats on stressed words
            tl, lid, mouths, lt = talk_t
            if not any(g[0] == 'word' and g[1] == lid for g in self.gestures) and lid in mouths:
                for st in M.stress_times(mouths[lid]):
                    du = lt - st
                    if 0 <= du < .55:
                        side = 1 if int(st * 7) % 3 else 0; a = arms[side]; a0 = a if isinstance(a, str) else None
                        if a0 in ('down', 'hip', 'pocket', 'cross', 'hold'):
                            arms[side] = (a0, 'gesture' if a0 != 'hold' else 'present', .32 * math.sin(math.pi * du / .55), 'raw')
                            nod += 1.4 * math.sin(math.pi * du / .55)
        return tuple(arms), lean, nod
    def _pose_at(self, evs, t):
        cur = sorted(evs, key=lambda p: p[0])[0][1]
        for tp, a in sorted(evs, key=lambda p: p[0]):
            if tp <= t: cur = a
        return tuple(x if isinstance(x, str) else x[1] for x in cur)
    def _gest_times(self):
        """Gestures in SHOT time: [(t, pose, side, hold)]. Word gestures need the shot offset, set in _draw2."""
        out = []
        for g in self.gestures:
            if g[0] == 'time': out.append(g[1:])
            else:
                _, lid, word, pose, side, hold, nth = g
                for tl, l2, mouths in self.lines:
                    if l2 != lid: continue
                    st, d = tl.cues[lid]; mo = mouths.get(lid)
                    vs = M.voiced_span(mo) if mo else (0.0, d)
                    out.append((st + M.word_time(tl.by_id[lid]['text'], word, vs, nth) - self._off, pose, side, hold))
        return out
    def _face(self, t, abs_t):
        """Head turn + eye direction + extra tilt from look_at / listen_to / nod / shake gestures."""
        face, pupil, tilt = self.face, 0.0, 0.0; tgt = None; tl0 = 0.0
        for tt, target, amt in self.looks:
            if tt <= t: tgt, tl0, amount = target, tt, amt
        if tgt is not None:
            tx = tgt.x if isinstance(tgt, Actor) else (tgt[0] if isinstance(tgt, (tuple, list)) else tgt)
            d = 1 if tx > self.x else -1; u = t - tl0
            face = self.face + (d * amount - self.face) * M.smooth(u / .38); pupil = d * M.smooth(u / .12)
        for o in self.listens:
            tk = o._talking(abs_t)
            if tk:
                d = 1 if o.x > self.x else -1; u = tk[3]
                face = face + (d * .4 - face) * M.smooth(u / .35); pupil = d * M.smooth(u / .12)
                tilt += 2.2 * math.sin(math.pi * min(max((u % 2.6) - 1.2, 0) / .5, 1))   # small listening nod
        for tg, pose, side, hold in self._gest_times():
            u = t - tg
            if pose == 'nod' and 0 <= u <= .6: tilt += 5 * math.sin(math.pi * u / .3) * (1 - u / .6)
            if pose == 'shake' and 0 <= u <= .7: face += .18 * math.sin(2 * math.pi * u / .35) * (1 - u / .7)
        return max(min(face, .8), -.8), pupil, tilt
    def _draw2(self, c, t, abs_t=None):
        abs_t = t if abs_t is None else abs_t; self._off = abs_t - t
        e = dict(self.expr); prev_e = dict(self.expr); tch = -9.0
        for te, kw in self.exprs:
            if te <= t:
                if te > .05: prev_e = dict(e); tch = te                                         # the opening expression is just there
                e.update(kw)
                if te <= .05: prev_e = dict(e)
        u = M.smooth((t - tch) / .15)                                                         # brows blend, not jump
        brow = prev_e['brow'] + (e['brow'] - prev_e['brow']) * u; brow_tilt = prev_e['brow_tilt'] + (e['brow_tilt'] - prev_e['brow_tilt']) * u
        surprise = e['brow'] - prev_e['brow'] > .35 and 0 <= t - tch < .45
        if surprise: brow += .3 * math.sin(math.pi * (t - tch) / .45)
        x, y, legs, walking, dirx, settle = self._pos(t)
        bob, breathe, swx, swl = M.idle(t, self.sd); lean = swl
        if walking > 0: bob = 7 * abs(math.sin(self._ph)) * min(1, walking + .2); lean = dirx * 3.2 * walking; swx = 0
        squash = 0.06 * max(0, 1 - t / 0.25) * math.sin(t / 0.25 * math.pi) if t < 0.25 else 0.0
        if 0 < settle < .3: squash += .035 * math.sin(math.pi * settle / .3)                       # settle step after a walk
        squash += breathe
        talk = self._talking(abs_t); arms, alean, nod = self._arm_state(t, talk); lean += alean
        if any((a if isinstance(a, str) else a[1]) in ('hold', 'phone') for a in arms) and walking == 0: swx = 0; lean = alean   # props held in hand stay in the hand
        if walking > 0:                                                                       # arms swing opposite the legs
            sw = math.sin(self._ph) * .22 * walking
            arms = tuple((a, 'shrug', max(0, sw if i == 0 else -sw), 'raw') if a == 'down' else a for i, a in enumerate(arms))
        face, pupil, tilt = self._face(t, abs_t); tilt += nod
        if talk and talk[0].by_id[talk[1]]['text'].rstrip().endswith('?'): tilt += 3.5 * M.smooth(talk[3] / .4)   # questions: head tilts
        if talk:
            tl, lid, mouths, _ = talk; m = tl.mouth_at(mouths, lid, abs_t)
            if m:
                base = e['mouth']; happy = base in ('smile', 'smirk', 'open', 'grin')
                e['mouth'] = {'open': 'open' if happy else ('o' if base == 'o' else 'mid'), 'mid': 'mid' if happy or base != 'o' else 'o', 'closed': base if base in ('flat', 'smile', 'smirk', 'o') else 'flat'}[m]
        blink = kit.blink(t, 2.7 + self.sd, self.sd * 2.7) or (surprise and t - tch < .07)
        eyes = 'closed' if blink and e['eyes'] in ('dot', 'wide') else e['eyes']
        if SHADOW and getattr(self, 'shadow', True): contact_shadow(c, x + swx * self.s, y, self.s, 1 - min(bob, 10) * .02)
        c.save(); c.translate(x + swx * self.s, y); c.rotate(lean); c.translate(-(x + swx * self.s), -y)   # lean pivots at the feet
        kit.draw_char(c, x + swx * self.s, y, self.s, self.spec, face=face, eyes=eyes, mouth=e['mouth'], brow=brow, brow_tilt=brow_tilt,
                      arms=arms, tilt=tilt, bob=bob, squash=squash, sweat=(t % 1.0) if e['sweat'] >= 0 else -1.0, light=self.light, rim=self.rim,
                      hat=self.hat, legs=legs, pupil=pupil, sparkle=e.get('sparkle', 0.0))
        c.restore()
