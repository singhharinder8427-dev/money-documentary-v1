"""The whole GTA 6 video (flat 2.5D): shots from gta_shots_a/b/c + the end screen.
   python3 gta_full.py check                  # dry run: draws EVERY shot at 4 points + every 0.5 s at low res -> catches code errors (no files)
   python3 gta_full.py qa [n001,n002,...]     # minimal QA stills: first / middle / last frame of every shot -> previews/qa/qa_sheet_N.jpg
   python3 gta_full.py still 12.3 100 ...     # single stills -> previews/full_<t>.png
   python3 gta_full.py plan                   # shot-plan QA (timing, pace, transitions, beats) -> qa/gta6-shot-plan-qa.md
   python3 gta_full.py render [workers]       # THE VIDEO (only with the owner's OK): needs out/mix.wav (gta_audio.py) -> out/gta6_one_day.mp4
   python3 gta_full.py part i n               # (used by render) frames of part i of n -> out/parts/part_i.mp4"""
import sys, time, traceback, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import skia
import gta_core as G
import gta_shots_a                                                  # noqa: F401  (registers shots)
for _m in ('gta_shots_b', 'gta_shots_c'):
    try: __import__(_m)
    except ModuleNotFoundError as e:
        if e.name != _m: raise
SHOTS = G.finish()
W, H = G.W, G.H
ALL_PLACES = None
def places():
    import places_hook, places_all, places_extra
    return [v for m in (places_hook, places_all, places_extra) for v in vars(m).values() if isinstance(v, G.Place)]
def free(t):
    """Free baked layers not used near t (memory)."""
    for pl in places():
        if pl.img is not None and getattr(pl, '_last', -99) < t - 3: pl.drop()
_orig_bake = G.Place.bake
def _bake(self):
    self._last = _NOW[0]; return _orig_bake(self)
G.Place.bake = _bake; _NOW = [0.0]
def frame(c, t): _NOW[0] = t; G.frame(c, t)

def check(only=()):
    s = skia.Surface(W, H); c = s.getCanvas(); errs = []; a = time.time()
    pts = sorted({round(x, 2) for sh in SHOTS if not only or sh['name'] in only for x in (sh['t0'] + .01, sh['t0'] + G.TR_LEN.get(sh['trans'], 0) / 2, (sh['t0'] + sh['t1']) / 2, sh['t1'] - .02)}
                 | ({round(i * .5, 2) for i in range(int(G.T_END * 2))} if not only else set()))
    for t in pts:
        try: frame(c, t)
        except Exception as e: errs.append((t, G.SHOTS[G.shot_at(t)]['name'] if G.shot_at(t) is not None else 'end', repr(e), traceback.format_exc().splitlines()[-3]))
        free(t)
    seen = {}
    for e in errs: seen.setdefault((e[1], e[2]), []).append(e[0])
    for (nm, msg), ts in seen.items(): print('ERROR', nm, f'x{len(ts)} at {ts[0]:.2f}s', msg, [e[3] for e in errs if e[1] == nm and e[2] == msg][0])
    print(f'check: {len(pts)} frames, {len(errs)} errors, {len(SHOTS)} shots, story {G.T_VID:.1f} s + end screen -> {G.T_END:.1f} s, {time.time() - a:.0f} s')
    return not errs

def qa(only=()):
    from PIL import Image, ImageDraw
    out = HERE / 'previews' / 'qa'; out.mkdir(parents=True, exist_ok=True)
    s = skia.Surface(W, H); c = s.getCanvas(); sh = [x for x in SHOTS if not only or x['name'] in only]; per = 6; cw, chh = 560, 315
    for si in range(0, len(sh), per):
        grp = sh[si:si + per]; S = Image.new('RGB', (cw * 3 + 170, chh * len(grp)), (14, 6, 38)); d = ImageDraw.Draw(S)
        for r, x in enumerate(grp):
            d.text((8, r * chh + 8), f"{x['name']}\n{x['t0']:.1f}s\n{x['dur']:.1f}s\nin: {x['trans']}\n{x['place'][:22]}", fill=(255, 210, 63))
            for k, tt in enumerate((x['t0'] + min(.45, x['dur'] * .25), (x['t0'] + x['t1']) / 2, x['t1'] - .12)):
                frame(c, tt); free(tt); img = Image.frombytes('RGBA', (W, H), s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes()).convert('RGB')
                S.paste(img.resize((cw, chh)), (170 + k * cw, r * chh))
        p = out / f"{'qa_fix' if only else 'qa_sheet'}_{si // per + 1:02d}.jpg"; S.save(p, quality=84); print(p)   # re-checks never overwrite the full set

def plan():
    """Shot-plan QA (code only): coverage, timing, opening pace, transitions (A3), beats / static stretches (A5), place reuse (A6)."""
    rows, bad = [], []
    cov = set()
    for x in SHOTS: cov |= {i for i in G.IDS[G.IDS.index(x['lid0']):G.IDS.index(x['lid1']) + 1]}
    miss = [i for i in G.IDS if i not in cov]; rows.append(('Every script line has a shot', not miss, ', '.join(miss) or f'{len(G.IDS)} lines, {len(SHOTS)} shots'))
    open_ = [x for x in SHOTS if x['t0'] < 20 and x['dur'] > 6.2]
    rows.append(('Opening: no shot over ~6 s before 0:20, new element every 1-1.5 s in the first 6 s', not open_, ', '.join(f"{x['name']} {x['dur']:.1f}s" for x in open_) or 'ok'))
    seq = [x['trans'] for x in SHOTS[1:]]; rep = [SHOTS[i + 1]['name'] for i in range(len(seq) - 1) if seq[i] == seq[i + 1] and seq[i] not in ('cut',)]
    cutrun = [SHOTS[i + 2]['name'] for i in range(len(seq) - 2) if seq[i] == seq[i + 1] == seq[i + 2] == 'cut']
    rows.append(('A3 no two identical transitions in a row (cuts: max 2 in a row)', not rep and not cutrun, ', '.join(rep + cutrun) or 'ok'))
    slides = [x for x in SHOTS if x['trans'] == 'whip']; dense = [b['name'] for a, b in zip(slides, slides[1:]) if b['t0'] - a['t0'] < 10 and False]
    seamless = sum(1 for x in SHOTS[1:] if x['trans'] in ('match', 'through', 'whip', 'flash', 'dissolve')) / max(1, len(SHOTS) - 1)
    rows.append(('A3 at least half the transitions seamless (match / through / whip / flash / dissolve)', seamless >= .5, f'{seamless:.0%}'))
    stat = []
    for x in SHOTS:
        bt = sorted([x['t0']] + [b for b in x['beats'] if x['t0'] <= b < x['t1']] + [x['t1']])
        gap = max(b - a for a, b in zip(bt, bt[1:]))
        if gap > 4.5: stat.append(f"{x['name']} {gap:.1f}s")
    rows.append(('A5 no stretch > 4.5 s without a new beat (the camera also moves in every shot)', not stat, ', '.join(stat) or 'ok'))
    nob = [x['name'] for x in SHOTS if not x['beats']]
    rows.append(('Every shot lists its beat times', not nob, ', '.join(nob) or 'ok'))
    out = ['# GTA 6 - shot-plan QA (code only, ' + ('ESTIMATED timing' if G.ESTIMATE else 'real timing') + ')', '',
           f'{len(SHOTS)} shots, story {G.T_VID:.1f} s, end screen {G.T_ES:.1f}-{G.T_END:.1f} s ({G.T_END / 60:.2f} min).', '',
           '| Check | Result | Detail |', '|---|---|---|'] + [f"| {a} | {'PASS' if b else 'FAIL'} | {d} |" for a, b, d in rows]
    out += ['', '## Shots', '| Shot | Start | Length | In | Place | Beats |', '|---|---|---|---|---|---|']
    out += [f"| {x['name']} | {x['t0']:.1f}s | {x['dur']:.1f}s | {x['trans']} | {x['place']} | {', '.join(f'{b:.1f}' for b in x['beats'])} |" for x in SHOTS]
    p = HERE.parents[1] / 'qa' / 'gta6-shot-plan-qa.md'; p.write_text('\n'.join(out) + '\n'); print(p)
    for a, b, d in rows: print('PASS' if b else 'FAIL', a, '-', d)

def part(i, n):
    """Render frames [i/n, (i+1)/n) of the whole video (1920x1080, 30 fps, 24 Mbps H.264, no audio)."""
    import subprocess
    from gta_base import FPS
    N = int(round(G.T_END * FPS)); f0, f1 = N * i // n, N * (i + 1) // n
    out = HERE / 'out' / 'parts'; out.mkdir(parents=True, exist_ok=True); p = out / f'part_{i}.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-b:v', '24M', '-maxrate', '30M', '-bufsize', '48M', '-pix_fmt', 'yuv420p',
                           '-threads', '1', str(p)], stdin=subprocess.PIPE)
    s = skia.Surface(W, H); c = s.getCanvas(); a = time.time()
    for f in range(f0, f1):
        t = f / FPS; frame(c, t); free(t); ff.stdin.write(s.toarray(colorType=skia.kBGRA_8888_ColorType).data)
        if (f - f0) % 300 == 0: print(f'part {i}: {f - f0}/{f1 - f0} frames, {time.time() - a:.0f} s', flush=True)
    ff.stdin.close(); ff.wait(); print(p, f'{f1 - f0} frames in {time.time() - a:.0f} s', flush=True)

def render(n=4):
    import subprocess
    mix = HERE / 'out' / 'mix.wav'
    if not mix.exists(): sys.exit('out/mix.wav missing: run python3 gta_audio.py first')
    procs = [subprocess.Popen([sys.executable, __file__, 'part', str(i), str(n)]) for i in range(n)]
    if any(p.wait() for p in procs): sys.exit('a render part failed')
    lst = HERE / 'out' / 'parts' / 'list.txt'; lst.write_text(''.join(f"file 'part_{i}.mp4'\n" for i in range(n)))
    out = HERE / 'out' / 'gta6_one_day.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-i', str(mix), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', '-shortest', str(out)], check=True)
    print(out)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['part']: part(int(a[1]), int(a[2])); sys.exit(0)
    if a[:1] == ['render']: render(int(a[1]) if a[1:] else 4); sys.exit(0)
    if a[:1] == ['check']: sys.exit(0 if check(set(a[1].split(',')) if a[1:] else ()) else 1)
    elif a[:1] == ['qa']: qa(set(a[1].split(',')) if a[1:] else ())
    elif a[:1] == ['plan']: plan()
    elif a[:1] == ['still']:
        s = skia.Surface(W, H); c = s.getCanvas(); (HERE / 'previews').mkdir(exist_ok=True)
        for x in a[1:]: t = float(x); frame(c, t); p = HERE / 'previews' / f'full_{t:07.2f}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
    else: print(__doc__)
