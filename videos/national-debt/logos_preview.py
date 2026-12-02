import sys, pathlib, skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from assets_preview1 import W, H, P, grad, label, text, font
import nd_props as N
s = skia.Surface(W, H); c = s.getCanvas(); grad(c, skia.Rect(0, 0, W, H), ['#F3EEE2', '#DCD5C4'])
for k, (fn, name, cols) in enumerate(((N.svb_logo, 'SILICON VALLEY BANK', '#00A1E4 + #005B7F'), (N.alphabet_logo, 'ALPHABET', '#ED1C24'), (N.bnp_logo, 'BNP PARIBAS', '#008859'))):
    y = 300 + k * 250; fn(c, 560, y, 1.6); text(c, f'{name}  ·  {cols}', 1500, y + 14, font('BarlowCondensed-Bold.ttf', 32), '#3A3A48', 'center')
label(c, 'COMPANY MARKS  -  rough 2D, drawn fresh, real colours (most-cited)')
s.makeImageSnapshot().save(str(HERE / 'previews' / 'logos.png'), skia.kPNG); print('ok')
