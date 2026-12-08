"""Dirty Dollar rebrand around the money detective (owner, 8 Dec 2026; format THE DIRTY DOLLAR FILES, CLAUDE.md 4f).
New files only - the old CEO profile / banner (make_branding.py) stay untouched until the owner picks.
   python3 branding/make_detective_branding.py
   -> branding/profile_detective_800.png      (profile photo, 800x800, no text; YouTube shows it as a circle)
   -> branding/banner_detective_2560x1440.png (banner; everything that matters inside the 1546x423 phone-safe strip)
   -> branding/preview_detective_branding.png (how both look on a phone: circle crop + the strip a phone shows)"""
import sys, math, pathlib, skia
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / '.claude' / 'skills' / 'documentary-animator'))
from engine import kit
from engine.cast import CAST
from engine.core import NAVY, GOLD, WHITE, F_TITLE, F_LABEL
from engine.kit import fp, ink, rect, draw_char, magnifier, notebook
from make_branding import dotted_bg, coin

DET = CAST['detective']; RIM = '#9FB8F0'; RED = '#C8102E'; MANILA = '#E2C285'; MANILA_D = '#C9A462'
SAFE = (507, 508, 2053, 931)   # YouTube banner area visible on every device

def rays(c, cx, cy, size, n=16, a=38):
    for i in range(n):
        t = i / n * 2 * math.pi; p = skia.Path(); p.moveTo(cx, cy)
        p.lineTo(cx + math.cos(t - .09) * size, cy + math.sin(t - .09) * size); p.lineTo(cx + math.cos(t + .09) * size, cy + math.sin(t + .09) * size); p.close()
        c.drawPath(p, fp(GOLD, a))

def profile(path, size=800):
    """The detective peering through his gold magnifier, knowing smirk; gold rays; no text (owner rule)."""
    s = skia.Surface(size, size); c = s.getCanvas(); c.drawImage(dotted_bg(size, size), 0, 0)
    R = size / 2; rays(c, R, R * .9, size); c.drawCircle(R, R * .85, size * .34, fp(GOLD, 70, blur=size * .08))
    sc = size / 400; feet = size * .55 + sc * 461; arms = ('down', 'count')
    draw_char(c, R, feet, sc, DET, face=-.12, eyes='dot', pupil=.4, mouth='smirk', brow=.1, brow_tilt=.35, arms=arms, hat=True, light=-1, rim=RIM)
    magnifier(c, R, feet, sc, arms, side=1, angle=-40, skin=DET['skin'])
    for inset, wd in ((size * .03, size * .025), (size * .075, size * .01)): c.drawCircle(R, R, R - inset, ink(wd, '#9DB0DA'))
    s.makeImageSnapshot().save(path, skia.kPNG)

def case_file(c, x, y, w, h, rot=-6):
    """Manila case folder with a tab, typed label and a red CASE OPEN stamp (the series' signature prop)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect(-w / 2 + 14, -h / 2 + 20, w / 2 + 14, h / 2 + 20), fp((0, 0, 0), 120, blur=14))
    rect(c, -w / 2, -h / 2 - 34, -w / 2 + w * .38, -h / 2 + 6, MANILA_D, 6, r=12)                    # tab
    rect(c, -w / 2, -h / 2, w / 2, h / 2, MANILA, 6, r=10)
    ft = skia.Font(F_LABEL, 30); c.drawString('CASE FILE  No. 001', -w / 2 + 34, -h / 2 + 62, ft, fp('#3A2A12'))
    rect(c, -w / 2 + 30, -h / 2 + 86, w / 2 - 30, -h / 2 + 140, '#F6EFE2', 3, r=4)
    t = 'THE DIRTY DOLLAR FILES'; fl = skia.Font(F_TITLE, 34); fl.setSize(34 * min(1, (w - 84) / fl.measureText(t)))
    c.drawString(t, -fl.measureText(t) / 2, -h / 2 + 113 + fl.getSize() * .36, fl, fp(NAVY))
    c.save(); c.translate(w * .05, h * .3); c.rotate(-10)
    fs = skia.Font(F_TITLE, 46); t = 'CASE OPEN'; tw = fs.measureText(t)
    rect(c, -tw / 2 - 20, -46, tw / 2 + 20, 18, None, 6, r=10, v=RED); c.drawString(t, -tw / 2, 4, fs, fp(RED)); c.restore()
    c.restore()

def evidence_strings(c, W):
    """Faint evidence board across the top (desktop / TV only): pinned notes joined by red string."""
    pins = [(180, 180), (620, 330), (980, 140), (1420, 300), (1860, 120), (2300, 280), (2420, 120)]
    for (a, b) in zip(pins, pins[1:]): c.drawLine(a[0], a[1], b[0], b[1], ink(5, RED, 150))
    for i, (px, py) in enumerate(pins):
        c.save(); c.translate(px, py + 40); c.rotate(-6 + (i * 5) % 12)
        rect(c, -70, -40, 70, 60, '#F6EFE2', 0, r=3)
        if i % 2: c.drawRect(skia.Rect(-58, -28, 58, 30), fp('#7A8AA8')); c.drawCircle(0, -2, 16, fp('#B9C4DA')); c.drawRect(skia.Rect(-20, 14, 20, 30), fp('#B9C4DA'))
        else: [c.drawLine(-54, -22 + k * 16, 54 - (k % 2) * 30, -22 + k * 16, ink(3, '#6A7280')) for k in range(5)]
        c.drawRect(skia.Rect(-70, -40, 70, 60), fp('#0B1230', 95)); c.restore()
        kit.circ(c, px, py, 10, RED, 3)

def banner(path, W=2560, H=1440):
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawImage(dotted_bg(W, H, P=10.0), 0, 0)
    evidence_strings(c, W)
    x0, y0, x1, y1 = SAFE; cx = W / 2
    c.drawCircle(760, 760, 330, fp(GOLD, 50, blur=90))
    S = .85; FEET = 1062; arms = ('hold', 'point')                                            # detective bust in the strip, pointing at the title
    draw_char(c, 720, FEET, S, DET, face=.35, eyes='dot', pupil=.6, mouth='smirk', brow=.3, brow_tilt=.2, arms=arms, hat=True, light=-1, rim=RIM)
    notebook(c, 720, FEET, S, arms, side=-1, skin=DET['skin'])
    case_file(c, 1830, 735, 330, 250)
    f = skia.Font(F_TITLE, 132)
    for word, col, y in (('DIRTY', WHITE, 690), ('DOLLAR', GOLD, 830)):
        w = f.measureText(word); c.drawString(word, cx - w / 2 + 7, y + 9, f, fp((0, 0, 0), 140, blur=6))
        c.drawString(word, cx - w / 2, y, f, ink(16, '#0A1124')); c.drawString(word, cx - w / 2, y, f, fp(col))
    coin(c, cx, 575, 46)
    tag = 'EVERY FORTUNE LEAVES A TRAIL'; ft = skia.Font(F_LABEL, 40); tw = ft.measureText(tag)
    rect(c, cx - tw / 2 - 30, 856, cx + tw / 2 + 30, 914, NAVY, 5, r=10); c.drawString(tag, cx - tw / 2, 899, ft, fp(WHITE))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(24, 24, W - 24, H - 24), 40, 40), ink(14, '#9DB0DA'))
    s.makeImageSnapshot().save(path, skia.kPNG)

def preview(prof, ban, path):
    """Owner preview: the banner as a phone shows it (safe strip) + the profile as a circle, plus the full banner small."""
    from PIL import Image, ImageDraw
    b = Image.open(ban).convert('RGB'); p = Image.open(prof).convert('RGBA')
    out = Image.new('RGB', (1600, 1150), (10, 14, 30)); d = ImageDraw.Draw(out)
    strip = b.crop(SAFE).resize((1546, 423)); out.paste(strip, (27, 60)); d.text((27, 30), 'PHONE: the banner strip phones show', fill=(255, 210, 63))
    m = Image.new('L', p.size, 0); ImageDraw.Draw(m).ellipse((0, 0) + p.size, fill=255)
    pc = p.resize((260, 260)); out.paste(pc, (40, 520), m.resize((260, 260))); d.text((40, 495), 'PROFILE (as a circle)', fill=(255, 210, 63))
    out.paste(b.resize((1200, 675)), (360, 520 - 25 + 25)); d.text((360, 495), 'FULL BANNER (desktop / TV show more)', fill=(255, 210, 63))
    dd = ImageDraw.Draw(out); sx = 1200 / 2560; dd.rectangle((360 + SAFE[0] * sx, 520 + SAFE[1] * sx, 360 + SAFE[2] * sx, 520 + SAFE[3] * sx), outline=(255, 210, 63), width=2)
    out.save(path)

if __name__ == '__main__':
    p, b = str(HERE / 'profile_detective_800.png'), str(HERE / 'banner_detective_2560x1440.png')
    profile(p); banner(b); preview(p, b, str(HERE / 'preview_detective_branding.png')); print('saved')
