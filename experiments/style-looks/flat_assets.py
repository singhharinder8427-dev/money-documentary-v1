"""Our LOCKED cast (engine Actor, unchanged) inside library places + props redrawn in the flat vector + soft shading look.
Run: D:\\pyenv\\Scripts\\python.exe experiments\\style-looks\\flat_assets.py [n ...] -> experiments/style-looks/flat_<n>.png"""
import sys, os, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
from detailed import W, H, R, P, hx, poly, rr, rect, text, font, label, office, cash_stack, MODE
from engine.actor import Actor
from engine.core import BRASS, BRASS_OLD, GOLD, LAMP_WARM, OBJ_AMBER_9A6A34, OBJ_AMBER_C08C4C, OBJ_AMBER_C97A10, OBJ_AMBER_C98A2A, OBJ_AMBER_FFB347, WINDOW_LIT  # theme colours (owner, 4 Dec 2026)

def save(s, n):
    if MODE.on: MODE.surf = s; return
    s.makeImageSnapshot().save(str(HERE / f'flat_{n}.png'), skia.kPNG); print('saved flat', n)
def grad(c, r_, top, bot, vertical=True):
    pts = [(r_.left(), r_.top()), (r_.left(), r_.bottom())] if vertical else [(r_.left(), r_.top()), (r_.right(), r_.top())]
    c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(pts, [hx(top), hx(bot)])))
def vignette(c): c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 520), 1150, [hx('#000000', 0), hx('#000000', 0), hx('#050818', 150)], [0, .55, 1])))
class _Nob:
    def draw(self, *a, **k): pass
def actor(who, x, y, s, arms=('down', 'down'), face=.3, **e):
    if MODE.on: return _Nob()
    a = Actor(who, x, y, s, face=face, rim='#9FB8F0'); a.pose(0, arms); a.expression(0, **e); return a

# ---------------------------------------------------------------------------------------------------------- 1 office
def flat1():
    sc = actor('scammer', 960, 1010, 1.1, ('hip', 'present'), mouth='smirk', brow=-.3)
    s = office('vector', actor=lambda c: sc.draw(c, 1.0)); label(s.getCanvas(), 'CEO OFFICE  +  THE SCAMMER (our cast)'); save(s, 1)

# ---------------------------------------------------------------------------------------------------------- 2 street
def flat2():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(12)
    grad(c, skia.Rect(0, 0, W, 700), '#0B1230', '#3A2E6E')
    for _ in range(80): c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, 330), rnd.uniform(.8, 2.2), P('#FFFFFF', a=rnd.randint(80, 220)))
    r.glow(1650, 140, 120, '#FFD98A', 60); c.drawCircle(1650, 140, 46, P('#FFEFC8'))
    x = -20   # far skyline
    while x < W:
        bw = rnd.uniform(70, 140); bh = rnd.uniform(220, 420); r.fill(rect(x, 640 - bh, x + bw, 700), '#232660', depth=0)
        for wy in range(int(640 - bh + 16), 630, 22):
            for wx in range(int(x + 10), int(x + bw - 10), 18):
                if rnd.random() < .3: c.drawRect(skia.Rect(wx, wy, wx + 8, wy + 11), P(WINDOW_LIT, a=110))
        x += bw + rnd.uniform(4, 16)
    # sidewalk + road
    grad(c, skia.Rect(0, 820, W, 900), '#4A4F6E', '#353A56'); c.drawRect(skia.Rect(0, 818, W, 828), P('#6A7090'))
    grad(c, skia.Rect(0, 900, W, H), '#24273A', '#181A28')
    for x in range(0, W, 240): c.drawRect(skia.Rect(x + 40, 985, x + 170, 995), P('#E9D9A6', a=180))
    for x in range(0, W, 160): c.drawLine(x, 828, x - 40, 900, P('#2E3350', stroke=2))
    # BANK (left)
    bx0, bx1 = 120, 900
    r.fill(rect(bx0, 380, bx1, 820), '#E9E2F5', '#A9A0CF'); r.fill(poly([(bx0 - 40, 380), ((bx0 + bx1) / 2, 250), (bx1 + 40, 380)]), '#F4F0FB', '#D9D2EE')
    r.fill(rect(bx0 - 30, 380, bx1 + 30, 420), '#CFC6E6', depth=0); text(c, 'FIRST TRUST BANK', (bx0 + bx1) / 2, 410, font('AlfaSlabOne-Regular.ttf', 32), '#4A3F80', 'center')
    for i in range(6):
        x = bx0 + 50 + i * 128; grad(c, skia.Rect(x, 420, x + 48, 790), '#FFFFFF', '#B8AFD6'); c.drawRect(skia.Rect(x + 32, 420, x + 48, 790), P('#8D84B8', a=110))
    c.drawRect(skia.Rect(bx0 - 20, 790, bx1 + 20, 820), P('#BDB3DD'))
    r.glow(510, 700, 170, OBJ_AMBER_FFB347, 120, 1, .8); r.fill(rr(450, 600, 570, 790, 10), '#FFD58A', OBJ_AMBER_FFB347)
    c.drawLine(510, 600, 510, 790, P(OBJ_AMBER_C98A2A, stroke=3)); c.drawOval(skia.Rect(380, 805, 640, 845), P(LAMP_WARM, blur=20, a=90))
    # PAWN SHOP (right)
    px0, px1 = 1060, 1840
    r.fill(rect(px0, 330, px1, 820), '#8A4A3A', '#5E2E24'); for_bricks = [(x, y) for y in range(345, 600, 26) for x in range(px0 + 10 + (13 if (y // 26) % 2 else 0), px1 - 20, 52)]
    for (x, y) in for_bricks: c.drawRect(skia.Rect(x, y, x + 44, y + 18), P('#6E3A2E', a=120))
    r.fill(rect(px0 - 20, 600, px1 + 20, 620), '#3A2018', depth=0)
    aw = skia.Path(); aw.moveTo(px0 - 10, 600); aw.lineTo(px1 + 10, 600); aw.lineTo(px1 + 40, 660); aw.lineTo(px0 - 40, 660); aw.close(); r.fill(aw, '#C0392B', '#8E2A20')
    for k in range(0, 14, 2): c.drawPath(poly([(px0 - 10 + k * 56, 600), (px0 + 46 + k * 56, 600), (px0 + 30 + k * 59, 660), (px0 - 30 + k * 59, 660)]), P('#F3EEE2', a=200))
    win = skia.Rect(px0 + 40, 670, px0 + 470, 805); r.glow(win.centerX(), win.centerY(), 260, LAMP_WARM, 90, 1, .5); r.fill(skia.Path().addRect(win), '#FFE2A0', LAMP_WARM)
    for k, (ix, col) in enumerate([(px0 + 100, BRASS_OLD), (px0 + 190, '#B0B0B8'), (px0 + 280, '#7A2E3B'), (px0 + 380, '#2F5D8C')]):
        r.fill(rr(ix - 30, 730, ix + 30, 800, 8), col, depth=0); c.drawRect(skia.Rect(ix - 34, 798, ix + 34, 805), P('#3A2018'))
    text(c, '$', px0 + 100, 778, font('AlfaSlabOne-Regular.ttf', 34), '#7A5A0A', 'center')
    r.fill(rr(px0 + 520, 670, px0 + 640, 820, 8), '#3A2018', depth=0); r.glow(px0 + 580, 745, 60, LAMP_WARM, 70)
    # neon sign
    sg = rr(px0 + 140, 420, px0 + 640, 540, 18); r.fill(sg, '#1A1A28', depth=0)
    for blur, a in ((16, 160), (0, 255)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px0 + 156, 436, px0 + 624, 524), 12, 12), P('#FF6B9A', stroke=6, blur=blur, a=a))
    for blur, a in ((14, 200), (0, 255)):
        p = P('#FFE08A', blur=blur, a=a); w = font('AlfaSlabOne-Regular.ttf', 58).measureText('PAWN  &  LOAN'); c.drawString('PAWN  &  LOAN', px0 + 390 - w / 2, 502, font('AlfaSlabOne-Regular.ttf', 58), p)
    for k in range(3): c.drawCircle(px0 + 700 + k * 40, 470 + (k % 2) * 30, 22, P(BRASS)); c.drawCircle(px0 + 700 + k * 40, 470 + (k % 2) * 30, 22, P('#8C6420', stroke=3))
    # street lamp
    for lx in (980, 60):
        c.drawLine(lx, 900, lx, 470, P('#2B2E44', stroke=12)); c.drawLine(lx, 480, lx + 50, 470, P('#2B2E44', stroke=10))
        r.glow(lx + 60, 490, 150, '#FFD27A', 120, 1, 1.2); r.fill(rr(lx + 35, 468, lx + 90, 490, 8), GOLD, depth=0)
        c.drawPath(poly([(lx + 40, 490), (lx + 85, 490), (lx + 170, 900), (lx - 50, 900)]), P('#FFD58A', a=30))
    # cast: the saver outside the pawn shop, the agent watching from the bank steps
    actor('saver', 1770, 925, .7, ('down', 'phone'), face=-.3, mouth='flat', brow=.4, sweat=0).draw(c, 1.0)
    actor('agent', 640, 905, .74, ('hip', 'down'), face=.4, mouth='flat', brow=-.2).draw(c, 1.0)
    vignette(c); label(c, 'MODERN STREET (bank + pawn shop)  +  THE SAVER, THE AGENT'); save(s, 2)

# ---------------------------------------------------------------------------------------------------------- 3 kitchen
def flat3():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector'); rnd = random.Random(31)
    grad(c, skia.Rect(0, 0, W, 760), '#3A3F6E', '#272B52')
    for y in range(0, 560, 60):   # tile backsplash band
        for x in range(1080 + (30 if (y // 60) % 2 else 0), W, 60): c.drawRect(skia.Rect(x, 300 + y * .4, x + 56, 300 + y * .4 + 22), P('#4A5088', a=90))
    # window with night
    r.fill(rect(150, 120, 700, 560), '#E9E4D6', depth=0); c.drawRect(skia.Rect(170, 140, 680, 540), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 140), (0, 540)], [hx('#0C1430'), hx('#4A3470')])))
    for _ in range(40): c.drawCircle(rnd.uniform(170, 680), rnd.uniform(140, 330), rnd.uniform(.8, 2), P('#FFFFFF', a=200))
    for (x, h) in [(170, 140), (250, 210), (360, 120), (440, 240), (560, 170)]:
        r.fill(rect(x, 540 - h, x + 90, 540), '#22265A', depth=0)
        for wy in range(int(540 - h + 12), 530, 20):
            for wx in range(x + 10, x + 80, 16):
                if rnd.random() < .35: c.drawRect(skia.Rect(wx, wy, wx + 7, wy + 10), P(WINDOW_LIT, a=180))
    c.drawRect(skia.Rect(420, 140, 432, 540), P('#E9E4D6')); c.drawRect(skia.Rect(170, 336, 680, 348), P('#E9E4D6'))
    r.fill(rect(130, 555, 720, 585), '#D9D2C0', depth=0)
    for k, x in enumerate((210, 300)): r.fill(rr(x, 500, x + 50, 556, 8), '#B85C3A', depth=0); [r.fill(poly([(x + 25, 500), (x + 25 + 40 * math.cos(a), 500 - 50 * abs(math.sin(a)) - 10), (x + 25 + 20 * math.cos(a + .3), 480)]), '#3E7D55') for a in (-2.6, -2.0, -1.2, -.5)]
    # cabinets + fridge
    r.fill(rect(1080, 90, 1820, 300), '#C9B48C', '#A8946C')
    for x in range(1080, 1820, 185): c.drawRect(skia.Rect(x + 10, 100, x + 175, 290), P('#8C7A55', stroke=3)); c.drawCircle(x + 150, 270, 6, P('#5A4A2A'))
    r.fill(rect(1080, 560, 1680, 760), '#C9B48C', '#A8946C'); r.fill(rect(1070, 545, 1690, 565), '#E9E4D6', depth=0)
    r.fill(rr(1700, 160, 1900, 760, 14), '#E3E6EE', '#B8BDCC'); c.drawLine(1710, 380, 1890, 380, P('#9AA0B4', stroke=3)); c.drawRect(skia.Rect(1720, 200, 1730, 340), P('#7A8098'))
    for (x, y, col) in [(1760, 230, GOLD), (1820, 280, '#C0392B'), (1780, 450, '#2F5D8C')]: r.fill(rr(x, y, x + 50, y + 60, 4), '#F3EEE2', depth=0); c.drawCircle(x + 25, y + 6, 7, P(col))
    r.fill(rect(0, 760, W, H), '#4A3A30', '#2E241C', 0)
    # hanging lamp over the table
    c.drawLine(960, 0, 960, 260, P('#1A1A22', stroke=4)); r.glow(960, 560, 520, LAMP_WARM, 120, 1.2, .7)
    lamp = poly([(900, 260), (1020, 260), (1080, 330), (840, 330)]); r.fill(lamp, GOLD, OBJ_AMBER_C97A10); r.glow(960, 336, 70, '#FFF0C0', 220, 1.5, .4)
    c.drawPath(poly([(850, 330), (1070, 330), (1400, 870), (520, 870)]), P('#FFD58A', a=34))
    # the retiree at the table, worried
    actor('retiree', 960, 1030, 1.0, ('facepalm', 'down'), face=.15, eyes='half', mouth='flat', brow=.6, sweat=0).draw(c, 1.0)
    # table + bills + calculator + mug
    top = poly([(420, 800), (1500, 800), (1640, 920), (280, 920)]); r.fill(top, '#9A6A44', '#7A4E30', 1)
    r.fill(rect(300, 920, 1620, 960), '#6A4228', depth=0); r.fill(rect(340, 960, 380, H), '#5A3620', depth=0); r.fill(rect(1540, 960, 1580, H), '#5A3620', depth=0)
    for i, (x, y, a, head, col) in enumerate([(600, 850, -8, 'PAST DUE', '#C0392B'), (780, 860, 5, 'RENT', '#2F5D8C'), (1080, 850, -4, 'FINAL NOTICE', '#C0392B'), (1260, 866, 9, 'CARD BILL', '#3A3A48')]):
        c.save(); c.rotate(a, x, y); pp = rr(x - 85, y - 52, x + 85, y + 52, 4); r.fill(pp, '#F6F2E8', '#E2DCCB', .6)
        text(c, head, x, y - 22, font('BarlowCondensed-Bold.ttf', 24), col, 'center')
        for k in range(4): c.drawLine(x - 64, y - 4 + k * 12, x + 64, y - 4 + k * 12, P('#9A9AAA', stroke=2))
        c.restore()
    r.fill(rr(930, 870, 1010, 930, 8), '#2B2E3A', depth=.6); c.drawRect(skia.Rect(940, 878, 1000, 894), P('#9FC9A0'))
    text(c, '-$412', 970, 893, font('BarlowCondensed-Bold.ttf', 17), '#1A2A1A', 'center')
    r.fill(rr(1400, 820, 1450, 880, 8), '#E9E4D6', depth=.6); c.drawOval(skia.Rect(1400, 814, 1450, 828), P('#4A2E1E'))
    vignette(c); label(c, 'KITCHEN (bills on the table)  +  THE RETIREE'); save(s, 3)

# ---------------------------------------------------------------------------------------------------------- 4 props sheet
def flat4():
    s = skia.Surface(W, H); c = s.getCanvas(); r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, H), '#2A3166', '#1A1F48'); c.drawOval(skia.Rect(200, 200, 1720, 1000), P('#4A55A0', blur=200, a=90))
    lab = font('BarlowCondensed-Bold.ttf', 26)
    def tag(x, y, t): text(c, t, x, y, lab, '#C9D2F0', 'center')
    def shadow(x, y, w): c.drawOval(skia.Rect(x - w, y - 12, x + w, y + 12), P('#000000', blur=10, a=110))
    # 1 AI chip
    x, y = 240, 280; shadow(x, y + 110, 120)
    for k in range(10): c.drawRect(skia.Rect(x - 95 + k * 20, y - 120, x - 87 + k * 20, y + 120), P(BRASS_OLD)); c.drawRect(skia.Rect(x - 120, y - 95 + k * 20, x + 120, y - 87 + k * 20), P(BRASS_OLD))
    r.fill(rr(x - 100, y - 100, x + 100, y + 100, 16), '#2A3570', '#151B40'); r.fill(rr(x - 60, y - 60, x + 60, y + 60, 10), '#3E4FA8', '#24306A')
    r.glow(x, y, 60, GOLD, 80); text(c, 'AI', x, y + 20, font('AlfaSlabOne-Regular.ttf', 54), GOLD, 'center'); tag(x, y + 160, 'AI CHIP')
    # 2 server rack
    x, y = 620, 300; shadow(x, y + 190, 110)
    r.fill(rr(x - 95, y - 180, x + 95, y + 190, 10), '#2B2E3A', '#16181F')
    for k in range(9):
        yy = y - 160 + k * 38; r.fill(rr(x - 80, yy, x + 80, yy + 30, 4), '#3A3E50', '#262936', 0)
        for j in range(5): c.drawCircle(x + 20 + j * 12, yy + 15, 4, P(GOLD if (j + k) % 3 else '#4FA3FF'))
        c.drawRect(skia.Rect(x - 70, yy + 10, x - 10, yy + 20), P('#1A1C25'))
    tag(x, y + 235, 'SERVER RACK')
    # 3 sealed crate
    x, y = 1000, 330; shadow(x, y + 120, 150)
    r.fill(poly([(x - 140, y - 60), (x + 60, y - 60), (x + 140, y - 120), (x - 60, y - 120)]), '#D9A866', OBJ_AMBER_C08C4C)
    r.fill(rect(x - 140, y - 60, x + 60, y + 120), OBJ_AMBER_C08C4C, OBJ_AMBER_9A6A34); r.fill(poly([(x + 60, y - 60), (x + 140, y - 120), (x + 140, y + 60), (x + 60, y + 120)]), OBJ_AMBER_9A6A34, '#7A5024')
    for k in range(4): c.drawLine(x - 140, y - 30 + k * 45, x + 60, y - 30 + k * 45, P('#8C5E2C', stroke=3))
    c.drawLine(x - 140, y - 60, x + 60, y + 120, P('#E9D9A6', stroke=14)); c.drawLine(x + 60, y - 60, x - 140, y + 120, P('#E9D9A6', stroke=14))
    text(c, 'FRAGILE', x - 40, y + 40, font('AlfaSlabOne-Regular.ttf', 30), '#7A1F1F', 'center'); tag(x, y + 190, 'SEALED CRATE')
    # 4 memo folder + gold stamp
    x, y = 1400, 300; shadow(x, y + 130, 160)
    r.fill(rr(x - 150, y - 120, x + 150, y + 120, 8), '#E2C28A', '#C9A66A'); r.fill(rr(x - 150, y - 140, x - 40, y - 110, 6), '#E2C28A', depth=0)
    r.fill(rr(x - 130, y - 100, x + 140, y + 100, 4), '#F6F2E8', '#E2DCCB', .4); c.drawRect(skia.Rect(x - 150, y - 30, x + 150, y + 10), P('#14213D'))
    text(c, 'TOP SECRET', x, y - 2, font('AlfaSlabOne-Regular.ttf', 30), '#F6F2E8', 'center')
    c.save(); c.rotate(-12, x + 40, y + 60); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 40, y + 30, x + 130, y + 90), 8, 8), P('#14213D', stroke=8)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 40, y + 30, x + 130, y + 90), 8, 8), P(GOLD, stroke=4))
    text(c, 'REPORTED', x + 45, y + 72, font('AlfaSlabOne-Regular.ttf', 28), GOLD, 'center'); c.restore(); tag(x, y + 180, 'MEMO FOLDER + STAMP')
    # 5 calendar
    x, y = 1720, 300; shadow(x, y + 120, 110)
    r.fill(rr(x - 100, y - 110, x + 100, y + 110, 12), '#F6F2E8', '#DCD5C4'); r.fill(rr(x - 100, y - 110, x + 100, y - 40, 12), '#C0392B', '#8E2A20', 0)
    for k in range(3): r.fill(rr(x - 60 + k * 50, y - 128, x - 48 + k * 50, y - 94, 5), '#6A6E80', depth=0)
    text(c, 'DAY', x, y - 58, font('BarlowCondensed-Bold.ttf', 30), '#FFFFFF', 'center'); text(c, '45', x, y + 70, font('AlfaSlabOne-Regular.ttf', 110), '#14213D', 'center'); tag(x, y + 160, 'CALENDAR')
    # 6 handcuffs
    x, y = 260, 760
    for dx in (-60, 60):
        c.drawCircle(x + dx, y, 62, P('#000000', stroke=26, blur=8, a=90)); c.drawCircle(x + dx, y, 58, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=22, Shader=skia.GradientShader.MakeLinear([(x + dx - 60, y - 60), (x + dx + 60, y + 60)], [hx('#E9EDF5'), hx('#8A90A4')])))
    for k in range(3): c.drawOval(skia.Rect(x - 20 + k * 14, y - 10, x - 4 + k * 14, y + 10), P('#B8BDCC', stroke=5))
    tag(x, y + 120, 'HANDCUFFS')
    # 7 newspaper
    x, y = 640, 760; shadow(x, y + 120, 160)
    c.save(); c.rotate(-6, x, y); r.fill(rect(x - 150, y - 110, x + 150, y + 110), '#F3EEE2', '#D9D2C0', .6)
    text(c, 'THE DAILY LEDGER', x, y - 78, font('SpecialElite-Regular.ttf', 22), '#3A3A48', 'center'); c.drawLine(x - 135, y - 66, x + 135, y - 66, P('#3A3A48', stroke=2))
    text(c, 'FUND FROZEN', x, y - 22, font('AlfaSlabOne-Regular.ttf', 40), '#14213D', 'center')
    r.fill(rect(x - 135, y, x - 10, y + 90), '#B8BDCC', '#8A90A4', 0)
    for k in range(6): c.drawLine(x + 5, y + 8 + k * 14, x + 135, y + 8 + k * 14, P('#9A9AAA', stroke=2))
    c.restore(); tag(x, y + 160, 'NEWSPAPER')
    # 8 phone with frozen withdrawal
    x, y = 1000, 740; shadow(x, y + 160, 90); r.glow(x, y, 160, '#4FA3FF', 70)
    r.fill(rr(x - 85, y - 160, x + 85, y + 160, 26), '#15151C', depth=0); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 72, y - 140, x + 72, y + 140), 14, 14), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, y - 140), (0, y + 140)], [hx('#1E3A6E'), hx('#0E1A36')])))
    text(c, 'WITHDRAWAL', x, y - 80, font('BarlowCondensed-Bold.ttf', 26), '#BFD7FF', 'center'); text(c, '$48,000', x, y - 40, font('AlfaSlabOne-Regular.ttf', 32), '#FFFFFF', 'center')
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 55, y + 10, x + 55, y + 26), 8, 8), P('#2A3A60')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 55, y + 10, x - 10, y + 26), 8, 8), P(GOLD))
    text(c, 'PROCESSING...', x, y + 64, font('BarlowCondensed-Bold.ttf', 24), GOLD, 'center'); tag(x, y + 200, 'PHONE SCREEN')
    # 9 police car
    x, y = 1420, 800; shadow(x, y + 60, 230)
    body = skia.Path(); body.moveTo(x - 220, y + 40); body.lineTo(x - 220, y - 10); body.lineTo(x - 120, y - 30); body.lineTo(x - 70, y - 90); body.lineTo(x + 90, y - 90); body.lineTo(x + 150, y - 30); body.lineTo(x + 220, y - 15); body.lineTo(x + 220, y + 40); body.close()
    r.fill(body, '#F3F3F6', '#C8CAD6'); c.drawRect(skia.Rect(x - 220, y - 5, x + 220, y + 20), P('#14213D'))
    for wx0, wx1 in ((-60, 10), (20, 85)): r.fill(poly([(x + wx0, y - 80), (x + wx1, y - 80), (x + wx1 + (25 if wx1 > 50 else 0), y - 34), (x + wx0 - (25 if wx0 < 0 else 0), y - 34)]), '#7FB4E8', '#3E6FA8', 0)
    text(c, 'POLICE', x, y + 16, font('BarlowCondensed-Bold.ttf', 24), '#FFFFFF', 'center')
    r.fill(rr(x - 30, y - 108, x + 30, y - 90, 6), '#14213D', depth=0); c.drawRect(skia.Rect(x - 28, y - 106, x, y - 92), P('#F35B04')); c.drawRect(skia.Rect(x, y - 106, x + 28, y - 92), P('#4F7BFF'))
    r.glow(x - 14, y - 99, 60, '#F35B04', 120); r.glow(x + 14, y - 99, 60, '#4F7BFF', 110)
    for wx in (-130, 130): c.drawCircle(x + wx, y + 42, 38, P('#1A1A22')); c.drawCircle(x + wx, y + 42, 16, P('#9AA0B4'))
    tag(x, y + 130, 'POLICE CAR')
    # 10 money: cash + coins + bag
    x, y = 1760, 800; shadow(x, y + 70, 140)
    bag = skia.Path(); bag.moveTo(x - 60, y - 70); bag.cubicTo(x - 150, y - 10, x - 140, y + 70, x, y + 70); bag.cubicTo(x + 140, y + 70, x + 150, y - 10, x + 60, y - 70); bag.close(); r.fill(bag, '#C9A66A', '#8C6A3A')
    r.fill(rr(x - 50, y - 92, x + 50, y - 66, 10), '#8C6A3A', depth=0); text(c, '$', x, y + 36, font('AlfaSlabOne-Regular.ttf', 70), '#5A3E14', 'center')
    for k, (cx_, cy_) in enumerate([(x - 110, y + 60), (x - 80, y + 72), (x + 100, y + 66)]): c.drawCircle(cx_, cy_, 20, P(GOLD)); c.drawCircle(cx_, cy_, 13, P('#FFD27A', stroke=3))
    tag(x, y + 130, 'MONEY BAG + COINS')
    label(c, 'LIBRARY PROPS  -  flat vector + soft shading'); save(s, 4)

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 5): globals()[f'flat{n}']()
