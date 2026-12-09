"""Sound mix for the 30 s test -> audio/mix.wav (48 kHz, loudnorm -14 LUFS via engine audio.mix).
   python3 hk_audio.py            (after make_voice.py; needs audio/narration.wav + timing.json)
Layers: voice (Kokoro placeholder, tightened, no pauses) / music: the engine's suspense bed (noir, case-file mood), a slow riser
into the last line, a soft boom on "Seven years" / beds: crowd murmur at the court, TV hum in the hotel room /
SFX: a sound on every transition, paper slide + stamp on the case file, ticks + ding (gold) / low tone (orange) on the counters,
camera shutters with the press flashes, two stamps on the sentence paper, a pop on the other beats (engine/sfxmix variety rules)."""
import sys, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]; sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import audio as A, sfxmix
import hk_video as V
SR = A.SR; SHOTS = V.finish(); K, L0, L1, T_END = V.K, V.L0, V.L1, V.T_END

TRANS = {'whip': ('whoosh', -.08, .9), 'through': ('lib:whoosh-deep', -.1, .35), 'dissolve': ('lib:whoosh-memory', -.05, .22),
         'cut-in': ('lib:click-transition', 0, .25)}
BEDS = {'S2 court': 'murmur', 'S5 hotel': 'hum'}

def plan():
    T1B = V.T_S1B
    special = {                                                   # shot -> [(abs time, sound, gain)]
        'S1b case file': [(T1B, 'paper', .7), (T1B + .3, 'stamp', .8)],
        'S2 court': [(K('n002', 'leaked', -.2), 'lib:thud-heavy', .35), (K('n002', 'walked'), 'shutter', .5), (K('n002', 'court', -.1), 'lib:camera-shutter', .5)],
        'S3 sentence': [(K('n003', 'seven', -.05), 'stamp', .9), (K('n003', 'same', -.1), 'stamp', .8), (K('n003', 'day', .15), 'paper', .4)],
        'S4 forum': [(K('n004', 'stole'), 'lib:typing-keyboard', .25)],
        'S5 hotel': [(K('n005', 'stick', -.35), 'lib:whoosh-short', .35)],
        'S7 follow the money': [(K('n007', 'follow', -.2), 'lib:swish-jump', .3)],
    }
    for x in SHOTS:
        ev = []
        if x['trans'] in TRANS: nm, dt, gg = TRANS[x['trans']]; ev.append((dt, nm, None, gg))
        sp = special.get(x['name'], []); used = {round(t - x['t0'], 1) for t, _, _ in sp}
        for t, nm, gg in sp: ev.append((t - x['t0'], nm, 1.2 if 'typing' in nm else None, gg))
        for b in x['beats']:
            r = b - x['t0']
            if .25 < r < x['dur'] - .05 and round(r, 1) not in used and not any(abs(r - u) < .25 for u in used): ev.append((r, 'pop', None, .45))
        x['sfx'] = ev
    return SHOTS

def build():
    n = int(T_END * SR) + SR
    for x in SHOTS: x['dur'] = x['t1'] - x['t0']
    v = np.zeros(n); nar = A.voice_chain(A.load(str(HERE / 'audio' / 'narration.wav')), 'narrator'); ref = A.rms(nar)
    A.add(v, nar, V.TIM.get('offset', .4))
    mu = np.zeros(n); A.add(mu, A.music_suspense(T_END + 1), 0)
    fo = int(.8 * SR); e = int(T_END * SR); mu[e - fo:e] *= np.linspace(1, 0, fo); mu[e:] = 0
    mu *= (ref * 10 ** (-10 / 20)) / (A.rms(mu[:e]) + 1e-9)
    sfx = np.zeros(n); plan(); sfxmix.spread(SHOTS); plays = {}
    def hit(clip, t, g=1.0, name=''):
        k = plays.get(name, 0); plays[name] = k + 1; r, gg = sfxmix.jitter(name, k)
        if r != 1.0: clip = np.interp(np.arange(0, len(clip) - 1, r), np.arange(len(clip)), clip)
        A.add(sfx, clip, max(0.0, t), g * gg)
    for x in SHOTS:
        for e_ in x['sfx']:
            tr, name = e_[0], e_[1]; d = e_[2] if len(e_) > 2 else None; g = (e_[3] if len(e_) > 3 else None) or 1.0
            hit(A.lib(name[4:], d) if name.startswith('lib:') else A.SFX[name](), x['t0'] + tr, g, name)
        if x['name'] in BEDS: A.add(sfx, A.room_tone(BEDS[x['name']], x['dur'] + .3), x['t0'], .35)
    for lid, land_col in (('n001', 'gold'), ('n006', 'orange')):  # counters: ticks into the landing, then ding / low tone
        t_open = K('n001', 'made', .2) if lid == 'n001' else K('n006', 'cost', -.1)
        A.add(sfx, A.counter_ticks(1.0), t_open, .45); A.add(sfx, A.ding() if land_col == 'gold' else A.low_tone(), t_open + 1.05, .55)
    A.add(sfx, A.boom(), K('n003', 'seven', -.05), .3)
    rn = int(1.2 * SR); tt = np.arange(rn) / rn; A.add(sfx, A.bp(A.noise(rn), 600, 6000) * tt ** 2 * .5, max(0, L0('n007') - 1.2), .4)
    print(A.mix(v[:e], mu[:e], sfx[:e], str(HERE / 'audio' / 'mix.wav'), music_gain=1.0, sfx_gain=.3, duck=.3))
    print('\n'.join(sfxmix.check(SHOTS)) or 'SFX variety: ok (max 2 in a row, max 3 in 15 s)')

if __name__ == '__main__': build()
