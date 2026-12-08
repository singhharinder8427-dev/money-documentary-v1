"""The money detective's emotion sheet (owner, 8 Dec 2026: "happy, sad, arrogant, angry - all emotions").
Each emotion = face (eyes, mouth, brows, one-brow lift, tear, sweat) + body (arms, head tilt) from kit.draw_char, so any shot can copy it:
   from characters.detective_emotions import EMOTIONS; kit.draw_char(c, x, y, s, cast.CAST['detective'], hat=True, **EMOTIONS['angry'])
   python3 characters/detective_emotions.py   -> characters/detective_emotions.png (1920x1080)"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parent
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
import skia
from engine import kit, cast
from engine.kit import draw_char, magnifier, notebook, fp
from engine.core import GOLD

EMOTIONS = {
 'happy':      dict(eyes='happy', mouth='smile', brow=.5, face=.15, arms=('down', 'gesture')),
 'laughing':   dict(eyes='happy', mouth='open', brow=.6, tilt=-7, arms=('hold', 'hold')),
 'sad':        dict(eyes='half', mouth='frown', brow=.2, brow_tilt=-.8, tilt=5, tear=.6, arms=('down', 'down')),
 'angry':      dict(eyes='dot', mouth='grit', brow=-.2, brow_tilt=1.0, arms=('down', 'count')),
 'arrogant':   dict(eyes='half', mouth='smirk', brow=0, brow_lift=.6, face=-.3, tilt=-6, arms=('cross', 'cross')),
 'shocked':    dict(eyes='wide', mouth='o', brow=1.0, arms=('gesture', 'gesture')),
 'scared':     dict(eyes='wide', mouth='wavy', brow=.7, brow_tilt=-.8, sweat=.95, arms=('hold', 'hold')),
 'confused':   dict(eyes='dot', mouth='flat', brow=0, brow_lift=.65, tilt=8, pupil=.6, arms=('shrug', 'hat')),
 'thinking':   dict(eyes='dot', mouth='flat', brow=.4, brow_tilt=.2, face=.25, pupil=.8, arms=('down', 'chin')),
 'suspicious': dict(eyes='half', mouth='smirk', brow=.1, brow_tilt=.5, face=-.3, pupil=-.7, arms=('count', 'hold')),   # + magnifier
 'disgusted':  dict(eyes='half', mouth='wavy', brow=.1, brow_tilt=.6, face=.5, tilt=5, arms=('push', 'down')),
 'case closed': dict(eyes='dot', mouth='smile', brow=.35, brow_tilt=.15, face=.3, pupil=.6, arms=('hold', 'point')),   # + notebook
}

def main():
    W, H = 1920, 1080; s_ = skia.Surface(W, H); c = s_.getCanvas(); spec = cast.CAST['detective']
    c.drawRect(skia.Rect(0, 0, W, H), kit.sp(kit.linear(0, 0, 0, H, [kit.col('#1A2A4E'), kit.col('#0B1230')])))
    f = skia.Font(skia.Typeface('DejaVu Sans', skia.FontStyle.Bold()), 38); fl = skia.Font(skia.Typeface('DejaVu Sans', skia.FontStyle.Bold()), 26)
    c.drawString('THE MONEY DETECTIVE  ·  emotions', 40, 56, f, fp(GOLD))
    s = .58
    for i, (name, kw) in enumerate(EMOTIONS.items()):
        col, row = i % 6, i // 6; x = 160 + col * 320 - (40 if name == 'case closed' else 0); floor = 500 + row * 500
        c.drawRect(skia.Rect(col * 320 + 6, floor - 410, col * 320 + 314, floor + 4), fp('#1E3157', 120))
        c.drawCircle(x, floor - 230, 120, fp(GOLD, 30, blur=50))
        c.drawLine(col * 320 + 6, floor, col * 320 + 314, floor, kit.ink(2, '#2B4A7A'))
        c.drawOval(skia.Rect(x - 46, floor - 8, x + 46, floor + 8), fp('#000000', 110, blur=5))
        draw_char(c, x, floor, s, spec, hat=True, **kw)
        if name == 'suspicious': magnifier(c, x, floor, s, kw['arms'], side=-1, angle=-25, skin=spec['skin']); notebook(c, x, floor, s, kw['arms'], side=1, skin=spec['skin'])
        if name == 'case closed': notebook(c, x, floor, s, kw['arms'], side=-1, skin=spec['skin'])
        c.drawString(name.upper(), x - fl.measureText(name.upper()) / 2, floor + 40, fl, fp('#FFFFFF'))
    p = HERE / 'detective_emotions.png'; s_.makeImageSnapshot().save(str(p), skia.kPNG); print(p)

if __name__ == '__main__': main()
