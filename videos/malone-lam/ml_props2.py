"""Props batch 2 for Malone Lam (case 003). Papers use engine/paper.py (LOCKED paper look). Quotes are word for word from the sources:
text message = indictment p. 23, jail call = indictment p. 31, judge = AP. Company marks are rough, simplified shapes in the companies' colours (rule 3b)."""
from ml_places3 import *                                         # noqa: F401,F403
from engine.paper import card, T, bars, stamp, round_stamp, squiggle, INK, GREY, P as PP_, receipt as _rc
from hk_props import case_folder                                 # case_folder(..., case='CASE 003')
ORANGE = '#F35B04'                                               # brand orange: losses only
def money(v): return f'${int(round(v)):,}'

def club_receipt(c, x, y, val=569000, h=860, rot=2, w_=430):
    """the long club tab; val = running total (orange: money burned)"""
    card(c, x, y, w_, h, rot, '#FFFFFF', '#F2F3F7', r=3); T(c, 'NIGHTCLUB', w_ / 2, 74, 50, INK, F_TITLE, 'center'); T(c, 'LOS ANGELES', w_ / 2, 110, 28, GREY, align='center')
    n = int((h - 330) // 46); r = random.Random(4)
    for k in range(n):
        yy = 168 + k * 46; g(c, 34, yy - 18, 34 + r.uniform(120, 200), yy - 4, '#C9D0DE', '#B4BCCE', r=5); g(c, w_ - 34 - r.uniform(70, 110), yy - 18, w_ - 34, yy - 4, '#C9D0DE', '#B4BCCE', r=5)
    yy = h - 150; [c.drawLine(34 + k * 18, yy, 44 + k * 18, yy, PP_(INK, stroke=3)) for k in range(int((w_ - 68) // 18))]; T(c, 'TOTAL', w_ / 2, yy + 44, 34, INK, align='center'); T(c, money(val), w_ / 2, yy + 112, 74, ORANGE, F_TITLE, 'center'); c.restore()
def laundry(c, x, y, s=1.0, open_k=1.0, cash=True):
    """front-load washer; (x, y) = bottom centre; open_k swings the door; the duffel sits in the drum"""
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 210, 140); g(c, -190, -460, 190, 0, '#F4F6FB', '#B4BACE', r=16); g(c, -190, -460, 190, -384, '#DCE1EE', '#B9C0D4', r=16); g(c, -164, -446, -40, -400, '#C9D0E2', '#AEB6CC', r=8); c.drawCircle(60, -422, 22, fp('#8A92AC')); c.drawLine(60, -422, 60, -440, st(5, '#23273A')); [c.drawCircle(112 + k * 28, -422, 8, fp(('#5C7FF0', '#C8102E')[k])) for k in range(2)]
    c.drawCircle(0, -196, 146, fp('#9AA2BC')); c.drawCircle(0, -196, 122, sp(radial(0, -196, 122, [col('#3A3F56'), col('#0E1020')]))); [c.drawCircle(math.cos(k * .52) * 98, -196 + math.sin(k * .52) * 98, 5, fp('#5A6078')) for k in range(12)]
    if cash: c.save(); q = skia.Path(); q.addCircle(0, -196, 120); c.clipPath(q, doAntiAlias=True); duffel(c, 0, -96, 216, 0, open_k=1); c.restore()
    if open_k: w_ = 146 * open_k; c.save(); c.translate(-146 - w_ * .72, -196); c.drawOval(skia.Rect(-w_ * .8, -146, w_ * .8, 146), fp('#8A92AC')); c.drawOval(skia.Rect(-w_ * .62, -118, w_ * .62, 118), fp('#BFD0F0', 190)); c.restore()
    else: c.drawCircle(0, -196, 120, fp('#BFD0F0', 70)); c.drawCircle(-122, -196, 13, fp('#5A6078'))
    c.restore()
def name_list(c, x, y, w_=520, h=720, rot=-3, circle=0.0):
    """the stolen list: names blacked out; circle 0..1 draws the red ring round one line"""
    card(c, x, y, w_, h, rot, '#FFFFFF', '#F0F2F8', r=4); T(c, 'CRYPTO OWNERS', w_ / 2, 66, 46, INK, F_TITLE, 'center'); T(c, 'NAME', 44, 116, 26, GREY); T(c, 'EMAIL', w_ * .52, 116, 26, GREY); r = random.Random(8)
    for k in range(int((h - 160) // 42)): yy = 146 + k * 42; c.drawRect(skia.Rect(44, yy, 44 + r.uniform(130, 200), yy + 24), fp('#14161F')); c.drawRect(skia.Rect(w_ * .52, yy, w_ * .52 + r.uniform(120, 196), yy + 24), fp('#14161F'))
    if circle: p = skia.Path(); p.addArc(skia.Rect(22, 300, w_ - 20, 372), 200, 359 * circle); c.drawPath(p, PP_(RED, stroke=8))
    c.restore()
def alerts(c, x, y, n=7.0, w_=430):
    """security alerts stacking up on his phone, one a day; fractional n slides the newest in"""
    c.save(); c.translate(x, y); shadow(c, -w_ / 2 - 10, -400, w_ / 2 + 20, 420, 130, 26, 46); g(c, -w_ / 2, -410, w_ / 2, 410, '#23273A', '#0E1020', r=46); g(c, -w_ / 2 + 14, -396, w_ / 2 - 14, 396, '#2B4A7A', '#14213D', r=36); c.save(); c.clipRect(skia.Rect(-w_ / 2 + 14, -396, w_ / 2 - 14, 396))
    for k, d in enumerate(('SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT')):
        u = clamp(n - k)
        if u: yy = -352 + k * 104 - 60 * (1 - ease_out(u)); a = int(255 * u); c.saveLayerAlpha(None, a); g(c, -w_ / 2 + 32, yy, w_ / 2 - 32, yy + 90, '#FFFFFF', '#E6ECF8', r=18); c.drawPath(P((-w_ / 2 + 74, yy + 18), (-w_ / 2 + 102, yy + 68), (-w_ / 2 + 46, yy + 68)), fp(RED)); text(c, '!', -w_ / 2 + 74, yy + 62, 36, '#FFFFFF', align='center'); text(c, 'SECURITY ALERT', -w_ / 2 + 118, yy + 40, 32, INK); text(c, 'Someone tried to sign in', -w_ / 2 + 118, yy + 70, 23, '#5A6480'); text(c, d, w_ / 2 - 46, yy + 28, 19, GREY, align='right'); c.restore()
    c.restore(); c.restore()
def day_card(c, x, y, n, sub='', s=1.0, rot=0, red=False):
    """the 31-day counter: DAY n on a tear-off page"""
    c.save(); c.translate(x, y); c.scale(s, s); card(c, 0, 0, 300, 330, rot, '#FFFFFF', '#F2F4F9'); g(c, 0, 0, 300, 76, RED if red else '#2B4A7A', '#8A0A1E' if red else '#1E3157', r=10); T(c, 'DAY', 150, 58, 54, '#FFFFFF', F_TITLE, 'center'); T(c, str(n), 150, 232, 156, INK, F_TITLE, 'center')
    if sub: T(c, sub, 150, 296, 34, GREY, align='center')
    [c.drawCircle(q, 4, 9, fp('#8A92AC')) for q in (70, 230)]; c.restore(); c.restore()
def tow_truck(c, x, y, s=1.0, t=0.0, load=None):
    """flatbed tow truck facing right, amber lights; load(c) draws the car on the bed (its floor = bed line)"""
    c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 640, 160); g(c, -620, -150, 330, -112, '#5C7FB8', '#23406C', r=6); g(c, -600, -112, 560, -70, '#23273A', '#12142A')
    p = curve((300, -80), ((296, -230), (300, -330), (330, -372)), ((360, -392), (440, -392), (480, -384)), ((530, -340), (550, -260), (566, -232)), ((620, -220), (640, -200), (640, -80))); p.close(); grad(c, p, -390, -80, '#FFFFFF', '#A9B0C6'); q = curve((400, -236), ((400, -300), (410, -346), (430, -350)), ((470, -352), (490, -340), (536, -236))); q.close(); grad(c, q, -350, -236, '#4A5A92', '#12162E'); g(c, 330, -190, 640, -168, '#5C7FB8', '#23406C'); g(c, 606, -160, 642, -128, '#FFFFFF', '#FFE9B8', r=6)
    for k, lx in enumerate((352, 412)): on = math.sin(t * 9 + k * 3.14) > 0; g(c, lx, -412, lx + 48, -388, '#FFC94A' if on else '#A8761E', '#D68408' if on else '#7A5414', r=8); lit(c, lx + 24, -400, 130, 170, '#FFC060') if on else None
    for wx in (-440, -290, 480): c.drawCircle(wx, -62, 66, fp('#1B1D28')); c.drawCircle(wx, -62, 36, fp('#B9BECE')); c.drawCircle(wx, -62, 11, fp('#4A5068'))
    if load: c.save(); c.translate(-150, -150); load(c); c.restore()
    c.restore()

# ------------------------------------------------------------------ rough company marks
def google(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); shadow(c, -104, -90, 110, 110, 90, 12, 50); c.drawCircle(0, 0, 100, fp('#FFFFFF')); rc = skia.Rect(-58, -58, 58, 58)
    for a, sw, v in ((-46, -98, '#EA4335'), (-144, -72, '#FBBC05'), (144, -100, '#34A853'), (44, -44, '#4285F4')): c.drawArc(rc, a, sw, False, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=24, Color=col(v)))
    g(c, 2, -12, 70, 12, '#4285F4', '#4285F4'); c.restore()
def gemini(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); shadow(c, -104, -90, 110, 110, 90, 12, 50); c.drawCircle(0, 0, 100, fp('#0E1420')); [c.drawCircle(dx, dy, 34, st(13, '#00DCFA')) for dx, dy in ((22, -20), (-22, 22))]; text(c, 'GEMINI', 0, 150, 50, '#FFFFFF', align='center'); c.restore()
def car_badge(c, x, y, who, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sh = curve((-74, -92), ((-30, -104), (30, -104), (74, -92)), ((80, 0), (62, 66), (0, 104)), ((-62, 66), (-80, 0), (-74, -92))); sh.close(); q = skia.Path(sh); q.offset(5, 9); c.drawPath(q, fp('#000000', 110, blur=10))
    if who == 'lamborghini':
        c.drawPath(sh, fp('#0B0B0E')); c.drawPath(sh, st(8, '#D9B04A'))
        v = '#D9B04A'                                                                                                              # a bull's head from the front: horns, ears, muzzle
        for sx in (-1, 1): h_ = curve((sx * 20, -28), ((sx * 44, -28), (sx * 58, -44), (sx * 52, -74)), ((sx * 42, -54), (sx * 30, -48), (sx * 14, -48))); h_.close(); c.drawPath(h_, fp(v)); c.drawPath(P((sx * 24, -24), (sx * 52, -18), (sx * 28, -6)), fp(v))
        hd = curve((-24, -40), ((-10, -50), (10, -50), (24, -40)), ((30, -10), (24, 14), (18, 34)), ((16, 56), (-16, 56), (-18, 34)), ((-24, 14), (-30, -10), (-24, -40))); hd.close(); c.drawPath(hd, fp(v)); [c.drawPath(P((sx * 17, -16), (sx * 6, -8), (sx * 15, -5)), fp('#0B0B0E')) for sx in (-1, 1)]; [c.drawCircle(sx * 7, 38, 3.6, fp('#0B0B0E')) for sx in (-1, 1)]
    elif who == 'ferrari':
        c.drawPath(sh, fp('#FFD21E')); c.save(); c.clipPath(sh, doAntiAlias=True); [c.drawRect(skia.Rect(-90 + k * 60, -110, -30 + k * 60, -72), fp(v)) for k, v in enumerate(('#2E8B57', '#FFFFFF', '#D8232A'))]; c.restore(); c.drawPath(sh, st(6, '#1A1A1A'))
        k_ = '#14141A'; bd = curve((-26, 22), ((-34, 2), (-14, -12), (6, -22)), ((18, -30), (30, -12), (20, 2)), ((8, 18), (0, 34), (-14, 34)), ((-24, 34), (-26, 28), (-26, 22))); bd.close(); c.drawPath(bd, fp(k_))      # rearing horse: body, neck, head, legs, tail
        nk = curve((4, -20), ((6, -40), (14, -54), (26, -62)), ((34, -58), (46, -46), (48, -40)), ((42, -36), (34, -42), (30, -40)), ((28, -28), (26, -16), (20, -6))); nk.close(); c.drawPath(nk, fp(k_)); c.drawPath(P((20, -60), (24, -72), (30, -60)), fp(k_))
        for q in (((18, -8), (40, -16), (46, 2)), ((14, 2), (36, 8), (32, 24)), ((-14, 28), (-4, 48), (-16, 72)), ((-22, 26), (-30, 46), (-40, 62))): pp = skia.Path(); pp.moveTo(*q[0]); pp.lineTo(*q[1]); pp.lineTo(*q[2]); c.drawPath(pp, st(8, k_))
        c.drawPath(curve((-26, 18), ((-50, 14), (-38, -14), (-54, -26))), st(10, k_))
    else: g(c, -58, -100, 58, 100, '#F4F6FB', '#A9B0C6', r=12); g(c, -48, -90, 48, 90, '#1E3157', '#14213D', r=8); text(c, 'R', -11, 12, 62, '#F4F6FB', F_TITLE, 'center'); text(c, 'R', 11, 38, 62, '#F4F6FB', F_TITLE, 'center')
    c.restore(); text(c, dict(lamborghini='LAMBORGHINI', ferrari='FERRARI', rolls='ROLLS-ROYCE')[who], x, y + 152 * s, 40 * s, '#FFFFFF', align='center')

# ------------------------------------------------------------------ papers + quotes
def llc_form(c, x, y, rot=-3, w_=640):
    h = 460; card(c, x, y, w_, h, rot, '#FFFDF7', '#F1ECDF', r=4); T(c, 'NEW COMPANY FORM', w_ / 2, 66, 42, INK, F_TITLE, 'center'); c.drawLine(40, 90, w_ - 40, 90, PP_(INK, stroke=3)); T(c, 'COMPANY NAME', 44, 138, 26, GREY); c.drawRect(skia.Rect(40, 154, w_ - 40, 244), PP_(INK, stroke=3)); T(c, 'Crypto Administration LLC', w_ / 2, 212, 35, INK, F_TYPE, 'center'); T(c, 'WHAT IT OWNS', 44, 294, 26, GREY); T(c, '30+ cars', 44, 340, 40, INK, F_TYPE); T(c, 'SIGNED', w_ * .56, 294, 26, GREY); squiggle(c, w_ * .56, 350, 200); stamp(c, 'FILED', w_ - 130, 412, rot=-8, size=44); c.restore()
def lease(c, x, y, rot=3, w_=600):
    h = 640; card(c, x, y, w_, h, rot, '#FFFFFF', '#F1F3F8', r=4); T(c, 'HOUSE LEASE', w_ / 2, 72, 52, INK, F_TITLE, 'center'); c.drawLine(40, 98, w_ - 40, 98, PP_(INK, stroke=3))
    for k, (a, b) in enumerate((('TENANT', 'Man, age 55'), ('LIVING HERE', 'His family'), ('TO GET IT', '$3,000,000'))): yy = 156 + k * 112; T(c, a, 48, yy, 28, GREY); T(c, b, 48, yy + 50, 48, INK, F_TYPE); c.drawLine(48, yy + 66, w_ - 48, yy + 66, PP_('#BFD6EA', stroke=2))
    squiggle(c, 60, 560, 220); T(c, 'SIGNATURE', 60, 604, 24, GREY); c.restore()
def text_thread(c, x, y, u1=1.0, u2=1.0):
    """two crew members texting (roles only). The quoted words are exact; the reply is a paraphrase, so it has no quote marks."""
    c.save(); c.translate(x, y); shadow(c, -300, -400, 310, 420, 140, 26, 50); g(c, -300, -410, 300, 410, '#23273A', '#0E1020', r=50); g(c, -284, -394, 284, 394, '#EEF2FA', '#D3DCEC', r=40); g(c, -284, -394, 284, -300, '#FFFFFF', '#F2F5FB', r=40); text(c, 'SEPT 6, 2024', 0, -332, 34, '#5A6480', align='center')
    if u1: c.save(); c.translate(-256, -260); c.scale(ease_out(u1), ease_out(u1)); g(c, 0, 0, 470, 268, '#FFFFFF', '#F4F6FB', r=34); text(c, 'About Malone:', 30, 54, 34, '#5A6480'); [text(c, q, 30, 118 + k * 58, 50, INK, F_TYPE) for k, q in enumerate(('"a huge chance', 'of getting', 'caught"'))]; c.restore()
    if u2: c.save(); c.translate(256, 60); c.scale(ease_out(u2), ease_out(u2)); g(c, -420, 0, 0, 150, '#2B4A7A', '#1E3157', r=34); text(c, 'Hoping he', -388, 62, 44, '#FFFFFF', F_TYPE); text(c, 'simmers down', -388, 114, 44, '#FFFFFF', F_TYPE); c.restore()
    c.restore()
def quote_paper(c, x, y, lines_, head, foot, w_=1080, h=470, rot=-1.5, size=52):
    card(c, x, y, w_, h, rot, '#FFFDF7', '#F1ECDF', r=4); T(c, head, 52, 62, 34, RED); c.drawLine(48, 82, w_ - 48, 82, PP_(INK, stroke=3)); [T(c, q, 56, 156 + k * size * 1.36, size, INK, F_TYPE) for k, q in enumerate(lines_)]; T(c, foot, w_ - 52, h - 34, 30, GREY, align='right'); c.restore()
def jail_call(c, x, y): quote_paper(c, x, y, ('"We always talked about what it', 'would be like if I were to go down,', 'but never thought it would', 'be this crazy."'), 'RECORDED JAIL CALL', 'Malone Lam, from the indictment')
def judge_quote(c, x, y): quote_paper(c, x, y, ('"Ferris Bueller', 'gone bad"'), 'IN COURT, MIAMI', 'US Magistrate Judge Alicia Valle', w_=760, h=400, rot=2, size=78)
def court_order(c, x, y, big='15 YEARS', sub='Danbury carjacking case', rot=-3):
    card(c, x, y, 640, 500, rot, '#FFFDF7', '#F1ECDF', r=4); T(c, 'US DISTRICT COURT', 320, 74, 48, INK, F_TITLE, 'center'); c.drawLine(40, 100, 600, 100, PP_(INK, stroke=3)); T(c, sub, 320, 160, 38, INK, F_TYPE, 'center'); bars(c, 60, 196, 580, 3); stamp(c, big, 320, 390, rot=-6, size=84); c.restore()
def bear_tally(c, x, y, n, label=None, w_=760, per=10):
    """n bears lined up as a measuring stick (up to 30 drawn), with the count under them"""
    SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); m = int(min(n, 30)); rows = math.ceil(m / per); q = w_ / per
    for k in range(m): i, j = k % per, k // per; nx = min(per, m - j * per); cx = x + (i - (nx - 1) / 2) * q; cy = y + j * q * .98; contact(c, cx, cy, q * .34, 80); c.drawImageRect(bear_img(k % 3), skia.Rect(cx - q * .5, cy - q * 1.06, cx + q * .5, cy), SO)
    text(c, label or f'{int(n):,} BEARS', x, y + (rows - 1) * q * .98 + 74, 62, GOLD, F_TITLE, 'center')
