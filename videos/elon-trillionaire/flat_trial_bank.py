"""Owner trial (5 Dec 2026): First City Bank drawn FLAT with faked depth (no 3D engine) - one still.
Same place as the locked 3D BankLobby, in the flat-vector look: soft gradients, no outlines on the place, soft shadows,
light glows, and 3 depth layers (far wall / counter / queue in front) so a clip can slide them at different speeds.
   cd .claude/skills/documentary-animator && python ../../../videos/elon-trillionaire/flat_trial_bank.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
sys.path.insert(0, str(REPO / 'experiments' / 'style-looks'))
import skia
from detailed import P, poly, rr, rect, text, font, R
from engine.actor import Actor
from engine.core import W, H, GOLD, BRASS
from engine import brandvig

AL, BC = 'AlfaSlabOne-Regular.ttf', 'BarlowCondensed-Bold.ttf'
def grad(c, r_, a, b): c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
    [(r_.left(), r_.top()), (r_.left(), r_.bottom())], [skia.Color(*_rgb(a)), skia.Color(*_rgb(b))])))
def _rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def shadow(c, x, y, w, a=120): c.drawOval(skia.Rect(x - w, y - w * .13, x + w, y + w * .13), P('#000000', blur=w * .12 + 4, a=a))
def glow(c, x, y, r_, col, a): c.drawOval(skia.Rect(x - r_, y - r_, x + r_, y + r_), P(col, blur=r_ * .45, a=a))
def layer_surface(): s = skia.Surface(W, H); s.getCanvas().clear(skia.ColorTRANSPARENT); return s

FLOOR_Y, COUNTER_Y, COUNTER_FRONT = 820, 610, 800       # floor line at the back wall, counter top, bottom of counter front
WIN = [(500, 740), (760, 1000), (1020, 1260), (1280, 1520)]  # 4 teller windows (x0, x1)

def far(c):
    """Back wall, ceiling, sign, TV, vault, posters, floor - everything behind the tellers."""
    r = R(c, 'vector')
    grad(c, skia.Rect(0, 0, W, 110), '#141B3F', '#1E2756')                      # ceiling
    grad(c, skia.Rect(0, 110, W, FLOOR_Y), '#2E3770', '#1C2452')                # navy wall
    c.drawRect(skia.Rect(0, 104, W, 116), P(BRASS))                              # brass cornice
    for x in (320, 960, 1600):                                                   # pendant lamps + light on the wall
        c.drawLine(x, 0, x, 52, P('#0B1230', stroke=4)); r.fill(poly([(x - 46, 82), (x + 46, 82), (x + 22, 52), (x - 22, 52)]), BRASS, '#9A7420')
        glow(c, x, 120, 230, '#FFD58A', 70); c.drawOval(skia.Rect(x - 30, 76, x + 30, 92), P('#FFF3D0'))
    text(c, 'FIRST CITY BANK', 960, 178, font(AL, 64), GOLD, 'center')            # gold bank name
    # wall TV - the hero screen (light page, easy to read; same words as the 3D version)
    tx0, ty0, tx1, ty1 = 700, 200, 1220, 398
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(tx0 + 10, ty0 + 14, tx1 + 10, ty1 + 14), 10, 10), P('#000000', blur=12, a=120))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(tx0 - 12, ty0 - 12, tx1 + 12, ty1 + 12), 12, 12), P('#14161C'))
    grad(c, skia.Rect(tx0, ty0, tx1, ty1), '#FFFFFF', '#EEF1F6')
    for gx in range(tx0, tx1, 24): c.drawLine(gx, ty0, gx, ty1, P('#D9E2EE', stroke=1))
    for gy in range(ty0, ty1, 24): c.drawLine(tx0, gy, tx1, gy, P('#D9E2EE', stroke=1))
    c.drawRect(skia.Rect(tx0, ty0, tx1, ty0 + 40), P('#E8505B')); text(c, 'BREAKING', tx0 + 18, ty0 + 30, font(BC, 28), '#FFFFFF')
    text(c, 'FIRST PERSON EVER', 960, ty0 + 100, font(AL, 42), '#1E2230', 'center')
    fw = font(AL, 42); w1, w2, gap = fw.measureText('WORTH'), fw.measureText('$1 TRILLION'), 22; x0_ = 960 - (w1 + gap + w2) / 2   # measured, no overlap
    text(c, 'WORTH', x0_, ty0 + 166, fw, '#1E2230'); text(c, '$1 TRILLION', x0_ + w1 + gap, ty0 + 166, fw, '#2F6FD6')
    glow(c, 960, 420, 300, '#DCE8FF', 40)                                        # screen light spilling down
    # open vault door on the left wall
    c.drawCircle(250, 420, 168, P('#141A3C'))                                    # vault opening
    grad(c, skia.Rect(160, 300, 340, 600), '#3A4270', '#20264A'); [c.drawRect(skia.Rect(178 + k * 34, 320, 192 + k * 34, 600), P('#2A3160')) for k in range(5)]
    c.drawCircle(250, 420, 168, P('#9AA3B8', stroke=16))
    r.fill(rr(392, 266, 470, 576, 36), '#C9CFDA', '#8E96A8'); c.drawCircle(431, 420, 26, P('#6E768A', stroke=7))   # swung-open door edge
    for k in range(6): c.drawLine(431, 420, 431 + 22 * (1 if k % 2 else -1), 420 + (k - 3) * 9, P('#6E768A', stroke=5))
    text(c, 'VAULT', 250, 640, font(BC, 30), '#C9CFDA', 'center')
    # product posters on the right wall (real US bank lobby)
    for i, (t1, t2, col) in enumerate((('HOME', 'LOANS', '#2F6FD6'), ('STUDENT', 'LOANS', '#E8505B'), ('AUTO', 'LOANS', '#3A9A8A'), ('SAVINGS', '& CDs', '#E8A33A'))):
        x0 = 1590 + (i % 2) * 160; y0 = 250 + (i // 2) * 200
        c.drawRect(skia.Rect(x0 + 6, y0 + 8, x0 + 136, y0 + 178), P('#000000', blur=6, a=100))
        r.fill(rect(x0, y0, x0 + 130, y0 + 170), '#FFFFFF', '#EDEAE2'); c.drawRect(skia.Rect(x0, y0, x0 + 130, y0 + 58), P(col))
        text(c, t1, x0 + 65, y0 + 100, font(BC, 28), '#1E2230', 'center'); text(c, t2, x0 + 65, y0 + 134, font(BC, 28), '#1E2230', 'center')
    # floor: warm marble tiles with soft lamp reflections
    grad(c, skia.Rect(0, FLOOR_Y, W, H), '#CDBF9F', '#A8946E')
    for x in range(-1200, W + 1300, 150): c.drawLine(960 + (x - 960) * 2.6, H, x, FLOOR_Y, P('#B4A07C', stroke=2))
    for y in (850, 900, 970, 1060): c.drawLine(0, y, W, y, P('#B4A07C', stroke=2))
    for x in (320, 960, 1600): c.drawOval(skia.Rect(x - 120, 880, x + 120, 940), P('#FFF3D0', blur=26, a=60))

def near(c):
    """The counter with its glass windows: stands in front of the tellers and hides them below the waist (World 'front' layer)."""
    r = R(c, 'vector')
    for i, (x0, x1) in enumerate(WIN):
        c.drawRect(skia.Rect(x0, 470, x1, COUNTER_Y), P('#CFE0F2', a=30))                                       # glass tint
        c.drawPath(poly([(x0 + 14, 470), (x0 + 60, 470), (x0 + 24, COUNTER_Y - 8), (x0 + 14, COUNTER_Y - 8)]), P('#FFFFFF', a=40))  # glass sheen
    for x in [w[0] for w in WIN] + [WIN[-1][1]]: c.drawRect(skia.Rect(x - 8, 470, x + 8, COUNTER_Y), P(BRASS)); c.drawCircle(x, 470, 11, P(BRASS))
    r.fill(rect(470, COUNTER_Y, 1550, COUNTER_Y + 26), '#A06A3E', '#7A4E2A')                                  # walnut top
    c.drawRect(skia.Rect(470, COUNTER_Y + 26, 1550, COUNTER_Y + 34), P(BRASS))
    r.fill(rect(480, COUNTER_Y + 34, 1540, COUNTER_FRONT), '#6E4426', '#4E2E18')                               # front panel
    for x in range(480, 1540 - 116, 132): r.fill(rr(x + 16, COUNTER_Y + 62, x + 116, COUNTER_FRONT - 24, 6), '#7A4E2C', '#5A361E')
    for i, (x0, x1) in enumerate(WIN):   # teller number plates on the counter front (open-top glass screens keep heads clear)
        r.fill(rr((x0 + x1) / 2 - 64, COUNTER_Y + 40, (x0 + x1) / 2 + 64, COUNTER_Y + 78, 6), '#0B1230'); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect((x0 + x1) / 2 - 64, COUNTER_Y + 40, (x0 + x1) / 2 + 64, COUNTER_Y + 78), 6, 6), P(BRASS, stroke=3))
        text(c, f'TELLER {i + 1}', (x0 + x1) / 2, COUNTER_Y + 68, font(BC, 26), GOLD, 'center')
    c.drawRect(skia.Rect(470, COUNTER_FRONT, 1550, COUNTER_FRONT + 14), P('#3A2212'))                         # kick plate
    c.drawRect(skia.Rect(470, COUNTER_FRONT + 14, 1550, COUNTER_FRONT + 40), P('#000000', blur=14, a=90))     # contact shadow
    r.fill(rr(930, COUNTER_Y - 48, 994, COUNTER_Y - 2, 4), '#1A1C22', '#2A2D36'); c.drawRect(skia.Rect(956, COUNTER_Y - 2, 968, COUNTER_Y + 2), P('#1A1C22'))  # teller terminal
    r.fill(rr(560, COUNTER_Y - 12, 640, COUNTER_Y, 3), '#6FAF6A', '#4E8A4C')                                  # cash bundle

def fore(c):
    """Queue in front of the camera: brass posts + navy rope + customers seen from behind (faceless, no outlines)."""
    for x in (120, 560, 1360, 1800):
        shadow(c, x, 1048, 34, 90); c.drawRect(skia.Rect(x - 7, 900, x + 7, 1046), P(BRASS)); c.drawOval(skia.Rect(x - 26, 1036, x + 26, 1052), P('#9A7420')); c.drawCircle(x, 898, 13, P(BRASS))
    for a, b in ((120, 560), (1360, 1800)):
        c.drawPath(skia.Path().moveTo(a, 906).quadTo((a + b) / 2, 960, b, 906), P('#1E2A6E', stroke=12))
    for x, s, body in ((330, .8, '#5A4A6E'), (640, .72, '#3E5470'), (1580, .78, '#6E5040')):   # backs of heads + shoulders, clear of the tellers
        top = 1080 - 190 * s; hy = top - 52 * s
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 130 * s, top, x + 130 * s, H + 40), 64 * s, 64 * s), P(body))
        c.drawCircle(x, hy, 72 * s, P('#2A2230'))
        c.drawCircle(x - 20 * s, hy - 20 * s, 44 * s, P('#FFFFFF', blur=18, a=22))                           # soft rim light from the lamps

def build():
    lay = {}
    for k, fn in (('far', far), ('near', near), ('fore', fore)):
        s = layer_surface(); fn(s.getCanvas()); lay[k] = s.makeImageSnapshot()
    for k in ('far', 'near'):   # brand vignette baked in once (213 ms per frame if drawn live), background layers only
        s = layer_surface(); brandvig.layer(s.getCanvas(), lay[k], 1000, 420); lay[k + '_v'] = s.makeImageSnapshot()
    return lay

def still(path):
    lay = build(); s = skia.Surface(W, H); c = s.getCanvas()
    teller = Actor('clerk', 850, 812, .72, face=-.15, light=1, mouth='o', brow=.5)
    banker = Actor('banker', 1140, 806, .68, face=-.3, light=1, mouth='smile')
    fx, fy = brandvig.subject_of([teller, banker])
    brandvig.layer(c, lay['far'], fx, fy)                    # background only gets the brand vignette
    for a in (banker, teller): a.draw(c, 1.0)
    brandvig.layer(c, lay['near'], fx, fy)
    c.drawImage(lay['fore'], 0, 0)
    s.makeImageSnapshot().save(str(path), skia.kPNG); print(path)

PARALLAX = dict(far=.75, act=1.0, near=1.12, fore=1.6)    # how strongly each layer follows the push-in (fake depth)

def clip(path, dur=5.0, fps=30):
    """Push-in toward window 2 with a small pan; near layers grow and slide more than far ones. Silent trial clip."""
    import subprocess, time, math
    t_start = time.time(); lay = build()
    teller = Actor('clerk', 850, 812, .72, face=-.15, light=1, mouth='flat', brow=0)
    teller.expression(2.2, mouth='o', brow=.5)                 # "Is that a typo?" - she reacts to the screen
    banker = Actor('banker', 1140, 806, .68, face=-.3, light=1, mouth='smile')
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-b:v', '24M', '-pix_fmt', 'yuv420p', str(path)], stdin=subprocess.PIPE)
    s = skia.Surface(W, H); c = s.getCanvas(); n = int(dur * fps)
    for f in range(n):
        t = f / fps; u = t / dur; e = u * u * (3 - 2 * u)      # smooth ease in/out
        z, pan = 1 + .22 * e, -60 * e                          # zoom toward the teller, drift right
        fx, fy = 900, 470
        def cam(k):
            sk = 1 + (z - 1) * k; c.translate(fx, fy); c.scale(sk, sk); c.translate(-fx + pan * k, -fy)
        c.clear(skia.ColorBLACK)
        c.save(); cam(PARALLAX['far']); c.drawImage(lay['far_v'], 0, 0); c.restore()
        c.save(); cam(PARALLAX['act']); [a.draw(c, t) for a in (banker, teller)]; c.restore()
        c.save(); cam(PARALLAX['near']); c.drawImage(lay['near_v'], 0, 0); c.restore()
        c.save(); cam(PARALLAX['fore']); c.translate(0, 4 * math.sin(t * 1.3)); c.drawImage(lay['fore'], 0, 0); c.restore()  # queue sways a little
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait()
    print(path, f'{n} frames in {time.time() - t_start:.1f} s')

if __name__ == '__main__':
    out = HERE / 'previews'; out.mkdir(exist_ok=True)
    if sys.argv[1:] == ['clip']: clip(out / 'flat_trial_bank.mp4')
    else: still(out / 'flat_trial_bank.png')
