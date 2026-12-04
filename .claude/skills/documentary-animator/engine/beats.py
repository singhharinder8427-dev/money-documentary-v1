"""Visual-beats planner (owner, 30 Nov 2026: "make the code smart so we kill the repetition").
Before any shot is coded, `make_video.py beats` writes beats.md: for every script line it works out
  - how many visual beats the line needs (one new element about every 3 s, each on its key word),
  - the key words to show (money, numbers, dates, names, things),
  - matching assets already in ASSET_LIBRARY.md (reuse first), with their code keys,
  - callbacks to the video's metaphor objects (script.json "metaphors": {"debt": "gold coin mountain behind a vault door"}),
  - widgets to use (counter for money, date_tag for dates, tag labels on props).
Claude fills the empty beat slots, the owner reads it, then shots.py is written from it. QA then checks every shot
declares enough beats (shot dict 'beats': [seconds into the shot where a new element arrives])."""
import math, re, pathlib

BEAT_EVERY = 3.0          # seconds per visual beat (CLAUDE.md 4a: change the main visual every 3-3.5 s)
STOP = set('''a an the and or but if then than that this these those there here is are was were be been being am do does did done
have has had having i you he she it we they me him her us them my your his its our their what which who whom whose when where why how
all any both each few more most other some such no nor not only own same so too very can will just should now of at by for with about
against between into through during before after above below to from up down in out on off over under again further once also
says said say get got gets one two three four five six seven eight nine ten hundred thousand million billion trillion every
would could might must shall may yet still even back way well like really already never always ever much many lot'''.split())
MONTHS = 'january february march april may june july august september october november december jan feb mar apr jun jul aug sep sept oct nov dec'.split()
MONEY = re.compile(r'\$[\d,.]+\s*(?:thousand|million|billion|trillion|[kmbt]\b)?|\b[\d,.]+\s*(?:%|percent)|\b\d[\d,.]*\b', re.I)
DATE = re.compile(r'\b(?:(?:mon|tues|wednes|thurs|fri|satur|sun)day\b|(?:' + '|'.join(MONTHS) + r')\b(?:\s+\d{1,2}(?!\d))?(?:,?\s+\d{4})?|(?:19|20)\d{2}\b|last (?:week|month|year)|yesterday|tonight)', re.I)

def _stem(w): w = w.lower(); return w[:-1] if len(w) > 4 and w.endswith('s') and not w.endswith('ss') else w

def library(path):
    """Rows of every table in ASSET_LIBRARY.md -> list of (name, key, words)."""
    rows = []
    for ln in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        if not ln.startswith('|') or ln.startswith('|---') or ln.startswith('| Name'): continue
        cells = [x.strip() for x in ln.strip('|').split('|')]
        if len(cells) < 2: continue
        name, key = cells[0], cells[1].replace('`', '')
        rows.append((name, key, {_stem(w) for w in re.findall(r'[a-zA-Z]{3,}', ' '.join(cells[:3]))}))
    return rows

def keywords(text):
    dates = [m.group(0) for m in DATE.finditer(text)]
    money = [m.group(0).strip() for m in MONEY.finditer(text) if any(ch.isdigit() for ch in m.group(0)) and not any(m.group(0).strip() in d for d in dates)]
    words = re.findall(r"[A-Za-z][A-Za-z'-]+", text)
    names = [w for i, w in enumerate(words) if i and w[0].isupper() and w.lower() not in STOP]
    things = [w for w in words if len(w) > 3 and w.lower() not in STOP and w not in names and w.lower() not in MONTHS]
    return money, dates, names, things

def plan_line(l, dur, lib, metaphors):
    text = l['text']; money, dates, names, things = keywords(text)
    need = max(1, math.ceil(dur / BEAT_EVERY))
    keys = {_stem(w) for w in names + things}
    hits = sorted(((len(keys & ws), n, k) for n, k, ws in lib if keys & ws), reverse=True)[:4]
    calls = [f'{k} -> {v}' for k, v in metaphors.items() if re.search(r'\b' + re.escape(k), text, re.I)]
    tools = []
    if money: tools.append('counter / tag for ' + ', '.join(money))
    if dates: tools.append("date_tag('" + dates[0] + "')")
    if l.get('speaker', 'NARRATOR') != 'NARRATOR': tools.append('acting change on the line (face + gesture)')
    return dict(id=l['id'], speaker=l.get('speaker', 'NARRATOR'), text=text, dur=dur, need=need, show=names + things,
                money=money, dates=dates, reuse=[f'{n} (`{k}`)' for _, n, k in hits], callbacks=calls, tools=tools)

def write(script, cues, lib_path, out):
    lib = library(lib_path); metaphors = script.get('metaphors', {}); rows = []; total = 0
    for l in script['lines']:
        if l['id'] not in cues: continue
        p = plan_line(l, cues[l['id']][1], lib, metaphors); total += p['need']; rows.append(p)
    md = [f'# Visual beats plan ({len(rows)} lines, {total} beats, one new element every ~{BEAT_EVERY:.0f} s)',
          'Fill every beat slot BEFORE coding shots: what NEW element appears, on which word. Same set may stay while elements change;',
          'never the same text stage within 60 s; label props with widgets.tag; metaphors come back changed (callbacks).', '']
    if metaphors: md += ['**Metaphor objects:** ' + '; '.join(f'{k} = {v}' for k, v in metaphors.items()), '']
    for p in rows:
        md.append(f"## {p['id']} · {p['speaker']} · {p['dur']:.1f}s · {p['need']} beat{'s' * (p['need'] > 1)}")
        md.append(f"> {p['text']}")
        if p['show']: md.append('- show: ' + ', '.join(dict.fromkeys(p['show'])))
        if p['tools']: md.append('- widgets: ' + '; '.join(p['tools']))
        if p['callbacks']: md.append('- CALLBACK: ' + '; '.join(p['callbacks']))
        if p['reuse']: md.append('- reuse from library: ' + '; '.join(p['reuse']))
        md += [f'- beat {i + 1}: ' for i in range(p['need'])] + ['- muted, the viewer understands: ', '']   # CLAUDE.md 4c (owner, 3 Dec 2026)
    pathlib.Path(out).write_text('\n'.join(md), encoding='utf-8'); return out, len(rows), total

def check(shots, every=3.5):
    """QA: shots longer than `every` seconds must declare enough beats (shot['beats'] = times of new elements), AND no stretch
    inside a shot may go longer than `every` without one (engine upgrade 3: three beats crammed into the first second no
    longer pass). Without 'beats' the shot's sfx times are used as a fallback (an action usually has a sound)."""
    out = []
    for x in shots:
        need = max(1, math.ceil(x['dur'] / every))
        if 'beats' in x: ts, src = [b for b in x['beats'] if 0 < b < x['dur']], ''
        else: ts, src = sorted({round(s[0], 1) for s in x.get('sfx', []) if 0 < s[0] < x['dur']}), ' (from sfx)'
        have = 1 + len(ts)
        if have < need: out.append(f"FEW BEATS {x['name']}: {x['dur']:.1f}s has {have} beat(s){src}, needs {need}"); continue
        pts = [0.0] + sorted(ts) + [x['dur']]; gaps = [(b - a, a) for a, b in zip(pts, pts[1:])]; g, at = max(gaps)
        if g > every + .25: out.append(f"BEAT GAP {x['name']}: {g:.1f}s with nothing new from {at:.1f}s{src} (max {every:.1f}s)")
    return out

def frozen(shots, frame_fn, every=3.5, step=.5, min_change=.6):
    """QA (engine upgrade 3): measure how much the picture REALLY changes. frame_fn(shot, t) -> small greyscale numpy frame of
    the world + labels / tags (no camera, no captions). Flags any stretch longer than `every` s where no half-second step changes the picture
    by at least `min_change` (mean 0-255 difference) - small background life alone does not count as a new element."""
    import numpy as np
    out = []
    for x in shots:
        if x['dur'] <= every: continue
        ts = [i * step for i in range(int(x['dur'] / step) + 1)]; prev = None; quiet_from = 0.0; worst = (0, 0)
        for t in ts:
            f = frame_fn(x, t).astype(np.float32)
            if prev is not None and np.abs(f - prev).mean() >= min_change: quiet_from = t
            worst = max(worst, (t - quiet_from, quiet_from)); prev = f
        if worst[0] > every: out.append(f"FROZEN {x['name']}: {worst[0]:.1f}s of almost the same picture from {worst[1]:.1f}s")
    return out

def set_repeats(shots, gap=60.0, away=20.0):
    """QA (engine upgrade 3): a place (set) that comes BACK within `gap` s after the story left it for at least `away` s.
    Staying in one place, or a quick cutaway and back (A-B-A editing), is fine; leaving and returning soon feels like repetition.
    Planned callbacks (a metaphor object coming back changed) can be marked shot['callback'] = True."""
    out, last, cur, t = [], {}, None, 0.0
    for x in shots:
        a = getattr(x['draw'], 'amb_sound', None); st = a[0] if a else None
        if st and st != cur:
            if st in last and away <= t - last[st][0] < gap and not x.get('callback'): out.append(f"PLACE AGAIN {st}: left after {last[st][1]} ({last[st][0]:.0f}s), back at {x['name']} ({t:.0f}s)")
        if st: cur = st
        if st: last[st] = (t + x['dur'], x['name'])
        t += x['dur']
    return out

def opening(shots, hook=20.0, hold=3.0, first=6.0, gap=1.5):
    """QA, owner 3 Dec 2026 ("same Treasury building for 8 s, who will stay"): before `hook` s no place (set) may stay on screen
    longer than `hold` s in a row (only the time BEFORE `hook` counts: a scene that starts at 19.5 s is not a slow opening), and in the first `first` s something new must arrive at least every `gap` s."""
    out, t, run = [], 0.0, None   # run = [set, start, first shot]
    events = []
    for x in shots:
        sn = getattr(x['draw'], 'set_name', None)
        if run and sn and sn == run[0]: pass
        else:
            if run and run[1] < hook and min(t, hook) - run[1] > hold: out.append(f"SLOW OPENING {run[2]}: '{run[0]}' stays {t - run[1]:.1f}s from {run[1]:.1f}s (max {hold:.0f}s before {hook:.0f}s)")
            run = [sn, t, x['name']] if sn else None
        events += [t] + [t + b for b in x.get('beats', [s[0] for s in x.get('sfx', [])]) if 0 < b < x['dur']]
        t += x['dur']
    if run and run[1] < hook and min(t, hook) - run[1] > hold: out.append(f"SLOW OPENING {run[2]}: '{run[0]}' stays {t - run[1]:.1f}s from {run[1]:.1f}s")
    ev = sorted(e for e in set(round(e, 2) for e in events) if e < first) + [first]
    for a, b in zip(ev, ev[1:]):
        if b - a > gap: out.append(f"SLOW HOOK: nothing new from {a:.1f}s to {b:.1f}s (max {gap}s in the first {first:.0f}s)")
    return out

def counter_boxes(src):
    """QA, owner 3 Dec 2026 (digits touching the border): a counter without its own panel must get box=(l, t, r, b) of the
    screen / frame it sits in, so widgets.counter can centre and fit it. Returns the offending lines of shots.py."""
    return [f"COUNTER NO BOX line {i}: {ln.strip()[:90]}" for i, ln in enumerate(src.splitlines(), 1)
            if 'counter(' in ln and 'panel=False' in ln and 'box=' not in ln]

if __name__ == '__main__':   # self-check
    class _D: pass
    def _sh(n, d, sn, **k): f = _D(); f.set_name = sn; return dict(name=n, dur=d, draw=f, **k)
    assert opening([_sh('a', 6, 'x', beats=[1, 2, 3, 4, 5]), _sh('b', 8, 'x', beats=[1, 2])])                           # one place for 14 s
    assert not opening([_sh('a', 3, 'x', beats=[1, 2]), _sh('b', 3, 'y', beats=[1.5]), _sh('c', 3, 'z', beats=[1.5])])
    assert counter_boxes("W.counter(c, 1, 2, 0, 9, u, panel=False)") and not counter_boxes("W.counter(c, 1, 2, 0, 9, u, panel=False, box=(0, 0, 9, 9))")
    m, d, n, t = keywords('Last week, the Justice Department moved $15 billion on June 1, 2023.')
    assert '$15 billion' in m and any('June 1, 2023' in x for x in d) and '2023' not in m and 'Justice' in n, (m, d, n)
    assert check([dict(name='a', dur=7.5, beats=[2.5])]) and not check([dict(name='b', dur=7.5, beats=[2.5, 5.0])])
    assert check([dict(name='c', dur=7.5, beats=[.3, .6, 1.0])])   # crammed at the start: gap flagged
    print('beats self-check ok')
