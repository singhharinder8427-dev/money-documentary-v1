"""Bridge from our Python pipeline to engine3d (Remotion + three.js), engine upgrade 7 (owner, 4 Dec 2026).
The 3D engine draws the PLACES and the camera; everything that is LOCKED in the channel look still comes from our Python code:
the cast (engine/kit.draw_char via engine/actor.Actor, with lip-sync, gestures and listening), paper props (engine/paper.py),
stamps, name tags (widgets.lower_third), captions, voices, music and SFX (engine/audio.py, mixed to -14 LUFS).

Run from a video folder (python <skill>/bridge3d.py <scene>), scene = videos/<slug>/scenes3d/<scene>.py, which defines:
  LINES    ['n001', ...]                 the script lines of this 3D scene, in order
  CAST     {key: dict(who, face, pose, expr, gestures=[(lid, word, pose, side)], exprs=[(lid, offset, {..})])}
  SPEAKERS {lid: cast key}               who speaks each dialogue line (narrator lines are not listed)
  CAST_SPAN ('n005', 'n007')             cast frames are drawn only for these lines (plus 0.6 s either side)
  TAGS     {key: (name, role)}           name + role lower-thirds, exported as images
  EVENTS   {name: (lid, 'start'|'end'|fraction, offset_s)}   picture events, resolved to scene seconds for the TSX
  SFX      [(event or (lid, where, offset), sound, dur, gain)]  sound on events: 'lib:<file>', an engine/audio SFX name, or 'amb:<kind>'
  BED      [(from_event, to_event, 'amb:<kind>' or 'lib:<file>', gain)]  continuous room / city sound under the scene
  MUSIC    'suspense'                    code music under everything (never stops: owner point 5)
  PADS     {lid: seconds}                extra pause BEFORE a line, so a through-object move has room (voices move with it)
  def papers(): {name: (w, h, draw(c))}  paper props / photos / logos drawn with our Python helpers on a transparent card
Writes engine3d/public/<slug>/<scene>/ (timing.json, cast/<key>/f_00000.png..., papers/<name>.png, tags/<key>.png, mix.wav) and
copies the channel fonts to engine3d/public/fonts/. VOICES_DIR=voices_estimate uses estimated, silent line lengths."""
import os, sys, json, math, shutil, pathlib, importlib.util
SKILL = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(SKILL))
import numpy as np, skia
from engine import timeline as T, audio as A, actor as AC, widgets as Wd, captions as CP
from engine.core import REPO

V = pathlib.Path.cwd(); VO = V / os.environ.get('VOICES_DIR', 'voices'); E3 = SKILL / 'engine3d'
FPS = 30; LEAD_IN = 0.6; TAIL = 1.4
CAST_S = 1.6; IMG_W, IMG_H, FOOT_X, FOOT_Y = 1300, 1150, 650, 1100      # cast frame canvas (feet at FOOT_X, FOOT_Y)
FIG_PX = int(-(-345 - 116 - 100 - 28) * CAST_S)                          # head top (with hair) above the feet, in image px

def load_scene(name):
    p = V / 'scenes3d' / f'{name}.py'; spec = importlib.util.spec_from_file_location('scene3d', p); m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(V)); spec.loader.exec_module(m); return m

def timeline():
    s = json.load(open(V / 'script.json', encoding='utf-8'))
    c = json.load(open(VO / 'clips.json')) if (VO / 'clips.json').exists() else {}
    if not c: sys.exit(f'No voice clips in {VO}. On the PC run the voices step first; in the cloud use VOICES_DIR=voices_estimate.')
    c = {k: tuple(v) for k, v in c.items()}
    return T.build(s['lines'], c, title_after=s.get('title_after'), end_screen=s.get('end_screen', 18.0)), s

def png(path, w, h, draw):
    surf = skia.Surface(w, h); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0)); draw(c)
    path.parent.mkdir(parents=True, exist_ok=True); surf.makeImageSnapshot().save(str(path), skia.kPNG); return path

def main(name):
    sc = load_scene(name); tl, script = timeline(); slug = V.name; out = E3 / 'public' / slug / name
    shift, marks, pads = 0.0, [], getattr(sc, 'PADS', {})                    # scene pauses: move this scene's lines (and captions, cast, voices) later
    for lid in sc.LINES:
        st, d = tl.cues[lid]
        if lid in pads: shift += pads[lid]; marks.append((st, shift))
        tl.cues[lid] = (st + shift, d)
    for e in tl.events:                                                       # title / chapter / outro cards after a pause move with the lines
        k = max((sh for st, sh in marks if st <= e['t0'] + 1e-6), default=0.0); e['t0'] += k; e['t1'] += k
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    fonts = E3 / 'public' / 'fonts'; fonts.mkdir(parents=True, exist_ok=True)
    for f in (REPO / 'fonts').glob('*.ttf'): shutil.copy(f, fonts / f.name)
    T0 = tl.start(sc.LINES[0]) - LEAD_IN; T1 = tl.end(sc.LINES[-1]) + TAIL; dur = round(T1 - T0, 3)
    rel = lambda t: round(t - T0, 3)
    lines = {lid: dict(t0=rel(tl.start(lid)), dur=round(tl.cues[lid][1], 3), text=tl.by_id[lid]['text'], speaker=tl.by_id[lid].get('speaker', 'NARRATOR')) for lid in sc.LINES}
    def where(lid, w, off=0.0):
        st, d = tl.cues[lid]
        t = st if w == 'start' else st + d if w == 'end' else st + d * float(w)
        return rel(t + off)
    ev = {k: where(*v) for k, v in getattr(sc, 'EVENTS', {}).items()}
    caps = [dict(t0=rel(a), t1=rel(b), words=[[w, rel(x), rel(y)] for w, x, y in ws]) for a, b, ws in CP.chunks(tl) if T0 <= a < T1]

    # ---- the cast: our locked characters, one transparent frame per video frame of the span (lip-sync from the voice clips)
    AC.MOTION = True; AC.SHADOW = False                                   # the 3D world draws the real ground shadow
    mouths = tl.mouths(); cast_meta = {}
    if getattr(sc, 'CAST', None) and getattr(sc, 'SPANS', None):
        # multi-span mode (full videos): ONE actor per cast key drawn in ABSOLUTE timeline seconds, so poses / expressions / lip-sync stay
        # consistent; frames are exported only for the speaking windows (SPANS) + a 2 s idle loop per key (IDLE) the 3D scene loops anywhere
        actors = {}
        for k, cf in sc.CAST.items():
            a = AC.Actor(cf['who'], FOOT_X, FOOT_Y, CAST_S, face=cf.get('face', 0.0), rim=cf.get('rim', '#9FB8F0'))
            a.pose(-99.0, cf.get('pose', ('down', 'down'))).expression(-99.0, **cf.get('expr', {})); a.shadow = False; actors[k] = a
        for lid, k in sc.SPEAKERS.items(): actors[k].say(tl, lid, mouths)
        for k, cf in sc.CAST.items():
            for lid, word, pose, side in cf.get('gestures', ()): actors[k].gesture_on(lid, word, pose, side)
            for lid, off, kw in cf.get('exprs', ()): actors[k].expression(tl.start(lid) + off, **kw)
            for lid, off, pose in cf.get('poses', ()): actors[k].pose(tl.start(lid) + off, pose)
            for lid, off, d in cf.get('looks', ()): actors[k].look_at(tl.start(lid) + off, actors[k].x + (1 if d > 0 else -1), abs(d))   # head + eyes turn image-right (+) / left (-)
        for k, a in actors.items():
            meta = dict(imgW=IMG_W, imgH=IMG_H, footX=FOOT_X, footY=FOOT_Y, figPx=FIG_PX, spans=[], idle=0)
            for i, (la, lb) in enumerate(sc.SPANS.get(k, ())):
                s0 = tl.start(la) - 0.5; s1 = tl.end(lb) + 0.6; n = int(round((s1 - s0) * FPS)); d = out / 'cast' / k / f's{i}'
                for f in range(n):
                    t = s0 + f / FPS; png(d / f'f_{f:05d}.png', IMG_W, IMG_H, lambda c: a.draw(c, t, t))
                meta['spans'].append(dict(n=n, t0=rel(s0), dir=f'cast/{k}/s{i}'))
            if k in getattr(sc, 'IDLE', ()):
                d = out / 'cast' / k / 'idle'; meta['idle'] = 60
                for f in range(60):
                    t = f / FPS; png(d / f'f_{f:05d}.png', IMG_W, IMG_H, lambda c: a.draw(c, t, -500.0 + t))
            cast_meta[k] = meta; print('cast', k, sum(x['n'] for x in meta['spans']), 'span frames,', meta['idle'], 'idle')
    elif getattr(sc, 'CAST', None):
        a0, a1 = sc.CAST_SPAN; s0 = tl.start(a0) - 0.6; s1 = tl.end(a1) + 0.6; n = int(round((s1 - s0) * FPS))
        actors = {}
        for k, cf in sc.CAST.items():
            a = AC.Actor(cf['who'], FOOT_X, FOOT_Y, CAST_S, face=cf.get('face', 0.0), rim=cf.get('rim', '#9FB8F0'))
            a.pose(0.0, cf.get('pose', ('down', 'down'))).expression(0, **cf.get('expr', {})); a.shadow = False; actors[k] = a
        for k, a in actors.items():
            a.listen_to(*[o for k2, o in actors.items() if k2 != k])
            # listen_to compares screen x; give each actor its stage side so heads turn the right way
            a.x = FOOT_X + (-1 if sc.CAST[k].get('side', 'left') == 'left' else 1) * 0.01
        for lid, k in sc.SPEAKERS.items(): actors[k].say(tl, lid, mouths)
        for k, cf in sc.CAST.items():
            for lid, word, pose, side in cf.get('gestures', ()): actors[k].gesture_on(lid, word, pose, side)
            for lid, off, kw in cf.get('exprs', ()): actors[k].expression(tl.start(lid) + off - s0, **kw)
            for lid, off, pose in cf.get('poses', ()): actors[k].pose(tl.start(lid) + off - s0, pose)
        for k, a in actors.items():
            d = out / 'cast' / k
            for f in range(n):
                t = f / FPS; png(d / f'f_{f:05d}.png', IMG_W, IMG_H, lambda c: (c.translate(FOOT_X - a.x, 0), a.draw(c, t, s0 + t)))
            cast_meta[k] = dict(n=n, t0=rel(s0), imgW=IMG_W, imgH=IMG_H, footX=FOOT_X, footY=FOOT_Y, figPx=FIG_PX)
            print('cast', k, n, 'frames')

    # ---- paper props, photos, logos (our Python drawing helpers, exact channel look)
    paper_meta = {}
    for pname, (w, h, draw) in (sc.papers() if hasattr(sc, 'papers') else {}).items():
        png(out / 'papers' / f'{pname}.png', w, h, draw); paper_meta[pname] = dict(w=w, h=h)
    # ---- name + role tags
    tag_meta = {}
    for k, (nm, role) in getattr(sc, 'TAGS', {}).items():
        f1, f2 = skia.Font(Wd.F_LABEL, 84), skia.Font(Wd.F_LABEL2, 48); w = int(max(f1.measureText(nm.upper()), f2.measureText(role.upper())) + 90)
        png(out / 'tags' / f'{k}.png', w + 20, 190, lambda c: Wd.lower_third(c, nm, role, 1.0, x=10, y=50)); tag_meta[k] = dict(src=f'{slug}/{name}/tags/{k}.png', w=w + 20, h=190, name=nm, role=role)

    # ---- sound: voices + code music (never stops) + room / city beds + SFX on picture events, mixed to -14 LUFS
    n_s = int(dur * A.SR) + A.SR; voice = np.zeros(n_s); sfx = np.zeros(n_s)
    narr = [k for k in tl.clips if tl.by_id[k].get('speaker', 'NARRATOR') == 'NARRATOR']
    rs = [A.rms(A.voice_chain(A.load(tl.clips[k][0]), 'narrator')) for k in narr[:6]]; ref = (float(np.mean(rs)) or None) if rs else None
    for lid in sc.LINES:
        if lid not in tl.clips: continue
        sp = tl.by_id[lid].get('speaker', 'NARRATOR').lower(); y = A.voice_chain(A.load(tl.clips[lid][0]), 'narrator' if sp == 'narrator' else 'character', None if sp == 'narrator' else ref)
        A.add(voice, y, tl.start(lid) - T0, script.get('narrator_gain', 1.0) if sp == 'narrator' else 1.0)
    def snd(nm, d=None):
        if nm.startswith('lib:'): return A.lib(nm[4:], d)
        if nm.startswith('amb:'): return A.room_tone(nm[4:], d or 4.0)
        f = A.SFX[nm]; return f(d) if (d and nm in ('car_pass', 'jet')) else (f() if callable(f) else f)
    def at(x): return ev[x] if isinstance(x, str) else where(*x)
    for a_, b_, nm, g in getattr(sc, 'BED', ()):
        t_a, t_b = at(a_), at(b_) if b_ != 'end' else dur; y = snd(nm, t_b - t_a) if nm.startswith('amb:') else np.tile(snd(nm), int(math.ceil((t_b - t_a) * A.SR / max(1, len(snd(nm))))))[:int((t_b - t_a) * A.SR)]
        f = int(min(.4, (t_b - t_a) / 3) * A.SR); y = y.copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); A.add(sfx, y, t_a, g)
    for e in getattr(sc, 'SFX', ()):
        x, nm = e[0], e[1]; d = e[2] if len(e) > 2 else None; g = e[3] if len(e) > 3 else 1.0; A.add(sfx, snd(nm, d), at(x), g)
    mus = A.MOODS[getattr(sc, 'MUSIC', 'suspense')](dur + 1.0)[:n_s]
    fi = np.minimum(np.arange(len(mus)) / (0.4 * A.SR), 1); mus = mus * fi
    A.mix(voice, mus, sfx, str(out / 'mix.wav'))

    ex = dict(chapters=[dict(t0=rel(e['t0']), t1=rel(e['t1']), title=e['title']) for e in tl.events if e['kind'] == 'chapter'],
              title=next(([rel(e['t0']), rel(e['t1'])] for e in tl.events if e['kind'] == 'title'), None), outro=next(([rel(e['t0']), rel(e['t1'])] for e in tl.events if e['kind'] == 'outro'), None),
              endscreen=next(([rel(e['t0']), rel(e['t1'])] for e in tl.events if e['kind'] == 'endscreen'), None))
    est = 'estimate' in str(VO)
    json.dump(dict(video=slug, scene=name, fps=FPS, dur=dur, estimate=est, lines=lines, ev=ev, caps=caps, **ex, cast=cast_meta, papers=paper_meta, tags=tag_meta),
              open(out / 'timing.json', 'w'), indent=1)
    print(f'{slug}/{name}: {dur:.1f} s, {len(ev)} events, {len(cast_meta)} cast, {len(paper_meta)} papers', '(ESTIMATED timing - silent voices)' if est else '')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else sys.exit('usage: python <skill>/bridge3d.py <scene>'))
