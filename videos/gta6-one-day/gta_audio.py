"""The full sound mix for the GTA 6 video -> out/mix.wav (48 kHz stereo, two-pass loudnorm -14 LUFS, true peak -1.5 dB).
   python3 gta_audio.py            (after make_narration.py; needs audio/narration.wav + audio/cta.wav + timing.json)
Layers (owner rule for this video: sound never stops, no pauses; research: bed about 9 dB under the voice, steady):
  - voice: the owner's tightened ElevenLabs narration at timing.json 'offset', the subscribe line at T_CTA (engine voice_chain)
  - music: a code-made synth-wave bed (Vice City night mood: A minor, 96 bpm, pad + bass + arpeggio + drums), a riser into
    every chapter card, the drums drop out for the midpoint twist (n069) and the ending (n094-n101), the LOCKED end-screen bed
  - beds: crowd murmur in the store / cinema / arena / billboards, server hum in the studio / hacker room, city rumble in Miami
  - SFX: a sound on every transition (whip / through / flash / dissolve / match), a light pop on every beat, page flips on the
    calendars, stamps, typing on the typed cards, ticks + a ding (gold) or low tone (orange) on every counter;
    engine/sfxmix.spread keeps the variety rules (QA A4: max 2 in a row, max 3 in 15 s) and repeats vary in pitch / level."""
import sys, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]; sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import audio as A, sfxmix
import gta_core as G
import gta_shots_a, gta_shots_b, gta_shots_c                       # noqa: F401  (register the shots)
from gta_timing import T_ES, T_END, T_CTA, L0, L1, TIM
SR = A.SR; S = json.loads((HERE / 'script.json').read_text(encoding='utf-8')); BY = {l['id']: l for l in S['lines']}
SHOTS = G.finish()

# ------------------------------------------------------------------ music: synth-wave bed
PROG = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]     # Am F C G
def saw(f, d, det=(0, 7, -7)):
    t = np.arange(int(d * SR)) / SR
    return sum(2 * ((t * f * 2 ** (c / 1200)) % 1) - 1 for c in det) / len(det)
def synthwave(dur, drums=True, bpm=96):
    out = np.zeros(int(dur * SR) + 2 * SR); beat = 60 / bpm; bar = 4 * beat; b = 0
    while b * bar < dur:
        bass, ch = PROG[b % 4]; t0 = b * bar
        pad = sum(saw(A.note_hz(n), bar) for n in ch) / 3; pad = A.lp(pad, 1500) * np.minimum(1, np.arange(len(pad)) / (.25 * SR))
        A.add(out, pad, t0, .16)
        for i in range(8):                                                           # bass 8ths
            A.add(out, A.lp(saw(A.note_hz(bass), beat / 2 * .9, (0,)), 380) * A.env(int(beat / 2 * .9 * SR), .004, .18), t0 + i * beat / 2, .22)
        arp = ch + [ch[0] + 12]
        for i in range(16):                                                          # arpeggio 16ths
            A.add(out, A.pluck(A.note_hz(arp[i % 4] + 12), .22, .8), t0 + i * beat / 4, .055)
        if drums:
            for i in range(4):
                A.add(out, A.kick(), t0 + i * beat, .55)
                if i % 2: A.add(out, A.bp(A.noise(int(.18 * SR)), 900, 6000) * A.env(int(.18 * SR), .001, .07), t0 + i * beat, .16)
            for i in range(8): A.add(out, A.hat(), t0 + i * beat / 2, .1 if i % 2 else .06)
        b += 1
    return out[:int(dur * SR)]
def riser(d=1.2):
    n = int(d * SR); t = np.arange(n) / n; return A.bp(A.noise(n), 600, 6000) * t ** 2 * .5

def music_track():
    total = T_END; out = np.zeros(int(total * SR) + SR)
    calm = [(L0('n069') - .1, L1('n069') + .1), (L0('n094') - .1, T_ES)]           # midpoint twist + ending: no drums
    def fade(y, a=.6): n = len(y); r = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (a * SR)); return y * r
    t = 0.0; edges = sorted({0.0, T_ES} | {x for seg in calm for x in seg})
    for a, b in zip(edges, edges[1:]):
        drums = not any(c0 <= a < c1 for c0, c1 in calm)
        y = synthwave(b - a + .6, drums); A.add(out, fade(y), a)
    A.add(out, A.music_endscreen(T_END - T_ES) * 2.2, T_ES)
    return out[:int(total * SR)]

# ------------------------------------------------------------------ per-shot sound events
TRANS = {'whip': ('whoosh', -.08, .9), 'through': ('lib:whoosh-deep', -.1, .35), 'flash': ('boom', 0, .45),
         'dissolve': ('lib:whoosh-memory', -.05, .22), 'match': ('lib:click-transition', 0, .25)}
BEDS = (('murmur', ('STORE', 'CINEMA', 'ARENA', 'BILLBOARDS')), ('hum', ('STUDIO', 'HACKER')), ('rumble', ('MIAMI',)))
STAMP = {'n058', 'n080'}                                                             # DELAYED / REDEEMED stamps land on a beat
CHAPTERS = ['n010', 'n028', 'n049', 'n065', 'n094']
CARDS = {'n005': 'IN ONE DAY.', 'n026': 'ONE GAME.ONE STUDIO.', 'n069': "TAKE-TWO DOESN'T GET$3.79 BILLION.", 'n100': 'ONE RECEIPT AT A TIME.'}   # the typed text, as typed() draws it
def plan_events():
    for x in SHOTS:
        ev = []
        if x['trans'] in TRANS:
            nm, dt, g = TRANS[x['trans']]; ev.append((dt, nm, None, g) if nm.startswith('lib:') else (dt, nm, None, g))
        pl = x['place'].upper()
        for i, b in enumerate(sorted(x['beats'])):
            r = b - x['t0']
            if r < .25 or r > x['dur'] - .05: continue
            if 'CALENDAR' in pl: ev.append((r, 'page', None, .8))
            elif x['name'] in STAMP and i == len(x['beats']) - 1: ev.append((r, 'stamp', None, .9))
            else: ev.append((r, 'pop', None, .55))
        x['sfx'] = ev
    return SHOTS

def build():
    total = T_END; n = int(total * SR) + SR
    # voice
    v = np.zeros(n); nar = A.voice_chain(A.load(str(HERE / 'audio' / 'narration.wav')), 'narrator'); ref = A.rms(nar)
    A.add(v, nar, TIM.get('offset', .4)); A.add(v, A.voice_chain(A.load(str(HERE / 'audio' / 'cta.wav')), 'narrator', ref), T_CTA)
    # music, level-matched: about 10 dB under the voice before ducking (research: ~9 dB under, steady)
    mu = music_track(); mu *= (ref * 10 ** (-10 / 20)) / (A.rms(mu) + 1e-9)
    # SFX + beds
    sfx = np.zeros(n); plan_events(); sfxmix.spread(SHOTS); plays = {}
    def hit(clip, t, g=1.0, name=''):
        k = plays.get(name, 0); plays[name] = k + 1; r, gg = sfxmix.jitter(name, k)
        if r != 1.0: clip = np.interp(np.arange(0, len(clip) - 1, r), np.arange(len(clip)), clip)
        A.add(sfx, clip, max(0.0, t), g * gg)
    for x in SHOTS:
        for e in x['sfx']:
            tr, name = e[0], e[1]; d = e[2] if len(e) > 2 else None; g = e[3] if len(e) > 3 and e[3] else 1.0
            if name.startswith('lib:'): hit(A.lib(name[4:], d), x['t0'] + tr, g, name)
            else: hit(A.SFX[name](), x['t0'] + tr, g, name)
        pl = x['place'].upper()
        for kind, keys in BEDS:
            if any(k in pl for k in keys): A.add(sfx, A.room_tone(kind, x['dur'] + .3), x['t0'], .35); break
    for lid in CHAPTERS:                                                             # riser into each chapter card + a soft hit on it
        A.add(sfx, riser(), max(0, L0(lid) - 1.2), .6); A.add(sfx, A.boom(), L0(lid), .25)
    A.add(sfx, A.boom(), L0('n069'), .45)                                            # midpoint twist
    for lid, l in BY.items():
        if l.get('card'):                                                            # typed card: one key per letter at 26 chars/s
            txt = CARDS.get(lid, l['text']); times = [.1 + i / 26 for i in range(len(txt))]
            A.add(sfx, A.typing(times, txt), L0(lid), .25)
        if l.get('counter'):                                                         # ticks into the landing, then ding / low tone
            land = L1(lid) - .45; A.add(sfx, A.counter_ticks(1.3), land - 1.3, .5)
            A.add(sfx, A.low_tone() if l['counter'].get('colour') == 'orange' else A.ding(), land, .6)
    A.add(sfx, A.sound_logo(), T_ES + .05, .8)
    out = HERE / 'out'; out.mkdir(exist_ok=True)
    print(A.mix(v[:int(total * SR)], mu, sfx[:int(total * SR)], str(out / 'mix.wav'), music_gain=1.0, sfx_gain=.3, duck=.3))
    print('\n'.join(sfxmix.check(SHOTS)) or 'SFX variety: ok (max 2 in a row, max 3 in 15 s)')

if __name__ == '__main__': build()
