"""Chapter 5 "Paid in Stock" + ending (n055-n078) in the LOCKED flat 2.5D style. 236.0 s (chapter page) -> 361.3 s (end of the end screen).
Same rules as flat_ch1-3 (FIXES 66-70): window views clipped to the glass, chapter pages = next place blurred, round red stamps,
camera kept inside each picture (cam), grounded characters, furniture that hides a character drawn AFTER the character, no tags on
generic roles, nothing violent shown, every number sits on its object (TV screen, contract, sign, plate).

Research checklists (CLAUDE.md 3f):
 boardroom  dark-wood panelled room, dusk window onto a city, company plaque, long table (front layer, hides legs), papers on the table.
 lobby      the HERO bank lobby (flat_trial_bank30 layers) with the wall TV = "richest people" ranking; the TV comes back changed.
 tower      night city, a tall office tower, a crane hoisting a company sign (Twitter blue #1D9BF0, rough bird drawn fresh, rule 3b).
 court      wood-panelled courtroom: raised bench with the judge behind it (front layer), gavel, flag, foreground table with the contract.
 hall       shareholder meeting: dark stage, big screen, rows of faceless people raising voting cards.
 nasdaq     glass tower + round LED screen at street level, bell, confetti (June 2026 listing day).
 dinner     close-up dinner table: cloth, plate, fork + knife, dusk window.
 stairs     the school stairs from Chapter 1 (callback), the bag at the bottom step.
   cd .claude/skills/documentary-animator && python ../../../videos/elon-trillionaire/flat_ch4.py [still SECONDS ...]"""
import sys, math, random, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import skia
from flat25 import *                                           # noqa: F401,F403
from flat25 import _rgb, _rgba
from engine.actor import Actor
from engine.core import ORANGE
from engine import widgets, paper as PP, kit
import props_elon as PE
import flat_ch2 as C2
import flat_ch3 as C3
import flat_ch1 as C1
from flat_ch2 import inset, BANK, B, money
from flat_ch3 import rocket, smoke, flash, PAD, PW, PX

CH5 = TIM['chapters'][4]
T_START, T_VID = round(CH5['t1'] - .1, 2), TIM['dur']
T_OUTRO, T_ES, T_END = TIM['outro'][0], TIM['endscreen'][0], TIM['endscreen'][1]
LIDS = ['n%03d' % i for i in range(55, 79)]
CAPS = make_caps(LIDS)
L = {lid: TIM['lines'][lid]['t0'] for lid in LIDS}
w, we = wt, wend
C = dict(salary=w('n055', 'salary.'), y2018=w('n056', '2018,'), deal=w('n056', 'deal'), onlystock=w('n056', 'Only'), grows=w('n056', 'grows'),
         jan=w('n057', 'January'), passes=w('n057', 'passes'), richest=w('n057', 'Richest'),
         owns=w('n058', 'owns'), helped=w('n059', 'helped.'),
         y2022=w('n060', '2022,'), buys=w('n060', 'buys'), fortyfour=w('n060', 'forty-four'), dollars60=we('n060', 'dollars.'),
         sold=w('n061', 'sold'), billions=w('n062', 'Billions'), drops=w('n063', 'drops.'), loses=w('n063', 'loses'),
         cancels=w('n064', 'cancels'), nov25=w('n065', 'November'), approve=w('n065', 'approve'), trillion=w('n065', 'trillion'), targets=w('n065', 'targets.'),
         court=w('n066', 'Supreme'), back=w('n066', 'back.'), hundred=w('n066', 'hundred'), billion66=we('n066', 'billion.'),
         rockets=w('n067', 'rockets.'), jump=w('n067', 'jump'),
         june=w('n068', 'June'), spacex=w('n068', 'SpaceX'), public=w('n068', 'public.'), biggest=w('n068', 'biggest'),
         owns69=w('n069', 'owns'), fortytwo=w('n069', 'forty-two'), percent=we('n069', 'percent.'), paper=w('n069', 'paper,'), first=w('n069', 'first'), trill=we('n069', 'trillionaire.'),
         spend=w('n070', 'spend'), sells=w('n071', 'sells.'),
         cash=w('n072', 'cash.'), stock=w('n072', 'stock.'), moves=w('n072', 'moves.'),
         nov5=w('n073', 'November'), tumble=w('n073', 'tumble'), loses73=w('n073', 'loses'), eighty=w('n073', 'eighty'), day=we('n073', 'day.'),
         twothirty=w('n074', 'thirty'), america=we('n074', 'America.'), gone=w('n074', 'Gone'), dinner=w('n074', 'dinner.'),
         today=w('n075', 'Today,'), e87=w('n075', 'eighty-seven'), dollars75=we('n075', 'dollars.'), half=w('n075', 'half'), trill75=we('n075', 'trillion.'),
         kid=w('n076', 'kid'), stairs=w('n076', 'stairs'), more=w('n076', 'more'), lived=we('n076', 'lived.'),
         same=w('n077', 'same'), allin=w('n077', 'All'), market=we('n078', 'market.'))

def kf(keys, t):                                                   # eased piecewise value
    if t <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if t < b: return lerp(va, vb, ease((t - a) / (b - a)))
    return keys[-1][1]

# ================================================================== the hero TV: richest people ranking (comes back changed every time)
MUSK_V = [(236, .44), (250.4, .50), (252.2, .80), (266.4, .80), (267.8, .46), (297, .62), (302.4, .62), (303.2, .99), (314.0, .99), (315.0, .98), (318.4, .88), (324.6, .88)]
OTH = {'BEZOS': [(236, .70), (250.4, .70), (262, .70), (266.4, .52), (324.6, .52), (328, .30)], 'ARNAULT': [(236, .58), (324.6, .58), (328, .36)], 'ELLISON': [(236, .40), (324.6, .40), (328, .24)]}
def tv_dim(t, name):                                               # n077: every row goes dark except MUSK
    d = {'ELLISON': C['same'] + .5, 'ARNAULT': C['same'] + 1.1, 'BEZOS': C['allin'] - .2}
    return 1 - .86 * ease((t - d[name]) / .5) if name in d else 1.0
def rank_tv(c, t):
    c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), P('#0B1230'))
    wob = 0
    if C['stock'] + .6 < t < C['nov5'] - .1: wob = 1.0                                  # "stock moves"
    if C['tumble'] - .2 < t < C['day'] + .3: wob = 1.3
    if wob: c.translate(960, 540); c.rotate(1.3 * wob * math.sin(t * 17) * (1 if t > C['tumble'] - .2 else ease((t - C['stock'] - .6) / 1.5))); c.translate(-960, -540)
    grad(c, skia.Rect(0, 0, W, 150), '#1C2A5A', '#14213D'); txt(c, 'RICHEST PEOPLE ON EARTH', 960, 100, 70, WHITE, AL)
    c.drawRect(skia.Rect(0, 146, W, 154), P(GOLD))
    vals = {'MUSK': kf(MUSK_V, t)}; vals.update({k: kf(v, t) for k, v in OTH.items()})
    pie = ease((t - C['fortytwo'] + .2) / .4) * (1 - ease((t - L['n070'] + .05) / .4))
    for nm, v in vals.items():
        rank = sum(clamp((vals[o] - v) / .05 + .5) for o in vals if o != nm)
        y = 215 + rank * 200; al = tv_dim(t, nm) if nm != 'MUSK' else 1.0
        c.saveLayerAlpha(None, int(255 * al * (1 - pie)))
        col = GOLD if nm == 'MUSK' else '#6F83B5'
        txt(c, nm, 70, y + 84, 54, WHITE if nm != 'MUSK' else GOLD, BC, align='left')
        x1 = 430 + 1380 * v; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(430, y, x1, y + 118), 16, 16), P(col))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(430, y, x1, y + 40), 16, 16), P(WHITE, a=40))
        if rank < .5: c.drawCircle(x1 - 62, y + 59, 44, P(NAVY)); txt(c, '#1', x1 - 62, y + 78, 52, GOLD, AL)
        if nm == 'MUSK':
            if t > C['e87'] and t < L['n076'] + 1.5:
                a = pop(t, C['e87']); c.save(); c.translate(x1 - 330, y + 82); c.scale(a, a); txt(c, '$887B', 0, 0, 62, NAVY, AL); c.restore()
            if C['loses73'] - .1 < t < C['day'] + 4.5:
                a = pop(t, C['loses73'] - .1); c.save(); c.translate(x1 - 310, y + 150 + 18 * 0); c.scale(a, a)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-260, -56, 260, 36), 18, 18), P('#05070F', a=230)); txt(c, '-$79.7B', 0, 14, 82, ORANGE, AL); c.restore()
        c.restore()
    if t > C['half'] - .3 and t < L['n076']:                                             # the gap to number two
        a = ease((t - C['half'] + .3) / .4); ya = 215 + 200 * 1 + 59
        x2 = 430 + 1380 * kf(OTH['ARNAULT'], t); x1 = 430 + 1380 * vals['MUSK']; c.saveLayerAlpha(None, int(255 * a))
        c.drawLine(x2, ya + 70, x1, ya + 70, P(GOLD, stroke=8)); c.drawLine(x2, ya + 50, x2, ya + 90, P(GOLD, stroke=8)); c.drawLine(x1, ya + 50, x1, ya + 90, P(GOLD, stroke=8))
        txt(c, 'MORE THAN HALF A TRILLION AHEAD', (x1 + x2) / 2, ya + 150, 52, WHITE, BC); c.restore()
    if pie > 0:                                                                          # n069: 42% of SpaceX = the first trillionaire
        c.saveLayerAlpha(None, int(255 * pie)); grad(c, skia.Rect(0, 154, W, H), '#14213D', '#0B1230')
        cx, cy, r = 520, 620, 270; c.drawCircle(cx, cy, r, P('#2A3A6A')); frac = .42 * ease((t - C['fortytwo']) / .8)
        c.drawArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -90, 360 * frac, True, P(GOLD)); c.drawCircle(cx, cy, r, P(WHITE, stroke=6, a=90))
        txt(c, '42%', cx + 130, cy - 40, 84, NAVY, AL) if frac > .3 else None; txt(c, 'OF SPACEX', cx, cy + r + 80, 52, WHITE, BC)
        v = lerp(6.2e11, 1e12, ease((t - C['paper']) / (C['trill'] - C['paper'] - .1))) if t > C['paper'] else 0
        if v:
            txt(c, 'HIS STAKE ON PAPER', 1320, 400, 52, SOFT, BC); txt(c, money(v), 1320, 520, 82, GOLD, AL)
            if t > C['first']: a2 = pop(t, C['first']); c.save(); c.translate(1320, 650); c.scale(a2, a2); txt(c, 'FIRST TRILLIONAIRE', 0, 0, 64, WHITE, AL); c.restore()
        c.restore()
    if t > C['spend'] and t < L['n073']: pass
    if t > C['trill'] + 3.0 and False: pass
    if t > C['market'] - 3.0:                                                           # last flicker between the two numbers
        k = int(t * 7) % 2; txt(c, '$887,000,000,000' if k else '$1,000,000,000,000', 960, 1040, 56, GOLD, AL, a=200)
        if int(t * 13) % 5 == 0: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', a=70))
def tvwrap(k, t): inset(k, B.TV, rank_tv, t)

SV4 = Actor('saver', 640, 1000, .8, face=.5, light=1, motion=True, mouth='flat', brow=.05)
TL4 = Actor('clerk', 850, 812, .72, face=-.3, light=1, motion=True, mouth='flat')
BK4 = Actor('banker', 1140, 806, .68, face=-.3, light=1, motion=True, mouth='flat')
MS4 = Actor('musk', 520, 1000, .8, face=.5, light=1, motion=True, mouth='flat', brow=.1)
SV4.pose(0, ('down', 'down')); SV4.look_at(0, 960, .4); SV4.pose(C['owns'] - .2, ('point', 'down')); SV4.pose(L['n059'] - .1, ('hold', 'down')); SV4.look_at(L['n059'], 850, .4)
TL4.pose(0, ('down', 'down')); TL4.pose(L['n059'] - .1, ('present', 'down')); TL4.look_at(L['n059'] - .3, 640, .4)
BK4.pose(0, ('down', 'down')); BK4.pose(C['spend'] + .5, ('count', 'down')); BK4.look_at(C['spend'] + .3, 520, .4)
MS4.pose(0, ('down', 'down')); MS4.pose(C['spend'] - .4, ('present', 'down')); MS4.pose(C['sells'] + .4, ('down', 'push'))
talk(SV4, 'n058'); talk(TL4, 'n059'); talk(BK4, 'n071'); talk(MS4, 'n070')
def lobby(c, t, path, who=(), who_front=()):
    z, fx, fy = cam(path, t, W)
    BANK.layer(c, 'far', z, fx, fy, live=lambda k: tvwrap(k, t)); vignette(c, *to_screen(*B.SUBJECT, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: [a.draw(k, t) for a in who])
    BANK.layer(c, 'near', z, fx, fy)
    in_world(c, z, fx, fy, 1.12, lambda k: [a.draw(k, t) for a in who_front])
    BANK.layer(c, 'fore', z, fx, fy)
P_LB1 = [(L['n057'] - .3, 1.3, 960, 520), (C['jan'] + 1.2, 2.0, 960, 330), (C['passes'] + .6, 2.1, 960, 320), (C['richest'], 1.6, 960, 400), (L['n058'] - .1, 1.45, 800, 600), (L['n059'] + .4, 1.6, 880, 600)]
def s_lobby1(c, t): lobby(c, t, P_LB1, [TL4, BK4], [SV4])
P_LB2 = [(L['n063'] - .3, 1.5, 960, 420), (C['drops'] - .1, 2.1, 960, 320), (L['n064'] - .1, 1.7, 960, 360)]
def s_lobby2(c, t): lobby(c, t, P_LB2)
P_LB3 = [(L['n069'] - .3, 1.5, 960, 400), (C['fortytwo'], 1.9, 960, 320), (C['trill'], 1.9, 960, 320), (L['n070'] + .1, 1.3, 900, 520)]
def s_lobby3(c, t): lobby(c, t, P_LB3)
P_LB4 = [(L['n070'] - .3, 1.25, 800, 600), (C['sells'], 1.7, 760, 640), (L['n072'] - .1, 1.7, 800, 620)]
def s_lobby4(c, t): lobby(c, t, P_LB4, [TL4, BK4], [MS4])
P_LB5 = [(L['n073'] - .3, 1.6, 960, 420), (C['loses73'] - .3, 2.1, 960, 340), (C['day'] + 1.5, 1.9, 960, 360), (L['n074'] - .1, 1.8, 960, 380)]
def s_lobby5(c, t): lobby(c, t, P_LB5)
P_LB6 = [(L['n075'] - .3, 1.7, 960, 420), (C['e87'], 2.05, 960, 330), (C['half'] - .2, 1.7, 960, 400), (L['n076'] - .1, 1.6, 960, 420)]
def s_lobby6(c, t): lobby(c, t, P_LB6)
P_LB7 = [(L['n077'] - .3, 1.5, 960, 420), (C['same'], 1.8, 960, 380), (C['allin'] + .4, 2.2, 960, 330), (C['market'] - 1.0, 2.3, 960, 320), (T_ES - .1, 2.4, 960, 320)]
def s_lobby7(c, t): lobby(c, t, P_LB7)

# ================================================================== BOARDROOM (n055-n056, n061-n062)
PYW = 2400
def tesla_mark(c, x, y, s, col='#E82127'):                      # rough Tesla "T" (rule 3b): a curved top bar + stem
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(skia.Path().moveTo(-120, -50).quadTo(0, -90, 120, -50).lineTo(100, -28).quadTo(0, -60, -100, -28).close(), P(col))
    c.drawPath(skia.Path().moveTo(-18, -40).lineTo(18, -40).lineTo(14, 100).lineTo(0, 118).lineTo(-14, 100).close(), P(col)); c.restore()
def pay_main(c):
    grad(c, skia.Rect(0, 0, PYW, H), '#22325F', '#121C3E')
    for x in range(0, PYW, 200): c.drawRect(skia.Rect(x, 60, x + 5, 880), P('#000000', a=40)); c.drawRect(skia.Rect(x + 5, 60, x + 8, 880), P(WHITE, a=14))
    c.drawRect(skia.Rect(0, 0, PYW, 60), P('#0B1230')); c.drawRect(skia.Rect(0, 56, PYW, 66), P('#C9A45C'))
    win = (260, 170, 800, 640)
    def view(k):
        grad(k, skia.Rect(*win), '#2A3F7A', '#F2A65A')
        for x, h in ((280, 220), (350, 330), (440, 170), (510, 360), (610, 240), (700, 300)):
            k.drawRect(skia.Rect(x, 640 - h, x + 66, 640), P('#14213D'))
            for yy in range(int(640 - h) + 16, 630, 34): k.drawRect(skia.Rect(x + 12, yy, x + 24, yy + 14), P('#FFD58A', a=200)); k.drawRect(skia.Rect(x + 40, yy, x + 52, yy + 14), P('#FFD58A', a=140))
    window_view(c, win, view)
    c.drawRect(skia.Rect(*win), P('#E8ECF4', stroke=14)); c.drawLine(530, 170, 530, 640, P('#E8ECF4', stroke=8)); c.drawLine(260, 405, 800, 405, P('#E8ECF4', stroke=8))
    c.drawRect(skia.Rect(240, 640, 820, 664), P('#C9D3EA'))
    drop(c, 1500, 180, 1960, 480, 10, 110, 12, 6, 10); box(c, 1500, 180, 1960, 480, '#FFFFFF', '#E6EAF2', 10); tesla_mark(c, 1730, 300, 1.0); txt(c, 'TESLA', 1730, 440, 74, '#E82127', AL)
    box(c, 0, 880, PYW, H, '#5A3F2A', '#3A281A'); c.drawRect(skia.Rect(0, 876, PYW, 884), P('#C9A45C', a=120))
    for x in (1050, 1130):                                                                 # a lamp and a plant behind the table
        pass
    c.drawRect(skia.Rect(2080, 640, 2100, 880), P('#3A281A')); glow(c, 2090, 600, 150, '#FFD58A', 120); c.drawPath(poly([(2030, 640), (2150, 640), (2120, 560), (2060, 560)]), P('#FFE9B0'))
def pay_front(c):
    drop(c, 0, 880, PYW, H + 40, 0, 120, 16, 0, -6)
    box(c, 0, 880, PYW, H, '#8A5A34', '#5A3A20'); c.drawRect(skia.Rect(0, 876, PYW, 892), P('#C99860'))
    for x in range(0, PYW, 140): c.drawLine(x, 892, x + 60, H, P('#6A4326', stroke=3, a=120))
PAY = Place('boardroom', {'main': (1.0, pay_main, PYW), 'front': (1.12, pay_front, PYW)})
E5 = Actor('musk', 960, 1010, .8, face=.25, light=1, motion=True, mouth='flat', brow=.1)
E5.pose(0, ('down', 'down')); E5.pose(C['salary'] - .8, ('present', 'present')); E5.pose(C['onlystock'] - .2, ('present', 'down')); E5.pose(C['grows'], ('down', 'down'))
E5.expression(C['salary'] - .5, mouth='flat', brow=.2); talk(E5, 'n055')
def tesla_cert(c, s=1.0):
    c.save(); c.scale(s, s); PP.card(c, 0, 0, 300, 200, 0, '#FBF6E8', '#F3EAD2', r=4)
    c.drawRect(skia.Rect(0, 0, 300, 44), P('#E82127')); PP.T(c, 'TESLA, INC.', 150, 34, 28, '#FFFFFF', PP.F_TITLE, 'center'); PP.T(c, 'SHARES', 150, 112, 36, PP.INK, PP.F_TITLE, 'center')
    c.drawRect(skia.Rect(30, 150, 270, 154), P(PP.INK, a=120)); c.restore(); c.restore()
def pay_props(c, t):
    # payroll stub (n055): slides in on "salary" and sits on the table; the contract (n056) replaces it
    u = ease((t - C['salary'] + 1.5) / .5); out = ease((t - L['n056'] + .1) / .4)
    if 0 < u and out < 1:
        c.save(); c.translate(lerp(2400, 1500, u) + 900 * out, 930); c.scale(.6, .6); PE.payroll_stub(c, 0, 0, -2); c.restore()
    u2 = ease((t - L['n056'] + .1) / .5)
    if u2 > 0:
        c.save(); c.translate(lerp(2300, 1500, u2), 850); c.scale(.5, .5); PE.pay_contract(c, 0, 0, 2, 'blank')
        k = pop(t, C['onlystock'] + .15, .2)
        if k > 0: c.save(); c.translate(-280 + 64, -350 + 198 + 0); c.scale(k, k); PE.tick(c, -20, -20, 40); c.restore()
        c.restore()
        if t > C['onlystock'] - .5 and t < C['onlystock'] + .9:                                                 # the pen that ticks the first box
            pu = ease((t - C['onlystock'] + .5) / .6); c.save(); c.translate(1500 - 175 + 40 * (1 - pu) + 20, 850 - 175 + 20 + 90 * (1 - pu)); c.rotate(-35)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(0, -7, 120, 7), 6, 6), P('#14213D')); c.drawRect(skia.Rect(0, -7, 14, 7), P(GOLD)); c.restore()
P_PAY = [(T_START, 1.2, 1250, 640), (C['salary'] - .6, 1.3, 1250, 680), (C['salary'] + .4, 1.5, 1300, 740), (L['n056'] + .2, 1.5, 1330, 700), (C['onlystock'] + .9, 1.55, 1340, 720), (L['n057'] - .2, 1.3, 1300, 680)]
def s_pay(c, t):
    z, fx, fy = cam(P_PAY, t, PYW)
    PAY.layer(c, 'main', z, fx, fy); vignette(c, *to_screen(1300, 700, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: E5.draw(k, t))
    PAY.layer(c, 'front', z, fx, fy, live=lambda k: pay_props(k, t))
def s_pay_behind(c, t): s_pay(c, T_START + .3)                   # the chapter page's blurred background (also used by flat_ch3.card_ch5)
# n061-n062: the sale of Tesla stock, boxes of certificates on the table, two people talk
SV5 = Actor('saver', 1280, 1010, .8, face=.45, light=1, motion=True, mouth='flat', brow=.2); BK5 = Actor('banker', 1820, 1010, .8, face=-.45, light=1, motion=True, mouth='flat')
SV5.pose(0, ('down', 'down')); SV5.pose(L['n061'] + .2, ('present', 'down')); BK5.pose(0, ('down', 'down')); BK5.pose(C['billions'] - .1, ('present', 'push')); talk(SV5, 'n061'); talk(BK5, 'n062')
SV5.look_at(0, 1560, .3); BK5.look_at(0, 1560, .3)
def sale_props(c, t):
    bx, by = 1560, 905
    c.save(); c.translate(bx, by); drop(c, -150, -170, 150, 0, 6, 100, 10, 6, 10); box(c, -150, -170, 150, 0, '#B98550', '#8A6038', 6); c.drawRect(skia.Rect(-150, -170, 150, -150), P('#A06E3C'))
    c.drawRect(skia.Rect(-70, -120, 70, -50), P('#FFFFFF')); tesla_mark(c, 0, -92, .22); c.restore()
    n = 0
    for i in range(9):
        t0 = C['sold'] + i * .14 if i < 4 else C['billions'] + (i - 4) * .22
        u = (t - t0) / 1.1
        if 0 < u < 1:
            rnd = random.Random(i); dx = (-1 if i % 2 else 1) * (200 + 90 * u * rnd.uniform(.6, 1.4))
            c.save(); c.translate(bx + dx * ease(u) * .9, by - 200 - 160 * math.sin(math.pi * u) + 260 * u * u); c.rotate(rnd.uniform(-30, 30) + 160 * u); c.saveLayerAlpha(None, int(255 * (1 - clamp((u - .7) / .3))))
            tesla_cert(c, .5); c.restore(); c.restore()
P_SALE = [(L['n061'] - .3, 1.3, 1500, 700), (C['sold'], 1.7, 1520, 700), (C['billions'], 1.5, 1560, 700), (L['n063'] - .1, 1.4, 1560, 700)]
def s_sale(c, t):
    z, fx, fy = cam(P_SALE, t, PYW)
    PAY.layer(c, 'main', z, fx, fy); vignette(c, *to_screen(1560, 700, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: (SV5.draw(k, t), BK5.draw(k, t)))
    PAY.layer(c, 'front', z, fx, fy, live=lambda k: sale_props(k, t))

# ================================================================== TOWER (n060): Twitter sign hoisted
TWW = 2400
def tw_sky(c):
    grad(c, skia.Rect(0, 0, TWW, H), '#0B1230', '#3A2E6E')
    rnd = random.Random(7)
    for _ in range(40): c.drawCircle(rnd.uniform(0, TWW), rnd.uniform(0, 500), rnd.uniform(1, 2.4), P(WHITE, a=int(rnd.uniform(60, 160))))
    c.drawCircle(300, 200, 70, P('#F4EBD0')); glow(c, 300, 200, 260, '#FFD58A', 70)
def tw_main(c):
    rnd = random.Random(11)
    for x in range(0, TWW, 120):                                                         # far skyline
        h = rnd.uniform(260, 520); c.drawRect(skia.Rect(x, 900 - h, x + 110, 900), P('#1B2450'))
        for yy in range(int(900 - h) + 20, 880, 40):
            for xx in (x + 18, x + 52, x + 84):
                if rnd.random() < .45: c.drawRect(skia.Rect(xx, yy, xx + 14, yy + 18), P('#FFD58A', a=180))
    gpath(c, skia.Path().addRect(skia.Rect(940, 180, 1500, 900)), '#2E3770', '#1C2450')    # the tower
    for yy in range(210, 880, 52):
        for xx in range(970, 1480, 50): c.drawRect(skia.Rect(xx, yy, xx + 30, yy + 28), P('#FFD58A' if rnd.random() < .55 else '#3B4688', a=210))
    c.drawRect(skia.Rect(930, 170, 1510, 190), P('#4A5590')); c.drawRect(skia.Rect(1190, 90, 1250, 170), P('#4A5590'))
    c.drawLine(1220, 90, 1220, 20, P('#AEB8D8', stroke=4)); glow(c, 1220, 20, 40, '#FF4040', 160)
    c.drawRect(skia.Rect(1700, 880, 1710, 120), P('#8E3E2C'))                              # crane mast (right), arm over the tower
    c.drawRect(skia.Rect(1000, 120, 1720, 134), P('#B24A30')); c.drawRect(skia.Rect(1680, 90, 1760, 130), P('#8E3E2C'))
    for gx in range(1000, 1700, 70): c.drawLine(gx, 134, gx + 35, 160, P('#8E3E2C', stroke=3)); c.drawLine(gx + 35, 160, gx + 70, 134, P('#8E3E2C', stroke=3))
    box(c, 0, 900, TWW, H, '#2A2F4A', '#14182E'); c.drawRect(skia.Rect(0, 896, TWW, 906), P('#4A5590', a=140))
    for x in range(40, TWW, 220): c.drawRect(skia.Rect(x, 990, x + 110, 1000), P('#E8C040', a=120))
TOWER = Place('tower', {'sky': (.5, tw_sky, TWW), 'main': (1.0, tw_main, TWW)})
def bird(c, x, y, s, col):                                                             # rough Twitter bird (drawn fresh, simplified)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect(-60, -20, 40, 50), P(col)); c.drawCircle(30, -34, 28, P(col)); c.drawPath(poly([(52, -40), (88, -28), (52, -22)]), P('#FFB020'))
    c.drawPath(poly([(-60, 6), (-130, -30), (-70, -4)]), P(col)); c.drawPath(skia.Path().moveTo(-30, 0).quadTo(-20, -60, 20, -50).quadTo(-10, -20, -10, 10).close(), P(WHITE, a=80))
    c.drawCircle(38, -38, 5, P(WHITE)); c.restore()
def tw_live(c, t):
    u = ease((t - L['n060'] + .1) / (C['fortyfour'] + .6 - L['n060'] + .1)); sx = 1220; sy = lerp(880, 330, u)
    c.drawLine(sx - 150, 134, sx - 150, sy - 120, P('#2A2F4A', stroke=5)); c.drawLine(sx + 150, 134, sx + 150, sy - 120, P('#2A2F4A', stroke=5))
    c.save(); c.translate(sx, sy); c.rotate(2.5 * math.sin(t * 3) * (1 - u * .8))
    drop(c, -230, -130, 230, 130, 14, 130, 14, 8, 12); box(c, -230, -130, 230, 130, '#1D9BF0', '#1478C0', 14); c.drawRect(skia.Rect(-230, -130, 230, -100), P(WHITE, a=40))
    bird(c, -150, -4, .9, WHITE); txt(c, 'twitter', 90, 22, 70, WHITE, AL); c.restore()
    v = 4.4e10 * ease((t - C['fortyfour']) / (C['dollars60'] - C['fortyfour'] - .4)) if t > C['fortyfour'] else 0
    if t > C['buys'] and u > .2:
        a = pop(t, C['buys'], .3); c.save(); c.translate(sx, sy + 215); c.scale(a, a); c.drawLine(-120, -85, -120, -62, P('#2A2F4A', stroke=4)); c.drawLine(120, -85, 120, -62, P('#2A2F4A', stroke=4))
        PP.card(c, 0, 0, 560, 130, -1, '#FFFFFF', '#F4F4F2'); PP.T(c, 'BOUGHT FOR', 280, 40, 26, PP.GREY, PP.F_LABEL, 'center'); PP.T(c, money(v), 280, 104, 62, PP.INK, PP.F_TITLE, 'center'); c.restore(); c.restore()
P_TW = [(L['n060'] - .3, 1.15, 1220, 720), (C['buys'], 1.3, 1220, 620), (C['fortyfour'], 1.6, 1220, 470), (C['dollars60'] - .3, 1.5, 1220, 450), (L['n061'] + .1, 1.4, 1220, 440)]
def s_tower(c, t):
    z, fx, fy = cam(P_TW, t, TWW)
    TOWER.layer(c, 'sky', z, fx, fy); TOWER.layer(c, 'main', z, fx, fy, live=lambda k: tw_live(k, t)); vignette(c, *to_screen(1220, 450, z, fx, fy))

# ================================================================== COURT (n064, n066)
CTW = 2400
def ct_main(c):
    grad(c, skia.Rect(0, 0, CTW, H), '#6A4326', '#3E2814')
    for x in range(0, CTW, 150): c.drawRect(skia.Rect(x, 60, x + 140, 860), P('#7A4F2E', a=120)); c.drawRect(skia.Rect(x, 60, x + 6, 860), P('#000000', a=60))
    c.drawRect(skia.Rect(0, 0, CTW, 60), P('#2A1A0C')); c.drawRect(skia.Rect(0, 56, CTW, 66), P('#C9A45C'))
    c.drawCircle(1200, 250, 110, P('#C9A45C')); c.drawCircle(1200, 250, 90, P('#14213D'))                                    # court seal
    for i in range(10): a = math.radians(i * 36 - 90); star(c, 1200 + 62 * math.cos(a), 250 + 62 * math.sin(a), 11, '#FFFFFF', 220, .5)
    for fx0, d in ((780, -1), (1620, 1)):                                                                                     # flags
        c.drawLine(fx0, 880, fx0, 150, P('#C9A45C', stroke=8)); c.drawPath(poly([(fx0, 190), (fx0 + d * 170, 200), (fx0 + d * 160, 320), (fx0, 310)]), P('#1F3A7A'))
        for k in range(3): c.drawRect(skia.Rect(min(fx0, fx0 + d * 160), 215 + k * 40, max(fx0, fx0 + d * 165), 235 + k * 40), P('#FFFFFF', a=190))
    box(c, 0, 880, CTW, H, '#4A3320', '#2A1C10')
def ct_front(c):
    box(c, 880, 640, 1520, 900, '#8A5A34', '#5A3A20', 6); c.drawRect(skia.Rect(860, 626, 1540, 650), P('#C99860'))            # the bench front (hides the judge's legs)
    for x in range(900, 1500, 80): c.drawRect(skia.Rect(x, 670, x + 60, 880), P('#000000', a=40), )
    drop(c, 0, 700, CTW, H + 40, 0, 130, 16, 0, -6); box(c, 0, 700, CTW, H, '#9A6A3C', '#6A4326'); c.drawRect(skia.Rect(0, 696, CTW, 712), P('#D4A870'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1040, 604, 1100, 628), 5, 5), P('#5A3A20')); c.drawRect(skia.Rect(1060, 560, 1080, 606), P('#8A5A34'))             # gavel block + handle
CTP = Place('court', {'main': (1.0, ct_main, CTW), 'front': (1.1, ct_front, CTW)})
JD = Actor('judge', 1200, 880, .78, face=0, light=1, motion=True, mouth='flat', brow=.1)
JD.pose(0, ('down', 'down')); JD.pose(C['cancels'] - .5, ('hold', 'down')); JD.pose(C['cancels'], ('point', 'down')); JD.pose(C['cancels'] + .6, ('down', 'down'))
JD.pose(C['court'] - .3, ('hold', 'down')); JD.pose(C['back'] - .3, ('present', 'down')); JD.expression(C['back'], mouth='smile', brow=-.1)
def court_props(c, t, restored):
    cx, cy = 1200, 870
    c.save(); c.translate(cx, cy); c.scale(.5, .5); PE.pay_contract(c, 0, 0, -2, 'blank'); c.restore()
    if not restored:
        u = clamp((t - C['cancels']) / .22)
        if u > 0:
            s = 1.5 - .5 * ease(u); c.save(); c.translate(cx + 20, cy - 20); c.scale(s * .5, s * .5); c.saveLayerAlpha(None, int(255 * min(1, u * 1.5)))
            PP.round_stamp(c, 'PAY DEAL 2018', 'CANCELED', 0, 0, r=170, rot=-14); c.restore(); c.restore()
    else:
        u = clamp((t - C['back'] + .15) / .22)
        if u > 0:
            s = 1.5 - .5 * ease(u); c.save(); c.translate(cx + 20, cy - 20); c.scale(s * .5, s * .5); c.saveLayerAlpha(None, int(255 * min(1, u * 1.5)))
            PP.round_stamp(c, 'PAY DEAL 2018', 'RESTORED', 0, 0, r=170, col=GOLD, rot=-14); c.restore(); c.restore()
        if t > C['hundred'] - .2:
            v = 1.39e11 * ease((t - C['hundred']) / (C['billion66'] - C['hundred'] - .15)); a = pop(t, C['hundred'] - .2)
            c.save(); c.translate(1650, 880); c.scale(.5 * a, .5 * a); PP.card(c, 0, 0, 640, 220, 3, '#FFFFFF', '#F4F4F2')
            PP.T(c, 'THE OLD DEAL IS WORTH', 320, 62, 30, PP.GREY, PP.F_LABEL, 'center'); PP.T(c, money(v), 320, 168, 62, PP.INK, PP.F_TITLE, 'center'); c.restore(); c.restore()
def court_gavel(c, t):
    u = clamp((t - C['cancels'] + .3) / .3); a = -40 * (1 - abs(2 * clamp((t - C['cancels'] + .35) / .35) - 1)) if t < C['cancels'] + .1 else 0
    c.save(); c.translate(1090, 612); c.rotate(-30 + a); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-70, -9, 4, 9), 4, 4), P('#5A3A20'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-100, -22, -64, 22), 8, 8), P('#8A5A34')); c.restore()
P_CT1 = [(L['n064'] - .3, 1.3, 1200, 650), (C['cancels'] - .2, 1.5, 1200, 740), (C['cancels'] + .8, 1.6, 1200, 770), (L['n065'] - .1, 1.5, 1200, 750)]
P_CT2 = [(L['n066'] - .3, 1.35, 1400, 700), (C['back'] - .4, 1.6, 1260, 770), (C['hundred'], 1.5, 1440, 770), (C['billion66'] + .3, 1.5, 1440, 770), (L['n067'] - .1, 1.35, 1440, 720)]
def court(c, t, path, restored):
    z, fx, fy = cam(path, t, CTW)
    CTP.layer(c, 'main', z, fx, fy); vignette(c, *to_screen(1200, 720, z, fx, fy))
    in_world(c, z, fx, fy, 1.0, lambda k: JD.draw(k, t))
    CTP.layer(c, 'front', z, fx, fy, live=lambda k: (court_props(k, t, restored), court_gavel(k, t) if not restored else None))
def s_court1(c, t): court(c, t, P_CT1, False)
def s_court2(c, t): court(c, t, P_CT2, True)

# ================================================================== SHAREHOLDER HALL (n065)
HLW = 2400
def hl_main(c):
    grad(c, skia.Rect(0, 0, W, H), '#0B1230', '#1C2A5A'); c.drawRect(skia.Rect(0, 0, 2400, 70), P('#05070F'))
    for x in (160, 2240): c.drawRect(skia.Rect(x - 70, 0, x + 70, 880), P('#5A1A28')); c.drawRect(skia.Rect(x - 70, 0, x - 55, 880), P('#000000', a=60))   # curtains
    drop(c, 420, 150, 1980, 640, 14, 130, 20, 8, 12); box(c, 420, 150, 1980, 640, '#05070F', '#0B1230', 14); c.drawRect(skia.Rect(420, 150, 1980, 640), P(GOLD, stroke=6))
    box(c, 0, 900, 2400, H, '#2A1830', '#14081C'); c.drawRect(skia.Rect(0, 896, 2400, 906), P(GOLD, a=120))
    glow(c, 1200, 400, 700, GOLD, 26)
HALL2 = Place('hall2', {'main': (1.0, hl_main, HLW)})
def hl_live(c, t):
    txt(c, 'TESLA SHAREHOLDER VOTE', 1200, 250, 68, WHITE, AL)
    a = ease((t - C['trillion'] + .2) / .3)
    txt(c, 'NEW PAY DEAL, UP TO', 1200, 360, 44, SOFT, BC)
    if t > C['trillion'] - .2:
        v = 1e12 * ease((t - C['trillion']) / .9); txt(c, money(v), 1200, 480, 112, GOLD, AL)
    if t > C['targets'] - .3: txt(c, 'IF HE HITS THE TARGETS', 1200, 580, 46, WHITE, BC)
    rnd = random.Random(21)
    for row, (feet, h) in enumerate(((900, 300), (990, 340), (1070, 380))):
        for i in range(9):
            x = 220 + i * 240 + (row % 2) * 110 + rnd.uniform(-20, 20); k = ease((t - C['approve'] - .1 * i - .05 * row) / .35) * (1 - ease((t - C['targets'] - 1.0) / .4))
            hand = sil(c, x, feet, h, arm_up=k)
            if k > .3:
                c.save(); c.translate(hand[0], hand[1] - 20); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -64, 34, 6), 4, 4), P(WHITE)); c.drawRect(skia.Rect(-26, -44, 26, -34), P(GOLD)); c.restore()
P_HL = [(L['n065'] - .3, 1.0, 1200, 540), (C['nov25'] + .8, 1.03, 1200, 540), (C['approve'], 1.08, 1200, 560), (C['trillion'], 1.08, 1200, 540), (C['targets'] + .3, 1.05, 1200, 540)]
def s_hall(c, t):
    z, fx, fy = cam(P_HL, t, HLW)
    HALL2.layer(c, 'main', z, fx, fy, live=lambda k: hl_live(k, t)); vignette(c, *to_screen(1200, 420, z, fx, fy))

# ================================================================== LAUNCH + NASDAQ (n067, n068)
def s_launch(c, t):
    z, fx, fy = cam([(L['n067'] - .3, 1.15, 1500, 560), (C['jump'], 1.2, 1500, 520), (C['rockets'] - .4, 1.35, 1500, 460), (C['rockets'] + .5, 1.5, 1500, 300), (L['n068'] - .1, 1.6, 1500, 150)], t, PW)
    PAD.layer(c, 'sky', z, fx, fy)
    def live(k):
        t0 = C['jump']; u = max(t - t0, 0); y = 800 - 60 * u ** 2.4 - 40 * u ** 3.4
        C3.smoke(k, PX, 800, t0, t, 14, 50, '#E8EEF8')
        if t > t0 - .1: rocket(k, PX, y, 330, flame=1 if t > t0 else 0, t=t)
        else: rocket(k, PX, 800, 330)
        k.drawRect(skia.Rect(PX - 90, 780, PX + 90, 812), P('#4A5568'))
    PAD.layer(c, 'main', z, fx, fy, live=live); vignette(c, *to_screen(PX, 560, z, fx, fy))
NDW = 2400
def nd_sky(c): grad(c, skia.Rect(0, 0, NDW, H), '#5FA8E8', '#CFE6F8')
def nd_main(c):
    rnd = random.Random(5)
    for x in range(0, NDW, 130):
        h = rnd.uniform(300, 700); box(c, x, 900 - h, x + 120, 900, '#8FA6C8', '#5E7398')
        for yy in range(int(900 - h) + 16, 880, 34): c.drawRect(skia.Rect(x + 10, yy, x + 110, yy + 16), P('#CFE6F8', a=140))
    gpath(c, skia.Path().addRect(skia.Rect(860, 80, 1540, 900)), '#9CC2E8', '#3F6FA8')                   # the glass tower
    for yy in range(110, 880, 46): c.drawLine(860, yy, 1540, yy, P(WHITE, stroke=2, a=70))
    for xx in range(860, 1540, 85): c.drawLine(xx, 80, xx, 900, P(WHITE, stroke=2, a=60))
    c.drawRect(skia.Rect(1130, 0, 1270, 80), P('#3F6FA8')); c.drawRect(skia.Rect(1190, -40, 1210, 0), P('#AEB8D8'))
    box(c, 0, 900, NDW, H, '#6A6F80', '#3E4252'); c.drawRect(skia.Rect(0, 896, NDW, 906), P('#9AA0AC'))
    drop(c, 930, 420, 1470, 780, 18, 120, 14, 8, 12); box(c, 930, 420, 1470, 780, '#05070F', '#0B1230', 24); c.drawRect(skia.Rect(930, 420, 1470, 780), P('#9AA0AC', stroke=10))   # round LED screen
NASD = Place('nasdaq', {'sky': (.5, nd_sky, NDW), 'main': (1.0, nd_main, NDW)})
def nd_live(c, t):
    txt(c, 'SPACEX', 1200, 540, 96, WHITE, AL); a = ease((t - C['public'] + .3) / .4)
    if a > 0: c.saveLayerAlpha(None, int(255 * a)); txt(c, 'NOW TRADING', 1200, 630, 62, GOLD, BC); c.restore()
    if t > C['biggest']: txt(c, 'BIGGEST STOCK DEBUT EVER', 1200, 730, 46, SOFT, BC, a=int(255 * ease((t - C['biggest']) / .4)))
    box(c, 1520, 760, 1600, 900, '#C9A45C', '#8A6A2C', 8); c.drawCircle(1560, 760, 46, P('#E8C040'))                         # the opening bell
    if t > C['public'] - .2:
        rnd = random.Random(9)
        for i in range(70):
            u = (t - C['public'] + .2 - rnd.uniform(0, 1.5)) / 3.0
            if 0 < u < 1: c.save(); c.translate(rnd.uniform(500, 1900) + 30 * math.sin(u * 9 + i), -20 + 1000 * u); c.rotate(u * 400 + i * 20); c.drawRect(skia.Rect(-8, -4, 8, 4), P(rnd.choice([GOLD, WHITE, '#E8505B', '#7FC8FF']))); c.restore()
def s_nasdaq(c, t):
    z, fx, fy = cam([(L['n068'] - .3, 1.2, 1200, 560), (C['spacex'], 1.5, 1200, 560), (C['biggest'], 1.9, 1200, 600), (L['n069'] - .1, 1.8, 1200, 580)], t, NDW)
    NASD.layer(c, 'sky', z, fx, fy); NASD.layer(c, 'main', z, fx, fy, live=lambda k: nd_live(k, t)); vignette(c, *to_screen(1200, 560, z, fx, fy))

# ================================================================== CASH vs STOCK on the counter (n072), DINNER (n074)
def cash_stock(c, t):
    c.save(); c.translate(560, 790); drop(c, -120, -60, 120, 0, 4, 90, 8, 4, 8); box(c, -120, -60, 120, 0, '#6FA06A', '#4E7C4A', 4)
    for k in range(3): c.drawRect(skia.Rect(-120, -20 - k * 14, 120, -12 - k * 14), P('#4E7C4A'))
    c.drawRect(skia.Rect(-120, -42, 120, -30), P('#C9A45C')); c.restore()
    k = ease((t - C['stock'] + .3) / .6); sway = 7 * math.sin(t * 5) * ease((t - C['moves'] + .1) / .3) if t > C['moves'] - .1 else 0
    c.save(); c.translate(1380 + sway, 820)
    for i in range(int(14 * k) + 1):
        c.save(); c.translate(0, -i * 26); c.rotate(math.sin(i * 1.7) * 3 + sway * .5); c.save(); c.scale(.62, .62); drop(c, -150, -100, 150, 100, 4, 90, 8, 4, 8); tesla_cert(c, 1.0) if False else None; c.restore()
        c.save(); c.translate(-150 * .62, -100 * .62); c.scale(.62, .62); box(c, 0, 0, 300, 200, '#FBF6E8', '#F3EAD2', 4); c.drawRect(skia.Rect(0, 0, 300, 40), P('#E82127')); c.drawRect(skia.Rect(0, 0, 300, 200), P('#C9A45C', stroke=5, a=170)); c.restore(); c.restore()
    c.restore()
def s_cash(c, t):
    z, fx, fy = cam([(L['n072'] - .3, 1.0, 960, 540), (C['stock'], 1.15, 1000, 540), (C['moves'] + .2, 1.1, 1000, 540)], t, W)
    C2.COUNTER.layer(c, 'main', z, fx, fy, live=lambda k: cash_stock(k, t)); vignette(c, 960, 520)
def dn_main(c):
    grad(c, skia.Rect(0, 0, W, H), '#3A2E52', '#1C1630'); win = (1180, 90, 1780, 520)
    window_view(c, win, lambda k: (grad(k, skia.Rect(*win), '#2A3F7A', '#F2A65A'), k.drawRect(skia.Rect(1180, 400, 1780, 520), P('#14213D'))))
    c.drawRect(skia.Rect(*win), P('#E8ECF4', stroke=12)); c.drawLine(1480, 90, 1480, 520, P('#E8ECF4', stroke=7))
    grad(c, skia.Rect(0, 600, W, H), '#E8E2D0', '#B8AE92'); c.drawRect(skia.Rect(0, 596, W, 612), P('#FFFFFF', a=120))
    c.drawOval(skia.Rect(520, 640, 1400, 1040), P('#000000', blur=18, a=60))
DINNER = Place('dinner', {'main': (1.0, dn_main, W)})
def dn_live(c, t):
    gone = ease((t - C['gone']) / .5)
    c.save(); c.translate(960, 830); drop(c, -330, -90, 330, 90, 90, 90, 14, 0, 14)
    c.drawOval(skia.Rect(-330, -120, 330, 120), P('#FFFFFF')); c.drawOval(skia.Rect(-330, -120, 330, 120), P('#C9A45C', stroke=6)); c.drawOval(skia.Rect(-230, -84, 230, 84), P('#E8ECF4', stroke=4))
    if gone < 1:
        c.saveLayerAlpha(None, int(255 * (1 - gone))); k = pop(t, C['twothirty'] - .6, .3); c.save(); c.translate(0, -gone * 60); c.scale(k, k)
        box(c, -150, -40, 150, 40, '#6FA06A', '#4E7C4A', 6); c.drawRect(skia.Rect(-150, -12, 150, -4), P('#C9A45C', a=200)); txt(c, '$234', 0, 22, 74, WHITE, AL); c.restore(); c.restore()
    c.restore()
    for x, d in ((470, -1), (1450, 1)):                                                                       # fork and knife
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 16, 740, x + 16, 920), 8, 8), P('#C9D3EA')); c.drawRect(skia.Rect(x - 6, 880, x + 6, 960), P('#9AA0AC'))
    if t > C['twothirty'] - .4: widgets.tag(c, 'PER PERSON IN AMERICA', 960, 640, ease((t - C['twothirty'] + .4) / .5) * (1 - gone), rot=-3, size=34)
def s_dinner(c, t):
    z, fx, fy = cam([(L['n074'] - .3, 1.0, 960, 540), (C['twothirty'], 1.3, 960, 700), (C['dinner'] + .5, 1.45, 960, 760)], t, W)
    DINNER.layer(c, 'main', z, fx, fy, live=lambda k: dn_live(k, t)); vignette(c, 960, 700)

# ================================================================== SCHOOL STAIRS callback (n076)
def typed_note(c, t):
    k = ease((t - C['more'] + .2) / .4)
    if k <= 0: return
    c.save(); c.translate(1480, 1010 - 6 * (1 - k)); c.rotate(-3); c.scale(.85, .85); drop(c, -330, -70, 330, 70, 4, 100, 8, 4, 8); box(c, -330, -70, 330, 70, '#FBF6E8', '#F3EAD2', 4)
    n = int(len('MORE MONEY, ON PAPER, THAN ANYONE EVER') * clamp((t - C['more']) / (C['lived'] - C['more'] - .3)))
    txt(c, 'MORE MONEY, ON PAPER,', 0, -4, 36, PP.INK, TY); txt(c, 'THAN ANYONE EVER', 0, 44, 36, PP.INK, TY); c.restore() if False else c.restore()
def s_stairs(c, t):
    z, fx, fy = cam([(L['n076'] - .3, 1.3, 2200, 760), (C['stairs'], 1.55, 2000, 820), (C['more'], 1.7, 1760, 880), (L['n077'] - .1, 1.8, 1740, 900)], t, C1.KW)
    C1.SCHOOL.layer(c, 'main', z, fx, fy, live=lambda k: (C1.shadow(k, C1.STEP0[0] - 70, C1.STEP0[1], 40, 80), C1.school_bag(k, C1.STEP0[0] - 70, C1.STEP0[1] - 36, -12), typed_note(k, t)))
    vignette(c, *to_screen(1850, 900, z, fx, fy))

# ================================================================== the timeline
def card_pay(c, t):
    chapter_page(c, t, CH5, 'NO SALARY, ONLY STOCK', lambda k: s_pay_behind(k, T_START), blur_out=(T_START + .05, .5), t_end=T_START + .3)
def s_end(c, t):
    i = min(int((t - T_ES) * 30), 299); p = FULL / 'endscreen' / f'f_{i:05d}.jpg'
    img = skia.Image.open(str(p))
    if img: c.drawImage(img, 0, 0)
SEQ = [(T_START, L['n055'] + .6, card_pay),
       (L['n055'] - .05, L['n057'] + .05, s_pay),
       (L['n057'] - .3, L['n060'] + .05, s_lobby1),
       (L['n060'] - .3, L['n061'] + .05, s_tower),
       (L['n061'] - .3, L['n063'] + .05, s_sale),
       (L['n063'] - .3, L['n064'] + .05, s_lobby2),
       (L['n064'] - .3, L['n065'] + .05, s_court1),
       (L['n065'] - .3, L['n066'] + .05, s_hall),
       (L['n066'] - .3, L['n067'] + .05, s_court2),
       (L['n067'] - .3, L['n068'] + .05, s_launch),
       (L['n068'] - .3, L['n069'] + .05, s_nasdaq),
       (L['n069'] - .3, L['n070'] + .05, s_lobby3),
       (L['n070'] - .3, L['n072'] + .05, s_lobby4),
       (L['n072'] - .3, L['n073'] + .05, s_cash),
       (L['n073'] - .3, L['n074'] + .05, s_lobby5),
       (L['n074'] - .3, L['n075'] + .05, s_dinner),
       (L['n075'] - .3, L['n076'] + .05, s_lobby6),
       (L['n076'] - .3, L['n077'] + .05, s_stairs),
       (L['n077'] - .3, T_ES + .02, s_lobby7),
       (T_ES, T_END + 1, s_end)]
PLACES = {s_pay: PAY, s_sale: PAY, s_tower: TOWER, s_court1: CTP, s_court2: CTP, s_hall: HALL2, s_launch: PAD, s_nasdaq: NASD, s_cash: C2.COUNTER, s_dinner: DINNER, s_stairs: C1.SCHOOL,
          s_lobby1: BANK, s_lobby2: BANK, s_lobby3: BANK, s_lobby4: BANK, s_lobby5: BANK, s_lobby6: BANK, s_lobby7: BANK}

def frame(c, t):
    c.clear(skia.ColorBLACK); n0 = c.save()
    run_seq(c, t, SEQ); c.restoreToCount(n0)
    letterbox(c, 1 - ease((t - L['n055'] + .3) / .5))
    if t >= T_ES - .02: return
    f = lambda t0, t1, fn: fading(c, t, t0, t1, fn)
    f(C['y2018'], C['deal'] - .1, lambda u: widgets.date_tag(c, '2018', u))
    f(C['jan'], C['passes'] - .2, lambda u: widgets.date_tag(c, 'Jan 2021', u))
    f(C['y2022'], C['buys'] - .1, lambda u: widgets.date_tag(c, '2022', u))
    f(C['nov25'], C['approve'] - .2, lambda u: widgets.date_tag(c, 'Nov 2025', u))
    f(C['june'], C['spacex'] - .1, lambda u: widgets.date_tag(c, 'June 2026', u))
    f(C['nov5'], C['tumble'] - .1, lambda u: widgets.date_tag(c, 'Nov 5, 2026', u))
    if L['n055'] + .2 < t < C['market'] + .6: captions(c, t, CAPS)

if __name__ == '__main__': render_segment(sys.modules[__name__], 'ch4')
