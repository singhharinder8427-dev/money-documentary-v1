"""SFX variety (owner, 4 Dec 2026: "the same whoosh on every slide feels cheap").
Rules, checked by scripts/qa_check.py and applied here before the mix:
  - no single SFX file more than 2 times in a row (in the whole video's order of sounds),
  - no single SFX file more than 3 times in any 15-second window.
How: every sound name belongs to a FAMILY of sounds that do the same job (code-made sounds + the owner's recorded files in
assets/sfx). spread(shots) walks every shot SFX event in time order and, when a sound would break a rule, swaps it for the
next family member that does not. The mix (make_video.cmd_audio) also shifts pitch / level slightly on every repeat.
Beds and runs (amb:*, steps, flips, ring) are not single hits and are not counted."""
import math

# member = (name, dur or None, gain). Recorded files are cut to dur and mixed at gain (they are louder than the code sounds).
FAMILIES = {
    'pop':      [('pop', None, 1.0), ('lib:pop-2', None, .3), ('lib:click-pop-hard', .4, .25), ('lib:pop-bubble', .5, .25), ('lib:click', .3, .3)],
    'flick':    [('paper', None, 1.0), ('lib:paper-flip', .6, .3), ('lib:click-mouse', None, .3), ('lib:pencil', None, .3), ('page', None, .8)],
    'whoosh':   [('whoosh', None, 1.0), ('lib:whoosh-short', None, .4), ('lib:whoosh-clean', None, .35), ('lib:whoosh-plain', None, .35),
                 ('lib:swish-jump', None, .35), ('lib:whoosh-fast-2', None, .35), ('lib:whoosh-wind-transition', None, .3), ('lib:whoosh-deep', 1.0, .35)],
    'paper':    [('paper', None, 1.0), ('lib:paper-slide', None, .4), ('lib:paper-flip', .8, .35), ('page', None, .8)],
    'stamp':    [('stamp', None, 1.0), ('lib:punch', None, .35), ('lib:thud-heavy', .8, .4)],
    'coin':     [('coin', None, 1.0), ('ding', None, .7), ('lib:chaching', 1.0, .3)],
    'cash':     [('cash', None, 1.0), ('lib:cash-register-kaching', 1.0, .3), ('lib:chaching', 1.0, .3)],
    'boom':     [('boom', None, 1.0), ('lib:thud-heavy', 1.5, .4), ('lib:bass-drop', 2.0, .3)],
    'tick':     [('tick', None, 1.0), ('lib:display-digits-1', 1.0, .3), ('lib:display-digits-2', 1.0, .3), ('lib:display-digits-3', 1.0, .3)],
    'shutter':  [('shutter', None, 1.0), ('lib:camera-shutter', None, .4), ('lib:camera', None, .4)],
    'type_key': [('type_key', None, 1.0), ('lib:key-press', None, .4)],
    'click':    [('lib:click-transition', None, .25), ('lib:click-mouse', None, .25), ('lib:click', .3, .25)],
}
ALIAS = {}
for fam, mem in FAMILIES.items():
    for m in mem: ALIAS.setdefault(m[0], fam)
ALIAS.update({'flick': 'flick', 'lib:click-transition': 'click', 'lib:whoosh-memory': 'whoosh', 'lib:camera-shutter': 'shutter', 'lib:paper-slide': 'paper'})
SKIP = ('amb:', 'steps', 'flips', 'ring', 'logo', 'car_pass', 'chirp', 'jet', 'buzz', 'ding_carriage')
IN_A_ROW, PER_WINDOW, WINDOW = 2, 3, 15.0

def _counted(name): return not name.startswith(SKIP)

def events(shots):
    """[(abs_t, shot_index, event_index, name)] of every counted single-hit SFX, in time order."""
    out = []
    for i, x in enumerate(shots):
        for j, ev in enumerate(x.get('sfx', ())):
            if _counted(ev[1]): out.append((x['t0'] + ev[0], i, j, ev[1]))
    return sorted(out)

def _ok(name, t, seq):
    if len(seq) >= IN_A_ROW and all(n == name for _, n in seq[-IN_A_ROW:]): return False
    return sum(1 for tt, n in seq if n == name and t - tt < WINDOW) < PER_WINDOW

def spread(shots):
    """Swap sounds inside their family so the rules hold. Needs x['t0'] on every shot. Changes shots in place."""
    seq = []
    for t, i, j, name in events(shots):
        fam = FAMILIES.get(ALIAS.get(name, ''), [(name, None, 1.0)])
        start = next((k for k, m in enumerate(fam) if m[0] == name), 0); order = fam[start:] + fam[:start]
        pick = next((m for m in order if _ok(m[0], t, seq)), None)
        if pick is None: pick = min(order, key=lambda m: (seq[-1][1] == m[0] if seq else 0, sum(1 for tt, n in seq if n == m[0] and t - tt < WINDOW)))
        ev = list(shots[i]['sfx'][j])
        if pick[0] != name:
            ev = [ev[0], pick[0]] + ([pick[1], pick[2]] if pick[0].startswith('lib:') else ev[2:3])
            if pick[0].startswith('lib:') and ev[2] is None: ev[2] = None
            shots[i]['sfx'][j] = tuple(ev)
        seq.append((t, pick[0]))
    return shots

def check(shots):
    """QA: rule breaks as text lines (empty list = pass)."""
    out, seq = [], []
    for t, i, j, name in events(shots):
        if len(seq) >= IN_A_ROW and all(n == name for _, n in seq[-IN_A_ROW:]): out.append(f"SFX 3 IN A ROW {t:.1f}s {shots[i]['name']}: {name}")
        n = sum(1 for tt, nn in seq if nn == name and t - tt < WINDOW)
        if n >= PER_WINDOW: out.append(f"SFX >3 IN 15 s {t:.1f}s {shots[i]['name']}: {name} ({n + 1}x)")
        seq.append((t, name))
    return out

def jitter(name, nth):
    """(pitch ratio, gain) for the nth time a sound plays: small, deterministic variation so repeats never sound identical."""
    if nth == 0: return 1.0, 1.0
    return 1.0 + .055 * math.sin(nth * 2.399 + len(name)), 1.0 - .12 * abs(math.sin(nth * 1.7))
