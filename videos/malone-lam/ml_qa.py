"""Visual QA for the MALONE LAM video (same automated rows as videos/gta6-hacker/hk_qa.py + a layout probe), code only: small in-memory frames, no files but the report.
   python3 ml_qa.py            -> qa/malone-lam-qa-report.md, exit 1 when a row fails   (run in 4 parts at once, about a minute)
Rows: A1 gold, A2 fonts, A3 transition budget, A5 static stretches, A6 place reuse, A7 name tag (Malone Lam), A8 last 10 frames, A9 opening pace, A10 person tags,
      L1 face covered by a tag / card / counter, L2 two tags overlap, L3 a tag or face cut by the frame edge, L4 something under the captions, C1 captions too fast."""
import sys, re, pathlib, collections, multiprocessing as mp
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'scripts'))
import ml_video as V, ml_core as MC, ml_kit as MK, hk_lib, office25d
from engine import kit, widgets as WGm, transitions as TR
import qa_check as QC
from hk_qa_colours import OBJECT_COLOURS
SH = V.finish(); SC = 6; REC = {'now': [], 'mute': 0}
QA_OK = {   # (check, text in the finding) -> reason
    ('L1', 'n107'): 'design: the CASE CLOSED file covers the scene at the end', ('A10', 'n054'): 'the tag sits on the court paper about that man (no face shown on purpose)', ('A10', 'n093'): 'the jail tray and the hands stand for the two people (hands only, plan n093)', ('A10', 'n094'): '18 blank portrait cards are on the board', ('A10', 'n097'): 'his cars on the tow trucks; he is named in the shots before and after',
    ('L3', 'n008'): 'first moment of the pull-back out of the monitor, behind the chapter tab', ('L3', 'n025'): 'the neighbour caller at the edge while the split opens',
}
def rec(kind, name, r): REC['now'].append((kind, name, (r.left(), r.top(), r.right(), r.bottom()))) if not REC['mute'] else None
def wrap(owner, name, fn_):
    f = getattr(owner, name)
    def w(*a, **k): fn_(*a, **k); return f(*a, **k)
    setattr(owner, name, w); return w
def char(c, x, y, s, spec, *a, **k):
    m = c.getTotalMatrix(); who = 'lam' if spec.get('hair') == 'fringe' and spec.get('face_shape') == (.95, 1.02) else 'other'; h = kit.HEAD_CY; rec('face', who, m.mapRect(skia.Rect(x - 80 * s, y + (h - 70) * s, x + 80 * s, y + (h + 85) * s)))
def tagr(c, s, x, y, u, rot=-6, hang=None, size=40, *a):
    if u > .5: f = skia.Font(MC.F_LABEL, size); w = f.measureText(s.upper()) + 70; rec('tag', s, c.getTotalMatrix().mapRect(skia.Rect(x - w / 2, y - size * .75, x + w / 2, y + size * .75)))
def typedr(c, s, t, t0, dur=1.2, y=150, size=64, gold_words=(), t1=1e9):
    if t0 + .2 < t < t1: f = skia.Font(MC.TYPE_FONT, size); w = min(1700, f.measureText(s) + 130); rec('card', s, c.getTotalMatrix().mapRect(skia.Rect(960 - w / 2, y - size * .85, 960 + w / 2, y + size * .85)))
def install():
    wrap(kit, 'draw_char', char)
    og = MC._ORIG_TAG
    def ot(c, s, x, y, u, *a): tagr(c, s, x, y, u, *a); return og(c, s, x, y, u, *a)
    MC._ORIG_TAG = ot
    wrap(WGm, 'lower_third', lambda c, name, role, u, x=80, y=830: rec('nametag', name, c.getTotalMatrix().mapRect(skia.Rect(x, y - 40, x + 480, y + 130))))
    wrap(WGm, 'counter', lambda c, *a, box=None, **k: rec('counter', 'counter', c.getTotalMatrix().mapRect(skia.Rect(*box))) if box else None)
    mods = [m for n, m in sys.modules.items() if n.startswith('ml_')]; tf = MC.typed
    def ty(*a, **k): typedr(*a, **k); return tf(*a, **k)
    bf = MK.blurred
    def bl(c, r, fn):
        REC['mute'] += 1
        try: bf(c, r, fn)
        finally: REC['mute'] -= 1
    for m in mods:
        if hasattr(m, 'typed'): m.typed = ty
        if hasattr(m, 'blurred'): m.blurred = bl
    s25 = hk_lib.Set25.frame
    def sf(self, *a, **k): REC['now'].append(('place', self.name, (0, 0, 0, 0))) if not REC['mute'] else None; return s25(self, *a, **k)
    hk_lib.Set25.frame = sf; wrap(office25d, 'frame', lambda *a, **k: REC['now'].append(('place', 'office', (0, 0, 0, 0))) if not REC['mute'] else None)
def work(idx):
    install(); surf = skia.Surface(320, 180); c = surf.getCanvas(); out = []
    for i in idx:
        x = SH[i]; ts = list(np.arange(x['t0'] + .04, x['t1'] - .02, .4)) + [x['t1'] - .04]; fr, recs = [], []
        for t in ts: REC['now'] = []; c.restoreToCount(1); c.resetMatrix(); c.clear(skia.ColorBLACK); c.scale(1 / SC, 1 / SC); x['draw'](c, t); fr.append(surf.makeImageSnapshot().toarray()[:, :, :3].astype(np.float32).mean(axis=2)); recs.append([(k, n, tuple(v * SC for v in r)) for k, n, r in REC['now']])
        out.append((i, ts, fr, recs))
    return out
def inter(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
def area(a): return max(1e-6, (a[2] - a[0]) * (a[3] - a[1]))
def main():
    n = 4; parts = [list(range(k, len(SH), n)) for k in range(n)]
    with mp.get_context('fork').Pool(n) as p: res = sorted(sum(p.map(work, parts), []))
    S = [dict(shot=SH[i], ts=ts, fr=fr, recs=rc, place=next((nm for q in rc for k, nm, _ in q if k == 'place'), 'graphic:' + SH[i]['name'])) for i, ts, fr, rc in res]; bad = collections.defaultdict(list); add = lambda k, t, nm, s: bad[k].append(f'{t:7.1f}s {nm}: {s}')
    rows, tb = TR.budget([dict(name=x['name'], trans=x['trans'], dur=x['t1'] - x['t0']) for x in SH]); bad['A3'] = tb; seam = sum(1 for r in rows if r[2] in TR.SEAMLESS)
    last, seen, run, prev = {}, -1e9, None, None
    for i, s in enumerate(S):
        x = s['shot']; nm = x['name']; r0 = s['ts'][0]
        for (ta, a), (tb_, b) in zip(zip(s['ts'], s['fr']), list(zip(s['ts'], s['fr']))[1:]):
            if np.abs(a - b).mean() > .55: r0 = tb_
            elif tb_ - r0 > 2.5: add('A5', r0, nm, f'{tb_ - r0:.1f} s with nothing new and no camera move'); r0 = 1e9
        p = s['place']
        if not p.startswith('graphic'):
            if p in last and last[p][0] < i - 1 and np.abs(last[p][1] - s['fr'][0]).mean() < 4: add('A6', x['t0'], nm, f"'{p}' comes back on the same framing as {S[last[p][0]]['shot']['name']}")
            last[p] = (i, s['fr'][0])
        lam = any(k == 'face' and q == 'lam' for rr in s['recs'] for k, q, _ in rr); nt = any(k == 'nametag' for rr in s['recs'] for k, _, _ in rr)
        if lam or nt:
            if x['t0'] - seen > 60 and not nt: add('A7', x['t0'], nm, 'Malone Lam is back after %.0f s with no name tag' % (x['t0'] - seen))
            seen = x['t1']
        for b in x['beats']:
            if x['t1'] - 10 / 30 < b < x['t1']: add('A8', b, nm, f"a beat {x['t1'] - b:.2f} s before the cut")
        people = any(k == 'face' for rr in s['recs'] for k, _, _ in rr)
        for q in {q for rr in s['recs'] for k, q, _ in rr if k == 'tag'}:
            if QC.PERSON.search(q.upper()) and not people: add('A10', x['t0'], nm, f"tag '{q}' names a person, nobody on screen")
        done = set()
        for t, rr in zip(s['ts'], s['recs']):
            top = [(k, q, r) for k, q, r in rr if k in ('tag', 'card', 'counter', 'nametag')]; faces = [(q, r) for k, q, r in rr if k == 'face' and r[3] - r[1] > 60]
            for q, f in faces:
                for k, z, r in top:
                    if inter(f, r) / area(f) > .1 and ('L1', z) not in done: done.add(('L1', z)); add('L1', t, nm, f"{k} '{z}' covers {100 * inter(f, r) / area(f):.0f}% of a face")
                vis = inter(f, (0, 0, 1920, 1080)) / area(f)
                if .25 < vis < .93 and 'cut' not in done: done.add('cut'); add('L3', t, nm, f'a face is cut by the frame edge ({100 * vis:.0f}% visible)')
                if f[3] > 990 and f[1] < 985 and vis > .5 and 'fc' not in done: done.add('fc'); add('L4', t, nm, f'a face runs under the captions (chin at {f[3]:.0f})')
            for a_ in range(len(top)):
                k, z, r = top[a_]
                if k != 'counter' and inter(r, (0, 0, 1920, 1080)) / area(r) < .97 and ('L3', z) not in done: done.add(('L3', z)); add('L3', t, nm, f"{k} '{z}' is cut by the frame edge")
                if r[3] > 985 and r[1] < 1080 and ('L4', z) not in done: done.add(('L4', z)); add('L4', t, nm, f"{k} '{z}' runs under the captions")
                for k2, z2, r2 in top[a_ + 1:]:
                    if z2 != z and inter(r, r2) / min(area(r), area(r2)) > .06 and ('L2', z, z2) not in done: done.add(('L2', z, z2)); add('L2', t, nm, f"'{z}' overlaps '{z2}'")
        newview = prev is not None and np.abs(prev['fr'][-1] - s['fr'][0]).mean() > 8
        if run and (p != run[0] or newview):
            if run[1] < 20 and min(x['t0'], 20) - run[1] > 3: add('A9', run[1], run[2], f"'{run[0]}' stays {x['t0'] - run[1]:.1f}s")
            run = None
        run = run or (p, x['t0'], nm); prev = s
    ev = sorted({round(b, 2) for x in SH for b in x['beats'] + [x['t0']] if b < 6}) + [6.0]; [add('A9', a, 'hook', f'nothing new for {b - a:.1f} s') for a, b in zip(ev, ev[1:]) if b - a > 1.5]
    for i, gr in enumerate(MC.CAPS):
        end = min(MC.CAPS[i + 1][0][1], gr[-1][2] + .6) if i + 1 < len(MC.CAPS) else gr[-1][2] + .6; d = end - gr[0][1]; q = ' '.join(w[0] for w in gr)
        if len(q) / d > 25 or d < .6: add('C1', gr[0][1], 'caption', f"'{q}' is up for {d:.2f} s")
    QC.USED[:] = sorted(p for p in HERE.glob('ml_*.py')); bad['A1'] = [b for b in QC.check_gold(HERE) if b.rsplit(' ', 1)[1].upper() not in OBJECT_COLOURS]; bad['A2'] = [b for b in QC.check_fonts(HERE) if 'detective_emotions' not in b]
    names = dict(A1='Gold colours only from the theme', A2='Fonts only from the theme', A3=f'Transition budget ({len(rows)} transitions, {seam} seamless)', A5='No static stretch over 2.5 s', A6='A place that returns gets a new framing', A7='Name tag: Malone Lam first time + after a 60 s gap', A8="Nothing appears in a shot's last 10 frames", A9='Opening pace (first 6 s, first 20 s)', A10='A tag naming a person has someone on screen', L1='No face covered by a tag, card or counter', L2='No tags overlapping each other', L3='Nothing cut by the frame edge', L4='Nothing under the captions', C1='Every caption is readable')
    ok = lambda k, b: any(kk == k and q in b for kk, q in QA_OK); md = ['# Visual QA report - malone-lam', '', f"Automated, no video render (small in-memory frames every 0.4 s). {len(SH)} shots, {V.T_END:.1f} s, {'ESTIMATED timing (no narration yet)' if MC.TIM.get('estimate') else 'real narration timing'}. Generated by `python3 videos/malone-lam/ml_qa.py`.", '', '| # | Check | Result | Findings (time, shot) |', '|---|---|---|---|']; fail = 0
    for k, q in names.items(): b1 = [b for b in bad[k] if not ok(k, b)]; b2 = len(bad[k]) - len(b1); fail += bool(b1); md.append(f"| {k} | {q} | {'FAIL (%d)' % len(b1) if b1 else 'PASS' + (f' ({b2} approved)' if b2 else '')} | {'<br>'.join(b.strip() for b in b1) or '-'} |"); print(k, q, 'FAIL' if b1 else 'PASS', *(['\n   ' + b for b in b1])) 
    md += ['| A4 | Sound effects | NOT RUN | the sound plan is made after the narration arrives |', '', '## Approved exceptions', ''] + [f'- **{k} {n}**: {r}' for (k, n), r in QA_OK.items()]; (REPO / 'qa' / 'malone-lam-qa-report.md').write_text('\n'.join(md) + '\n', encoding='utf-8'); sys.exit(1 if fail else 0)
if __name__ == '__main__': main()
