"""MALONE LAM - "How a 20-Year-Old Stole $245 Million and Got Caught in 31 Days" (THE DIRTY DOLLAR FILES, case 003). The full video.
Shots per shot_plan.md (approved 24 Dec 2026): hook ml_ch0, Exhibit 1 ml_ch1, Exhibit 2 + twist ml_ch2, Exhibit 3 ml_ch3, Exhibit 4 ml_ch4, verdict ml_ch5.
Every element lands on a WORD (estimate at 155 wpm until timing.json from the real narration re-times everything).
   python3 ml_video.py check [from to]     draws every shot at many points, code errors only (no files)
   python3 ml_video.py qa n007 n020 name   check stills: 3 frames per shot for those lines -> previews/qa/name.jpg
   python3 ml_video.py still 3.2 ...       single stills
   python3 ml_video.py list                every shot with its times, transition and beats
   python3 ml_video.py render              THE VIDEO - only with the owner's OK (needs audio/mix.wav) -> out/malone_lam.mp4"""
import sys, importlib, pathlib
from ml_kit import *                                             # noqa: F401,F403
for _m in ('ml_ch0', 'ml_ch1', 'ml_ch2', 'ml_ch3', 'ml_ch4', 'ml_ch5'):
    if (HERE / f'{_m}.py').exists(): importlib.import_module(_m)
finish()
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'; a = sys.argv[2:]
    if cmd == 'check': sys.exit(1 if check(*(float(x) for x in a[:2])) else 0)
    elif cmd == 'qa': sheet(shot_times(L0(a[0]) - .3 if a[0] != 'n001' else 0, L0(a[1]) - .3 if a[1] != 'end' else 1e9), HERE / 'previews' / 'qa' / f'{a[2]}.jpg', cols=6 if len(a) > 3 else 3, tw=480 if len(a) > 3 else 640)
    elif cmd == 'still': still(a)
    elif cmd == 'list': [print(f"{s['name']:32s} {s['t0']:6.2f} -> {s['t1']:6.2f} ({s['t1'] - s['t0']:.2f}s) {s['trans']:8s} {['%.2f' % b for b in s['beats']]}") for s in SHOTS]; print('T_END', T_END, 'estimate' if TIM.get('estimate') else 'real voice')
    elif cmd == 'render': render()
