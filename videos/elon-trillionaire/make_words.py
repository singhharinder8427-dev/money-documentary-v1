"""Real word times for the flat 2.5D chapters: every script word gets the time it is spoken in the full mix.
Speech-to-text runs on each line's own voice clip (voices/<id>.wav, no music under it), then the script words are matched to the
heard words, and the line's start in the mix (engine3d/public/elon-trillionaire/full/timing.json) is added.
Run from videos/elon-trillionaire after `make_video.py voices` and `bridge3d.py full`:
   python make_words.py            -> flat_words_all.json  [[word, start, end], ...] in script order, n001-n078"""
import sys, json, re, difflib, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import voices as Vc

FULL = REPO / '.claude' / 'skills' / 'documentary-animator' / 'engine3d' / 'public' / 'elon-trillionaire' / 'full'
TIM = json.loads((FULL / 'timing.json').read_text(encoding='utf-8'))
_n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

def line_words(lid):
    ln = TIM['lines'][lid]; words = ln['text'].split(); t0, dur = ln['t0'], ln['dur']
    heard = Vc.words_with_times(str(HERE / 'voices' / f'{lid}.wav'))
    a, b = [_n(w) for w in words], [_n(w) for w, _, _ in heard]
    times = [None] * len(words)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size): times[blk.a + k] = heard[blk.b + k][1:]
    known = [i for i, x in enumerate(times) if x]
    for i, x in enumerate(times):                     # words the recogniser heard differently: share the gap between their neighbours
        if x: continue
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        s = times[lo][1] if lo is not None else 0.0; e = times[hi][0] if hi is not None else dur
        span = [k for k in range(i, len(words)) if not times[k] and (hi is None or k < hi)]
        n = len(span) + (i - (lo + 1 if lo is not None else 0)); j = i - (lo + 1 if lo is not None else 0)
        times[i] = (s + (e - s) * j / max(n, 1), s + (e - s) * (j + 1) / max(n, 1))
    out = []
    for i, (w, (s, e)) in enumerate(zip(words, times)):
        nxt = times[i + 1][0] if i + 1 < len(times) else e
        out.append([w, round(t0 + s, 3), round(t0 + min(e, max(nxt, s + .05)), 3)])
    return out

if __name__ == '__main__':
    allw = []
    for lid in sorted(TIM['lines']): allw += line_words(lid)
    (HERE / 'flat_words_all.json').write_text(json.dumps(allw, indent=0), encoding='utf-8'); print(len(allw), 'words ->', HERE / 'flat_words_all.json')
