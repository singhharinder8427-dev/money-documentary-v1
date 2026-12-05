"""Paper props for "How Elon Musk Became the First Trillionaire" (5 Dec 2026). Built ONLY from engine/paper.py helpers (LOCKED paper look, rule 3e).
Research checklist first (CLAUDE.md 3f) - what the real thing contains:
  check          bank/payer name, check no., date, PAY TO THE ORDER OF, amount box, amount in words, memo, signature line, routing digits
  business card  name, title, company mark, contact line
  boarding pass  airline (generic), passenger, from -> to, one-way, date, flight, seat, barcode strip
  student ID     photo box (faceless), name, program, ID number, barcode
  loan form      title, applicant lines, amount requested, purpose, signature, 'for office use' box (+ DENIED stamp, gold)
  payroll stub   employer, employee, pay period, gross / net, 'stock award only'
  pay contract   title, 12 milestone boxes (tranches), salary line, two signature lines (+ CANCELED orange / RESTORED gold stamps)
  NASA folder    manila folder + tab, blue agency label, cover sheet: program, 12 flights, total, date
  tax form       generic 'individual tax return' (not a copy of any real form): lines, boxes, signature
  stock cert     ornate border, company, shares, holder, seal, signature
  fax            thermal paper: FAX header, TO / RE, one big line, timestamp
Run:  cd .claude/skills/documentary-animator && python ../../../videos/elon-trillionaire/props_elon.py  -> previews/props_sheet.png"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine import paper as PP
from engine.paper import card, T, bars, stamp, squiggle, P, INK, CORAL, BLUE, GREY, LINE, YEL
from engine.core import F_TITLE, F_TYPE, F_LABEL, GOLD, W, H
from engine.kit import FONT_HAND

NASA_BLUE = '#0B3D91'      # NASA blue (agency colour; used on its own badge/label only, rule 3b)

def line(c, x0, y0, x1, y1, w=2, col=INK): c.drawLine(x0, y0, x1, y1, P(col, stroke=w))
def box(c, x, y, w, h, col=INK, sw=2.5): c.drawRect(skia.Rect(x, y, x + w, y + h), P(col, stroke=sw))
def tick(c, x, y, s=22): p = skia.Path(); p.moveTo(x, y); p.lineTo(x + s * .35, y + s * .45); p.lineTo(x + s, y - s * .5); c.drawPath(p, P(BLUE, stroke=5))

def check(c, x, y, payer, no, date, payee, num, words, memo, rot=0, bank='BANK'):
    card(c, x, y, 640, 280, rot, '#EAF4FC', '#D9EBF8')
    T(c, payer, 30, 50, 24 if len(payer) > 16 else 30, INK, F_TITLE); T(c, no, 610, 36, 22, INK, F_TYPE, 'right'); T(c, date, 610, 72, 22, GREY, F_TYPE, 'right')
    T(c, 'PAY TO THE ORDER OF', 30, 122, 22, GREY); line(c, 270, 126, 440, 126); T(c, payee, 280, 114, 30, INK, FONT_HAND)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(450, 88, 615, 140), 8, 8), P('#FFFFFF')); T(c, num, 532, 124, 26, INK, F_TYPE, 'center')
    T(c, words, 36, 188, 30, INK, FONT_HAND); line(c, 30, 196, 440, 196); T(c, 'DOLLARS', 450, 194, 22, GREY)
    T(c, 'MEMO', 30, 252, 20, GREY); T(c, memo, 96, 250, 26, INK, FONT_HAND); line(c, 90, 256, 300, 256, 1.5)
    line(c, 360, 240, 610, 240); squiggle(c, 390, 226, 200); T(c, bank, 610, 262, 18, GREY, F_TYPE, 'right'); c.restore()

def blastar_check(c, x, y, rot=0):
    check(c, x, y, 'PC AND OFFICE TECHNOLOGY', 'NO. 0412', '1984', 'Elon Musk', '$500', 'Five hundred', 'game: Blastar', rot)

def check_22m(c, x, y, rot=0):
    check(c, x, y, 'COMPAQ COMPUTER', 'NO. 5530', 'JUNE 1999', 'Elon Musk', '$22,000,000', 'Twenty-two million', 'Zip2 sale', rot)

def check_ebay(c, x, y, rot=0):
    check(c, x, y, 'EBAY INC.', 'NO. 2002', 'OCT 2002', 'PayPal owners', '$1.5 BILLION', 'One and a half billion', 'PayPal sale', rot)

def check_twitter(c, x, y, rot=0):
    check(c, x, y, 'ELON MUSK', 'NO. 0044', 'OCT 2022', 'Twitter owners', '$44 BILLION', 'Forty-four billion', 'Twitter', rot)

def check_allin(c, x, y, rot=0):   # Dec 2008: no amount invented - the line says "almost the last money he has"
    check(c, x, y, 'ELON MUSK', 'NO. 2008', 'DEC 2008', 'Tesla Motors', 'ALMOST ALL', 'Almost all I have', 'Keep it going', rot)

def business_card(c, x, y, rot=0):
    card(c, x, y, 560, 320, rot, '#FFFFFF', '#F4F4F2')
    c.drawRect(skia.Rect(0, 0, 18, 320), P(GOLD)); c.drawCircle(470, 80, 46, P('#0B1230')); T(c, 'X', 470, 100, 64, GOLD, F_TITLE, 'center')
    T(c, 'X.COM', 56, 110, 64, INK, F_TITLE); T(c, 'THE ONLINE BANK', 58, 156, 28, GREY, F_LABEL)
    line(c, 58, 190, 500, 190, 2, LINE); T(c, 'Elon Musk', 58, 244, 40, INK, FONT_HAND); T(c, 'Founder & CEO', 58, 282, 26, GREY, F_TYPE); c.restore()

def boarding_pass(c, x, y, rot=0):
    card(c, x, y, 700, 300, rot, '#FBF9F2', '#F1EEE4')
    c.drawRect(skia.Rect(0, 0, 700, 70), P('#1F2E55')); T(c, 'BOARDING PASS', 30, 48, 34, '#FFFFFF', F_TITLE); T(c, 'ONE WAY', 670, 48, 34, GOLD, F_TITLE, 'right')
    T(c, 'FROM', 30, 118, 20, GREY); T(c, 'SOUTH AFRICA', 30, 160, 34, INK, F_TITLE); T(c, '>>', 392, 160, 34, GOLD, F_TITLE, 'center')
    T(c, 'TO', 440, 118, 20, GREY); T(c, 'CANADA', 440, 160, 34, INK, F_TITLE)
    T(c, 'PASSENGER', 30, 216, 20, GREY); T(c, 'MUSK / ELON', 30, 252, 32, INK, F_TYPE); T(c, 'DATE', 300, 216, 20, GREY); T(c, 'JUN 1989', 300, 252, 30, INK, F_TYPE)
    for i in range(24): c.drawRect(skia.Rect(500 + i * 7, 196, 500 + i * 7 + (2 + i % 3), 272), P(INK))
    c.restore()

def student_id(c, x, y, rot=0):
    card(c, x, y, 520, 330, rot, '#FFFFFF', '#F4F4F2')
    c.drawRect(skia.Rect(0, 0, 520, 64), P('#8C1D40')); T(c, 'GRADUATE STUDENT', 28, 44, 30, '#FFFFFF', F_TITLE); T(c, '1995', 492, 44, 30, '#FFFFFF', F_TITLE, 'right')
    c.drawRect(skia.Rect(28, 92, 168, 262), P('#DCE3EC')); c.drawCircle(98, 150, 28, P('#8E98A8')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(52, 186, 144, 262), 30, 30), P('#8E98A8'))
    T(c, 'MUSK, ELON', 214, 130, 36, INK, F_TYPE); T(c, 'PH.D. PROGRAM', 214, 176, 26, GREY, F_LABEL); T(c, 'ENERGY PHYSICS', 214, 212, 26, GREY, F_LABEL)
    T(c, 'DAY 2', 214, 262, 36, CORAL, F_TITLE)
    for i in range(30): c.drawRect(skia.Rect(28 + i * 15, 288, 28 + i * 15 + (3 + i % 3), 316), P(INK))
    c.restore()

def loan_form(c, x, y, rot=0, denied=True):
    card(c, x, y, 500, 640, rot)
    T(c, 'LOAN APPLICATION', 250, 72, 40, INK, F_TITLE, 'center'); line(c, 40, 92, 460, 92, 3, BLUE)
    for i, (a, b) in enumerate((('APPLICANT', 'Elon Musk'), ('OCCUPATION', 'Founder'), ('PURPOSE', 'Keep the company open'), ('AMOUNT', '$ 5,000,000'))):
        yy = 150 + i * 70; T(c, a, 40, yy - 8, 18, GREY); line(c, 40, yy + 30, 460, yy + 30, 1.5); T(c, b, 52, yy + 24, 30, INK, FONT_HAND)
    box(c, 40, 440, 420, 90, GREY, 2); T(c, 'FOR BANK USE ONLY', 52, 466, 18, GREY, F_TYPE); bars(c, 56, 484, 440, 2, gap=22, seed=4)
    squiggle(c, 60, 600, 150)
    if denied: stamp(c, 'DENIED', 290, 578, GOLD, rot=-9, size=68)
    c.restore()

def payroll_stub(c, x, y, rot=0):
    card(c, x, y, 560, 360, rot, '#FFFFFF', '#F4F4F2')
    c.drawRect(skia.Rect(0, 0, 560, 64), P('#E82127')); T(c, 'PAYROLL STATEMENT', 28, 44, 30, '#FFFFFF', F_TITLE)
    T(c, 'EMPLOYEE', 30, 112, 20, GREY); T(c, 'Elon Musk, CEO', 30, 146, 32, INK, F_TYPE)
    T(c, 'BASE SALARY', 30, 206, 22, GREY); T(c, '$0.00', 530, 206, 44, INK, F_TITLE, 'right'); line(c, 30, 222, 530, 222)
    T(c, 'PAID IN', 30, 280, 22, GREY); T(c, 'STOCK ONLY', 530, 282, 40, GOLD, F_TITLE, 'right'); c.restore()

CHECKS = ('Customers', 'Cars delivered', 'Robots', 'Robotaxis', 'Profit', 'Value 1', 'Value 2', 'Value 3', 'Value 4', 'Value 5', 'Value 6', 'Value 7')
def pay_contract(c, x, y, rot=0, state='open'):
    card(c, x, y, 560, 700, rot)
    T(c, 'CEO PERFORMANCE AWARD', 280, 70, 34, INK, F_TITLE, 'center'); T(c, 'SALARY: $0', 280, 118, 32, INK, F_TYPE, 'center'); line(c, 40, 136, 520, 136, 2, LINE)
    for i in range(12):
        bx, by = 50 + (i % 4) * 116, 170 + (i // 4) * 110
        box(c, bx, by, 96, 84, INK, 3); T(c, f'#{i + 1}', bx + 48, by + 40, 34, INK, F_TITLE, 'center'); T(c, '1% STOCK', bx + 48, by + 70, 17, GREY, F_LABEL, 'center')
        if state == 'open' and i == 0: tick(c, bx + 14, by + 28)
    T(c, 'IF THE COMPANY GROWS', 280, 530, 26, GREY, F_TYPE, 'center')
    line(c, 50, 640, 240, 640); line(c, 320, 640, 510, 640); squiggle(c, 70, 626, 150); squiggle(c, 340, 626, 150)
    if state == 'canceled': stamp(c, 'CANCELED', 290, 420, CORAL, rot=-14, size=92)
    if state == 'restored': stamp(c, 'RESTORED', 290, 420, GOLD, rot=-14, size=92)
    c.restore()

def nasa_folder(c, x, y, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-330, -250)
    for dx, dy in ((8, 10),): PP.fill(c, PP.poly([(0, 40), (660, 40), (660, 500), (0, 500)]), '#05081A')
    PP.fill(c, PP.poly([(0, 40), (230, 40), (260, 0), (400, 0), (430, 40), (660, 40), (660, 500), (0, 500)]), '#E9C987', '#D9B66E', shadow=14)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(60, 100, 600, 180), 8, 8), P(NASA_BLUE)); T(c, 'NASA', 90, 160, 54, '#FFFFFF', F_TITLE)
    c.drawCircle(560, 140, 30, P('#FFFFFF')); c.drawCircle(560, 140, 24, P(NASA_BLUE)); T(c, '*', 560, 152, 40, '#FFFFFF', F_TITLE, 'center')
    T(c, 'COMMERCIAL RESUPPLY', 40, 244, 36, INK, F_TITLE); T(c, 'SERVICES · SPACE STATION CARGO', 40, 288, 24, GREY, F_LABEL)
    c.drawRect(skia.Rect(40, 330, 620, 420), P('#FFFFFF')); T(c, '12 FLIGHTS', 60, 384, 38, INK, F_TITLE); T(c, '$1.6 BILLION', 600, 384, 38, BLUE, F_TITLE, 'right')
    T(c, 'DEC 23, 2008', 40, 470, 28, INK, F_TYPE); c.restore()

def tax_form(c, x, y, rot=0):
    card(c, x, y, 520, 660, rot)
    T(c, 'INDIVIDUAL TAX RETURN', 260, 70, 28, INK, F_TITLE, 'center'); T(c, 'TAXPAYER NAME', 40, 112, 18, GREY); line(c, 40, 152, 480, 152); T(c, 'Every American', 52, 146, 28, INK, FONT_HAND)
    for i in range(6):
        yy = 190 + i * 62; T(c, f'LINE {i + 1}', 40, yy, 22, GREY); box(c, 330, yy - 28, 150, 44, INK, 2); line(c, 120, yy + 6, 320, yy + 6, 1.2, LINE)
    T(c, 'TAX OWED', 40, 600, 30, INK, F_TITLE); box(c, 330, 566, 150, 52, CORAL, 3); T(c, '$ ____', 405, 604, 28, CORAL, F_TYPE, 'center'); c.restore()

def stock_certificate(c, x, y, rot=0):
    card(c, x, y, 700, 460, rot, '#FBF6E8', '#F3EAD2', r=4)
    for k, col in ((14, '#1F2E55'), (26, '#C9A45C'), (34, '#E2C98E')): c.drawRect(skia.Rect(k, k, 700 - k, 460 - k), P(col, stroke=4))
    T(c, 'SPACE EXPLORATION', 350, 96, 32, INK, F_TITLE, 'center'); T(c, 'TECHNOLOGIES CORP.', 350, 134, 32, INK, F_TITLE, 'center'); T(c, 'SHARES OF COMMON STOCK', 350, 172, 22, GREY, F_LABEL, 'center')
    T(c, '100', 350, 282, 100, BLUE, F_TITLE, 'center'); T(c, 'SHARES  ·  THE HOLDER IS THE OWNER', 350, 326, 22, INK, F_TYPE, 'center')
    c.drawCircle(590, 380, 48, P(GOLD)); c.drawCircle(590, 380, 36, P('#FBF6E8', stroke=4)); T(c, '★', 590, 396, 44, GOLD, F_TITLE, 'center'); squiggle(c, 70, 396, 220); c.restore()

def fax(c, x, y, rot=0):
    card(c, x, y, 520, 420, rot, '#F6F3EA', '#ECE8DC', r=2)
    T(c, 'FAX', 40, 74, 56, INK, F_TITLE); T(c, 'DEC 24, 2008  11:48 PM', 480, 62, 22, GREY, F_TYPE, 'right'); line(c, 40, 94, 480, 94, 3)
    T(c, 'TO:   TESLA MOTORS', 40, 150, 28, INK, F_TYPE); T(c, 'RE:   FINANCING ROUND', 40, 192, 28, INK, F_TYPE); line(c, 40, 214, 480, 214, 1.5, LINE)
    T(c, 'FUNDING', 260, 300, 70, INK, F_TITLE, 'center'); T(c, 'CLOSED', 260, 370, 70, BLUE, F_TITLE, 'center'); c.restore()

PROPS = {'blastar_check': (700, 340, blastar_check), 'check_22m': (700, 340, check_22m), 'business_card': (620, 380, business_card), 'boarding_pass': (760, 360, boarding_pass),
         'student_id': (580, 390, student_id), 'loan_form': (560, 700, loan_form), 'payroll_stub': (620, 420, payroll_stub), 'pay_contract': (620, 760, pay_contract),
         'pay_contract_canceled': (620, 760, lambda c, x, y, rot=0: pay_contract(c, x, y, rot, 'canceled')), 'pay_contract_restored': (620, 760, lambda c, x, y, rot=0: pay_contract(c, x, y, rot, 'restored')),
         'nasa_folder': (740, 560, nasa_folder), 'tax_form': (580, 720, tax_form), 'stock_certificate': (760, 520, stock_certificate), 'fax': (580, 480, fax),
         'check_ebay': (700, 340, check_ebay), 'check_twitter': (700, 340, check_twitter), 'check_allin': (700, 340, check_allin),
         'loan_form_blank': (560, 700, lambda c, x, y, rot=0: loan_form(c, x, y, rot, denied=False))}   # the DENIED stamp lands live (S43)

if __name__ == '__main__':
    OUT = HERE / 'previews'; OUT.mkdir(exist_ok=True)
    names = list(PROPS); cols = 4; rows = (len(names) + cols - 1) // cols; cw, ch = 780, 760
    surf = skia.Surface(cols * cw, rows * ch); c = surf.getCanvas(); c.clear(skia.Color(190, 150, 100))
    for i, n in enumerate(names):
        w_, h_, fn = PROPS[n]; c.save(); c.translate((i % cols) * cw, (i // cols) * ch); fn(c, cw / 2, ch / 2 - 10, 0); c.restore()
        PP.T(c, n, (i % cols) * cw + cw / 2, (i // cols) * ch + ch - 20, 26, '#FFFFFF', F_LABEL, 'center')
    surf.makeImageSnapshot().save(str(OUT / 'props_sheet.png'), skia.kPNG); print(OUT / 'props_sheet.png')
