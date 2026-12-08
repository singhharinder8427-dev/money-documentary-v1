"""CHAPTER 4 "Where the $80 Goes" (n065-n093) + ENDING "24 Hours" (n094-n101) - shot_plan.md shots 65-101.
The end screen (LOCKED style A "The Coin", 10 s) + the spoken subscribe line follow automatically (gta_core.end_screen)."""
from gta_core import *                                            # noqa: F401,F403
from places_hook import STORE, MIAMI_NIGHT, PRINT_SLOT, RX, REG
from places_all import (LIVING, TV_RECT, INVESTOR, INVESTOR_SCREEN, HACKER, HACK_SCREENS, BUDGET, ARENA, jumbotron, SCORE_ROWS, CALENDAR,
                        calendar_pages, STUDIO, server_alert, scr_editions, scr_store_checkout, scr_code, scr_handle, scr_ransom, scr_crypto,
                        scr_download, used_bin, phone_stand, console, screen_bg, RELEASE_ROW)
from places_extra import (TOWER, research_report, pie_handout, support_ticket, price_strip, price_sticker, BOX_MOUNTAIN, MOUNT_SIGN)
from gta_shots_a import inset, desk_top, lit_windows, two, receipt_view, store_display_view, tv_view, mountain
from gta_shots_b import arena, ROW_Y, AFX, AFY
import random

def fxk(x, k): return 960 + (x - 960) / k                           # camera focus that centres world x of a layer with depth k
RC = (PRINT_SLOT[0], PRINT_SLOT[1] - 230)                             # the hero receipt hanging out of the printer (top edge)
def rec(k, t, p, slices=(), cut=0.0, extra=None):
    return view(k, t, STORE, p, lives={'main': lambda kk: (receipt(kk, RC[0], RC[1], 190, 1.0, slices=slices, cut=cut), extra(kk) if extra else None)})

# ================================================================== CHAPTER 4 - WHERE THE $80 GOES
@shot('n065', trans='dissolve', place='STORE receipt close', beats=(lambda: K('n065', 'Seventy-nine'),))
def s065(c, t):
    t0 = L0('n065'); p = [(t0, 2.6, RX, 470), (E('n065'), 3.4, RX, 520)]
    rec(c, t, p, extra=lambda k: glow(k, PRINT_SLOT[0] + 60, 525, 120, PINK, int(110 * u(t, K('n065', 'Seventy-nine'), .3))) if t > K('n065', 'Seventy-nine') else None)
    chap(c, t, t0, 'Where the $80 Goes', 'who really keeps your money', lambda k: rec(k, t, p), 1.6)
def shelf(k, t, new_u, nin_u=0.0, vi_u=0.0, t_vi=1e9):
    """Shelf strip ($69.99 most big games / $79.99 new price) with the $80 games standing above the $79.99 tag: a generic red
    Nintendo-style box (pops in, nin_u) and the GTA VI box (glows, vi_u). The strip carries the price, so $79.99 shows once per frame."""
    price_strip(k, 1420, 654, 2300, new_u)
    if nin_u > 0:
        a = pop(nin_u, 0, 1) if nin_u < 1 else 1.0; k.save(); k.translate(1960, 640); k.scale(a, a); k.translate(-1960, -640)
        box(k, 1928, 548, 1992, 640, '#E4002B', '#A8001E', 4); txt(k, 'NEW', 1960, 600, 20, WHITE, BC); k.restore()
        wtag(k, t, -1, 'MARIO KART WORLD, 2025', 1960, 520, 24, CYAN, t1=t_vi)
    if vi_u > 0: glow(k, 2140, 594, 90, YEL_G, int(150 * vi_u))
    gta_box(k, 2140, 594, 64)
    if vi_u > 0: wtag(k, t, t_vi, 'BIGGEST GAME YET AT THIS PRICE', 2140, 520, 24, YEL)
def shelf_close(k, t, s_, wx, sy, new_u, nin_u=0.0, vi_u=0.0, t_vi=1e9):
    """Close-up of one store shelf (screen space, on the blurred store): world x wx -> screen centre, the strip top (y 654) -> screen
    y sy, scale s_. A shelf unit (back panel, top surface) with older games above $69.99 and the $80 games above $79.99. QA 7 Dec: the
    far-layer strip was hidden behind the box pyramid and the register, so the price beat now gets its own close-up."""
    k.save(); k.translate(960 - wx * s_, sy - 654 * s_); k.scale(s_, s_)
    drop(k, 1380, 466, 2340, 710, 6, 90, 14); box(k, 1380, 470, 2340, 654, '#2A1450', '#1A0B36', 6); k.drawRect(skia.Rect(1380, 464, 2340, 474), P('#5A3A8E'))
    k.drawRect(skia.Rect(1380, 638, 2340, 654), P('#7A5AAE'))                       # shelf top surface the cases stand on
    for i, col in enumerate(('#4ADBC8', '#E8734A', '#8A6AE8', '#F4F1FA', '#3AB8E8')):
        x0 = 1480 + i * 76; box(k, x0, 552, x0 + 60, 642, col, mix(col, '#000000', .28), 4)
    shelf(k, t, new_u, nin_u, vi_u, t_vi); k.restore()
def shelf_shot(c, t, s_, wx, sy, *a): inset(c, lambda k: view(k, t, STORE, [(0, 1.5, 1500, 520)]), lambda k: shelf_close(k, t, s_, wx, sy, *a))
@shot('n066', trans='cut', place='shelf close-up: price strip', beats=(lambda: K('n066', 'ten'),))
def s066(c, t):
    t0 = L0('n066'); e = ease(lin(t, t0, L1('n066') - t0))
    shelf_shot(c, t, 1.7 + .12 * e, 1860, 640, lin(t, K('n066', 'ten'), .5))        # strip 1420-2300 -> screen 159-1761 at 1.82
    stag(c, t, K('n066', 'ten'), '+$10', 960, 150, 44, LOSS)
@shot('n067', trans='match', place='shelf close-up: the $80 games', beats=(lambda: K('n067', 'Nintendo'), lambda: K('n067', 'Mario'), lambda: K('n067', 'GTA'), lambda: K('n067', 'biggest')))
def s067(c, t):
    t0 = L0('n067'); e = ease(lin(t, t0, L1('n067') - t0))                         # push toward the $80 end ($69.99 tag stays whole: 49-427)
    shelf_shot(c, t, 1.95 + .15 * e, 1990 + 20 * e, 640 - 20 * e, 1.0, lin(t, K('n067', 'Nintendo', -.1), .35), lin(t, K('n067', 'GTA', -.1), .4), K('n067', 'GTA', -.1))
@shot('n068', trans='dissolve', place='STORE receipt push', beats=(lambda: K('n068', 'skips.'),))
def s068(c, t):
    t0 = L0('n068'); rec(c, t, [(t0, 2.4, RX, 470), (E('n068'), 4.0, PRINT_SLOT[0], 505)])     # receipt 380-563 whole at 4.0
@shot('n069', trans='cut', place='receipt (typed card)', beats=(lambda: K('n069', "doesn't"), lambda: K('n069', 'three')))
def s069(c, t):
    t0 = L0('n069'); b = lambda k: rec(k, t, [(0, 4.0, PRINT_SLOT[0], 500)]); b(c)
    typed(c, t, t0, ["TAKE-TWO DOESN'T GET", '$3.79 BILLION.'], behind=b, hi=('$3.79 BILLION.',))
@shot('n070', trans='match', place='STORE display callback', beats=(lambda: K('n070', 'paid'), lambda: K('n070', 'Pre-orders')))
def s070(c, t):
    t0 = L0('n070'); view(c, t, STORE, [(t0, 3.2, 1710, 460), (E('n070'), 2.2, 1710, 480)],
                          lives={'main': lambda k: display(k, *REG, '$3,790,000,000', YEL, 'WHAT BUYERS PAID', CYAN)})
    stag(c, t, K('n070', 'paid'), 'STORE SALES', 960, 150, 38, CYAN, t1=K('n070', 'Pre-orders')); stag(c, t, K('n070', 'Pre-orders'), 'PRE-ORDERS INCLUDED', 960, 150, 38, CYAN)
@shot('n071', trans='whip', place='desk: research report', beats=(lambda: K('n071', 'Sensor'), lambda: K('n071', 'PlayStation'), lambda: K('n071', 'two')))
def s071(c, t):
    t0 = L0('n071'); v = count_to(t, K('n071', 'two'), E('n071'), 2_360_000_000)
    desk_top(c, t, t0, L1('n071') - t0, lambda k: research_report(k, 960, 560, -2, money(v) if v else '$ ...', lin(t, K('n071', 'PlayStation'), 1.2)), wood=('#3A2E5A', '#1E1638'))
    stag(c, t, K('n071', 'Sensor'), 'SENSOR TOWER ESTIMATE', 1500, 200, 38, CYAN)
@shot('n072', trans='through', place='LIVING TV editions', beats=(lambda: K('n072', 'eighty.'), lambda: K('n072', 'eight'), lambda: K('n072', 'hundred-dollar')))
def s072(c, t):
    t0 = L0('n072'); f = .5 + .32 * lin(t, K('n072', 'eight'), 1.4)
    tv_view(c, t, [(t0, 2.6, 1350, 445), (E('n072'), 2.4, 1350, 445)], scr_editions, t, f)
    stag(c, t, K('n072', 'Sensor'), 'SENSOR TOWER ESTIMATE', 960, 930, 36, CYAN)
PS_BLUE, XB_GREEN = '#003791', '#107C10'                             # real brand colours (rule 3b; listed in sources.md)
def btag(k, s, x, y, size, fill):
    """Brand tag: the company's own colour as the fill, white text (rule 3b)."""
    fo = font(BC, size); w_ = fo.measureText(s); k.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w_ / 2 - 18, y - size * .95, x + w_ / 2 + 18, y + size * .35), 10, 10), P(fill))
    txt(k, s, x, y, size, WHITE, BC)
def consoles2(k, t):
    console(k, 980, 640, 130, 4, XB_GREEN)
    if t > K('n073', 'PlayStation', -.1): btag(k, 'PLAYSTATION 5', 1760, 500, 28, PS_BLUE)      # over the baked white-fin console
    if t > K('n073', 'Xbox.', -.1): btag(k, 'XBOX', 980, 500, 28, XB_GREEN)
    if t > K('n073', 'PC', -.1):
        p = skia.Path(); p.addRect(skia.Rect(1960, 560, 2160, 770)); k.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(230, 217, 255), Style=skia.Paint.kStroke_Style, StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([16, 10], 0)))
        tag(k, 'PC: NOT YET', 2060, 530, 28, LOSS)
@shot('n073', trans='cut', place='LIVING TV stand', beats=(lambda: K('n073', 'PlayStation'), lambda: K('n073', 'Xbox.'), lambda: K('n073', 'PC')))
def s073(c, t):
    t0 = L0('n073'); view(c, t, LIVING, [(t0, 2.4, 1350, 445), (E('n073'), 1.3, 1500, 520)], lives={'main': lambda k: consoles2(k, t)})
@shot('n074', trans='match', place='LIVING TV checkout', beats=(lambda: K('n074', "Sony's"), lambda: K('n074', 'thirty')))
def s074(c, t):
    t0 = L0('n074'); tv_view(c, t, [(t0, 2.3, 1350, 445), (E('n074'), 2.6, 1350, 445)], scr_store_checkout, t, t > K('n074', 'thirty', -.2))
    stag(c, t, K('n074', "Sony's"), "SONY'S OR MICROSOFT'S STORE", 960, 150, 36, CYAN)
def slice_tag(k, t, t0):
    if t < t0: return
    v = count(t, t0, .8, 24); a = pop(t, t0); k.save(); k.translate(RC[0] + 290, RC[1] + 40); k.scale(a, a); tag(k, f'-${int(round(v))}', 0, 0, 46, LOSS); k.restore()
@shot('n075', trans='dissolve', place='STORE receipt 30% slice', beats=(lambda: K('n075', 'twenty-four'), lambda: K('n075', 'Before')))
def s075(c, t):
    t0 = L0('n075'); rec(c, t, [(t0, 2.4, RX + 40, 470), (E('n075'), 2.6, RX + 50, 460)], slices=(SL_CONSOLE,), extra=lambda k: slice_tag(k, t, K('n075', 'twenty-four')))
    stag(c, t, K('n075', 'Before'), 'BEFORE ROCKSTAR GETS A CENT', 960, 930, 36, LOSS)
def box_insert(k, t, state, w=300, x=960, y=540):
    gta_box(k, x, y, w, 0, state, 'code')
@shot('n076', trans='whip', place='GTA VI box opens', beats=(lambda: K('n076', 'expect.'), lambda: K('n076', 'disc.')))
def s076(c, t):
    t0 = L0('n076'); st = 'open' if t > K('n076', 'disc.', -.5) else 'closed'
    inset(c, lambda k: view(k, t, STORE, [(0, 1.5, 1300, 520)]), lambda k: box_insert(k, t, st, 280 if st == 'open' else 330))
    stag(c, t, K('n076', 'disc.'), 'NO DISC', 1300, 230, 46, LOSS)
@shot('n077', trans='through', place='box code card -> LIVING TV', beats=(lambda: K('n077', 'download'), lambda: K('n077', 'confirmed')))
def s077(c, t):
    t0 = L0('n077'); tm = K('n077', 'download', .5)
    def a(k, t):
        inset(k, lambda kk: view(kk, t, STORE, [(0, 1.5, 1300, 520)]), lambda kk: (box_insert(kk, t, 'open', 280), code_card(kk, 820 - 260 * u(t, K('n077', 'code'), .5), 540, 180)))
    def b(k, t): tv_view(k, t, [(tm, 2.4, 1350, 445), (E('n077'), 2.0, 1350, 445)], scr_code, t - K('n077', 'Rockstar'), 'enter' if t < K('n077', 'Rockstar') else 'download')
    two(c, t, tm, a, b); stag(c, t, K('n077', 'confirmed'), 'ROCKSTAR CONFIRMED IT', 960, 150, 38, CYAN)
@shot('n078', trans='dissolve', place='INVESTOR handout pie', beats=(lambda: K('n078', 'CEO'), lambda: K('n078', 'ninety')))
def s078(c, t):
    t0 = L0('n078')
    inset(c, lambda k: view(k, t, INVESTOR, [(0, 1.2, 1400, 450)]), lambda k: (k.save(), k.translate(960, 540), k.scale(1.35, 1.35), pie_handout(k, 0, 0, 2, .92, lin(t, K('n078', 'ninety', -.5), 1.0)), k.restore()))
    stag(c, t, K('n078', 'CEO'), "TAKE-TWO'S CEO", 960, 130, 38, CYAN)
@shot('n079', trans='cut', place='STORE used bin', beats=(lambda: K('n079', 'used,'), lambda: K('n079', 'nothing')))
def s079(c, t):
    t0 = L0('n079')
    inset(c, lambda k: view(k, t, STORE, [(0, 1.4, 1500, 560)]), lambda k: used_bin(k, 960, 980, 700, lin(t, K('n079', 'once'), 1.0)))
    stag(c, t, K('n079', 'nothing'), 'NO LENDING, TRADING OR RESELLING', 960, 140, 38, LOSS)
@shot('n080', trans='dissolve', place='counter: code cards + ticket', beats=(lambda: K('n080', 'no'), lambda: K('n080', 'already'), lambda: K('n080', 'used.')))
def s080(c, t):
    t0 = L0('n080')
    def props(k):
        if t > K('n080', 'buyers', -.1): code_card(k, 520, 520, 300, 'blank'); wtag(k, t, K('n080', 'no'), 'NO CODE', 520, 300, 34, LOSS)
        if t > K('n080', 'already', -.3): code_card(k, 960, 560, 300, 'redeemed')
        if t > K('n080', 'used.', -.1): support_ticket(k, 1460, 560, 5, closed=False)
    desk_top(c, t, t0, L1('n080') - t0, props, wood=('#5A2E9A', '#2A1252')); stag(c, t, K('n080', 'Some'), 'SOME BUYERS SAID', 960, 120, 38, CYAN)
@shot('n081', trans='cut', place='STORE receipt store slice', beats=(lambda: K('n081', 'store'), lambda: K('n081', 'share.')))
def s081(c, t):
    t0 = L0('n081'); rec(c, t, [(t0, 2.2, RX + 30, 480), (E('n081'), 2.1, RX + 40, 500)], slices=(SL_CONSOLE, SL_STORE), cut=lin(t, K('n081', 'keeps'), 1.0))
    stag(c, t, K('n081', 'store'), 'THE STORE TAKES ITS CUT TOO', 960, 930, 36, LOSS)
def hacker(k, t, p, s1=None, s2=None, s3=None, phone_scr=None, extra=None):
    def live(kk):
        for r_, s in zip(HACK_SCREENS, (s1, s2, s3)):
            if s: screen_in(kk, r_, *s)
        if phone_scr: phone_stand(kk, 1660, 640, 110, lambda c2, r_, tt: phone_scr[0](c2, r_, *phone_scr[1:]), t)
        if extra: extra(kk)
    return view(k, t, HACKER, p, lives={'main': live})
@shot('n082', trans='through', place='HACKER handle', beats=(lambda: K('n082', 'hacker'), lambda: K('n082', 'Cyberleek')))
def s082(c, t):
    t0 = L0('n082'); n = max(0, int((t - K('n082', 'Cyberleek')) * 14))
    hacker(c, t, [(t0, 3.4, 720, 470), (E('n082'), 1.6, 1140, 460)], (scr_handle, t, 'CYBERLEEK', n))
def scr_leaks(c, r_, t, k_full=0.0):
    screen_bg(c, r_, '#0B0614', '#05020A'); x0, y0, x1, y1 = r_; w_, h_ = x1 - x0, y1 - y0; rnd = random.Random(3)
    for i in range(12):
        cx, cy = x0 + w_ * (.12 + (i % 4) * .25), y0 + h_ * (.15 + (i // 4) * .24); c.drawRect(skia.Rect(cx - w_ * .1, cy - h_ * .09, cx + w_ * .1, cy + h_ * .09), P(rnd.choice((VIOLET, PINK, '#3A2458')), a=150))
        txt(c, 'LEAKED', cx, cy + h_ * .03, h_ * .06, LOSS, BC)
    if k_full > 0:
        c.drawRect(skia.Rect(x0 + 10, y1 - h_ * .16, x1 - 10, y1 - 10), P('#3A2458')); c.drawRect(skia.Rect(x0 + 10, y1 - h_ * .16, x0 + 10 + (w_ - 20) * k_full, y1 - 10), P(LOSS))
        txt(c, 'FULL GAME', (x0 + x1) / 2, y1 - h_ * .05, h_ * .08, WHITE, BC)
@shot('n083', trans='cut', place='HACKER leaks', beats=(lambda: K('n083', 'leaked'), lambda: K('n083', 'whole')))
def s083(c, t):
    t0 = L0('n083'); s1 = (scr_leaks, t, lin(t, K('n083', 'whole'), 1.2)) if t > K('n083', 'leaked', -.2) else (scr_handle, t, 'CYBERLEEK')
    hacker(c, t, [(t0, 1.6, 1140, 460), (E('n083'), 2.8, 820, 470)], s1)
    stag(c, t, K('n083', 'months'), 'FOR MONTHS: LEAKED CLIPS', 960, 150, 36, LOSS)
def tray_photo(k):
    k.save(); k.translate(1100, 285); k.rotate(-4); k.drawRect(skia.Rect(-90, -80, 90, 90), P('#FFFFFF')); k.save(); k.translate(0, 0); k.scale(.3, .3); gta_box(k, 0, 0, 260, 0, 'open', 'code'); k.restore()
    k.drawCircle(0, -70, 8, P(LOSS)); k.restore()
def ransom_reveal(c, r_, t, n):
    scr_ransom(c, r_, t); x0, y0, x1, y1 = r_; kk = min((x1 - x0) / 700, (y1 - y0) / 380)
    if n < 2: c.drawRect(skia.Rect(x0 + 40 * kk, y0 + (150 + 70 * n) * kk, x1 - 30 * kk, y0 + 290 * kk), P('#F4F1FA'))
@shot('n084', trans='match', place='HACKER ransom', beats=(lambda: K('n084', 'disc.'), lambda: K('n084', 'apologize.')))
def s084(c, t):
    t0 = L0('n084'); n = (t > K('n084', 'real', -.2)) + (t > K('n084', 'apologize.', -.2))
    hacker(c, t, [(t0, 2.4, 1100, 400), (E('n084'), 2.3, 1100, 390)], None, (ransom_reveal, t, n), None, extra=lambda k: tray_photo(k) if t > K('n084', 'disc.') else None)
@shot('n085', trans='cut', place='HACKER phone crypto', beats=(lambda: K('n085', 'crypto'), lambda: K('n085', 'thirty')))
def s085(c, t):
    t0 = L0('n085'); hacker(c, t, [(t0, 2.0, 1300, 480), (K('n085', 'crypto'), 3.4, 1660, 520), (E('n085'), 3.6, 1660, 510)], phone_scr=(scr_crypto, t, 0.0))
    stag(c, t, K('n085', 'Only'), 'FULL LEAK ONLY IF THE COIN HITS ITS TARGET', 960, 150, 34, YEL)
@shot('n086', trans='dissolve', place='HACKER crypto crash', beats=(lambda: K('n086', 'never'), lambda: K('n086', 'CoinDesk'), lambda: K('n086', 'cashed')))
def s086(c, t):
    t0 = L0('n086'); hacker(c, t, [(t0, 3.6, 1660, 510), (E('n086'), 3.3, 1660, 520)], phone_scr=(scr_crypto, t, lin(t, K('n086', 'never'), 2.4)))
    stag(c, t, K('n086', 'CoinDesk'), 'COINDESK: ON-CHAIN DATA', 960, 150, 36, CYAN)
@shot('n087', trans='whip', place='HACKER download', beats=(lambda: K('n087', 'launch'), lambda: K('n087', 'Xbox')))
def s087(c, t):
    t0 = L0('n087'); hacker(c, t, [(t0, 1.8, 1300, 460), (E('n087'), 2.8, 1480, 470)], None, None, (scr_download, t - K('n087', 'posted'), 'dl'))
    dtag(c, t, K('n087', 'launch'), 'NOV 19, 2026')
@shot('n088', trans='cut', place='HACKER cannot run / malware', beats=(lambda: K('n088', 'Researchers'), lambda: K('n088', 'real.'), lambda: K('n088', 'nobody'), lambda: K('n088', 'fake'), lambda: K('n088', 'passwords')))
def s088(c, t):
    t0 = L0('n088'); st = 'dl' if t < K('n088', 'nobody', -.2) else ('norun' if t < K('n088', 'fake', -.2) else 'malware')
    hacker(c, t, [(t0, 2.8, 1480, 470), (E('n088'), 2.6, 1480, 470)], None, None, (scr_download, 3.0, st))
    stag(c, t, K('n088', 'Researchers'), 'RESEARCHERS: FILES LOOK REAL', 960, 150, 36, CYAN, t1=K('n088', 'fake', -.2))
    stag(c, t, K('n088', 'passwords'), 'FAKE COPIES STOLE PASSWORDS', 960, 150, 36, LOSS)
@shot('n089', trans='flash', place='STORE display callback', beats=(lambda: K('n089', 'comment.'), lambda: K('n089', 'Three')))
def s089(c, t):
    t0 = L0('n089'); v = count_to(t, K('n089', 'Three'), E('n089'), 3_790_000_000)
    view(c, t, STORE, [(t0, 1.6, 1500, 480), (E('n089'), 2.9, 1710, 460)], lives={'main': lambda k: display(k, *REG, money(v), YEL, 'GTA VI SALES', CYAN)})
    stag(c, t, K('n089', "didn't"), 'ROCKSTAR: NO COMMENT', 960, 150, 38, CYAN)
def envelope(k, x, y, s=1.0, lab='TAKE-TWO'):
    k.save(); k.translate(x, y); k.scale(s, s); k.drawRect(skia.Rect(-80, -50, 80, 50), P('#F6F1E4')); k.drawPath(poly([(-80, -50), (0, 10), (80, -50)]), P('#D8CFB8'))
    txt(k, lab, 0, 38, 20, '#1B1030', BC); k.restore()
def drawer(k, open_u, n_env=0):
    """The BUDGET cabinet's second drawer (world x 300-600, y 418-528) sliding out toward the camera, with envelopes inside."""
    if open_u <= 0: return
    dx = 60 * open_u; box(k, 320 - dx * .3, 418 + dx * .4, 580 + dx * .3, 528 + dx, '#9AA0B8', '#6A7088', 6)
    for i in range(n_env): envelope(k, 400 + (i % 3) * 50, 430 + dx * .4 - i * 9, .55, 'TAKE-TWO' if i == n_env - 1 else '')
@shot('n090', trans='cut', place='receipt slices -> BUDGET cabinet', beats=(lambda: K('n090', 'Sony,'), lambda: K('n090', 'Take-Two.'), lambda: K('n090', 'pay')))
def s090(c, t):
    t0 = L0('n090'); tm = K('n090', 'Take-Two.', -.2)
    a = lambda k, t: rec(k, t, [(t0, 2.2, RX + 30, 480), (tm, 2.4, RX + 30, 520)], slices=(SL_CONSOLE, SL_T2, SL_STORE), cut=lin(t, K('n090', 'take'), 1.0))
    def b(k, t):
        tp = K('n090', 'pay'); ue = lin(t, tm, max(1.0, tp - tm))
        view(k, t, BUDGET, [(tm, 2.0, 700, 480), (E('n090'), 2.0, 480, 470)],
             lives={'main': lambda kk: (drawer(kk, u(t, tp - .6, .6), 1 if ue >= 1 else 0), envelope(kk, lerp(1000, 450, ease(ue)), lerp(420, 440, ue), .8) if ue < 1 else None)})
    two(c, t, tm, a, b); stag(c, t, K('n090', 'billion-dollar'), 'PAYING BACK THE BET', 960, 150, 38, YEL)
@shot('n091', trans='dissolve', place='BUDGET drawer overflows', beats=(lambda: K('n091', 'thirty-two'), lambda: K('n091', 'bet'), lambda: K('n091', 'paid')))
def s091(c, t):
    t0 = L0('n091'); view(c, t, BUDGET, [(t0, 2.2, 480, 470), (E('n091'), 2.6, 460, 470)], lives={'main': lambda k: drawer(k, 1.0, 1 + int(9 * lin(t, t0, L1('n091') - t0)))})
    stag(c, t, K('n091', 'thirty-two'), '32.5M SOLD BEFORE LAUNCH', 960, 150, 38, YEL, t1=K('n091', 'bet')); stag(c, t, K('n091', 'bet'), 'THE BILLION-DOLLAR BET', 960, 150, 38, PINK); stag(c, t, K('n091', 'paid'), 'PAID OFF', 960, 930, 40, YEL)
def bars_anim(c, r_, t, k, v):
    screen_bg(c, r_); x0, y0, x1, y1 = r_; vals = ((2024, 5.35), (2025, 5.63), (2026, 6.66), (2027, 8.0)); n = len(vals); bw = (x1 - x0 - 120) / n
    txt(c, 'NET BOOKINGS FORECAST', x0 + 30, y0 + 56, 40, LILAC, BC, 'left'); taketwo_logo(c, x0 + 140, y0 + 120, .55)
    for i, (yr, val) in enumerate(vals):
        bx = x0 + 60 + i * bw; bh = (y1 - y0 - 200) * val / 8.5 * (k if i == 3 else 1)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx + 20, y1 - 70 - bh, bx + bw - 20, y1 - 70), 8, 8), P(YEL if i == 3 else VIOLET)); txt(c, f'FY{str(yr)[2:]}', bx + bw / 2, y1 - 30, 32, LILAC, BC)
        if i == 3 and v: display(c, bx + 10, y1 - 70 - bh - 110, bx + bw - 10, y1 - 70 - bh - 10, money(v), YEL, None, PINK)
@shot('n092', trans='whip', place='INVESTOR screen', beats=(lambda: K('n092', 'May,'), lambda: K('n092', 'expects'), lambda: K('n092', 'eight'), lambda: K('n092', 'mostly')))
def s092(c, t):
    t0 = L0('n092'); v = count_to(t, K('n092', 'eight'), E('n092', 'year,'), 8_000_000_000)
    view(c, t, INVESTOR, [(t0, 1.2, 1400, 420), (E('n092'), 1.55, 1400, 330)], lives={'far': lambda k: screen_in(k, INVESTOR_SCREEN, bars_anim, t, lin(t, K('n092', 'expects'), 1.2), v)})
    dtag(c, t, K('n092', 'May,'), 'MAY 2026'); stag(c, t, K('n092', 'mostly'), 'MOSTLY THANKS TO GTA 6', 960, 150, 36, YEL); stag(c, t, K('n092', 'told'), 'TAKE-TWO FORECAST', 960, 1000 - 70, 36, CYAN)
@shot('n093', trans='dissolve', place='TAKE-TWO TOWER', beats=(lambda: K('n093', 'carrying'),))
def s093(c, t):
    t0 = L0('n093'); view(c, t, TOWER, [(t0, 1.9, 1300, 760), (E('n093'), 1.15, 1300, 520)])
    stag(c, t, K('n093', 'carrying'), 'ONE GAME CARRYING A COMPANY', 960, 150, 38, YEL)

# ================================================================== ENDING - 24 HOURS
ALL_SL = (SL_CONSOLE, SL_T2, SL_STORE)
@shot('n094', trans='flash', place='STORE split receipt', beats=(lambda: K('n094', 'how'), lambda: K('n094', 'day?')))
def s094(c, t):
    t0 = L0('n094'); p = [(t0, 2.1, RX + 20, 480), (E('n094'), 2.5, RX + 20, 480)]
    rec(c, t, p, slices=ALL_SL, extra=lambda k: wtag(k, t, K('n094', 'how'), 'HOW?', PRINT_SLOT[0], 330, 40, PINK))
    chap(c, t, t0, '24 Hours', 'how it really happened', lambda k: rec(k, t, p, slices=ALL_SL), 1.6)
@shot('n095', trans='cut', place='receipt rolls back', beats=(lambda: K('n095', 'really'),))
def s095(c, t):
    t0 = L0('n095'); sh = 1 - .75 * lin(t, t0, L1('n095') - t0 + .2)
    view(c, t, STORE, [(t0, 2.5, RX + 20, 480), (E('n095'), 2.3, RX + 20, 440)], lives={'main': lambda k: receipt(k, RC[0], RC[1], 190, sh, slices=ALL_SL)})
    stag(c, t, K('n095', 'really'), 'NOT REALLY ONE DAY', 960, 930, 40, PINK)
@shot('n096', trans='through', place='BOX_MOUNTAIN callback', beats=(lambda: K('n096', '2013'),))
def s096(c, t):
    t0 = L0('n096'); mountain(c, t, [(t0, 1.6, 1200, 480), (E('n096'), 1.2, 1200, 470)],
                              tagf=lambda kk: wtag(kk, t, K('n096', '2013'), 'A 2013 GAME THAT NEVER STOPPED SELLING', 1200, 222, 30, YEL))
TOP_ROWS = [('GTA VI', '$3.79B / DAY 1', True, '*')] + SCORE_ROWS[:3]
@shot('n097', trans='cut', place='ARENA GTA VI top row', beats=(lambda: K('n097', 'nobody'),))
def s097(c, t):
    t0 = L0('n097'); arena(c, t, [(t0, 1.9, AFX, AFY), (E('n097'), 1.8, AFX, AFY)], 4, TOP_ROWS)
def montage(c, t):
    ts = (K('n098', 'hack,'), K('n098', 'two'), K('n098', 'box'), K('n098', 'thirteen-year'))
    i = sum(t >= x - .15 for x in ts) - 1; i = max(0, i)
    if i == 0: view(c, t, STUDIO, [(0, 1.6, 2350, 450)], lives={'far': lambda k: server_alert(k, t)}); stag(c, t, ts[0], 'A HACK', 960, 930, 40, LOSS)
    elif i == 1: view(c, t, CALENDAR, [(0, 1.15, 1200, 470)], lives={'far': lambda k: calendar_pages(k, t, 3)}); stag(c, t, ts[1], 'TWO DELAYS', 960, 150, 40, PINK)
    elif i == 2: inset(c, lambda k: view(k, t, STORE, [(0, 1.5, 1300, 520)]), lambda k: box_insert(k, t, 'open', 280)); stag(c, t, ts[2], 'NO DISC', 960, 150, 40, LOSS)
    else:
        z_, fx_, fy_ = fit((330, 150, 2230, 850), .9)                   # all four plinths (x 370-2190) + bars + plates in frame
        view(c, t, RELEASE_ROW, [(ts[3], z_, fx_, fy_), (ts[3] + 2.5, z_ * 1.05, fx_ + 40, fy_)], lives={'main': lambda k: gta_box(k, 2060, 561, 100)})
        stag(c, t, ts[3], '13 YEARS', 960, 110, 44, YEL)
@shot('n098', trans='dissolve', place='montage: hack / delays / no disc / 13 years', beats=(lambda: K('n098', 'two'), lambda: K('n098', 'box'), lambda: K('n098', 'thirteen-year')))
def s098(c, t): montage(c, t)
@shot('n099', trans='cut', place='MIAMI_NIGHT all windows', beats=(lambda: K('n099', 'millions'), lambda: K('n099', 'same')))
def s099(c, t):
    t0 = L0('n099')
    view(c, t, MIAMI_NIGHT, [(t0, 1.1, 1500, 520), (E('n099'), 1.25, 2300, 520)],
         lives={'far': lambda k: lit_windows(k, t, K('n099', 'millions'), 1.0, 200, 300, 3500, 470, 590, 21),
                'main': lambda k: lit_windows(k, t, K('n099', 'same'), .6, 140, 60, 3600, 560, 800, 22, col='#9EE8FF', size=14)})
    stag(c, t, K('n099', 'midnight.'), 'MIDNIGHT', 960, 150, 40, PINK)
@shot('n100', trans='through', place='STORE printer (typed card)', beats=(lambda: K('n100', 'receipt'),))
def s100(c, t):
    t0 = L0('n100'); b = lambda k: view(k, t, STORE, [(0, 2.6, RX, 520)], lives={'main': lambda kk: receipt_printing(kk, PRINT_SLOT[0], PRINT_SLOT[1], 190, lin(t, t0, 2.4))})
    b(c); typed(c, t, t0, ['ONE RECEIPT AT A TIME.'], behind=b, hi=('ONE RECEIPT AT A TIME.',))
def climb(c, t, t0, d):
    k = lin(t, t0, d); p = skia.Path(); pts = [(200 + i * 26, 980 - 640 * (i / 60) ** 1.6 * (1 + 1.2 * k)) for i in range(61)]
    p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; neon_path(c, p, YEL, 7)
@shot('n101', trans='cut', place='display + sales line climbing', beats=(lambda: K('n101', 'clue,'), lambda: K('n101', 'smallest')))
def s101(c, t):
    t0 = L0('n101')
    def fn(k):
        climb(k, t, K('n101', 'clue,'), E('n101') - K('n101', 'clue,'))
        display(k, 560, 380, 1360, 640, '$3,790,000,000', YEL, 'DAY ONE', CYAN)
        if t > K('n101', 'smallest'): tag(k, 'THE SMALLEST NUMBER IT WILL EVER POST', 960, 740, 38, PINK)
    inset(c, lambda k: view(k, t, STORE, [(0, 1.4, 1500, 500)]), fn)
