"""Owner's ElevenLabs narration -> tightened narration + real word times (owner, 7 Dec 2026: NO pauses in this video).
   python3 make_narration.py            (run from videos/gta6-one-day)
In:  audio/src_1.mp3 .. src_4.mp3      the owner's 4 ElevenLabs files, in script order (n001-n027, n028-n048, n049-n081, n082-e001)
Out: audio/narration.wav               the story voice (n001-n101), every pause longer than 0.15 s cut down to 0.12 s
     audio/cta.wav                     the subscribe line (e001), played over the end screen
     timing.json                       {"lines": {id: {t0, dur}}, "words": [[word, start, end], ...]} in VIDEO time (voice starts at OFFSET)
     qa/gta6-narration-report.md       pauses before / after, speech-to-text check against the script
The words are never sped up or stretched: only silence is removed (a 10 ms fade on each cut, so no clicks).
Needs ffmpeg + faster-whisper (pip install faster-whisper; English model small.en). The .wav outputs are not saved in git
(.gitignore): re-run this script to rebuild them from the src mp3s."""
import sys, json, re, difflib, subprocess, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import voices as Vc

SR = 44100; OFFSET = 0.4            # the voice starts 0.4 s into the video (same as the estimate)
MAX_GAP, KEEP = 0.15, 0.12           # silences longer than MAX_GAP become KEEP seconds (half kept on each side)
THRESH_DB = -40.0                    # below this (dBFS, 10 ms windows) counts as silence
AUD = HERE / 'audio'; S = json.loads((HERE / 'script.json').read_text(encoding='utf-8'))
LINES = [(l['id'], l['text']) for l in S['lines']] + [(S['end_cta']['id'], S['end_cta']['text'])]
_n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

def load(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).copy()

def silences(y):
    """[(start, end)] sample ranges quieter than THRESH_DB for at least MAX_GAP."""
    win = int(.01 * SR); n = len(y) // win
    db = 20 * np.log10(np.sqrt(np.mean(y[:n * win].reshape(n, win) ** 2, axis=1)) + 1e-9)
    quiet = db < THRESH_DB; out = []; i = 0
    for k in range(1, n - 2):                       # a 10-20 ms blip (breath click) inside a silence counts as silence
        if not quiet[k] and quiet[k - 1] and (quiet[k + 1] or (not quiet[k + 1] and quiet[k + 2])): quiet[k] = True
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if (j - i) * win >= MAX_GAP * SR: out.append((i * win, j * win))
            i = j
        else: i += 1
    return out

def tighten(y):
    """Cut every long silence down to KEEP; returns the new audio and the list of pause lengths before."""
    fade = int(.01 * SR); half = int(KEEP / 2 * SR); parts = []; pos = 0; before = []
    for a, b in silences(y):
        edge = a == 0 or b >= len(y) - 1
        before.append((b - a) / SR) if not edge else None
        keep_a = a + (0 if a == 0 else half); keep_b = b - (0 if b >= len(y) - 1 else half)
        seg = y[pos:keep_a].copy()
        if len(seg) > fade and a: seg[-fade:] *= np.linspace(1, 0, fade)
        parts.append(seg); pos = keep_b
        if pos < len(y) - fade and b < len(y) - 1: y[pos:pos + fade] *= np.linspace(0, 1, fade)
    parts.append(y[pos:]); return np.concatenate(parts), before

def save(p, y):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', str(p)],
                   input=np.clip(y, -1, 1).astype(np.float32).tobytes(), check=True)

def gaps(y):
    return [(b - a) / SR for a, b in silences_any(y)]
def silences_any(y, d=.12):
    global MAX_GAP; m = MAX_GAP; MAX_GAP = d; r = [s for s in silences(y) if s[0] > 0 and s[1] < len(y) - 1]; MAX_GAP = m; return r

def align(words, heard):
    """Script words -> (start, end) from the heard words; words heard differently (numbers as digits) share their neighbours' gap by length."""
    a, b = [_n(w) for w in words], [_n(w) for w, _, _ in heard]; times = [None] * len(words)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size): times[blk.a + k] = tuple(heard[blk.b + k][1:])
    i = 0; holes = []
    while i < len(words):
        if times[i]: i += 1; continue
        j = i
        while j < len(words) and not times[j]: j += 1
        s = times[i - 1][1] if i else heard[0][1]; e = times[j][0] if j < len(words) else heard[-1][2]
        wl = [len(_n(w)) + 2 for w in words[i:j]]; tot = sum(wl); acc = 0
        for k in range(i, j):
            times[k] = (s + (e - s) * acc / tot, s + (e - s) * (acc + wl[k - i]) / tot); acc += wl[k - i]
        holes.append((words[i:j], round(e - s, 2))); i = j
    return times, holes

if __name__ == '__main__':
    srcs = [AUD / f'src_{i}.mp3' for i in range(1, 5)]
    raw = [load(p) for p in srcs]
    tight = []; before = []
    for y in raw:
        t, b = tighten(y); tight.append(t); before += b
    full = np.concatenate(sum(([t, np.zeros(int(KEEP * SR), np.float32)] for t in tight), [])[:-1])
    tmp = AUD / '_full_tight.wav'; save(tmp, full)
    Vc.WHISPER = 'small.en'; Vc.LANG = 'en'
    heard = Vc.words_with_times(str(tmp))
    words = [(lid, w) for lid, tx in LINES for w in tx.split()]
    times, holes = align([w for _, w in words], heard)
    # split the story and the subscribe line
    cta_i = next(i for i, (lid, _) in enumerate(words) if lid == S['end_cta']['id'])
    story_end = times[cta_i - 1][1]; cta_start = times[cta_i][0]
    cut = int(min(story_end + .25, (story_end + cta_start) / 2) * SR); cta_a = int(max(cta_start - .05, story_end) * SR)
    save(AUD / 'narration.wav', full[:cut]); save(AUD / 'cta.wav', full[cta_a:]); tmp.unlink()
    lines = {}; out_words = []
    for (lid, w), (s, e) in zip(words[:cta_i], times[:cta_i]):
        out_words.append([w, round(s + OFFSET, 3), round(e + OFFSET, 3)])
        L = lines.setdefault(lid, [s + OFFSET, e + OFFSET]); L[1] = e + OFFSET
    tim = dict(source='owner ElevenLabs narration, pauses tightened (make_narration.py)', offset=OFFSET,
               lines={k: dict(t0=round(a, 3), dur=round(b - a, 3)) for k, (a, b) in lines.items()}, words=out_words,
               cta=dict(dur=round((len(full) - cta_a) / SR, 3)))
    (HERE / 'timing.json').write_text(json.dumps(tim, indent=0), encoding='utf-8')
    after = gaps(full[:cut])
    rawdur = sum(len(y) for y in raw) / SR; newdur = len(full) / SR
    big = [(w, d) for w, d in holes if len(w) > 6 or d > 3]
    rep = ['# GTA 6 - narration report (make_narration.py)', '',
           f'- Source: 4 ElevenLabs files, {rawdur:.1f} s in total. After tightening: {newdur:.1f} s (story {cut / SR:.1f} s + subscribe line {(len(full) - cta_a) / SR:.1f} s).',
           f'- Pauses before: {len(before)} longer than {MAX_GAP} s, {sum(before):.1f} s in all, longest {max(before):.2f} s, {sum(x > .35 for x in before)} longer than 0.35 s.',
           f'- Pauses after: every pause is at most {KEEP} s (+ up to 10 ms fades); measured: {len(after)} gaps of 0.12 s or more, longest {max(after, default=0):.2f} s, {sum(x > .35 for x in after)} longer than 0.35 s.',
           f'- Pace: {len(out_words)} story words in {(out_words[-1][2] - out_words[0][1]):.1f} s = {len(out_words) / (out_words[-1][2] - out_words[0][1]) * 60:.0f} words a minute.',
           f'- Speech-to-text: {len(heard)} words heard; {sum(len(w) for w, _ in holes)} script words timed from their neighbours (numbers heard as digits).',
           '- Gaps that need a listen (more than 6 words or 3 s not matched): ' + ('none' if not big else '; '.join(f'"{" ".join(w)}" ({d} s)' for w, d in big)), '',
           '| Line | Start (video s) | Length s |', '|---|---|---|'] + [f'| {k} | {v["t0"]:.2f} | {v["dur"]:.2f} |' for k, v in tim['lines'].items()]
    (REPO / 'qa' / 'gta6-narration-report.md').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print('\n'.join(rep[2:9]))
