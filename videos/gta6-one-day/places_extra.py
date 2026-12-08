"""GTA 6 video - the second asset generation (7 Dec 2026): the props and places the shot plan needs that the first library lacked
(shot_plan.md "New assets"). Same rules: flat 2.5D, Vice City palette, paper props in the paper.py look, nothing floating, no people
(crowds = jointless silhouettes), logos rough 2D (rule 3b), no game art. Each asset starts with its checklist (CLAUDE.md 3f)."""
import random, math, skia
from flat_gta import *
from gta_base import _rgb, _rgba
from places_all import (window, city_view, floor, wall, ceiling_lights, desk, chair_back, monitor, cardboard, lamp, plant, old_box,
                        screen_bg, clipboard, store2013, paper_flat)

def _fit(s, size, maxw, f=AL):
    fo = skia.Font(f, size) if isinstance(f, skia.Typeface) else font(f, size); tw = fo.measureText(s); return size * min(1, maxw / max(tw, 1))

# ================================================================== paper props (paper.py look: white card, INK text, red round stamps)
def press_release(c, x, y, rot=-2, hi=1.0):
    """Checklist: a company press release: letterhead with the rough Take-Two mark + name, FOR IMMEDIATE RELEASE, a bold headline,
    dateline, body lines, a pink highlighter stroke over the key phrase (hi 0..1 = how far it has been swept)."""
    w_, h_ = 620, 780; paper.card(c, x, y, w_, h_, rot)
    c.drawRect(skia.Rect(0, 0, w_, 120), P('#F1EEF6')); taketwo_logo(c, 150, 70, .55, '#1B1030')
    paper.T(c, 'FOR IMMEDIATE RELEASE', w_ - 40, 72, 20, paper.GREY, align='right')
    hl = 'BIGGEST LAUNCH IN'; hl2 = 'ENTERTAINMENT HISTORY'
    if hi > 0: c.drawRect(skia.Rect(34, 168, 34 + (w_ - 68) * clamp(hi), 270), P(PINK, a=110))
    paper.T(c, hl, w_ / 2, 210, _fit(hl, 46, w_ - 90), paper.INK, paper.F_TITLE, 'center'); paper.T(c, hl2, w_ / 2, 258, _fit(hl2, 46, w_ - 90), paper.INK, paper.F_TITLE, 'center')
    paper.T(c, 'NEW YORK - NOV 20, 2026', 40, 320, 22, paper.GREY)
    paper.bars(c, 40, 350, w_ - 40, 12, gap=30, seed=4); c.restore()

def certificate(c, x, y, rot=-3, u=1.0):
    """Checklist: a record certificate (OUR own design, no real Guinness artwork): cream paper, double border, RECORD title, the record
    line, the big 3 DAYS, a date, signature line, a round seal (gold foil = yellow) with ribbon tails at the bottom right."""
    w_, h_ = 760, 540; paper.card(c, x, y, w_, h_, rot, col='#FFF8E8', col2='#F5EAD0')
    for m, s in ((18, 5), (32, 2)): c.drawRect(skia.Rect(m, m, w_ - m, h_ - m), P('#B8913E', stroke=s))
    paper.T(c, 'OFFICIAL RECORD', w_ / 2, 100, 50, paper.INK, paper.F_TITLE, 'center')
    paper.T(c, 'FASTEST ENTERTAINMENT PRODUCT', w_ / 2, 166, 28, paper.INK, align='center'); paper.T(c, 'TO REACH $1 BILLION', w_ / 2, 204, 28, paper.INK, align='center')
    paper.T(c, '3 DAYS', w_ / 2, 320, 104, PINK, paper.F_TITLE, 'center'); paper.T(c, 'GRAND THEFT AUTO V  -  2013', w_ / 2, 380, 24, paper.GREY, align='center')
    c.drawLine(70, 470, 300, 470, P(paper.INK, stroke=2)); paper.squiggle(c, 90, 455, 190)
    sx, sy = w_ - 140, h_ - 120
    for dx in (-26, 26): c.drawPath(poly([(sx + dx - 18, sy + 40), (sx + dx + 18, sy + 40), (sx + dx + 22, sy + 120), (sx + dx, sy + 104), (sx + dx - 22, sy + 120)]), P(PINK))
    pts = [(sx + math.cos(k * math.pi / 16) * (78 if k % 2 else 70), sy + math.sin(k * math.pi / 16) * (78 if k % 2 else 70)) for k in range(32)]
    c.drawPath(poly(pts), P(YEL_G)); c.drawCircle(sx, sy, 56, P(YEL)); c.drawCircle(sx, sy, 48, P('#C98A1E', stroke=3)); paper.T(c, '#1', sx, sy + 16, 46, '#7A4E10', paper.F_TITLE, 'center')
    c.restore()

def newspaper(c, x, y, rot=2, value='$6,000,000,000', grow=1.0):
    """Checklist: a business page: masthead (our own THE MONEY DAILY), date line, headline, a line chart that climbs (grow 0..1) with the
    estimate printed ON the chart, a MORE THAN ANY MOVIE sub-head underlined, grey column text, torn bottom edge."""
    w_, h_ = 760, 620; c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w_ / 2, -h_ / 2)
    rnd = random.Random(7); edge = [(w_ * i / 30, h_ + rnd.uniform(-10, 10)) for i in range(31)]
    paper.fill(c, poly([(0, 0), (w_, 0)] + edge[::-1]), '#F6F3EC', '#ECE6DA', shadow=16)
    paper.T(c, 'THE MONEY DAILY', w_ / 2, 56, 40, paper.INK, paper.F_TITLE, 'center'); paper.T(c, 'BUSINESS  -  APRIL 2018', w_ / 2, 88, 20, paper.GREY, align='center')
    c.drawLine(30, 102, w_ - 30, 102, P(paper.INK, stroke=3))
    paper.T(c, 'GTA 5: THE $6 BILLION GAME', w_ / 2, 160, _fit('GTA 5: THE $6 BILLION GAME', 50, w_ - 60, paper.F_TITLE), paper.INK, paper.F_TITLE, 'center')
    gx0, gy0, gx1, gy1 = 40, 200, 470, 520; c.drawRect(skia.Rect(gx0, gy0, gx1, gy1), P('#FFFFFF')); c.drawRect(skia.Rect(gx0, gy0, gx1, gy1), P(paper.LINE, stroke=2))
    pts = [(gx0 + 20 + i * 39, gy1 - 30 - (gy1 - gy0 - 120) * (i / 10) ** 1.3) for i in range(11)]; n = max(2, int(1 + 10 * clamp(grow)))
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:n]]; c.drawPath(p, P(paper.BLUE, stroke=7)); c.drawCircle(*pts[n - 1], 9, P(paper.BLUE))
    paper.T(c, value, (gx0 + gx1) / 2, gy0 + 64, _fit(value, 48, gx1 - gx0 - 30, paper.F_TITLE), PINK, paper.F_TITLE, 'center')
    paper.T(c, 'MORE THAN', 500, 240, 30, paper.INK, paper.F_TITLE); paper.T(c, 'ANY MOVIE', 500, 278, 30, paper.INK, paper.F_TITLE)
    c.drawLine(500, 292, 720, 292, P(PINK, stroke=5)); paper.bars(c, 500, 320, w_ - 30, 7, gap=28, seed=9); paper.bars(c, 40, 548, w_ - 30, 2, gap=28, seed=2)
    c.restore()

def research_report(c, x, y, rot=-2, value='$2,360,000,000', grow=1.0):
    """Checklist: a research firm's report page: our own generic header (MARKET REPORT), title DIGITAL PRE-ORDERS, two bars
    (PlayStation / Xbox) that grow, the total estimate ON the chart, a footnote line, a binder-clip at the top."""
    w_, h_ = 640, 760; paper.card(c, x, y, w_, h_, rot, kind='grid')
    c.drawRect(skia.Rect(0, 0, w_, 90), P('#2B3A5E')); paper.T(c, 'MARKET REPORT', 40, 58, 30, '#FFFFFF', paper.F_TITLE)
    paper.T(c, 'GTA VI DIGITAL PRE-ORDERS', w_ / 2, 150, 32, paper.INK, paper.F_TITLE, 'center')
    paper.T(c, value, w_ / 2, 232, _fit(value, 58, w_ - 70, paper.F_TITLE), PINK, paper.F_TITLE, 'center')
    base = 640; c.drawLine(60, base, w_ - 60, base, P(paper.INK, stroke=3))
    for i, (lab, v, col) in enumerate((('PLAYSTATION', .78, '#2E6DB4'), ('XBOX', .46, '#3E9B48'))):
        bx = 130 + i * 230; bh = 330 * v * clamp(grow); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx, base - bh, bx + 150, base), 8, 8), P(col))
        paper.T(c, lab, bx + 75, base + 40, 24, paper.INK, align='center')
    paper.T(c, 'Estimate. Digital stores only.', 40, h_ - 30, 18, paper.GREY)
    c.drawRect(skia.Rect(w_ / 2 - 60, -18, w_ / 2 + 60, 14), P('#3A3E50')); c.restore()

def pie_handout(c, x, y, rot=2, frac=.92, grow=1.0):
    """Checklist: an investor handout: title GAMES SOLD, a pie DIGITAL (90%+) vs a thin DISC sliver, legend, page number + rough Take-Two mark."""
    w_, h_ = 640, 560; paper.card(c, x, y, w_, h_, rot)
    paper.T(c, 'HOW GAMES ARE SOLD', w_ / 2, 70, 38, paper.INK, paper.F_TITLE, 'center')
    cx, cy, R = 210, 320, 160; c.drawCircle(cx, cy, R, P('#E6E2EE'))
    a = 360 * frac * clamp(grow); p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect(cx - R, cy - R, cx + R, cy + R), -90, a, False); p.close(); c.drawPath(p, P(PINK))
    p2 = skia.Path(); p2.moveTo(cx, cy); p2.arcTo(skia.Rect(cx - R, cy - R, cx + R, cy + R), -90 + 360 * frac, 360 * (1 - frac), False); p2.close(); c.drawPath(p2, P('#9AA6B8'))
    for i, (col, lab) in enumerate(((PINK, 'DIGITAL 90%+'), ('#9AA6B8', 'DISC'))):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(410, 250 + i * 70, 440, 280 + i * 70), 6, 6), P(col)); paper.T(c, lab, 452, 276 + i * 70, 28, paper.INK)
    taketwo_logo(c, w_ - 90, h_ - 40, .3, '#1B1030'); paper.T(c, 'p. 7', 40, h_ - 30, 18, paper.GREY); c.restore()

def support_ticket(c, x, y, rot=4, closed=True):
    """Checklist: a printed support ticket: TICKET #48213, subject CODE MISSING FROM BOX, status line, a round red CLOSED stamp."""
    w_, h_ = 520, 380; paper.card(c, x, y, w_, h_, rot)
    paper.T(c, 'SUPPORT TICKET  #48213', 34, 64, 30, paper.INK, paper.F_TITLE); c.drawLine(34, 82, w_ - 34, 82, P(paper.LINE, stroke=2))
    paper.T(c, 'Subject: code missing from box', 34, 130, 24, paper.INK); paper.T(c, 'Status:', 34, 176, 24, paper.GREY)
    paper.bars(c, 34, 210, w_ - 200, 4, gap=28, seed=11)
    if closed: paper.round_stamp(c, 'SUPPORT', 'CLOSED', w_ - 130, h_ - 120, r=96, col=STAMP, rot=-10)
    c.restore()

def price_strip(c, x0, y, x1, new_u=1.0, sticker_u=0.0):
    """Checklist: a store shelf-edge price strip (the plastic channel on the shelf front) with two clip-in tags: $69.99 (older games)
    and $79.99 (slides in 150 px along the strip, new_u: stays inside the frame, QA 7 Dec). sticker_u > 0: a red $79.99 sticker slaps onto the GTA VI box above (drawn by the caller's box)."""
    c.drawRect(skia.Rect(x0, y, x1, y + 56), P('#DCD6E8')); c.drawRect(skia.Rect(x0, y, x1, y + 8), P('#F4F1FA')); drop(c, x0, y, x1, y + 56, 4, 70, 8)
    def tg(cx, s, col, sub):
        c.drawRect(skia.Rect(cx - 90, y + 6, cx + 90, y + 52), P('#FFFFFF')); txt(c, s, cx, y + 40, 34, col, AL); txt(c, sub, cx, y + 78, 20, LILAC, BC)
    tg(x0 + (x1 - x0) * .28, '$69.99', '#1B1030', 'MOST BIG GAMES')
    if new_u > 0:
        c.save(); c.translate((1 - ease(clamp(new_u))) * 150, 0); tg(x0 + (x1 - x0) * .72, '$79.99', LOSS, 'GTA VI'); c.restore()

def price_sticker(c, x, y, w=120, u=1.0, s='$79.99'):
    """Round-corner red price sticker that slaps on (u: scale-in with a small overshoot)."""
    k = pop(clamp(u), 0, 1) if u < 1 else 1.0
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-8)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -w * .28, w / 2, w * .28), 10, 10), P(LOSS)); txt(c, s, 0, w * .12, w * .3, WHITE, AL); c.restore()

def payroll_pile(c, x, surface, n=12, w=230):
    """Checklist: a pile of payroll envelopes (window envelopes, PAYROLL printed) stacked on a desk, slightly offset; n = how many."""
    for k in range(n):
        yy = surface - 14 - k * 13; dx = ((k * 37) % 23) - 11; rot = ((k * 53) % 9 - 4) * .8
        c.save(); c.translate(x + dx, yy); c.rotate(rot)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -12, w / 2, 12), 3, 3), P('#F6F1E4')); c.drawRect(skia.Rect(-w / 2, 8, w / 2, 12), P('#D8CFB8'))
        if k == n - 1:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -60, w / 2, 12), 4, 4), P('#F6F1E4')); c.drawRect(skia.Rect(-w * .35, -46, w * .1, -26), P('#D5DEEA'))
            txt(c, 'PAYROLL', w * .26, -22, 22, '#1B1030', BC)
        c.restore()
    shadow(c, x, surface, w * .6, 80)

def coming_soon_shelf(c, x0, y, x1):
    """An empty store shelf on brackets with a COMING SOON card and dust outlines where boxes would stand."""
    c.drawRect(skia.Rect(x0, y, x1, y + 22), P('#8A7AA8')); drop(c, x0, y, x1, y + 22, 4, 80, 8)
    for bx in (x0 + 40, x1 - 60): c.drawPath(poly([(bx, y + 22), (bx + 20, y + 22), (bx + 20, y + 80)]), P('#5A4A7A'))
    for k in range(5): xx = x0 + 70 + k * (x1 - x0 - 140) / 4; c.drawRect(skia.Rect(xx - 40, y - 110, xx + 40, y), P(LILAC, a=40, stroke=2))
    cx = (x0 + x1) / 2; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 170, y - 90, cx + 170, y - 6), 10, 10), P('#FFFFFF'))
    txt(c, 'GTA VI', cx, y - 52, 34, PINK, AL); txt(c, 'COMING SOON', cx, y - 18, 24, '#1B1030', BC)

# ================================================================== US map with box icons
US = [(.03, .2), (.12, .06), (.3, .08), (.46, .1), (.6, .12), (.66, .2), (.72, .14), (.8, .12), (.88, .1), (.95, .08), (.95, .18), (.9, .26),
      (.86, .36), (.84, .5), (.8, .6), (.82, .76), (.86, .92), (.8, .96), (.74, .78), (.66, .74), (.56, .76), (.5, .9), (.42, .8), (.34, .72),
      (.24, .72), (.16, .64), (.08, .56), (.04, .44), (.02, .32)]
def us_map(c, x0, y0, x1, y1, fill=1.0, seed=4):
    """Checklist: the lower 48 as ONE rough flat shape (our own simplified outline, not traced), pale land on a dark mat, a soft drop
    shadow, a few state lines, tiny GTA-box icons filling it from west to east (fill 0..1), cyan rim."""
    w_, h_ = x1 - x0, y1 - y0; path = poly([(x0 + a * w_, y0 + b * h_) for a, b in US])
    c.save(); c.translate(8, 12); c.drawPath(path, P('#000000', a=80, blur=10)); c.restore()
    gpath(c, path, '#3A2A66', '#22163F'); c.save(); c.clipPath(path, doAntiAlias=True)
    for k in range(1, 6): c.drawLine(x0 + w_ * k / 6, y0, x0 + w_ * k / 6 + 40, y1, P('#4A3A7A', stroke=2))
    s = max(14, w_ / 46); rnd = random.Random(seed); cols = int(w_ / s) + 1
    for i in range(cols):
        if i / cols > fill: break
        for j in range(int(h_ / s) + 1):
            if rnd.random() < .08: continue
            bx, by = x0 + i * s + 2, y0 + j * s + 2; c.drawRect(skia.Rect(bx, by, bx + s * .7, by + s * .9), P((PINK, YEL, VIOLET)[(i + j) % 3], a=230))
    c.restore(); neon_path(c, path, CYAN, 4)

# ================================================================== BOX MOUNTAIN (sunset) - the 230M GTA V copies
MOUNT_SIGN = (920, 10, 1480, 170)    # world rect (main layer) of the counter sign on top
def box_mountain():
    """Checklist: an open lot at sunset outside the city: a huge heap of GTA V boxes (stacked in rough rows, a few tumbled at the foot),
    a sign on two posts planted on the summit with the copies counter, palms and the low skyline far behind, long shadows; tiny rival
    boxes appear at its foot as a live item (n027). Nothing floats: every box sits on the one below."""
    def far(c):
        sky(c, -200, -100, 2800, 760, 'sunset', sun=(1900, 560, 120), seed=8)
        rnd = random.Random(5)
        for k in range(18): x = k * 160 - 40; hh = rnd.uniform(80, 220); c.drawRect(skia.Rect(x, 700 - hh, x + 130, 700), P('#3A1A5E', a=200))
        for x in (260, 2240): palm(c, x, 720, 360, mode='sil', seed=x)
        floor(c, -200, 700, 2800, '#C2708A', '#5A2A5E')
    def main(c):
        rnd = random.Random(12); bw = 64; bh = bw * 1.38; base = 960; cx = 1200
        for r_ in range(9):
            half = (8.6 - r_) * 1.7 * bw; n = int(2 * half / (bw + 4))
            for i in range(n):
                bx = cx - half + i * (bw + 4) + bw / 2 + (r_ % 2) * 18
                old_box(c, bx, base - bh / 2 - r_ * (bh - 6), bw, 'V', rot=rnd.uniform(-2.5, 2.5))
        for bx, rot in ((cx - 760, -70), (cx + 740, 80), (cx + 820, 12)): old_box(c, bx, base - bh * .32, bw, 'V', rot=rot)
        shadow(c, cx, base + 6, 900, 120)
        top = base - 9 * (bh - 6); l, t_, r, b = MOUNT_SIGN
        for px in (l + 120, r - 120): c.drawRect(skia.Rect(px - 9, b, px + 9, top + 30), P('#2A1E3E'))
        box(c, l - 14, t_ - 14, r + 14, b + 14, '#2B1257', '#1A0B3B', 16); neon_rect(c, l - 14, t_ - 14, r + 14, b + 14, PINK, 5, 16)
    return Place('box_mountain', {'far': (.8, far, 2600), 'main': (1.0, main, 2600)}, subject=(1200, 520))
BOX_MOUNTAIN = box_mountain()
def rival_boxes(c, u=1.0, base=960):
    """Tiny rival game boxes at the foot of the mountain (generic covers, no titles) popping in one by one."""
    for k, x in enumerate((200, 300, 2100, 2210, 2320)):
        kk = clamp(u * 5 - k)
        if kk <= 0: continue
        c.save(); c.translate(x, base - 30); c.scale(pop(kk, 0, 1), pop(kk, 0, 1)); drop(c, -22, -30, 22, 30, 4, 90, 6)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-22, -30, 22, 30), 4, 4), P(('#5A8EB0', '#B05A8E', '#8EB05A', '#B08E5A', '#7A6AB0')[k])); c.restore()

# ================================================================== CITY MODEL table (open worlds are built piece by piece)
def city_model_room():
    """Checklist: a dim studio model room: back wall with pinned concept sheets (abstract blocks, no game art), a big low table
    (front edge in `fore`), desk lamps clamped to the table, the block city itself is live (city_model) so it can grow."""
    def far(c):
        wall(c, 0, 2600, 720, '#2E1E5A', '#1A1036'); ceiling_lights(c, 0, 2600, 640)
        for k, x in enumerate(range(300, 2400, 420)):
            c.drawRect(skia.Rect(x, 160, x + 300, 380), P('#F4F1FA')); c.drawCircle(x + 150, 168, 8, P(LOSS))
            rnd = random.Random(k)
            for j in range(6): bx = x + 30 + j * 42; hh = rnd.uniform(40, 150); c.drawRect(skia.Rect(bx, 360 - hh, bx + 32, 360), P((VIOLET, PINK, CYAN)[(j + k) % 3], a=160))
        floor(c, 0, 720, 2600, '#3A2A5A', '#1E1430')
    def main(c):
        c.drawRect(skia.Rect(400, 700, 2200, 740), P('#6A4A8E')); box(c, 420, 740, 2180, 800, '#4E3470', '#3A2458')
        for lx in (520, 2080): c.drawRect(skia.Rect(lx - 14, 800, lx + 14, 1000), P('#2A1E3E')); shadow(c, lx, 1000, 60, 90)
        for lx, d in ((560, 1), (2040, -1)):
            c.drawRect(skia.Rect(lx - 10, 600, lx + 10, 700), P('#3A2E50')); c.drawLine(lx, 600, lx + d * 120, 520, P('#3A2E50', stroke=10))
            c.drawPath(poly([(lx + d * 80, 500), (lx + d * 170, 500), (lx + d * 150, 540), (lx + d * 100, 540)]), P(YEL_G)); glow(c, lx + d * 125, 640, 220, YEL_G, 60)
    return Place('city_model', {'far': (.85, far, 2600), 'main': (1.0, main, 2600)}, subject=(1300, 560))
CITY_MODEL = city_model_room()
def city_model(c, t, stage=1.0, surface=700, x0=560, x1=2040):
    """The block city on the table: stage 0 = a few boxy blocks (2001), 1 = dense towers (2013), 2 = towers + a beach strip + palms
    (2018+). Blocks rise out of the table as stage grows; two tiny cranes stand on the table while it builds (stage < 2)."""
    rnd = random.Random(21); n = 26
    c.drawRect(skia.Rect(x0, surface - 10, x1, surface), P('#2A2E3E'))
    for i in range(n):
        bx = x0 + 30 + i * (x1 - x0 - 60) / n; order = rnd.random() * 2; hmax = rnd.uniform(60, 330)
        k = clamp((stage - order) * 1.5 + (.5 if order < .3 else 0)); hh = 24 + hmax * k
        if k <= 0 and order >= .3: continue
        col = (VIOLET, '#C9A8FF', PINK, CYAN, '#F8B79C')[i % 5]; box(c, bx, surface - 10 - hh, bx + 44, surface - 10, mix(col, '#FFFFFF', .2), mix(col, '#000000', .3), 3)
        for wy in range(int(surface - hh), int(surface - 30), 22): c.drawRect(skia.Rect(bx + 8, wy, bx + 36, wy + 8), P(YEL, a=120))
    if stage > 1.5:
        u = clamp((stage - 1.5) * 2); c.drawRect(skia.Rect(x0, surface - 12, x0 + (x1 - x0) * u, surface - 2), P('#F8D9A0'))
        for px in range(int(x0 + 60), int(x0 + (x1 - x0) * u), 180): palm(c, px, surface - 10, 70, mode='day', seed=px)
    if stage < 2:
        for cx in (900, 1600):
            c.drawRect(skia.Rect(cx - 4, surface - 300, cx + 4, surface - 10), P(YEL_G)); c.drawLine(cx - 60, surface - 300, cx + 140, surface - 300, P(YEL_G, stroke=6))
            c.drawLine(cx + 120, surface - 300, cx + 120, surface - 220 + 20 * math.sin(t * 2), P('#C9C2D6', stroke=2))

# ================================================================== 2008 store (GTA IV launch) = the 2013 store dressed for 2008
STORE2008 = store2013(ed='IV', year='2008', cal=('APRIL', '29', '2008'), price='$59.99', banner='MIDNIGHT LAUNCH')

# ================================================================== TAKE-TWO TOWER (scale gag: one game holding up the company)
def tower():
    """Checklist: a New York street at night: neighbour towers with lit windows, ONE tall glass office tower with the rough Take-Two
    mark on its crown, standing on a GTA VI box the size of a building that rests on the street (the box carries the tower: n093),
    street lamps, cars passing, silhouettes on the sidewalk for scale."""
    def far(c):
        sky(c, -200, -100, 2800, 900, 'night', seed=9); rnd = random.Random(3); box(c, -200, 880, 2800, 1100, '#3A2A66', '#1E1438')
        for k in range(16):
            x = k * 170 - 60; hh = rnd.uniform(300, 760); box(c, x, 900 - hh, x + 150, 900, '#2A1A5E', '#1A0E3E')
            for wy in range(int(900 - hh + 30), 880, 36):
                for wx in range(int(x + 16), int(x + 140), 30):
                    if rnd.random() < .45: c.drawRect(skia.Rect(wx, wy, wx + 14, wy + 18), P(YEL, a=150))
    def main(c):
        bw = 300; bh = bw * 1.38; base = 960; cx = 1300
        c.drawRect(skia.Rect(-200, base, 2800, H + 200), P('#1E1438')); c.drawRect(skia.Rect(-200, base, 2800, base + 10), P('#5A4A8E'))
        gta_box(c, cx, base - bh / 2, bw)
        tw0, tw1, tt = cx - 150, cx + 150, 150
        box(c, tw0, tt, tw1, base - bh + 4, '#5A6AB0', '#2A2E6A', 6)
        for wy in range(tt + 60, int(base - bh - 20), 46):
            for wx in range(tw0 + 24, tw1 - 20, 44): c.drawRect(skia.Rect(wx, wy, wx + 28, wy + 30), P(CYAN if (wx + wy) % 5 else YEL, a=120))
        box(c, tw0 + 30, tt - 110, tw1 - 30, tt, '#4A5AA0', '#2A2E6A'); taketwo_logo(c, cx, tt - 50, .45, WHITE); c.drawRect(skia.Rect(cx - 3, tt - 190, cx + 3, tt - 110), P('#2A2E6A')); c.drawCircle(cx, tt - 190, 7, P(LOSS))
        for lx in (560, 2040):
            c.drawRect(skia.Rect(lx - 6, 640, lx + 6, base), P('#2A1E3E')); c.drawLine(lx, 640, lx + 60, 640, P('#2A1E3E', stroke=8)); glow(c, lx + 60, 700, 240, YEL_G, 70)
        crowd(c, 120, 680, base, 66, 6, seed=4); crowd(c, 1880, 2500, base, 66, 6, seed=8)
        car(c, 2100, base + 70, 250, VIOLET, 'night')
    return Place('tower', {'far': (.8, far, 2600), 'main': (1.0, main, 2600)}, subject=(1300, 540))
TOWER = tower()

# ================================================================== CASH SLOT screen (real bills in, glowing fake cash out)
def scr_cash_slot(c, r_, t, u=1.0, jam=False):
    """On the TV: a payment slot on the left eating a real green dollar bill (real object colour), on the right glowing in-game cash
    stacks pop out; jam=True: a rush of bills, the stacks shoot up."""
    x0, y0, x1, y1 = r_; w_, h_ = x1 - x0, y1 - y0; screen_bg(c, r_)
    sx, sy = x0 + w_ * .28, y0 + h_ * .55; box(c, sx - w_ * .16, sy - 16, sx + w_ * .16, sy + 16, '#0B0712', '#0B0712', 8)
    def bill(x, y, a=255):
        bw_, bh_ = w_ * .24, h_ * .16; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - bw_ / 2, y - bh_, x + bw_ / 2, y), 6, 6), P('#8FBF7A', a=a))
        c.drawCircle(x, y - bh_ / 2, bh_ * .3, P('#5E8E4A', a=a)); txt(c, '$', x, y - bh_ * .32, bh_ * .5, '#2E5E2A', AL)
    tall = 1.0
    if jam:                                                              # "a lot of them did": a rush of bills into the slot, the stacks shoot up
        for j in range(5):
            k = (t * 1.6 + j / 5) % 1; ox = (j - 2) * w_ * .07 * (1 - k)
            bill(sx + ox, sy - 6 + k * h_ * .18 - h_ * .3 * (1 - k), int(255 * min(1, (1 - k) * 3)))
        tall = 1.9
    else:
        k = (t * .8) % 1; bill(sx, sy - 6 + k * h_ * .18 - h_ * .18, int(255 * (1 - k)))
    for i in range(3):
        kk = clamp(u * 3 - i)
        if kk <= 0: continue
        cx = x0 + w_ * (.62 + i * .12); cy = y0 + h_ * .62
        glow(c, cx, cy, w_ * .08, PINK, int(120 * kk)); box(c, cx - w_ * .05, cy - h_ * .18 * kk * tall, cx + w_ * .05, cy, YEL, YEL_G, 4)
    txt(c, 'REAL $  ->  GAME $', x0 + w_ / 2, y0 + h_ * .16, h_ * .09, WHITE, BC)

EXTRA = {'box_mountain': BOX_MOUNTAIN, 'city_model': CITY_MODEL, 'store2008': STORE2008, 'tower': TOWER}
