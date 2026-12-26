"""Check sheet, places batch 4 -> previews/batch4.jpg"""
from ml_core import *                                            # noqa: F401,F403
from ml_places4 import *                                         # noqa: F401,F403
import sys
N = [('SGROOM', {}), ('TEXAS', dict(floor=lambda c, t: [gaming_chair(c, x, 1010, 1.0) for x in (640, 960, 1280)])), ('COURT', {}), ('GALLERY', {}), ('JAIL', dict(floor=lambda c, t: (handset(c, 760, 560), jail_cord(c, 760, 560)))), ('XRAY', dict(back=lambda c, t: xray_screen(c, t, 1, 1), mid=lambda c, t: xray_box(c))),
     ('LAUNDRY', dict(floor=lambda c, t: (laundry(c, 760, 960, 1.3), dryer(c, 1290, 960, 1.3), basket(c, 1700, 980, 1.2)))), ('PORCH', {}), ('PORCH2', {}), ('GATE', dict(mid=lambda c, t: gate(c, .0))), ('HALL', dict(back=lambda c, t: hall_door(c, .6))), ('INTERVIEW', dict(front=lambda c, t: recorder(c, .3, 960, 800))), ('EVIDENCE', {}), ('CARIN', {}), ('RUNWAY', {}), ('GATE52', {})]
S_ = skia.Surface(4 * 640, 5 * 360); k = S_.getCanvas(); b = skia.Surface(W, H)
for i, (n, lv) in enumerate(N):
    st_ = globals()[n]; b.getCanvas().clear(skia.ColorBLACK); st_.frame(b.getCanvas(), 1.0, {}, lives=lv); st_.drop(); k.save(); k.translate((i % 4) * 640, (i // 4) * 360); k.scale(1 / 3, 1 / 3); k.drawImage(b.makeImageSnapshot(), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); k.restore()
for i, fn in enumerate((lambda c: dark_map(c, 1), lambda c: (g(c, 0, 0, W, H, '#2E3770', '#171C44'), tumbler(c, 960, 430, 300, 1.0)))):
    b.getCanvas().clear(skia.ColorBLACK); fn(b.getCanvas()); k.save(); k.translate(i * 640, 4 * 360); k.scale(1 / 3, 1 / 3); k.drawImage(b.makeImageSnapshot(), 0, 0); k.restore()
(HERE / 'previews').mkdir(exist_ok=True); S_.makeImageSnapshot().save(str(HERE / 'previews' / 'batch4.jpg'), skia.kJPEG)
