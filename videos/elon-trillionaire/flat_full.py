"""The WHOLE video in the flat 2.5D style: opening (flat_trial_bank30, 0-32.5 s) + Chapters 1-5 (flat_ch1..flat_ch4) + end screen.
   cd .claude/skills/documentary-animator
   python ../../../videos/elon-trillionaire/flat_full.py still 12.3 100 ...        # check stills  -> previews/full_<t>.png
   python ../../../videos/elon-trillionaire/flat_full.py seg 150 170               # a cut-out clip with its sound -> previews/full_150_170.mp4
   python ../../../videos/elon-trillionaire/flat_full.py                           # the whole video (needs the owner's OK to render) -> out/elon_trillionaire_flat.mp4"""
import sys, time, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import skia
import flat_trial_bank30 as OPEN
import flat_ch1, flat_ch2, flat_ch3, flat_ch4
from flat25 import W, H, FPS, FULL, free_places

MODS = [flat_ch1, flat_ch2, flat_ch3, flat_ch4]
T_END = flat_ch4.T_END
_ST = {}
def setup():
    if not _ST: _ST['L'] = OPEN.build(); _ST['cast'] = OPEN.make_cast()
def mod_at(t):
    for m in MODS:
        if m.T_START <= t < m.T_END: return m
    return flat_ch4 if t >= flat_ch4.T_START else None
def frame(c, t):
    setup(); m = mod_at(t)
    if m is None: OPEN.frame(c, t, _ST['L'], _ST['cast'])
    else:
        for o in MODS:
            if o is not m:
                for pl in set(o.PLACES.values()):
                    if pl is not None and pl.img is not None: pl.drop()
        free_places(m, t); m.frame(c, t)
def encode(t0, t1, path, audio_from=None):
    s = skia.Surface(W, H); c = s.getCanvas(); n = int(round((t1 - t0) * FPS)); a = time.time()
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-ss', str(t0), '-i', str(FULL / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-af', 'apad', '-t', str(t1 - t0),
                           '-c:v', 'libx264', '-preset', 'medium', '-b:v', '24M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', str(path)], stdin=subprocess.PIPE)
    for f in range(n):
        frame(c, t0 + f / FPS); ff.stdin.write(s.toarray(colorType=skia.kBGRA_8888_ColorType).data)
        if f % 300 == 0: print(f'{f}/{n}  {time.time() - a:.0f} s', flush=True)
    ff.stdin.close(); ff.wait(); print(path, f'{n} frames in {time.time() - a:.1f} s')
if __name__ == '__main__':
    a = sys.argv[1:]
    out = HERE / 'previews'; out.mkdir(exist_ok=True)
    if a[:1] == ['still']:
        s = skia.Surface(W, H); c = s.getCanvas()
        for x in a[1:]:
            t = float(x); frame(c, t); p = out / f'full_{t:07.2f}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
    elif a[:1] == ['seg']: encode(float(a[1]), float(a[2]), out / f'full_{a[1]}_{a[2]}.mp4')
    else: (HERE / 'out').mkdir(exist_ok=True); encode(0.0, T_END, HERE / 'out' / 'elon_trillionaire_flat.mp4')
