"""Brand character design (owner, 8 Dec 2026): THE MONEY DETECTIVE - the channel's fixed face who draws the conclusions at
key moments (hook, chapter ends, ending), speaking with the narrator's voice. 3 looks in the LOCKED cast style (kit.draw_char)
for the owner to pick from. Not used in any video until the owner approves one.
   python3 characters/detective_preview.py   -> characters/detective_options.png (1920x1080)

Checklist (a detective at a glance, researched before building): fedora with a band and a dented crown, belted trench coat
(wide notched lapels, turned-up collar, epaulettes, double-breasted buttons, knee length), magnifying glass, pocket notepad,
a sharp knowing look. Brand link: the brand-gold hat band, belt buckle and magnifier rim on every look.
Kit pieces added for him (8 Dec 2026): outfit='trench' (+ spec 'belt', 'lapel'), hat_style='fedora', kit.magnifier(), kit.notebook()."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parent
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine import kit
from engine.kit import draw_char, magnifier, notebook, fp
from engine.core import GOLD

BASE = dict(outfit='trench', hat_style='fedora', hat_band=GOLD, shirt='#F4EFE2')
LOOKS = [
 ('A', 'CLASSIC', 'camel trench, brown fedora, navy tie',
  dict(BASE, skin='#E9B98F', skin_d='#CC9A6E', suit='#C8A064', suit_d='#A07A44', lapel='#B88E52', belt='#97703C', tie='#14213D',
       hair='slick', hair_col='#2A1A12', hat_col='#4A3426', pants='#3A3230', shoes='#2A1E18')),
 ('B', 'MODERN', 'navy trench, gold tie, glasses, beard',
  dict(BASE, skin='#B97A50', skin_d='#9A6038', suit='#2E3A5C', suit_d='#1F2842', lapel='#3A4870', belt='#1A2036', tie=GOLD,
       hair='buzz', hair_col='#121212', beard=True, beard_col='#1A1A1A', glasses=True, glasses_style='rect', hat_col='#262A36',
       pants='#1B2030', shoes='#121212')),
 ('C', 'VETERAN', 'grey trench, silver hair, moustache',
  dict(BASE, skin='#F0CDA4', skin_d='#D2AC80', suit='#8C8F98', suit_d='#6A6D76', lapel='#7C7F88', belt='#5A5D66', tie='#7E1C24',
       hair='slick', hair_col='#A2A2AE', moustache=True, moustache_col='#A2A2AE', hat_col='#2E2E38', pants='#3E4048', shoes='#23201E')),
]
FACES = [('hmm...', dict(face=.3, eyes='half', mouth='flat', brow=.2, brow_tilt=.4)),
         ('found it!', dict(face=-.15, eyes='wide', mouth='o', brow=.9, brow_tilt=-.3)),
         ('case closed', dict(face=-.3, eyes='dot', mouth='smirk', brow=.35, brow_tilt=.2))]
# owner, 8 Dec 2026: "I like A, how about black glasses" -> A without / with black square frames / with round frames
_A = LOOKS[0][3]
GLASSES = [('A', 'AS BEFORE', 'no glasses', _A),
           ('A1', 'SQUARE FRAMES', 'black square glasses', dict(_A, glasses=True, glasses_style='rect')),
           ('A2', 'ROUND FRAMES', 'black round glasses', dict(_A, glasses=True))]
# owner, 8 Dec 2026: "can we do him in Sherlock Holmes style" -> deerstalker + Inverness cape coat in check tweed (no pipe)
_SH = dict(_A, outfit='inverness', hat_style='deerstalker', suit='#A9875A', suit_d='#86663E', lapel='#8E6E44', hat_col='#A9875A',
           hat_d='#86663E', check='#4A3220', check2=GOLD, hat_band=GOLD)
SHERLOCK = [('S1', 'SHERLOCK', 'brown check tweed, deerstalker', _SH),
            ('S2', 'SHERLOCK + GLASSES', 'the same with black square glasses', dict(_SH, glasses=True, glasses_style='rect')),
            ('S3', 'GREY SHERLOCK', 'grey check tweed, black glasses', dict(_SH, suit='#8E929C', suit_d='#6C707A', lapel='#747882', hat_col='#8E929C',
                                                                       hat_d='#6C707A', check='#3A3D46', glasses=True, glasses_style='rect'))]
# owner, 8 Dec 2026: "A1 square frame is good but do the coat colour in matte black" (matte = no shine stripe; a soft black so the ink lines still read)
_A1 = dict(_A, glasses=True, glasses_style='rect')
_BLK = dict(_A1, suit='#2F2F36', suit_d='#222228', lapel='#3B3B44', belt='#1C1C21', gloss=False, pants='#26262C', shoes='#18181C')
BLACK = [('A1', 'CAMEL (BEFORE)', 'camel trench, brown fedora', _A1),
         ('A1-B', 'MATTE BLACK', 'matte black trench, brown fedora', _BLK),
         ('A1-BB', 'ALL BLACK', 'matte black trench, black fedora', dict(_BLK, hat_col='#1E1E24'))]
W, H, FLOOR = 1920, 1080, 925

def font(sz, bold=True): return skia.Font(skia.Typeface('DejaVu Sans', skia.FontStyle.Bold() if bold else skia.FontStyle.Normal()), sz)
def centred(c, s, x, y, f, col): c.drawString(s, x - f.measureText(s) / 2, y, f, fp(col))
def shadow(c, x, s): c.drawOval(skia.Rect(x - 78 * s, FLOOR - 12 * s, x + 78 * s, FLOOR + 14 * s), fp('#000000', 110, blur=7))

def main(looks=LOOKS, out='detective_options.png', title='pick a look: A, B or C'):
    s_ = skia.Surface(W, H); c = s_.getCanvas()
    c.drawRect(skia.Rect(0, 0, W, H), kit.sp(kit.linear(0, 0, 0, H, [kit.col('#1A2A4E'), kit.col('#0B1230')])))
    c.drawRect(skia.Rect(0, FLOOR, W, H), fp('#091029')); c.drawLine(0, FLOOR, W, FLOOR, kit.ink(3, '#2B4A7A'))
    c.drawString('THE MONEY DETECTIVE  ·  ' + title, 40, 58, font(38), fp(GOLD))
    for i, (key, name, desc, spec) in enumerate(looks):
        col = i * 640
        if i: c.drawLine(col, 90, col, FLOOR - 10, kit.ink(2, '#2B4A7A', 160))
        c.drawCircle(col + 300, 700, 260, fp(GOLD, 34, blur=90))
        # row 1: face close-ups (the same character, three moods he needs for "drawing conclusions")
        for k, (lab, kw) in enumerate(FACES):
            x0, y0, bw, bh = col + 16 + k * 207, 92, 195, 214; sh = .62
            box = skia.RRect.MakeRectXY(skia.Rect(x0, y0, x0 + bw, y0 + bh), 14, 14)
            c.drawRRect(box, fp('#1E3157')); c.save(); c.clipRRect(box, doAntiAlias=True)
            c.drawCircle(x0 + bw / 2, y0 + 92, 90, fp(GOLD, 50, blur=40))
            draw_char(c, x0 + bw / 2, y0 + 4 + 635 * sh, sh, spec, hat=True, **kw); c.restore()
            c.drawRRect(box, kit.ink(2.5, '#2B4A7A')); centred(c, lab, x0 + bw / 2, y0 + bh + 28, font(22, False), '#C9D4EE')
        # row 2, left: investigating - magnifier raised, notepad in the other hand
        s = .76; x = col + 182; arms = ('count', 'hold'); shadow(c, x, s)
        draw_char(c, x, FLOOR, s, spec, face=-.25, eyes='dot', pupil=-.7, mouth='smirk', brow=.45, brow_tilt=.25, arms=arms, hat=True)
        notebook(c, x, FLOOR, s, arms, side=1, skin=spec['skin']); magnifier(c, x, FLOOR, s, arms, side=-1, angle=-25, skin=spec['skin'])
        # row 2, right: the conclusion - checks his notes, points at the evidence
        x = col + 410; arms = ('hold', 'point'); shadow(c, x, s)
        draw_char(c, x, FLOOR, s, spec, face=.3, eyes='dot', pupil=.6, mouth='smile', brow=.3, brow_tilt=.15, arms=arms, hat=True)
        notebook(c, x, FLOOR, s, arms, side=-1, skin=spec['skin'])
        c.drawString(f'{key}  {name}', col + 40, 1004, font(40), fp('#FFFFFF')); c.drawString(desc, col + 40, 1044, font(23, False), fp('#9DB0DA'))
        c.drawString('investigating', col + 120, FLOOR + 27, font(18, False), fp('#7F93C0')); c.drawString('the conclusion', col + 352, FLOOR + 27, font(18, False), fp('#7F93C0'))
    p = HERE / out; s_.makeImageSnapshot().save(str(p), skia.kPNG); print(p)

if __name__ == '__main__':
    if sys.argv[1:2] == ['glasses']: main(GLASSES, 'detective_A_glasses.png', 'look A with black glasses?')
    elif sys.argv[1:2] == ['sherlock']: main(SHERLOCK, 'detective_sherlock.png', 'Sherlock Holmes style?')
    elif sys.argv[1:2] == ['black']: main(BLACK, 'detective_A1_black.png', 'A1 in a matte black coat')
    else: main()
