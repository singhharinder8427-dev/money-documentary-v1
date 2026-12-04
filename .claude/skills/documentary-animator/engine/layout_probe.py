"""Layout probe for the QA stills (owner, 4 Dec 2026: "none of these small mistakes can happen again - the QA must catch them
when rendering stills").

While `make_video.py qa` renders its 3 frames per shot, every tag, name tag, stamp, counter, paper prop, story prop and character is
drawn a second time onto a small mask with the SAME canvas matrix (camera included). From those masks we know exactly where each one
lands on screen and test, per frame:

  FACE COVERED     a tag / stamp / prop drawn over a character's face
  TAG HIDDEN       a tag or counter hidden behind a character drawn after it
  TAGS OVERLAP     two labels (tags, name tags, date tags, counters) on top of each other
  PROPS PILE UP    two copies of the same prop covering each other (e.g. bonds overlapping their titles)
  COVERS TEXT      a prop / stamp / tag drawn over the typed text of a card
  PROPS OVERLAP    two different props bunched on top of each other
  CUT AT EDGE      a tag / stamp / prop partly outside the frame (cut by the frame or the camera push)
  UNDER CAPTION    a tag / stamp / prop in the caption band

Findings go to out/qa_layout.txt (shot, frame time, what, which items). Fix every one, re-run QA_ONLY on the changed shots.
"""
import sys, functools, pathlib
import numpy as np
import skia

W, H = 1920, 1080
SC = .25                        # mask scale
M = 480                         # margin (device px) around the frame, to see what falls outside it
MW, MH = int((W + 2 * M) * SC), int((H + 2 * M) * SC)
CAP = (400, 975, 1520, 1065)    # caption band (device px)

LABELS = {'tag', 'lower_third', 'date_tag', 'counter'}
_items = []                     # per frame: dict(kind, name, mask(bool array), order)
_depth = [0]
_on = [False]
_patched = []
flagged = []                    # boxes (device px) of the items named in the last frame's findings, for the picture sheet


def _mask(fn, c, a, k, name=''):
    if name == 'text_card' and len(a) < 4: k = dict(k, bg=None)      # typed text only, not its black background
    s = skia.Surface(MW, MH); mc = s.getCanvas()
    mc.translate(M * SC, M * SC); mc.scale(SC, SC); mc.concat(c.getTotalMatrix())
    try: fn(mc, *a, **k)
    except Exception: return None
    px = np.asarray(s.makeImageSnapshot().toarray())[:, :, 3]
    return px > 40


def _wrap(fn, kind, name):
    @functools.wraps(fn)
    def w(c, *a, **k):
        if not _on[0] or _depth[0] or c.imageInfo().width() != W:      # off-screen helper canvases (e.g. the stamp-shake probe) are not the picture
            return fn(c, *a, **k)
        _depth[0] += 1
        try:
            m = _mask(fn, c, a, k, name)
            if m is not None and m.any(): _items.append(dict(kind=kind, name=name, mask=m, order=len(_items), args=a, kw=k))
            return fn(c, *a, **k)
        finally:
            _depth[0] -= 1
    w._probe_orig = fn
    return w


def _patch(mod, name, kind):
    f = getattr(mod, name, None)
    if not callable(f) or hasattr(f, '_probe_orig'): return
    setattr(mod, name, _wrap(f, kind, name)); _patched.append((mod, name, f))


def install(video_dir):
    """Wrap the drawing functions once (call before the shot list is built)."""
    from engine import widgets as Wd, kit
    for n in ('tag', 'lower_third', 'date_tag', 'counter'): _patch(Wd, n, 'label')
    _patch(Wd, 'stamp', 'stamp'); _patch(Wd, 'cash_stack', 'prop')
    _patch(kit, 'draw_char', 'char'); _patch(Wd, 'text_card', 'text')
    for modname in ('engine.paper', 'engine.props_btc'):
        try: mod = __import__(modname, fromlist=['x'])
        except Exception: continue
        for n in dir(mod):
            if not n.startswith('_') and callable(getattr(mod, n)) and getattr(getattr(mod, n), '__module__', '') == mod.__name__: _patch(mod, n, 'prop')
    vd = str(pathlib.Path(video_dir).resolve())
    for mod in list(sys.modules.values()):
        f = getattr(mod, '__file__', '') or ''
        if f.startswith(vd) and 'props' in pathlib.Path(f).name:
            for n in dir(mod):
                obj = getattr(mod, n)
                if not n.startswith('_') and callable(obj) and getattr(obj, '__module__', '') == mod.__name__ and not isinstance(obj, type):
                    _patch(mod, n, 'char' if 'silhouette' in n or n == 'walker' else 'prop')


def caption(fn):
    """Wrap the shot's caption drawer so UNDER CAPTION tests against the real caption letters."""
    return _wrap(fn, 'caption', 'caption') if fn else fn


def start():
    _items.clear(); _on[0] = True


def _hit(out, hits, msg, *xs):
    out.append(msg); hits.extend(xs)


def _frac(a, b):
    return (a & b).sum() / max(1, min(a.sum(), b.sum()))


def finish(shot, t, caption=True):
    """Stop recording and return the findings for this frame."""
    _on[0] = False
    out = []; hits = []; it = [x for x in _items if x['kind'] == 'text' or x['mask'].sum() < .5 * (W * H * SC * SC)]   # skip full-frame overlays / borders
    fx0, fy0 = int(M * SC), int(M * SC); fx1, fy1 = fx0 + int(W * SC), fy0 + int(H * SC)
    inside = np.zeros((MH, MW), bool); inside[fy0:fy1, fx0:fx1] = True
    cap = np.zeros((MH, MW), bool)
    for x in [x for x in _items if x['kind'] == 'caption']:           # the caption letters, grown by ~16 px
        m = x['mask']; g = m.copy()
        for dy in range(-4, 5):
            for dx in range(-4, 5): g |= np.roll(np.roll(m, dy, 0), dx, 1)
        cap |= g
    chars = [x for x in it if x['kind'] == 'char' and np.ptp(np.where(x['mask'].any(1))[0]) > .28 * H * SC]   # background walkers (small) don't count
    for ch in chars:                                   # head = top 32 % of the character's drawn area
        ys = np.where(ch['mask'].any(1))[0]; hm = ch['mask'].copy(); hm[int(ys[0] + .32 * (ys[-1] - ys[0])):, :] = False; ch['head'] = hm
    def nm(x): return x['name'] + (f" '{x['args'][1]}'" if x['name'] in ('tag', 'stamp', 'lower_third') and len(x['args']) > 1 and isinstance(x['args'][1], str) else
                                   f" '{x['args'][0]}'" if x['name'] in ('tag', 'stamp', 'lower_third', 'date_tag') and x['args'] and isinstance(x['args'][0], str) else '')
    texts = [x for x in it if x['kind'] == 'text']
    for x in it:
        if x['kind'] in ('char', 'text', 'caption'):
            continue
        m = x['mask']; tot = m.sum()
        out_frac = (m & ~inside).sum() / tot
        if .06 < out_frac < .98 and 'shadow' not in x['name']: _hit(out, hits, f'CUT AT EDGE      {nm(x)} ({out_frac:.0%} outside the frame)', x)
        if caption and (m & cap).sum() * (1 / SC / SC) > 600 and x['name'] not in ('lower_third',): _hit(out, hits, f'UNDER CAPTION    {nm(x)}', x)
        for tx in texts:
            if tx['order'] < x['order'] and (m & tx['mask']).sum() > .04 * tx['mask'].sum(): _hit(out, hits, f'COVERS TEXT      {nm(x)} over the typed text', x)
        for ch in chars:
            if ch['order'] < x['order'] and (m & ch['head']).sum() > .06 * max(1, ch['head'].sum()):
                _hit(out, hits, f'FACE COVERED     {nm(x)} over a character\'s face', x, ch)
            if x['name'] in LABELS and ch['order'] > x['order'] and (m & ch['mask']).sum() > .2 * tot:
                _hit(out, hits, f'TAG HIDDEN       {nm(x)} behind a character', x, ch)
    labs = [x for x in it if x['name'] in LABELS]
    for i, a in enumerate(labs):
        for b in labs[i + 1:]:
            if _frac(a['mask'], b['mask']) > .12: _hit(out, hits, f'TAGS OVERLAP     {nm(a)} / {nm(b)}', a, b)
    props = [x for x in it if x['kind'] == 'prop']
    for i, a in enumerate(props):
        for b in props[i + 1:]:
            if a['name'] == b['name'] and b['kw'].get('land', True) and _frac(a['mask'], b['mask']) > .25: _hit(out, hits, f'PROPS PILE UP    {a["name"]} x2 covering each other', a, b)
            elif a['name'] != b['name'] and min(a['mask'].sum(), b['mask'].sum()) > .3 * max(a['mask'].sum(), b['mask'].sum()) and _frac(a['mask'], b['mask']) > .5: _hit(out, hits, f'PROPS OVERLAP    {a["name"]} / {b["name"]} bunched on top of each other', a, b)
    flagged.clear()
    for x in hits:
        ys, xs = np.where(x['mask'])
        if len(xs): flagged.append(((xs.min() / SC - M, ys.min() / SC - M, xs.max() / SC - M, ys.max() / SC - M), x['name']))
    seen = set(); res = []
    for o in out:
        if o not in seen: seen.add(o); res.append(f'{shot:10s} {t:5.2f}s  {o}')
    return res
