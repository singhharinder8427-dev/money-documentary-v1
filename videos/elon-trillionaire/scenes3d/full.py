"""How Elon Musk Became the First Trillionaire - the whole video as ONE engine3d composition (ElonFull.tsx). Python side: cast frames
(banker / teller / shareholder / NASA official speak; Elon at four ages idles), the 14 paper props, timing, beds, SFX, music.
Run from videos/elon-trillionaire:  VOICES_DIR=voices_estimate python ../../.claude/skills/documentary-animator/bridge3d.py full"""
import sys, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; V = HERE.parent; sys.path.insert(0, str(V))
import props_elon as PE
_S = json.load(open(V / 'script.json', encoding='utf-8'))
LINES = [l['id'] for l in _S['lines']]
# ---- cast (LOCKED characters). Generic roles: no tags (CLAUDE.md section 2). Elon variants only idle (the camera does the work).
# the opening (round 4): the teller squints at her terminal (image-right), points at it on "typo"; the banker behind her raises a counting
# hand on "zeros" - acting is drawn every frame inside SPANS, then both go back to their neutral pose for their later scenes
_RESET = dict(eyes='dot', mouth='flat', brow=0, brow_tilt=0)
CAST = {'banker': dict(who='banker', face=.3, pose=('down', 'down'), expr=dict(mouth='flat'),
                       poses=[('n005', -0.25, ('down', 'count')), ('n005', 1.5, ('down', 'down'))],
                       exprs=[('n005', -0.3, dict(mouth='smirk', brow=-.25, eyes='dot')), ('n005', 1.6, _RESET)], looks=[('n005', -0.4, .45), ('n005', 1.6, .3)]),
        'teller': dict(who='clerk', face=-.3, pose=('down', 'down'), expr=dict(mouth='flat'),
                       poses=[('n004', -0.5, ('chin', 'down')), ('n004', 0.42, ('chin', 'point')), ('n004', 1.9, ('down', 'down'))],
                       exprs=[('n004', -0.5, dict(eyes='half', brow=.45, brow_tilt=.35, mouth='flat')), ('n004', 0.45, dict(eyes='wide', brow=.75, brow_tilt=0)), ('n004', 2.0, _RESET)],
                       looks=[('n004', -0.5, .5), ('n004', 2.0, -.3)]),
        'shareholder': dict(who='saver', face=-.25, pose=('down', 'down'), expr=dict(mouth='flat')),
        'nasa': dict(who='nasa', face=.2, pose=('down', 'down'), expr=dict(mouth='flat')),
        'elon_kid': dict(who='musk_kid', face=.2, expr=dict(mouth='flat', brow=.3)),
        'elon_teen': dict(who='musk_teen', face=-.2, expr=dict(mouth='smile')),
        'elon': dict(who='musk', face=.25, expr=dict(mouth='smirk')),
        'elon_worried': dict(who='musk', face=-.3, expr=dict(mouth='flat', brow=.6, brow_tilt=.5), pose=('hip', 'down')),
        # acting variants (round 3): one idle loop per emotion, so each shot shows the feeling of its line
        'elon_kid_read': dict(who='musk_kid', face=.35, expr=dict(eyes='half', mouth='smile', brow=.1)),
        'elon_kid_sad': dict(who='musk_kid', face=-.25, expr=dict(eyes='half', mouth='flat', brow=.55, brow_tilt=.6)),
        'elon_kid_hurt': dict(who='musk_kid', face=.3, expr=dict(eyes='closed', mouth='o', brow=.7, brow_tilt=.7), pose=('facepalm', 'down')),
        'elon_kid_happy': dict(who='musk_kid', face=.3, expr=dict(eyes='wide', mouth='open', brow=-.2), pose=('cheer', 'down')),
        'elon_teen_set': dict(who='musk_teen', face=.3, expr=dict(mouth='smirk', brow=-.2), pose=('hip', 'down')),
        'elon_zip2': dict(who='musk_1995', face=.25, expr=dict(mouth='smile')),
        'elon_zip2_tired': dict(who='musk_1995', face=-.2, expr=dict(eyes='half', mouth='flat', brow=.4, brow_tilt=.4)),
        'elon_zip2_rich': dict(who='musk_1995', face=.2, expr=dict(eyes='wide', mouth='open'), pose=('cheer', 'down')),
        'elon_shock': dict(who='musk', face=-.2, expr=dict(eyes='wide', mouth='o', brow=.7, brow_tilt=.6), pose=('facepalm', 'down')),
        'elon_sad': dict(who='musk', face=-.35, expr=dict(eyes='half', mouth='flat', brow=.6, brow_tilt=.7)),
        'elon_relief': dict(who='musk', face=.25, expr=dict(eyes='closed', mouth='smile', brow=-.1), pose=('cheer', 'down')),
        'elon_phone': dict(who='musk', face=.3, expr=dict(eyes='wide', mouth='open', brow=.3), pose=('phone', 'down')),
        'elon_proud': dict(who='musk', face=.15, expr=dict(mouth='smirk', brow=-.2), pose=('cross', 'cross')),
        'judge': dict(who='judge', face=.0, expr=dict(mouth='flat', brow=.35)),
        'saver_think': dict(who='saver', face=.3, expr=dict(eyes='half', mouth='flat', brow=.4, brow_tilt=.4)),
        'saver_shock': dict(who='saver', face=.2, expr=dict(eyes='wide', mouth='o', brow=.6))}
_K = {'TELLER': 'teller', 'BANKER': 'banker', 'SHAREHOLDER': 'shareholder', 'NASA OFFICIAL': 'nasa'}
SPEAKERS = {l['id']: _K[l['speaker']] for l in _S['lines'] if l['speaker'] in _K}
SPANS = {'banker': [('n005', 'n005'), ('n030', 'n030'), ('n038', 'n038'), ('n047', 'n047'), ('n059', 'n059'), ('n062', 'n062'), ('n071', 'n071')],
         'teller': [('n004', 'n004'), ('n031', 'n031'), ('n039', 'n039'), ('n048', 'n048')],
         'shareholder': [('n058', 'n058'), ('n061', 'n061'), ('n070', 'n070')], 'nasa': [('n050', 'n050')]}
IDLE = set(CAST)
CAST_SPAN = None
TAGS = {'elon_kid': ('Elon Musk', 'Pretoria, South Africa'), 'elon_teen': ('Elon Musk', 'Age 17'), 'elon': ('Elon Musk', 'Zip2 founder'), 'elon_zip2': ('Elon Musk', 'Zip2 founder'), 'elon_worried': ('Elon Musk', 'Christmas 2008')}
EVENTS = {}
# ---- sound: a room bed per place (ranges by line id), music that follows the story, SFX are placed from the shot table in ElonFull.tsx's
# sibling list SFX_AT below (line id, offset s, sound, gain)
BED = [(('n001', 'start', -0.6), ('n003', 'end', 0), 'amb:murmur', .5), (('n004', 'start', 0), ('n007', 'end', 0), 'amb:hum', .4),
       (('n008', 'start', 0), ('n010', 'end', 0), 'amb:hum', .2), (('n013', 'start', 0), ('n014', 'end', 0), 'amb:murmur', .35),
       (('n022', 'start', 0), ('n022', 'end', 0), 'amb:rumble', .4), (('n025', 'start', 0), ('n028', 'end', 0), 'amb:hum', .35),
       (('n029', 'start', 0), ('n033', 'end', 0), 'amb:murmur', .3), (('n035', 'start', 0), ('n039', 'end', 0), 'amb:hum', .4),
       (('n040', 'start', 0), ('n042', 'end', 0), 'amb:rumble', .4), (('n043', 'start', 0), ('n054', 'end', 0), 'amb:hum', .3),
       (('n057', 'start', 0), ('n064', 'end', 0), 'amb:murmur', .3), (('n065', 'start', 0), ('n066', 'end', 0), 'amb:murmur', .45),
       (('n068', 'start', 0), ('n069', 'end', 0), 'amb:murmur', .55), (('n070', 'start', 0), ('n078', 'end', 0), 'amb:hum', .35)]
BED = [((a if isinstance(a, tuple) else a), b, nm, g) for a, b, nm, g in BED]
SFX = []
_ABS = {'n%03d' % i for i in range(1, 21)}   # opening + Chapter 1 (flat 2.5D): a number = seconds after the line starts (elsewhere: fraction of the line)
_SX = [('n001', 2.1, 'lib:whoosh-fast', .45), ('n001', 3.3, 'lib:boxing-bell', .7), ('n001', 3.65, 'lib:camera-shutter', .5), ('n001', 4.75, 'lib:display-digits-1', .5),
       ('n002', 'start', 'lib:whoosh-clean', .6), ('n002', 0.2, 'lib:clock-ticking-fast', .45), ('n002', 1.9, 'lib:digital-counting-short', .55), ('n002', 3.15, 'lib:cash-register-kaching', .55),
       ('n003', .2, 'low_tone', .6), ('n003', 0.7, 'lib:camera', .45), ('n004', 0.4, 'lib:click-mouse', .5), ('n005', 0.75, 'lib:display-digits-2', .55), ('n005', 1.57, 'lib:bell-ding', .5),
       ('n006', 0.0, 'lib:riser-reverse', .55), ('n006', 1.45, 'lib:whoosh-memory', .45), ('n006', 1.9, 'lib:highlighter', .6), ('n006', 2.75, 'lib:swish-jump', .5), ('n006', 3.3, 'lib:paper-crumple', .5),
       ('n006', 3.75, 'pop', .6), ('n007', 0.2, 'lib:whoosh-short', .4), ('n007', 1.6, 'lib:ascending', .4), ('n007', 'end', 'boom', .6),
       # Chapter 1 (flat_ch1.py, 5 Dec 2026): every movement in the flat pictures has its sound, timed to the real word times
       ('n008', 2.94, 'lib:click', .4), ('n008', 3.52, 'pop', .35), ('n009', 1.95, 'lib:paper-flip', .45), ('n009', 2.99, 'lib:paper-flip', .45),
       ('n009', 4.35, 'lib:paper-slide', .45), ('n009', 5.55, 'lib:whoosh-short', .35), ('n010', 1.92, 'lib:paper-crumple', .6), ('n010', 2.05, 'lib:whoosh-wind', .35),
       ('n011', 1.61, 'lib:lens-flare', .35), ('n011', 2.59, 'lib:whoosh-plain', .35), ('n012', 2.04, 'lib:typing-keyboard', .5), ('n012', 4.55, 'lib:pop-2', .45),
       ('n012', 5.99, 'lib:boxing-bell', .45), ('n013', 1.79, 'lib:whoosh-short', .35), ('n014', .68, 'low_tone', .5), ('n014', 1.38, 'lib:swish-jump', .45),
       ('n014', 3.63, 'lib:thud-heavy', .5), ('n014', 3.82, 'lib:braaam-easy', .5), ('n014', 4.88, 'lib:bass-drop', .45), ('n015', .1, 'lib:ping', .4), ('n015', .88, 'pop', .35),
       ('n016', .38, 'lib:paper-slide', .5), ('n016', 4.56, 'lib:highlighter', .5), ('n016', 5.44, 'stamp', .8), ('n016', 7.01, 'lib:whoosh-deep', .45),
       ('n017', .54, 'lib:typing-keyboard', .55), ('n017', 2.15, 'lib:whoosh-short', .35), ('n018', 1.34, 'lib:scifi-ui', .45), ('n018', 3.44, 'lib:paper-slide', .5),
       ('n018', 4.46, 'lib:paper-flip', .45), ('n018', 4.76, 'lib:digital-counting-short', .45), ('n018', 6.0, 'cash', .55), ('n019', .44, 'lib:chaching', .5),
       ('n019', 1.23, 'lib:whoosh-fast-2', .4), ('n019', 1.68, 'boom', .5), ('n019', 3.3, 'lib:whoosh-plain', .35), ('n020', 1.68, 'lib:whoosh-long', .4), ('n020', 2.76, 'pop', .4),
       ('n021', .6, 'stamp', .8), ('n024', .5, 'lib:paper-flip', .5), ('n028', .5, 'cash', .5), ('n029', .3, 'lib:paper-slide', .6),
       ('n033', .2, 'lib:money', .6), ('n036', .5, 'lib:thud-heavy', .8), ('n037', .2, 'lib:whoosh-deep', .6), ('n040', .55, 'boom', .8), ('n041', .55, 'boom', .6), ('n042', .55, 'boom', .6),
       ('n047', .1, 'lib:paper-slide', .5), ('n048', .6, 'stamp', 1.0), ('n049', 'start', 'buzz', .7), ('n051', .4, 'lib:paper-slide', .5), ('n052', .1, 'low_tone', .6),
       ('n053', .3, 'lib:typing-digital', .6), ('n056', .5, 'pop', .5), ('n057', .3, 'lib:kids-yay', .5), ('n060', .4, 'lib:whoosh-wind', .5), ('n064', .5, 'stamp', 1.0), ('n066', .5, 'stamp', 1.0),
       ('n068', .2, 'lib:boxing-bell', .8), ('n069', .3, 'lib:digital-counting-short', .6), ('n073', .3, 'lib:digital-counting-short', .6), ('n078', .4, 'low_tone', .6)]
SFX = [((l, 'start', w) if isinstance(w, float) and l in _ABS else (l, w, 0.0), nm, None, g) for l, w, nm, g in _SX]
MUSIC = 'suspense'
PADS = {'n006': 1.0}   # room for the zero-count insert before the rewind (voices move with it)
def papers():
    out = {}
    for n, (w, h, fn) in PE.PROPS.items(): out[n] = (w, h, (lambda fn_, w_, h_: (lambda c: fn_(c, w_ / 2, h_ / 2, 0)))(fn, w, h))
    return out
