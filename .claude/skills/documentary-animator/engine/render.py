"""Rendering: one MP4 per shot (frames drawn in skia, piped into ffmpeg), joined without re-encoding, then the
audio mix is muxed on. LOCKED output: 1920x1080, 30 fps, H.264 at 24 Mbps.
Before ANY render of a new video, ask the owner: render on their Windows PC or in the cloud? Never assume.
On the PC with an NVIDIA card, set DOCANIM_ENCODER=h264_nvenc for faster encoding (same 24 Mbps)."""
import os, subprocess, math, shutil, pathlib
import skia
from engine import widgets as Wd
from engine.core import W, H, FPS, VIDEO_BITRATE
from engine.kit import ease, lerp, C, vignette as _vignette
from engine import camera as CM, transitions as TR

def _enc_args():
    enc = os.environ.get('DOCANIM_ENCODER', 'libx264')
    rate = ['-b:v', VIDEO_BITRATE, '-maxrate', VIDEO_BITRATE, '-bufsize', '48M']
    if enc == 'libx264': return ['-c:v', 'libx264', '-preset', 'medium', *rate, '-pix_fmt', 'yuv420p']
    return ['-c:v', enc, *rate, '-pix_fmt', 'yuv420p']

def _focus(focus, e):
    """focus = (x, y) or a pan ((x0, y0), (x1, y1)) eased over the shot."""
    if isinstance(focus[0], (tuple, list)): (a, b), (c_, d) = focus; return (lerp(a, c_, e), lerp(b, d, e))
    return focus

def _rot_cover(deg):
    """Extra zoom so a tilted camera never shows the black outside the world (owner QA, 25 Nov)."""
    a = abs(math.radians(deg)); return math.cos(a) + math.sin(a) * W / H

def _clamp(focus, z):
    """Keep the camera inside the 1920x1080 world so no black edges show."""
    hx, hy = W / (2 * z), H / (2 * z)
    return (min(max(focus[0], hx), W - hx), min(max(focus[1], hy), H - hy))

GRADES = {   # section moods (owner, 30 Nov 2026): shots.sepia(draw) for history flashbacks; day scenes use the day/ sets
    'sepia': skia.ColorFilters.Matrix([.42, .80, .17, 0, .03,  .36, .70, .15, 0, .015,  .27, .53, .12, 0, -.02,  0, 0, 0, 1, 0]),
}
def _grade(surf, c, draw):
    """Colour grade of the whole picture (not the HUD), e.g. sepia for a flashback."""
    g = getattr(draw, 'grade', None)
    if not g: return
    img = surf.makeImageSnapshot(); p = skia.Paint(); p.setColorFilter(GRADES[g]); c.drawImage(img, 0, 0, skia.SamplingOptions(), p)

def _cam(t, u, dur, cs):
    """Camera at shot time t (u = progress 0..1 used by the legacy eased zoom/pan). cs = the shot's camera settings."""
    if cs.get('cam'):
        z, foc = CM.keyed(cs['cam'], t, dur, cs.get('cam_drift', CM.DRIFT))
    else:
        e = ease(u); z = lerp(cs['zoom'][0], cs['zoom'][1], e); foc = _focus(cs['focus'], e)
    r = lerp(cs['rot'][0], cs['rot'][1], ease(u)); hx, hy, hr = CM.handheld(t, cs.get('cam_float', 0), cs.get('seed', 0))
    return z, foc, r + hr, hx, hy

def _scene(surf, draw, t, u, dur, cs, hud, wx=0.0):
    """One finished picture of a shot (world through the camera, mat, vignette, grade, HUD) - no captions."""
    c = surf.getCanvas(); dx, dy = cs['shake'](t) if cs.get('shake') else (0, 0); z, foc, r, hx, hy = _cam(t, u, dur, cs); CM.NOW['t'] = t
    c.clear(C((0, 0, 0))); c.save(); c.translate(W / 2 + wx + dx + hx, H / 2 + dy + hy); k = z * _rot_cover(r); c.scale(k, k)
    fx, fy = _clamp(foc, z); CM.NOW.update(z=z, fx=fx, fy=fy); c.rotate(r); c.translate(-fx, -fy); draw(c, t); c.restore()
    if getattr(draw, 'framed', False): Wd.framed_mat(c)
    if getattr(draw, 'vignette', 0):
        _vignette(c, draw.vignette, getattr(draw, 'vignette_inner', .42))
    _grade(surf, c, draw)
    if hud: hud(c, t)

def camset(zoom=(1.0, 1.07), focus=(960, 540), rot=(0.0, 0.0), shake=None, cam=None, cam_float=0, cam_drift=None, seed=0.0):
    d = dict(zoom=zoom, focus=focus, rot=rot, shake=shake, cam=cam, cam_float=cam_float, seed=seed)
    if cam_drift is not None: d['cam_drift'] = cam_drift
    return d

def _frame(surf, f, n, draw, dur, cs, hud, caps=None, trans=None, prev=None, wx=0.0, aux=None):
    """Frame f of n: the shot itself, blended with the previous shot (prev = dict(draw, dur, cs, hud)) while a transition
    runs (engine/transitions.py), then the captions on top. u for the legacy camera = f / (n - 1)."""
    t = f / FPS; u = f / max(n - 1, 1); c = surf.getCanvas()
    _scene(surf, draw, t, u, dur, cs, hud, wx)
    nt = TR.frames(trans) if prev else 0
    if f < nt:
        b = surf.makeImageSnapshot(); aux = aux or skia.Surface(W, H); pd = prev['dur']; pn = max(1, round(pd * FPS))
        _scene(aux, prev['draw'], pd + t, (pn - 1 + f) / max(pn - 1, 1), pd, prev['cs'], prev.get('hud'))
        TR.blend(c, aux.makeImageSnapshot(), b, (f + 1) / (nt + 1), trans)
    if caps: caps(c, t)
    return aux

def render_shot(out, dur, draw, zoom=(1.0, 1.07), focus=(960, 540), rot=(0.0, 0.0), whip_in=False, whip_out=False, shake=None, hud=None,
                cam=None, cam_float=0, cam_drift=None, trans=None, prev=None, caps=None, seed=0.0):
    """Render one shot to `out` (mp4).
    draw(c, t): draws the frame at local time t (seconds) in 1920x1080 world space.
    zoom: camera push-in from zoom[0] to zoom[1] with ease-in-out (every shot moves 5-10%). focus: world point kept centred.
    rot: small camera rotation in degrees (top-down desk shots). whip_in/out: horizontal whip-blur transition.
    shake(t) -> (dx, dy) optional camera shake (e.g. from widgets.stamp).
    hud(c, t): drawn on top in SCREEN space (name tags, place tags, labels) so the camera never crops them.
    Engine upgrade 1 (all optional, off = identical to before): cam = keyed camera (engine/camera.py, replaces zoom/focus),
    cam_float = handheld breathing, trans + prev = transition in from the previous shot (engine/transitions.py),
    caps(c, t) = captions drawn once on top of everything."""
    n = max(1, round(dur * FPS)); surf = skia.Surface(W, H); c = surf.getCanvas(); tmp = out + '.tmp.mp4'
    cs = camset(zoom, focus, rot, shake, cam, cam_float, cam_drift, seed); aux = None
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          *_enc_args(), '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    for f in range(n):
        wx = sig = 0
        if whip_out and n - f <= 5: wx = -((6 - (n - f)) ** 2) * 34; sig = (6 - (n - f)) * 16
        if whip_in and f < 4: wx = (4 - f) ** 2 * 52; sig = (4 - f) * 18
        aux = _frame(surf, f, n, draw, dur, cs, hud, caps, trans, prev, wx, aux)
        if sig:
            img = surf.makeImageSnapshot(); c.clear(C((0, 0, 0))); bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(sig, 0.01, skia.TileMode.kClamp))
            c.drawImage(img, 0, 0, skia.SamplingOptions(), bp)
        p.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError(f'ffmpeg failed for {out}')
    os.replace(tmp, out); return out

def still(draw, t, path, zoom=1.0, focus=(960, 540), hud=None):
    """One test frame (for contact sheets before the long render)."""
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(C((0, 0, 0))); c.save(); c.translate(W / 2, H / 2); c.scale(zoom, zoom); fx, fy = _clamp(_focus(focus, .6), zoom); c.translate(-fx, -fy)
    draw(c, t); c.restore()
    if getattr(draw, 'framed', False): Wd.framed_mat(c)
    if getattr(draw, 'vignette', 0):
        _vignette(c, draw.vignette, getattr(draw, 'vignette_inner', .42))
    _grade(surf, c, draw)
    if hud: hud(c, t)
    surf.makeImageSnapshot().save(path, skia.kPNG); return path

def contact_sheet(paths, out, cols=3):
    from PIL import Image
    ims = [Image.open(p).convert('RGB').resize((640, 360)) for p in paths]; rows = math.ceil(len(ims) / cols)
    S = Image.new('RGB', (640 * cols, 360 * rows), (20, 33, 61))
    for i, im in enumerate(ims): S.paste(im, ((i % cols) * 640, (i // cols) * 360))
    S.save(out, quality=88); return out

def join(shot_files, out):
    """Concatenate shot MP4s without re-encoding (all shots share size, fps, encoder)."""
    lst = pathlib.Path(out).with_suffix('.txt'); lst.write_text(''.join(f"file '{pathlib.Path(s).resolve()}'\n" for s in shot_files))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', out], check=True); return out

def mux(video, wav, out):
    """Put the final audio mix on the video (video stream copied, AAC 256 kbps)."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-shortest', '-movflags', '+faststart', out], check=True); return out

def frame_sheet(video, out, every=7):
    """One frame every N seconds tiled into a sheet (check for cut-off labels, overlaps, framing)."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf', f'fps=1/{every},scale=384:216,tile=5x4', '-frames:v', '1', out], check=True); return out

def render_parallel(jobs, workers=None):
    """jobs: list of (fn, args) - each fn renders one shot. Runs in separate processes (default: CPU count - 1)."""
    from concurrent.futures import ProcessPoolExecutor
    workers = workers or max(1, (os.cpu_count() or 2) - 1)
    with ProcessPoolExecutor(workers) as ex: return list(ex.map(_call, jobs))
def _call(job): fn, args = job; return fn(*args)


def frame_at(draw, t, dur, zoom=(1.0, 1.07), focus=(960, 540), rot=(0.0, 0.0), shake=None, hud=None, cam=None, cam_float=0, cam_drift=None,
             trans=None, prev=None, caps=None, seed=0.0):
    """QA frame: EXACTLY what render_shot draws at local time t (same camera, transition blend, vignette, hud, captions)."""
    surf = skia.Surface(W, H); n = max(1, round(dur * FPS)); f = min(int(round(t * FPS)), n - 1)
    cs = camset(zoom, focus, rot, shake, cam, cam_float, cam_drift, seed)
    _frame(surf, f, n, draw, dur, cs, hud, caps, trans, prev)
    return surf.makeImageSnapshot()
