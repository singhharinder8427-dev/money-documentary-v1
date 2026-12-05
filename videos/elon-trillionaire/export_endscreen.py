"""End screen style A "The Coin" (LOCKED, 10 s) -> engine3d/public/elon-trillionaire/full/endscreen/f_#####.jpg (300 frames). Run from the repo root."""
import sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / '.claude/skills/documentary-animator')); sys.path.insert(0, str(R / 'branding'))
import skia
from end_screens import draw_a
out = R / '.claude/skills/documentary-animator/engine3d/public/elon-trillionaire/full/endscreen'; out.mkdir(parents=True, exist_ok=True)
for f in range(300):
    s = skia.Surface(1920, 1080); draw_a(s.getCanvas(), f / 30); s.makeImageSnapshot().save(str(out / f'f_{f:05d}.jpg'), skia.kJPEG, 90)
print('endscreen frames done')
