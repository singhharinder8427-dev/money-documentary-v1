"""Timing for the GTA 6 video: every line and every word gets a start / end time; shots are timed on WORDS, never on fixed seconds.
Source of the times, in order:
  1. timing.json (written later from the real narration: {"lines": {id: {"t0", "dur"}}, "words": [[word, start, end], ...]})
  2. otherwise an ESTIMATE: 155 words a minute (the owner's narrator pace), longer words take longer, a small breath after commas /
     full stops, 0.1 s between lines (script max_pause: the owner wants no pauses). When the real voice arrives, write timing.json and
     every shot re-times itself because all shots ask for word times by name.
Also: the captions (a new caption after a comma / full stop or every 6 words; the spoken word lights up), and the end screen times."""
import json, re, pathlib
import skia
from gta_base import P, font, txt, BC
from flat_gta import YEL, WHITE

HERE = pathlib.Path(__file__).resolve().parent
S = json.loads((HERE / 'script.json').read_text(encoding='utf-8'))
LINES = S['lines']; IDS = [l['id'] for l in LINES]; TEXT = {l['id']: l['text'] for l in LINES}
WPM, GAP, T0 = 155, S.get('max_pause', .1), 0.4
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

def _estimate():
    def wlen(w): return .55 + .1 * len(re.sub(r'[^A-Za-z0-9]', '', w))           # weight: short words fast, long words slower
    def brk(w): return .55 if w[-1] in '.?!' else (.3 if w[-1] in ',:;' else 0.0)   # breath after punctuation (weight units)
    allw = [w for l in LINES for w in l['text'].split()]
    unit = (len(allw) / WPM * 60) / sum(wlen(w) + brk(w) for w in allw)            # seconds per weight unit -> 155 wpm overall
    lines, words, t = {}, [], T0
    for l in LINES:
        ws = l['text'].split(); t0 = t
        for i, w in enumerate(ws):
            d = wlen(w) * unit; words.append([w, round(t, 3), round(t + d * .92, 3)]); t += d
            if i < len(ws) - 1: t += brk(w) * unit
        lines[l['id']] = dict(t0=round(t0, 3), dur=round(t - t0, 3)); t += GAP
    return dict(lines=lines, words=words, estimate=True)

TIM = json.loads((HERE / 'timing.json').read_text(encoding='utf-8')) if (HERE / 'timing.json').exists() else _estimate()
WORDS = TIM['words']; ESTIMATE = TIM.get('estimate', False)
_START = {}; _n = 0
for lid in IDS: _START[lid] = _n; _n += len(TEXT[lid].split())
def line_words(lid): return WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]
def L0(lid): return TIM['lines'][lid]['t0']
def L1(lid): return TIM['lines'][lid]['t0'] + TIM['lines'][lid]['dur']
def wt(lid, word, n=1):
    """Start time of the n-th time `word` is spoken in line lid (punctuation and case ignored). A wrong word name is a coding error."""
    hits = [a for w, a, b in line_words(lid) if _norm(w) == _norm(word)]
    if len(hits) < n: raise KeyError(f'{lid}: word {word!r} (#{n}) not in "{TEXT[lid]}"')
    return hits[n - 1]
def wend(lid, word, n=1):
    hits = [b for w, a, b in line_words(lid) if _norm(w) == _norm(word)]
    if len(hits) < n: raise KeyError(f'{lid}: word {word!r} (#{n}) not in "{TEXT[lid]}"')
    return hits[n - 1]

T_VID = round(L1(IDS[-1]) + .7, 2)                 # last story word + a short ring-out
T_ES = T_VID; T_END = round(T_ES + S.get('end_screen', 10.0), 2)
CTA = S.get('end_cta', {}); T_CTA = T_ES + 1.2      # the subscribe line, spoken over the end screen

def make_caps():
    caps = []
    for lid in IDS:
        cur = []
        for w in line_words(lid):
            cur.append(list(w))
            if w[0][-1] in ',.?!"' or len(cur) == 6: caps.append(cur); cur = []
        if cur: caps.append(cur)
    caps = [dict(t0=g[0][1], t1=g[-1][2] + .25, words=g) for g in caps]
    for a, b in zip(caps, caps[1:]): a['t1'] = min(a['t1'], b['t0'])
    return caps
CAPS = make_caps()
def captions(c, t):
    cp = next((x for x in CAPS if x['t0'] <= t < x['t1']), None)
    if not cp: return
    fo = font(BC, 60); ws = cp['words']; gap = 16; total = sum(fo.measureText(w[0] + ' ') + gap for w in ws); x = 960 - total / 2
    st = P('#07020F', stroke=10); st.setStrokeJoin(skia.Paint.kRound_Join)
    for w, a, b in ws:
        s = w + ' '; c.drawString(s, x, 1010, fo, st); c.drawString(s, x, 1010, fo, P(YEL if a <= t < b else WHITE)); x += fo.measureText(s) + gap

if __name__ == '__main__':
    print('ESTIMATE' if ESTIMATE else 'timing.json', f'{len(WORDS)} words, story ends {T_VID:.1f} s, end screen {T_ES:.1f}-{T_END:.1f} s ({T_END / 60:.2f} min)')
