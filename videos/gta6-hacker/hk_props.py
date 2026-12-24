"""Props for the GTA 6 hacker video - paper props in the LOCKED paper look (engine/paper.py: card, T, bars, stamp; CLAUDE.md 3e).
case_folder   - manila case file (the series' opening prop): tab, typed label, CASE FILE No. 002 stamp; opens to show a photo
game_photo    - instant photo of the GTA VI box (rough box art from the GTA 6 video, rule 3b) - the $3.79B counter sits ON it
court_paper   - the sentence record: WOOLWICH CROWN COURT / R v ARION KURTAJ / SENTENCE, typed lines; 7 YEARS + RELEASED stamps
judge_hand    - a judge's hand (black robe sleeve, white cuff) setting a fountain pen down
cost_sheet    - Rockstar's damage estimate: rough Rockstar mark, RECOVERY COSTS + STAFF HOURS, total typed in orange (a loss)
keyboard      - small dark keyboard (the hacker's lap)
board_extra   - the evidence-board additions: the hotel photo + the gold '?' note joined by red string"""
import math, sys, skia
from hk_lib import *                                             # noqa: F401,F403
from engine.paper import card, T, bars, round_stamp, stamp as pstamp, INK, GREY, CORAL, P as PP_, fill
sys.path.insert(0, str(REPO / 'videos' / 'gta6-one-day'))
import flat_gta as FG                                            # rough GTA VI box + Rockstar mark (drawn in code for the GTA 6 video, rule 3b)

MANILA, MANILA_D = '#E2C285', '#C9A462'

def case_folder(c, x, y, w=760, rot=-3, open_k=0.0, stamp_t=-1.0, inner=None, case='CASE 002'):
    """Manila case file centred at (x, y). open_k 0..1 = the front cover flips up (foreshortened), showing `inner(c, w, h)` drawn in
    folder coords (0,0 = top-left of the folder). stamp_t = seconds since the CASE FILE stamp hit (-1 = not yet)."""
    h = w * .7; c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w / 2, -h / 2)
    fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(0, -26, w * .34, 20), 10, 10)), MANILA_D, '#B8924E', shadow=0)   # back tab
    fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, w, h), 10, 10)), MANILA_D, '#B8924E', shadow=18)            # back board
    if open_k > 0 and inner: c.save(); c.clipRect(skia.Rect(0, 0, w, h)); inner(c, w, h); c.restore()
    k = 1 - ease(open_k)                                                                                              # front cover height
    if k > 0.02:
        c.save(); c.translate(0, h * (1 - k) * 0); c.scale(1, k)
        fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(0, 0, w, h), 10, 10)), MANILA, '#D7B26F')
        T(c, 'CONFIDENTIAL', w * .06, h * .14, w * .045, '#7A5A26', F_TYPE)
        fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(w * .06, h * .2, w * .94, h * .36), 6, 6)), '#F6EFE2')
        ft = skia.Font(F_TITLE, w * .062); fs = w * .062 * min(1, w * .82 / ft.measureText('THE DIRTY DOLLAR FILES'))
        T(c, 'THE DIRTY DOLLAR FILES', w / 2, h * .31, fs, INK, F_TITLE, 'center')
        bars(c, w * .08, h * .48, w * .6, 4, h=10, col='#C9A86A', gap=30, seed=4)
        if stamp_t >= 0:                                       # circular rubber stamp (paper.round_stamp): variety vs the sentence stamps
            r = w * .15; kk = 2.2 - 1.2 * ease_out(min(stamp_t / .18, 1)); a = min(stamp_t / .06, 1)
            c.save(); c.translate(w * .78, h * .66); c.scale(kk, kk); c.saveLayerAlpha(None, int(255 * a))
            round_stamp(c, 'FOLLOW THE MONEY', case, 0, 0, r=r, col=RED, rot=-12); c.restore(); c.restore()
        c.restore()
    c.restore()

def game_photo(c, x, y, w=420, rot=4):
    """Instant photo of the GTA VI box on a shop shelf. Returns the photo's inner rect in the CALLER's coords (rot ignored)."""
    h = w * 1.12; c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w / 2, -h / 2)
    fill(c, skia.Path().addRect(skia.Rect(0, 0, w, h)), '#FFFFFF', '#F1EEE6', shadow=14)
    ix0, iy0, ix1, iy1 = w * .07, w * .07, w * .93, h * .78
    c.save(); c.clipRect(skia.Rect(ix0, iy0, ix1, iy1)); g(c, ix0, iy0, ix1, iy1, '#2A3560', '#141B38')
    FG.gta_box(c, w / 2, (iy0 + iy1) / 2 + 6, w * .46, rot=0.0); c.restore()
    T(c, 'DAY ONE', w / 2, h * .9, w * .07, INK, F_TYPE, 'center')
    c.restore(); return (x - w * .43, y - h / 2 + w * .07, x + w * .43, y - h / 2 + h * .78)

def slam_stamp(c, s, x, y, t, col, rot, size):
    """Paper-prop stamp (engine/paper.py: ONE border, clean letters - owner, 9 Dec 2026: the double-border slam stamp looked messy)
    with the slam-in: scale 2.2 -> 1 in 0.18 s, fading in over 0.06 s."""
    k = 2.2 - 1.2 * ease_out(min(t / .18, 1)); a = min(t / .06, 1)
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot); c.saveLayerAlpha(None, int(255 * a))
    f = skia.Font(F_TITLE, size); tw = f.measureText(s); px, top, bot = size * .42, -size * .86, size * .14   # box centred on the capitals (cap height ~.72)
    rr = skia.RRect.MakeRectXY(skia.Rect(-tw / 2 - px, top - size * .14, tw / 2 + px, bot + size * .14), size * .16, size * .16)
    c.drawRRect(rr, PP_('#FFFDF7', 235))                                         # paper backing: no text lines through the stamp
    c.drawRRect(rr, PP_(INK, 235, stroke=size * .11)); c.drawRRect(rr, PP_(col, 255, stroke=size * .07))   # ONE border, thin ink edge
    c.drawString(s, -tw / 2, size * .0, f, PP_(INK, 235, stroke=size * .05))
    T(c, s, 0, size * .0, size, col, F_TITLE, 'center'); c.restore(); c.restore()

def court_paper(c, x, y, w=820, rot=-2, s7=-1.0, srel=-1.0):
    """Sentence record (paper.card). s7 / srel = seconds since the 7 YEARS / RELEASED stamps hit (-1 = not yet)."""
    h = w * 1.05; card(c, x, y, w, h, rot, '#FFFDF7', '#F3EEE2')
    T(c, 'WOOLWICH CROWN COURT', w / 2, h * .1, w * .052, INK, F_TITLE, 'center')
    c.drawLine(w * .08, h * .135, w * .92, h * .135, PP_(INK, stroke=3))
    T(c, 'R  v  ARION KURTAJ', w * .08, h * .22, w * .045, INK, F_TYPE); T(c, '23 NOV 2026', w * .92, h * .22, w * .04, GREY, F_TYPE, 'right')
    T(c, 'SENTENCE', w * .08, h * .32, w * .06, INK, F_TITLE)
    bars(c, w * .08, h * .38, w * .9, 2, h=h * .012, gap=h * .042, seed=7)   # 2 lines only: the stamp sits below
    T(c, 'Six offences - guilty pleas', w * .08, h * .7, w * .04, INK, F_TYPE)
    if s7 >= 0: slam_stamp(c, '7 YEARS', w * .37, h * .56, s7, RED, -6, w * .1)
    if srel >= 0: slam_stamp(c, 'RELEASED', w * .62, h * .85, srel, GOLD, 5, w * .085)
    c.restore()

def judge_hand(c, x, y, s=1.0, pen_down=0.0):
    """Judge's hand from the right edge: black robe sleeve + white cuff + skin hand with a fountain pen; pen_down 0..1 lowers it flat."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-8 + 8 * pen_down)
    c.drawPath(path([(120, -70), (520, -110), (520, 110), (120, 70)]), sp(linear(0, -100, 0, 100, [col('#22222A'), col('#0E0E12')])))
    g(c, 80, -64, 140, 64, '#FFFFFF', '#D9DCE6', r=10)
    c.drawOval(skia.Rect(-40, -54, 100, 54), fp('#E9B98F')); c.drawOval(skia.Rect(-40, -54, 100, 54), kit.ink(4, '#B98A60'))
    for k in range(3): c.drawOval(skia.Rect(-70 + k * 6, -40 + k * 26, 10 + k * 6, -12 + k * 26), fp('#E9B98F'))
    c.save(); c.rotate(-24 + 24 * pen_down); g(c, -230, -10, 10, 10, '#1B2340', '#0B1230', r=8); c.drawRect(skia.Rect(-120, -11, -96, 11), fp(GOLD))
    c.drawPath(path([(-230, -8), (-262, 0), (-230, 8)]), fp(GOLD)); c.restore()
    c.restore()

def cost_sheet(c, x, y, w=700, rot=3, val=0.0, tag_u=-1.0):
    """Rockstar's estimate of what the hack cost (their own figure - the tag says so). val = shown dollar value."""
    h = w * 1.1; card(c, x, y, w, h, rot)
    FG.rockstar_logo(c, w * .14, h * .11, w / 700 * .9)
    T(c, 'COST OF THE 2022 HACK', w * .27, h * .12, w * .05, INK, F_TITLE); T(c, "Rockstar's estimate", w * .27, h * .17, w * .036, GREY, F_TYPE)
    c.drawLine(w * .08, h * .22, w * .92, h * .22, PP_(INK, stroke=3))
    for i, (a, b) in enumerate((('Recovery costs', ''), ('Staff time', 'thousands of hours'))):
        T(c, a, w * .08, h * (.33 + i * .09), w * .042, INK, F_TYPE); T(c, b, w * .92, h * (.33 + i * .09), w * .042, INK, F_TYPE, 'right')
    c.drawLine(w * .08, h * .5, w * .92, h * .5, PP_(INK, stroke=2))
    T(c, 'TOTAL', w * .08, h * .64, w * .07, INK, F_TITLE)
    T(c, '$' + f'{int(val):,}', w * .92, h * .645, w * .085, CORAL, F_TITLE, 'right')
    c.restore()
    if tag_u >= 0: WG.tag(c, 'ROCKSTAR SAYS', x - w * .18, y + h * .36, tag_u, rot=-5, size=34)

def keyboard(c, x, y, w=210, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); h = w * .3
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 10, sp(linear(0, -h / 2, 0, h / 2, [col('#3A3E48'), col('#1A1C22')])))
    for r_ in range(3):
        for k in range(10): c.drawRect(skia.Rect(-w / 2 + 12 + k * (w - 24) / 10, -h / 2 + 10 + r_ * h * .27, -w / 2 + 12 + k * (w - 24) / 10 + (w - 24) / 10 - 4, -h / 2 + 10 + r_ * h * .27 + h * .2), fp('#5A5F6C'))
    c.restore()

def board_extra(c, t, t_photo, t_string, t_q):
    """Evidence-board additions in office frame coords: the hotel-room photo (pinned at t_photo), the gold '?' note (t_q),
    the red string drawn from the photo to the '?' (t_string)."""
    from office25d import pin
    px, py, qx, qy = 250, 470, 790, 470
    if t >= t_photo:
        k = pop_k(t, t_photo); c.save(); c.translate(px, py); c.scale(k, k); c.rotate(-4)
        c.drawRect(skia.Rect(-80, -66, 88, 84), fp('#000000', 100, blur=8)); c.drawRect(skia.Rect(-84, -72, 84, 76), fp('#FFFFFF'))
        g(c, -72, -60, 72, 46, '#2E3770', '#1C2350'); g(c, -50, 0, 50, 40, '#F2F2F5', '#C9CEDA', r=6); c.drawRect(skia.Rect(-64, -40, -40, 30), fp('#0E1020'))
        T(c, 'HOTEL, 2022', 0, 66, 18, INK, F_TYPE, 'center'); c.restore(); pin(c, px, py - 62)
    if t >= t_q:
        k = pop_k(t, t_q); c.save(); c.translate(qx, qy); c.scale(k, k); c.rotate(5)
        c.drawRect(skia.Rect(-60, -56, 66, 64), fp('#000000', 100, blur=8)); c.drawRect(skia.Rect(-64, -60, 64, 60), fp(GOLD))
        T(c, '?', 0, 34, 96, NAVY, F_TITLE, 'center'); c.restore(); pin(c, qx, qy - 50)
    if t >= t_string:
        k = ease(clamp((t - t_string) / .6)); a, b = (px, py - 62), (qx, qy - 50)
        p = skia.Path(); p.moveTo(*a); p.quadTo((a[0] + b[0]) / 2, max(a[1], b[1]) + 60, *b)
        m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * k, seg, True); c.drawPath(seg, kit.ink(5, RED))

def pop_k(t, t0, d=.25):
    u = clamp((t - t0) / d); return 0 if u <= 0 else (1 + .14 * math.sin(u * math.pi) * (1 - u) if u < 1 else 1.0)
