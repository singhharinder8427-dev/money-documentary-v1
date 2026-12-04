"""Standard shot types built from sets, actors and widgets. Each returns draw(c, t) for render.render_shot.
Shot grammar (one picture per sentence): wide set | close-up | top-down desk | text card | chapter card |
title card | chart | counter over a set | polaroid ending."""
import skia
from engine.core import W, H
from engine.sets import get_set
from engine import widgets as Wd, ambience, stages as ST, depth as DP, foreground as FG
from engine import brandvig as BV
from engine.kit import vignette as _kvig   # background-only brand vignette on flat sets (owner, 3 Dec 2026)

VIGNETTE = 0.78   # owner: cinematic vignette on every scene shot (framed stage + cards have their own look)
def _v(f, k=VIGNETTE, inner=.42):
    f.vignette = k
    f.vignette_inner = inner
    return f

# Foreground drift (LOCKED by the owner 30 Nov 2026, from the competitor study; opt-in, default OFF so older videos render identically).
# Three planes move sideways at different speeds (px per second): set 4.8, characters 10.4, near plane (tables in front, `near`
# props, front actors) 16.8 - the reference's 12 / 26 / 42 px over 75 frames. Movement stops growing after DRIFT_CAP s.
# The set and the near plane are scaled up a little (overscan) so no edge ever shows. overlay (HUD, cards, tags) never moves.
DRIFT_SPEEDS, DRIFT_CAP = (4.8, 10.4, 16.8), 6.0
def _overscan(c, shift, anchor_y):
    k = 1 + 2 * (abs(shift) + 2) / W; c.translate(W / 2, anchor_y); c.scale(k, k); c.translate(-W / 2, -anchor_y)

def rack_at(rack, t):
    """Background blur (px) at shot time t from keys [(t, blur), ...], smooth between keys (engine upgrade 1)."""
    ks = sorted(rack); b = ks[0][1]
    for (ta, ba), (tb, bb) in zip(ks, ks[1:]):
        if t >= tb: b = bb; continue
        if t > ta: u = (t - ta) / max(tb - ta, 1e-3); b = ba + (bb - ba) * u * u * (3 - 2 * u)
        break
    return b

def wide(set_name, back_actors=(), front_actors=(), overlay=None, t0=0.0, amb=(), drift=0, near=None, rack=None, depth=None, fore=None, subject=None, calm=False):
    """Set + actors (back = behind desks/tables, front = in front). overlay(c, t) draws graphics on top. t0 = shot start (absolute).
    amb = extra living-background layers for this shot (engine/ambience.py; drawn over the set, behind every actor).
    drift = 0 (off) | 1 (planes slide right) | -1 (slide left): foreground drift, see DRIFT_SPEEDS.
    near(c, t) = story props on the NEAR plane (drift fastest); without drift it is drawn just before overlay.
    rack = rack focus (engine upgrade 1, opt-in): [(t, blur_px), ...] e.g. [(0, 0), (2.0, 9)] - the room (set + living
    background) softens while the characters, the set's front props (podiums, desks, tables), near props and overlay stay sharp; [(0, 9), (1.5, 0)] pulls focus back.
    depth = engine upgrade 3 (opt-in): True or dict(far=, near=, fore=) - layers move with the CAMERA (engine/depth.py): the room
    moves less than the characters, near props and foreground pieces more. Use with a moving camera ('cam' keys); replaces drift.
    fore = foreground pieces close to the lens, soft focus (engine/foreground.py), e.g. [('plant', dict(side=-1))].
    subject = (x, y) the brand vignette centres on (flat sets, engine/brandvig.py); default = the characters' upper bodies.
    calm = owner rule, 4 Dec 2026: any explainer / number / document / diagram shot - the room goes soft (blur 10 px) and gets a
    low-contrast navy wash, so the information on top is the focus. The place stays recognisable."""
    if calm: rack = rack or [(0, 10)]
    st = get_set(set_name); dp = DP.depths(depth); pieces = fore
    bv = BV.wants(set_name); foc = subject or BV.subject_of(list(back_actors) + list(front_actors))   # background-only brand vignette (owner, 3 Dec 2026)
    def fgimg(c): BV.layer(c, st.fg, *foc) if bv else c.drawImage(st.fg, 0, 0)
    def draw(c, t):
        if (rack or dp or pieces) and not drift:
            kf = dp['far'] if dp else 0
            b = rack_at(rack, t) if rack else 0; bp = skia.Paint()
            if b > .3: bp.setImageFilter(skia.ImageFilters.Blur(b, b, skia.TileMode.kClamp))
            with DP.layer(c, kf, DP.OVERSCAN if kf else 0):
                c.saveLayer(None, bp); c.drawImage(st.base, 0, 0); ambience.draw(c, t0 + t, set_name, amb)
                if bv: BV.paint(c, *foc)
                if calm: c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), skia.Paint(Color=skia.Color(12, 18, 44, 118)))
                c.restore()
            for a in back_actors: a.draw(c, t, t0 + t)
            if st.fg is not None and not calm: fgimg(c)   # podiums / desks / tables stand with the characters: always sharp (owner, 2 Dec)
            for a in front_actors: a.draw(c, t, t0 + t)
            if near:
                with DP.layer(c, dp['near'] if dp else 0): near(c, t)
            if pieces:
                with DP.layer(c, dp['fore'] if dp else DP.DEPTHS['fore']): FG.draw(c, t0 + t, pieces)
        elif not drift and bv:
            BV.layer(c, st.base, *foc, extra=lambda c: ambience.draw(c, t0 + t, set_name, amb))
            for a in back_actors: a.draw(c, t, t0 + t)
            if st.fg is not None: fgimg(c)
            for a in front_actors: a.draw(c, t, t0 + t)
            if near: near(c, t)
        elif not drift:
            st.draw(c, [lambda c: ambience.draw(c, t0 + t, set_name, amb)] + [lambda c, a=a: a.draw(c, t, t0 + t) for a in back_actors],
                    [lambda c, a=a: a.draw(c, t, t0 + t) for a in front_actors])
            if near: near(c, t)
        else:
            tt = min(max(t, 0.0), DRIFT_CAP); rear, mid, fore = (v * tt * drift for v in DRIFT_SPEEDS)
            full = DRIFT_SPEEDS[0] * DRIFT_CAP
            c.save(); c.translate(rear, 0); _overscan(c, full, H / 2)
            if bv: BV.layer(c, st.base, *foc, extra=lambda c: ambience.draw(c, t0 + t, set_name, amb))
            else: c.drawImage(st.base, 0, 0); ambience.draw(c, t0 + t, set_name, amb)
            c.restore()
            c.save(); c.translate(mid, 0)
            for a in back_actors: a.draw(c, t, t0 + t)
            c.restore()
            c.save(); c.translate(fore, 0)
            if st.fg is not None: c.save(); _overscan(c, DRIFT_SPEEDS[2] * DRIFT_CAP, H); fgimg(c); c.restore()
            if near: near(c, t)
            for a in front_actors: a.draw(c, t, t0 + t)
            c.restore()
        if overlay: overlay(c, t)
    draw.amb_sound = (set_name, amb, t0)                                # living-background sounds (make_video audio)
    draw.set_name = set_name   # qa: how long one place stays on screen (owner, 3 Dec 2026)
    draw.calm = calm
    if bv: return _v(draw, 0)   # brand vignette is in the background itself; no full-frame black vignette over characters / graphics
    return _v(draw, *st.vignette) if st.vignette else _v(draw)

_BLUR = {}
def closeup(set_name, actor, focus=(960, 540), overlay=None, t0=0.0, blur=13, zoom=1.5, amb=()):
    """Close-up: the set blurred and zoomed behind a big character (actor.s ~2.15, feet y ~1390).
    Living-background layers (ambience) get the same zoom + blur, so they sit inside the soft background."""
    hx, hy = W / (2 * zoom), H / (2 * zoom)                             # keep the blurred room filling the frame (owner QA, 25 Nov)
    focus = (min(max(focus[0], hx), W - hx), min(max(focus[1], hy), H - hy))
    key = (set_name, focus, blur, zoom)
    if key not in _BLUR:
        st = get_set(set_name); s = skia.Surface(W, H); c = s.getCanvas(); p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        c.save(); c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-focus[0], -focus[1]); c.drawImage(st.base, 0, 0, skia.SamplingOptions(), p); c.restore()
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(10, 16, 36, 70))); _BLUR[key] = s.makeImageSnapshot()
    img = _BLUR[key]
    bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    bv = BV.wants(set_name); foc = (getattr(actor, 'x', W / 2), H * .45)
    def draw(c, t):
        c.drawImage(img, 0, 0)
        if ambience.ENABLED and (ambience.AMBIENCE.get(set_name) or amb):
            c.saveLayer(None, bp); c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-focus[0], -focus[1])
            ambience.draw(c, t0 + t, set_name, amb); c.restore()
        if bv: BV.paint(c, *foc, atop=False)          # the blurred room fills the frame: plain overlay = background only
        actor.draw(c, t, t0 + t)
        if overlay: overlay(c, t)
    draw.set_name = set_name   # qa: how long one place stays on screen (owner, 3 Dec 2026)
    draw.amb_sound = (set_name, amb, t0)
    return _v(draw, 0 if bv else .85)

def sepia(draw):
    """History flashback mood (owner, 30 Nov 2026): the whole picture in sepia, HUD stays in brand colours. Pair with date_tag."""
    draw.grade = 'sepia'; return draw

def card(kind, dur, **kw):
    """kind: 'text' (text=, gold_words=, stage=, set_name=), 'chapter' (n=, title=), 'title' (title=, gold_word=, sub=).
    stage (owner, 30 Nov 2026): type the text INSIDE a story object - 'desk' 'cork' 'board' 'monitor' 'phone' 'blur' (engine/stages.py);
    default None = the plain black card. Never the same stage twice within ~60 s."""
    stage = kw.get('stage')
    def draw(c, t):
        u = t / max(dur, 1e-3)
        if kind == 'text' and stage: ST.text(c, stage, kw['text'], max(t - kw.get('lead', 0.3), 0), kw.get('gold_words', ()), dur, kw.get('set_name'))
        elif kind == 'text': Wd.text_card(c, kw['text'], max(t - kw.get('lead', 0.3), 0), kw.get('gold_words', ()), dur=dur)   # typing starts with the voice (0.3 s lead)
        elif kind == 'chapter': Wd.chapter_card(c, kw.get('n'), kw['title'], u)
        else: Wd.title_card(c, kw['title'], u, kw.get('gold_word'), kw.get('sub'))
    if kind == 'text': draw.stage = stage or 'black'
    return draw

def desk(overlay, set_name='night/desk'):
    """Top-down desk (documents, cash, hands). overlay(c, t) slides documents / stamps in."""
    st = get_set(set_name)
    def draw(c, t): c.drawImage(st.base, 0, 0); overlay(c, t)
    draw.set_name = set_name   # qa: how long one place stays on screen (owner, 3 Dec 2026)
    return _v(draw)

def plain(overlay, bg='#14213D', framed=True, stage=None, set_name=None):
    """Stage for diagrams, documents, newspapers, charts, counters. framed=True (default, owner's reference):
    navy with a soft dotted vignette and a double rounded border. stage= draws the graphic inside a story object instead
    (engine/stages.py: 'desk' 'cork' 'board' 'monitor' 'phone' 'blur' + set_name; place it in ST.AREA[stage]['box'])."""
    if stage: framed = False
    def draw(c, t):
        if stage: ST.bg(c, stage, t, set_name)
        elif framed: Wd.framed_bg(c)
        else: c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color4f.FromColor(int('FF' + bg.lstrip('#'), 16))))
        _kvig(c, .5, .42)              # owner, 4 Dec 2026: vignette on the BACKGROUND only - never over counters, typed text, tags
        overlay(c, t)
    draw.cap_y = 975 if framed else None
    draw.stage = stage or ('framed' if framed else 'plain')
    draw.framed = framed                                                 # border drawn in screen space (render: Wd.framed_mat)                                 # captions sit above the inner border (owner, 25 Nov)
    return _v(draw, 0)
