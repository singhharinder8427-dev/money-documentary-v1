"""The channel's cast. The first five are LOCKED looks (BRAND.md). The rest are reusable archetypes in the same
style. Real people: copy an archetype and change only their signature traits (hair, colour, glasses, outfit),
and identify them with a name tag (lower third). Never a likeness of a photo."""
from engine.core import NAVY, GOLD, GREY, WHITE
from engine.core import GOLD, GOLD_SHADOW, OBJ_AMBER_C08A3A, OBJ_AMBER_D88A06  # theme colours (owner, 4 Dec 2026)

LOCKED = {
 'ceo': dict(skin='#F8E2D2', skin_d='#E6C4AE', suit=NAVY, suit_d='#0C152B', shirt=WHITE, tie=GOLD, hair='silver', hair_col='#ECECF1',
             glasses=True, moustache=True, moustache_col='#FFFFFF', moustache_outline=True, moustache_dy=10),
 'analyst': dict(skin='#C8875A', skin_d='#A86C43', suit=GREY, suit_d='#BDBDBD', shirt=WHITE, tie=NAVY, hair='slick', hair_col='#1A1414', glasses=True),
 'worker': dict(skin='#F0CDA4', skin_d='#D2AC80', suit='#6B4A2E', suit_d='#4F3520', shirt='#F4EFE2', tie='#2B4A7A', hair='slick', hair_col='#7A4A26',
                hat_col='#3A3F4A', hat_band=GOLD),   # wears the hat with hat=True
 'banker': dict(skin='#E2B48C', skin_d='#C49468', suit='#2E2E38', suit_d='#1E1E26', shirt=WHITE, tie=GOLD, bowtie=True, hair='slick', hair_col='#3A2A20',
                moustache=True, hanky=GOLD),
 'investor': dict(skin='#8D5A3B', skin_d='#6F4429', suit=GOLD, suit_d=OBJ_AMBER_D88A06, shirt=WHITE, tie=NAVY, hair='bob', hair_col='#15110F'),
}
ARCHETYPES = {
 'saver': dict(skin='#E9B98F', skin_d='#CC9A6E', suit='#2B4A7A', suit_d='#1F3860', shirt='#F4EFE2', outfit='sweater', hair='long', hair_col='#4A2E1C'),
 'grad': dict(skin='#B97A50', skin_d='#9A6038', suit='#3A3F4A', suit_d='#2A2E36', shirt='#F4EFE2', outfit='hoodie', hair='curly', hair_col='#1A1414'),
 'scammer': dict(skin='#F2D3B5', skin_d='#D9B593', suit='#1E1E26', suit_d='#121218', shirt='#2E2E38', outfit='open', hair='slick', hair_col='#0E0E12', glasses=True),
 'agent': dict(skin='#7E4E32', skin_d='#633A22', suit='#24304A', suit_d='#18203A', shirt=WHITE, tie='#0E1424', hair='buzz', hair_col='#121212'),
 'reporter': dict(skin='#F5D9C4', skin_d='#DDBBA3', suit=GREY, suit_d='#BDBDBD', shirt=NAVY, outfit='open', hair='bun', hair_col='#8A5A2E', glasses=True),
 'retiree': dict(skin='#EFCFB2', skin_d='#D4AF8F', suit='#6B5A46', suit_d='#52432F', shirt='#F4EFE2', outfit='sweater', hair='bald', hair_col='#D9D9DE', glasses=True),
}
CAST = {**LOCKED, **ARCHETYPES}
# Real people (our style, signature traits only - always shown with a name tag)
REAL = {
 # Charles Ponzi (1882-1949), from period photos: short + dapper, slicked-back side-parted dark hair, thin trimmed
 # moustache, straw boater, light suit, pocket square, high starched collar, gold-handled cane (kit.cane), easy smile.
 'ponzi': dict(skin='#E6BC93', skin_d='#C99E76', suit='#E3DAC6', suit_d='#C7BCA3', shirt='#FFFFFF', tie='#2B2B36', hair='slick', hair_col='#15110F',
               hair_part=True, moustache=True, moustache_style='pencil', moustache_col='#15110F', wing_collar=True,
               hat_style='boater', hat_col='#E8C77A', hat_band='#14213D', hanky='#FFFFFF'),   # wear with hat=True; he was short: use ~0.9x scale
}
# LOCKED by the owner 22 Nov 2026: jensen, jensen93, alice, inspector, inspector2, professor (see ASSET_LIBRARY.md; do not change without asking)
# ---- The Nvidia Files (real people: signature traits only, never a photo likeness; always shown with a name tag)
REAL.update({
 # Jensen Huang: black leather jacket (his signature), swept salt-and-pepper hair, no glasses, warm round-ish face, easy smile.
 'jensen': dict(skin='#E9C7A5', skin_d='#CBA682', suit='#22222A', suit_d='#121218', lapel='#3E3E4C', shirt='#15151B', tie=None, outfit='jacket',
                hair='quiff', hair_col='#A5A5B2', hair_grey='#C9C9D3', glasses=True, glasses_style='rect', face_shape=(1.04, .98)),
 # 1993 version (company co-founder, 30): same jacket + glasses; hair grey like the current Jensen (owner, 22 Nov).
 'jensen93': dict(skin='#EBCBAA', skin_d='#CDAA86', suit='#22222A', suit_d='#121218', lapel='#3E3E4C', shirt='#15151B', tie=None, outfit='jacket',
                  hair='quiff', hair_col='#A5A5B2', hair_grey='#C9C9D3', glasses=True, glasses_style='rect', face_shape=(1.04, .98)),
 # Alice Huang (ALLEGED, per reports; never speaks): neutral professional look - dark bob, charcoal blazer, white shirt, ID lanyard.
 'alice': dict(skin='#F1D3B8', skin_d='#D8B496', suit='#3A3F4A', suit_d='#2A2E36', shirt='#FFFFFF', tie=None, outfit='open',
               hair='bob', hair_col='#15110F', lanyard=GOLD),
})
ARCHETYPES.update({
 'inspector': dict(skin='#B97A50', skin_d='#9A6038', suit='#4A5568', suit_d='#363F4F', shirt='#F4EFE2', tie=None, outfit='vest', hair='buzz', hair_col='#121212', lanyard=NAVY, hat_col='#E5E5E5', hat_band=GOLD),
 'inspector2': dict(skin='#F0CDA4', skin_d='#D2AC80', suit='#4A5568', suit_d='#363F4F', shirt='#F4EFE2', tie=None, outfit='vest', hair='long', hair_col='#4A2E1C', glasses=True, lanyard=NAVY),
 'professor': dict(skin='#EFCFB2', skin_d='#D4AF8F', suit='#6B5A46', suit_d='#52432F', shirt='#F4EFE2', tie='#2B4A7A', hair='slick', hair_col='#B8B8C2', glasses=True, moustache=True, moustache_col='#B8B8C2'),
})
CAST.update(ARCHETYPES); CAST.update(REAL)
CAST.update(REAL)
NAMES = {'ceo': 'THE CEO', 'analyst': 'THE ANALYST', 'worker': 'THE WORKER', 'banker': 'THE BANKER', 'investor': 'THE INVESTOR',
         'saver': 'THE SAVER', 'grad': 'THE GRAD', 'scammer': 'THE SCAMMER', 'agent': 'THE AGENT', 'reporter': 'THE REPORTER', 'retiree': 'THE RETIREE', 'inspector': 'THE INSPECTOR', 'inspector2': 'THE COLLEAGUE', 'professor': 'THE PROFESSOR', 'jensen': 'JENSEN HUANG', 'jensen93': 'JENSEN HUANG, 1993', 'alice': 'ALICE HUANG (ALLEGED)', 'ponzi': 'CHARLES PONZI'}

def person(base, **changes):
    """New character from a cast entry: person('ceo', hair='slick', suit='#2E2E38', glasses=False)."""
    d = dict(CAST[base]); d.update(changes); return d

# LOCKED 22 Nov 2026 (owner approved): Nvidia Files Part 1, CH2-CH5 role characters (see ASSET_LIBRARY.md)
ARCHETYPES.update({
    'officer': dict(skin='#C98E62', skin_d='#A8714A', suit='#1E2A40', suit_d='#141D30', shirt='#9DB0DA', tie='#0E1424', hair='buzz', hair_col='#141414',
                    hat_style='peaked', hat_col='#1E2A40', hat_band='#0E1424', badge=True),
    'clerk': dict(skin='#F0CDA4', skin_d='#D2AC80', suit='#3A3F4A', suit_d='#2A2E36', shirt='#F4EFE2', outfit='sweater', hair='long', hair_col='#2A1A12', glasses=True),
    'manager': dict(skin='#8A5A3C', skin_d='#6E4428', suit='#2E2E38', suit_d='#1E1E26', shirt=WHITE, tie=GOLD, hair='slick', hair_col='#121212'),
    'lawyer': dict(skin='#EFCFB2', skin_d='#D4AF8F', suit='#22283A', suit_d='#161B2A', shirt=WHITE, tie='#7A1E2A', hair='slick', hair_col='#8A8A94', glasses=True),
    'director': dict(skin='#E2B48C', skin_d='#C49468', suit='#3A3F4A', suit_d='#2A2E36', shirt=WHITE, tie=NAVY, hair='bald', hair_col='#D9D9DE'),
    'director2': dict(skin='#B97A50', skin_d='#9A6038', suit='#2B4A7A', suit_d='#1F3860', shirt=WHITE, tie=GOLD, outfit='open', hair='long', hair_col='#1A1414'),
    'trader': dict(skin='#F5D9C4', skin_d='#DDBBA3', suit='#3E6BB0', suit_d='#2E5590', shirt='#F4EFE2', tie=NAVY, outfit='open', hair='slick', hair_col=OBJ_AMBER_C08A3A, lanyard=GOLD),
    'supervisor': dict(skin='#7E4E32', skin_d='#633A22', suit='#24304A', suit_d='#18203A', shirt=WHITE, tie='#0E1424', hair='slick', hair_col='#8A8A94', glasses=True),
    'customer': dict(skin='#E9B98F', skin_d='#CC9A6E', suit='#C0582A', suit_d='#9A4420', shirt='#F4EFE2', outfit='hoodie', hair='curly', hair_col='#3A2414'),
    'seller': dict(skin='#F0CDA4', skin_d='#D2AC80', suit='#F4EFE2', suit_d='#D8D2C4', shirt=NAVY, outfit='sweater', apron='#9DB0DA', hair='buzz', hair_col='#5A3A22'),
})
CAST.update({k: ARCHETYPES[k] for k in ('officer', 'clerk', 'manager', 'lawyer', 'director', 'director2', 'trader', 'supervisor', 'customer', 'seller')})
NAMES.update({'officer': 'THE OFFICER', 'clerk': 'THE CLERK', 'manager': 'THE MANAGER', 'lawyer': 'THE LAWYER', 'director': 'THE DIRECTOR',
              'director2': 'THE SECOND DIRECTOR', 'trader': 'THE TRADER', 'supervisor': 'THE SUPERVISOR', 'customer': 'THE CUSTOMER', 'seller': 'THE SELLER'})

# ---- The Nvidia Files Part 2: 'trump' LOCKED by the owner 23 Nov 2026 (see ASSET_LIBRARY.md; do not change without asking). Real person, signature traits only, never a photo
# likeness; always shown with a name tag. Reference: official portrait sent by the owner (23 Nov).
REAL.update({
 # Donald Trump: thick light-blond hair swept up and over to the side, fair-warm skin, navy suit, white shirt, long blue patterned tie
 # (blue as in the reference - fits our navy palette), wide easy smile.
 'trump': dict(skin='#EBB48C', skin_d='#CE9468', suit=NAVY, suit_d='#0C152B', lapel='#22304F', shirt=WHITE, tie='#2B4A7A', hair='swoop',
               hair_col='#E2BE7E', hair_grey='#F0DCA8', face_shape=(1.12, 1.0), brow_col='#E6CB98', eye_h=.72, pin=True),
})
CAST['trump'] = REAL['trump']
NAMES['trump'] = 'DONALD TRUMP'

# Marco Rubio: 'rubio' LOCKED by the owner 23 Nov 2026 (see ASSET_LIBRARY.md; do not change without asking). Real person, signature traits only (never a photo likeness); always with a name tag.
# Reference: photo sent by the owner: short dark-brown hair combed to the side, high forehead, slimmer face, darker brows, calm serious look,
# navy suit, white shirt, red patterned tie.
REAL.update({
 'rubio': dict(skin='#E6B894', skin_d='#C99A74', suit='#1B2A4A', suit_d='#0F1A33', lapel='#2A3A5E', shirt=WHITE, tie='#9B2C3A', hair='slick',
               hair_col='#2E1D15', hair_part=True, face_shape=(.97, 1.05), brow_col='#3A2418', eye_h=.88),
})
CAST['rubio'] = REAL['rubio']
NAMES['rubio'] = 'MARCO RUBIO'

# Howard Lutnick: 'lutnick' LOCKED by the owner 23 Nov 2026 (see ASSET_LIBRARY.md; do not change without asking). Real person, signature traits only (never a photo likeness); always with a name tag.
# Reference: photo sent by the owner: bald on top with short grey hair at the sides, full trimmed grey-white beard, broad warm grin,
# wide ruddy face, dark suit, white shirt, navy patterned tie.
REAL.update({
 'lutnick': dict(skin='#E9AE8E', skin_d='#CC8E6E', suit='#1C2030', suit_d='#10131E', lapel='#2B3248', shirt=WHITE, tie='#444A86', hair='bald',
                 hair_col='#9C9CA6', beard=True, beard_col='#B9B9C0', moustache=True, moustache_col='#B9B9C0', moustache_outline=True, blush='#E58A82',
                 face_shape=(1.1, .98), brow_col='#9A9AA4', eye_h=.8),
})
CAST['lutnick'] = REAL['lutnick']
NAMES['lutnick'] = 'HOWARD LUTNICK'

# ---- The Nvidia Files Part 2 generic roles: 'intel', 'reporter2' LOCKED by the owner 23 Nov 2026 (do not change without asking) (see ASSET_LIBRARY.md)
ARCHETYPES.update({
    # intel / security officer for the Washington scenes: dark suit, white shirt, dark tie, gold-badge lanyard, short grey-flecked hair (NOT the hi-vis Inspector)
    'intel': dict(skin='#D9A27A', skin_d='#BC8760', suit='#2B3445', suit_d='#1B2230', shirt=WHITE, tie='#1B1B22', hair='slick', hair_col='#3A3A44',
                  lanyard=GOLD, glasses=False),
    # reporter, no bun (owner): short brown bob, glasses, soft blue jacket, press lanyard
    'reporter2': dict(skin='#F2D3B5', skin_d='#D9B593', suit='#5B6B82', suit_d='#44536A', shirt=WHITE, outfit='open', hair='bob', hair_col='#7A4A26',
                      glasses=True, lanyard=GOLD),
})
CAST.update({k: ARCHETYPES[k] for k in ('intel', 'reporter2')})
NAMES.update({'intel': 'THE OFFICER', 'reporter2': 'THE REPORTER'})

# ---- The $1.7 Trillion Morning (24 Nov 2026) - LOCKED by the owner 24 Nov 2026 (do not change without asking). Real people: signature traits only (never a photo
# likeness), always with a name tag; main characters carry their company's rough logo on the chest (chest=, engine/logos.py).
REAL.update({
 # Dario Amodei (ref: Wikimedia Commons, TechCrunch Disrupt 2023 photo): dark-brown curly hair receding at the temples, thick
 # dark-navy rectangular glasses, fuller round face, blue chambray button shirt (casual, no jacket).
 'dario': dict(skin='#EEC6A4', skin_d='#D1A783', suit='#5A78AA', suit_d='#465F8C', shirt='#F4EFE2', tie=None, outfit='sweater',
               hair='curly', hair_col='#3A2618', glasses=True, glasses_style='rect', face_shape=(1.08, .98), brow_col='#3A2618', chest='anthropic'),
 # Daniela Amodei: long straight brown hair, no glasses, dark blazer over a light top.
 'daniela': dict(skin='#F2D0B0', skin_d='#D6B190', suit='#3B3530', suit_d='#2A2522', shirt='#F4EFE2', tie=None, outfit='open',
                 hair='long', hair_col='#5A3A24', face_shape=(.96, 1.02), chest='anthropic'),
 # Sam Altman (ref: Wikimedia Commons, Feb 2025 meeting photo): greying light-brown tousled hair pushed UP, slim long face,
 # dark brows, navy suit, white shirt, navy (polka-dot) tie.
 'altman': dict(skin='#F0CCAE', skin_d='#D4AE8E', suit='#24345A', suit_d='#18243F', lapel='#2E4170', shirt=WHITE, tie='#1B2440',
                hair='tousled', hair_col='#76604C', face_shape=(.95, 1.07), brow_col='#4A3828', chest='openai'),
})
ARCHETYPES['trader2'] = dict(ARCHETYPES['trader'], hair='curly', hair_col='#1A1414', skin='#B97A50', skin_d='#9A6038', suit='#2B4A7A', suit_d='#1F3860')
CAST.update(REAL); CAST['trader2'] = ARCHETYPES['trader2']
NAMES.update({'dario': 'DARIO AMODEI', 'daniela': 'DANIELA AMODEI', 'altman': 'SAM ALTMAN', 'trader2': 'THE SECOND TRADER'})

# ---- The $15 Billion Bitcoin Seizure (29 Nov 2026) - 'chen' LOCKED by the owner 29 Nov 2026 (do not change without asking). Real person: signature traits only (never a photo likeness), always with
# a name tag ("Chen Zhi", "Chairman, Prince Group" / "Charged, not convicted"). Ref: VnExpress 17 Oct 2025 press photo (Prince Holding Group):
# short black hair swept up and back, high forehead, narrow longish face, thin chin goatee + faint moustache, charcoal suit, white shirt, navy tie, no glasses.
REAL.update({
 'chen': dict(skin='#EBC49C', skin_d='#CFA67E', suit='#2E3036', suit_d='#1E2025', lapel='#3A3D45', shirt=WHITE, tie='#1F2E52',
              hair='quiff', hair_col='#15141A', goatee=True, moustache=True, moustache_style='pencil', moustache_col='#2A2830',
              face_shape=(.94, 1.06), brow_col='#1A1A20', eye_h=.72, chest='prince'),
})
CAST['chen'] = REAL['chen']
NAMES['chen'] = 'CHEN ZHI'

# The Judge (generic, Bitcoin Seizure 29 Nov 2026) - LOCKED by the owner 29 Nov 2026: black robe, white shirt collar, dark tie, silver hair, glasses.
ARCHETYPES['judge'] = dict(skin='#E8BE98', skin_d='#CBA07A', suit='#17171C', suit_d='#0E0E12', shirt=WHITE, tie='#2A2A33', outfit='robe',
                           hair='silver', glasses=True)
CAST['judge'] = ARCHETYPES['judge']; NAMES['judge'] = 'THE JUDGE'

# ---- The Race for the Ocean Floor (30 Nov 2026) - batch 3 generic roles, LOCKED by the owner 30 Nov 2026 (see ASSET_LIBRARY.md).
ARCHETYPES.update({
    'geologist': dict(skin='#C98E62', skin_d='#A8714A', suit='#2E4A6E', suit_d='#22385A', shirt='#C9B98F', tie=None, outfit='open', hair='buzz', hair_col='#1A1414',
                      glasses=True, hat_style='hard', hat_col=GOLD, hat_band=GOLD_SHADOW),          # pass hat=True to Actor for the hard hat
    'engineer':  dict(skin='#EBC49C', skin_d='#CFA67E', suit='#2F4A78', suit_d='#22385E', shirt='#2F4A78', tie=None, outfit='sweater', hair='slick', hair_col='#15141A',
                      headset=True, chest='cn_flag'),                                                   # ship crew coveralls + headset
    'engineer2': dict(skin='#F0CFA8', skin_d='#D4AE84', suit='#2F4A78', suit_d='#22385E', shirt='#2F4A78', tie=None, outfit='sweater', hair='buzz', hair_col='#15141A',
                      glasses=True, chest='cn_flag'),
    'delegate':  dict(skin='#8A5A3C', skin_d='#6E4428', suit='#1E2433', suit_d='#141824', shirt=WHITE, tie='#002B7F', hair='curly', hair_col='#121212',
                      pin='nauru', lanyard=NAVY),                                                       # Pacific delegate: dark suit, Nauru pin, delegate badge
    'scientist': dict(skin='#F2D3B5', skin_d='#D9B593', suit='#F1F0EA', suit_d='#D6D4CC', shirt='#9DB0DA', tie=None, outfit='open', hair='long', hair_col='#3A2414',
                      glasses=True),                                                                    # white lab coat
    'scientist2': dict(skin='#B97A50', skin_d='#9A6038', suit='#F1F0EA', suit_d='#D6D4CC', shirt='#4A5568', tie=None, outfit='open', hair='curly', hair_col='#1A1414'),
})
CAST.update({k: ARCHETYPES[k] for k in ('geologist', 'engineer', 'engineer2', 'delegate', 'scientist', 'scientist2')})
NAMES.update({'geologist': 'THE GEOLOGIST', 'engineer': 'THE ENGINEER', 'engineer2': 'THE SECOND ENGINEER', 'delegate': 'THE DELEGATE',
              'scientist': 'THE SCIENTIST', 'scientist2': 'THE SECOND SCIENTIST'})
# Andrew Sweetman (REAL, Ocean Floor 30 Nov 2026) - LOCKED by the owner 30 Nov 2026. Signature traits only (never a photo likeness), always with
# the name tag 'Andrew Sweetman', 'Marine scientist'. Ref: official SAMS staff photo (sams.ac.uk/people/researchers/sweetman-professor-andrew-k):
# tousled light-brown hair swept up, high forehead, short light-brown stubble beard (no separate moustache, keeps the smile visible), fair skin, wide smile, navy crew-neck t-shirt.
REAL.update({
 'sweetman': dict(skin='#F0C9A6', skin_d='#D6AA84', suit='#22345A', suit_d='#18264A', shirt='#22345A', tie=None, outfit='sweater',
                  hair='tousled', hair_col='#7A5A3A', beard=True, beard_col='#C09670', brow_col='#6A4A30'),
})
CAST['sweetman'] = REAL['sweetman']; NAMES['sweetman'] = 'ANDREW SWEETMAN'
# Variants of LOCKED characters for this video (new keys; the locked originals are untouched) - LOCKED by the owner 30 Nov 2026:
ARCHETYPES['diplomat'] = person('director', lanyard='#5B92E5'); ARCHETYPES['executive'] = person('ceo', chest='tmc')
CAST.update({k: ARCHETYPES[k] for k in ('diplomat', 'executive')}); NAMES.update({'diplomat': 'THE DIPLOMAT', 'executive': 'THE EXECUTIVE'})

# ---- "Who's Still Lending America $40 Trillion?" (flat-vector test video) - LOCKED by the owner 1 Dec 2026, branch style/flat-vector only.
# Real people designed from public descriptions (owner's choice, no reference photos); signature traits only, always with a name tag.
REAL.update({
 # Scott Bessent (Treasury Secretary): short silver-grey hair swept to the side, navy suit, light-blue tie, flag pin, tie clip, steel watch, white pocket square
 'bessent': dict(skin='#F0CDB0', skin_d='#D6AE8E', suit='#1E2A4A', suit_d='#121A30', shirt='#FFFFFF', tie='#5B8BD0', hair='silver', hair_col='#D8D8DE',
                 face_shape=(1.04, .98), pin=True, tie_clip=True, watch='steel', hanky='#FFFFFF', hanky_style='points'),
 # Kevin Warsh (Fed Chair): dark-brown side-parted hair, lean face, charcoal suit, navy tie, cufflinks, steel watch
 'warsh': dict(skin='#EFC9A8', skin_d='#D3A887', suit='#2E3240', suit_d='#1E212B', shirt='#FFFFFF', tie='#22304F', hair='slick', hair_col='#3E2A1E',
               hair_part=True, face_shape=(.94, 1.04), cufflinks=True, watch='steel'),
 # Liz Truss (UK Prime Minister, 2022): chin-length blonde bob, royal-blue jacket, pearl necklace, earrings
 'truss': dict(skin='#F4D2BC', skin_d='#DDB49B', suit='#2457B8', suit_d='#183E8A', shirt='#FFFFFF', outfit='open', hair='bob', hair_col='#E2C47E',
               pearls=True, earrings=True),
})
# Security guard (SVB door): uniform, peaked cap (draw with hat=True), 2 gold shoulder stars, gold badge, steel watch
ARCHETYPES['guard'] = dict(CAST['agent'], suit='#1F2A44', suit_d='#141B30', shirt='#BFD3EA', tie='#141B30', badge=True, rank_stars=2,
                           hat_style='peaked', hat_col='#1F2A44', watch='steel')
for _k in ('bessent', 'warsh', 'truss'): CAST[_k] = REAL[_k]
CAST['guard'] = ARCHETYPES['guard']
NAMES.update({'bessent': 'SCOTT BESSENT', 'warsh': 'KEVIN WARSH', 'truss': 'LIZ TRUSS', 'guard': 'THE GUARD'})

# ---- "The $4.5 Billion Heist That Paid for The Wolf of Wall Street" (Jho Low, 3 Dec 2026) - LOCKED by the owner 3 Dec 2026.
# Real people designed from public descriptions (owner's choice: "do it yourself", no reference photos); signature traits only, never a
# photo likeness, always with a name tag. Jho Low is CHARGED, NOT CONVICTED: tag 'Jho Low', 'Malaysian financier - charged, denies wrongdoing'.
REAL.update({
 # Jho Low (Low Taek Jho): round full face, chubby build, thin rectangular glasses, short neat black hair with a side part, dark suit,
 # white shirt open at the collar (no tie), gold watch (the big spender).
 'jholow': dict(skin='#EEC9A2', skin_d='#D2AA82', suit='#1E2433', suit_d='#141824', lapel='#2A3146', shirt='#FFFFFF', tie=None,
                hair='slick', hair_col='#121116', hair_part=True, glasses=True, glasses_style='rect', face_shape=(1.14, .95),
                brow_col='#121116', watch='gold'),
 # Najib Razak (PM 2009-2018; convicted): combed-back grey-black hair with a side part, trimmed dark moustache, broad face, dark suit,
 # white shirt, dark-red tie; songkok (black velvet cap) for official scenes: Actor(..., hat=True).
 'najib': dict(skin='#D8A87E', skin_d='#BB8B62', suit='#22252E', suit_d='#16181F', shirt='#FFFFFF', tie='#6E1F2A',
               hair='slick', hair_col='#4A4A52', hair_part=True, moustache=True, moustache_style='pencil', moustache_col='#2A2A30',
               face_shape=(1.08, .98), brow_col='#2A2A30', hat_style='songkok', hat_col='#15141A'),
 # Tim Leissner (ex-Goldman banker, pleaded guilty): tall, tanned, swept-back sandy-grey hair, navy suit, white shirt, light-blue tie.
 'leissner': dict(skin='#E8B890', skin_d='#CC9A70', suit='#1E2A4A', suit_d='#121A30', shirt='#FFFFFF', tie='#7FA6D8',
                  hair='slick', hair_col='#B9A27A', face_shape=(.95, 1.05), brow_col='#8A7450', cufflinks=True),
 # Roger Ng (ex-Goldman banker, convicted): short black hair, round face, glasses, grey suit, navy tie.
 'rogerng': dict(skin='#EBC49C', skin_d='#CFA67E', suit='#4A4F5C', suit_d='#363A44', shirt='#FFFFFF', tie='#1F2E52',
                 hair='buzz', hair_col='#15141A', glasses=True, face_shape=(1.06, .97)),
 # Pras Michel (Fugees rapper, convicted): tall, dark skin, short beard, close-cropped hair, black suit, open collar, gold chain.
 'pras': dict(skin='#6E4430', skin_d='#55321F', suit='#1A1A20', suit_d='#0F0F14', shirt='#2A2A33', tie=None, outfit='open',
              hair='buzz', hair_col='#0E0E12', beard=True, beard_col='#16141A', chain=True, face_shape=(.96, 1.05)),
})
# Role characters (generic, dramatised) - LOCKED by the owner 3 Dec 2026
ARCHETYPES.update({
 'pitboss':   dict(skin='#E2B48C', skin_d='#C49468', suit='#17171C', suit_d='#0E0E12', shirt='#FFFFFF', tie='#17171C', hair='slick', hair_col='#2A2622',
                  lanyard=GOLD),                                      # casino floor manager: black suit, gold ID badge
 'dealer':    dict(skin='#B97A50', skin_d='#9A6038', suit='#FFFFFF', suit_d='#E2E2E6', shirt='#FFFFFF', tie='#7E1C24', bowtie=True, outfit='vest',
                  vest_col='#7E1C24', vest_stripes=False, pants='#17171C', hair='buzz', hair_col='#15141A'),                         # white shirt, burgundy vest + bow tie
 'bartender': dict(skin='#F0CDA4', skin_d='#D2AC80', suit='#FFFFFF', suit_d='#E2E2E6', shirt='#FFFFFF', tie='#17171C', bowtie=True, outfit='vest',
                  vest_col='#17171C', vest_stripes=False, pants='#17171C', hair='curly', hair_col='#3A2414', apron='#2A2A33'),          # white shirt, black vest, bow tie, apron
 'mypolice':  dict(skin='#C98E62', skin_d='#A8714A', suit='#1B2A55', suit_d='#121D3E', shirt='#1B2A55', tie='#0E1424', hair='buzz', hair_col='#121212',
                  badge=True, rank_stars=2, epaulette='#121D3E', hat_style='peaked', hat_col='#1B2A55', hat_band='#0E1424'),   # Royal Malaysia Police dark blue (hat=True)
 'spokesman': dict(skin='#D8A87E', skin_d='#BB8B62', suit='#2E3240', suit_d='#1E212B', shirt='#FFFFFF', tie='#22304F', hair='slick', hair_col='#15141A',
                  glasses=True, glasses_style='rect'),
})
for _k in ('jholow', 'najib', 'leissner', 'rogerng', 'pras'): CAST[_k] = REAL[_k]
for _k in ('pitboss', 'dealer', 'bartender', 'mypolice', 'spokesman'): CAST[_k] = ARCHETYPES[_k]
NAMES.update({'jholow': 'JHO LOW', 'najib': 'NAJIB RAZAK', 'leissner': 'TIM LEISSNER', 'rogerng': 'ROGER NG', 'pras': 'PRAS MICHEL',
              'pitboss': 'THE PIT BOSS', 'dealer': 'THE DEALER', 'bartender': 'THE BARTENDER', 'mypolice': 'THE OFFICER', 'spokesman': 'THE SPOKESMAN'})

# ---- "How Elon Musk Became the First Trillionaire" (5 Dec 2026) - LOCKED by the owner 5 Dec 2026 ("approve them"; Tesla logo on adult Musk's chest) (preview: videos/elon-trillionaire/character_preview.py)
# Elon Musk designed from public descriptions, signature traits only, never a photo likeness, always with a name tag. Three ages.
REAL.update({
 # adult: tall, broad, fair skin, thick dark-brown hair swept back, longer jaw, black crew-neck T-shirt (his usual look) or dark jacket for events
 'musk': dict(skin='#F2D2B4', skin_d='#D8B494', suit='#17171C', suit_d='#0E0E12', shirt='#17171C', tie=None, outfit='sweater', pants='#2F3A55', chest='tesla',
              hair='quiff', hair_col='#3A2A20', face_shape=(.98, 1.05), brow_col='#2E2018'),
 # teen (17, 1989): skinny, messy lighter-brown hair, grey hoodie - the one-way ticket to Canada
 'musk_teen': dict(skin='#F2D2B4', skin_d='#D8B494', suit='#8A8F9C', suit_d='#6E7380', shirt='#F4EFE2', tie=None, outfit='hoodie',
                   pants='#2F3A55', hair='tousled', hair_col='#5A3E28', face_shape=(.94, 1.0), brow_col='#4A3020'),
 # kid (about 12, Pretoria): school uniform - navy blazer, white shirt, striped-look gold/navy tie, messy light-brown hair
 'musk_kid': dict(skin='#F4D6BA', skin_d='#DAB89A', suit='#1F2E55', suit_d='#142040', shirt='#FFFFFF', tie='#C9A23A',
                  pants='#5E6678', hair='tousled', hair_col='#7A5638', face_shape=(1.02, .94), brow_col='#5A3E28'),
})
ARCHETYPES.update({
 # NASA official: navy suit, white shirt, NASA-blue tie + lanyard badge (NASA blue #0B3D91, a real agency colour on its own badge, rule 3b)
 'nasa': dict(skin='#C98E62', skin_d='#A8714A', suit='#1E2A44', suit_d='#141C30', shirt='#FFFFFF', tie='#0B3D91', hair='slick', hair_col='#2A2622',
              glasses=True, glasses_style='rect', lanyard='#0B3D91'),
})
for _k in ('musk', 'musk_teen', 'musk_kid'): CAST[_k] = REAL[_k]
CAST['musk_1995'] = dict(REAL['musk'], chest=None)   # LOCKED 6 Dec 2026: same locked adult Musk before Tesla existed (Zip2 years): no chest logo
CAST['nasa'] = ARCHETYPES['nasa']
NAMES.update({'musk': 'ELON MUSK', 'musk_teen': 'ELON MUSK, 17', 'musk_kid': 'ELON MUSK, 12', 'musk_1995': 'ELON MUSK', 'nasa': 'THE NASA OFFICIAL'})

# ---- THE MONEY DETECTIVE - the channel's brand character, LOCKED by the owner 8 Dec 2026 ("A1-B matte, hat perfect"; preview
# characters/detective_A1_black.png, made by characters/detective_preview.py). Do not change without asking.
# Matte black belted trench coat (no shine), brown fedora with the brand-gold band, black square glasses, navy tie, slick dark-brown hair.
# Always drawn with hat=True. Props: kit.magnifier() (gold rim) and kit.notebook(). He speaks with the narrator's voice (the owner's
# ElevenLabs narrator); mouth = kit.mouth_track(narration) while he is on screen. Rule: CLAUDE.md 4f. In dark night scenes give him the
# kit rim light so the black coat never sinks into the navy background. NO name tag (brand character, not a story person).
BRAND_CAST = {
 'detective': dict(skin='#E9B98F', skin_d='#CC9A6E', suit='#2F2F36', suit_d='#222228', lapel='#3B3B44', belt='#1C1C21', gloss=False,
                   shirt='#F4EFE2', tie=NAVY, outfit='trench', hair='slick', hair_col='#2A1A12', glasses=True, glasses_style='rect',
                   hat_style='fedora', hat_col='#4A3426', hat_band=GOLD, pants='#26262C', shoes='#18181C'),
}
CAST.update(BRAND_CAST); NAMES['detective'] = 'THE MONEY DETECTIVE'

# ---- GTA 6 hacker video (8 Dec 2026, owner: "hooded hacker") ----
REAL.update({
 # Arion Kurtaj (Lapsus$, GTA 6 leak 2022; aged 17 then, 21 at sentencing in Nov 2026): few clear public photos. Owner (8 Dec 2026):
 # "hood looked like a helmet - a hat and a black mask with hoodie will work": black baseball cap, black face mask, charcoal hoodie
 # (hood down). Always hat=True. Young + slim; only the eyes show.
 'kurtaj': dict(skin='#E6BD98', skin_d='#C99C76', suit='#3A3F4A', suit_d='#2A2E36', shirt='#C9CED6', tie=None, outfit='hoodie',
                hat_style='cap', hat_col='#1C1C22', mask='#17171D', pants='#2F3A55', shoes='#1E1E24', hair='slick', hair_col='#2A1E18',
                face_shape=(.94, 1.02), brow_col='#2A1E18'),
})
CAST['kurtaj'] = REAL['kurtaj']; NAMES['kurtaj'] = 'ARION KURTAJ'

# ---- GTA 6 hacker video (9 Dec 2026): UK roles, CREATED (Claude). Generic roles: no name tags. hat=True for ukpolice + ukjudge only (prison officer + doctor: hat=False).
CAST.update({
 'ukpolice': dict(skin='#E2B48E', skin_d='#C49570', suit='#17181F', suit_d='#0F1015', shirt='#F4F4F4', tie='#14141A', outfit='vest',
                  vest_col='#1C1D25', vest_stripes=False, vest_label='POLICE', hair='buzz', hair_col='#3A2A1E', pants='#15161C', shoes='#0E0F14',
                  hat_style='peaked', hat_col='#15161C', hat_band='#15161C', hat_check=True, hat_badge='#C9CED6'),
 'ukjudge':  dict(skin='#EDC9A8', skin_d='#D2AA88', suit='#4E3A6E', suit_d='#3A2B54', shirt='#FFFFFF', tie='#F4F4F4', outfit='robe',
                  hair='bob', hair_col='#6A5646', glasses=True, hat_style='wig', face_shape=(.96, 1.02)),
 'ukguard':  dict(skin='#8A5A3C', skin_d='#6E4529', suit='#1C1E26', suit_d='#121319', shirt='#EDEFF3', tie='#14141A', outfit='sweater',
                  hair='buzz', hair_col='#121212', epaulette='#0E0F14', rank_stars=0, watch='steel', pants='#15161C', shoes='#0E0F14', lanyard='#8A8F99'),
 'doctor':   dict(skin='#C99772', skin_d='#AC7A55', suit='#F4F3EE', suit_d='#D8D6CE', shirt='#7FA6C9', tie=None, outfit='open',
                  hair='slick', hair_col='#1A1410', glasses=True, lanyard='#5B86B8'),
})
# GTA 6 hacker video (9 Dec 2026): tech-company staff (Uber / Rockstar) - generic roles, no company or flag badge
CAST.update({
 'developer':  dict(skin='#EBC49C', skin_d='#CFA67E', suit='#3A3F55', suit_d='#2A2E40', shirt='#3A3F55', tie=None, outfit='sweater', hair='slick', hair_col='#15141A',
                    headset=True, lanyard='#2A5BD7'),                                                   # hoodie-grey sweater, headset, lanyard
 'developer2': dict(skin='#8A5A3C', skin_d='#6E4428', suit='#5A2E3A', suit_d='#44222C', shirt='#5A2E3A', tie=None, outfit='sweater', hair='curly', hair_col='#121212',
                    glasses=True, lanyard='#2A5BD7'),
})

# ---- Malone Lam (case 003, 24 Dec 2026) - LOCKED by the owner 24 Dec 2026. Real person, pleaded guilty 8 Sept 2026: signature traits
# only (thick black fringe to the brows, slim face, clean-shaven), never a photo likeness; always shown with a name tag. Two looks: club and court.
REAL['lam'] = dict(skin='#EFCDA6', skin_d='#D3AC82', suit='#F1EEE8', suit_d='#CFCAC2', shirt='#FFFFFF', tie=None, outfit='hoodie', hair='fringe', hair_col='#17161C',
                   face_shape=(.95, 1.02), pants='#23252E', shoes='#F1EEE8', chain='pendant', watch='gold')
REAL['lam_court'] = dict(skin='#EFCDA6', skin_d='#D3AC82', suit='#3A3F4A', suit_d='#2A2E36', shirt='#FFFFFF', tie='#23252E', outfit='suit', hair='fringe', hair_col='#17161C',
                         face_shape=(.95, 1.02))
for _k in ('lam', 'lam_court'): CAST[_k] = REAL[_k]; NAMES[_k] = 'MALONE LAM'

# Crew role for case 003: the caller (generic, never named or tagged, not modeled on any real person). Three variants fill the call center. CREATED (Claude)
CAST['caller'] = dict(skin='#D9A47A', skin_d='#B98259', suit='#7A2E3A', suit_d='#5A2029', shirt='#E8E2D8', tie=None, outfit='hoodie', hair='curly', hair_col='#2A1A12', headset=True, pants='#2A2E36')
CAST['caller2'] = dict(skin='#F2D3B5', skin_d='#D9B593', suit='#5B6474', suit_d='#424A58', shirt='#E8E2D8', tie=None, outfit='hoodie', hair='buzz', hair_col='#8A5A2E', headset=True, pants='#2A2E36')
CAST['caller3'] = dict(skin='#8D5A3B', skin_d='#6F4429', suit='#C9A98A', suit_d='#A98A6C', shirt='#3A2E26', tie=None, outfit='sweater', hair='quiff', hair_col='#15110F', headset=True, pants='#2A2E36')
# Crew role for case 003: the cash guy (generic, never named or tagged, not modeled on any real person). CREATED (Claude)
CAST['cashguy'] = dict(skin='#E2B48C', skin_d='#C49468', suit='#4A4F63', suit_d='#343848', shirt='#E8E2D8', tie=None, outfit='sweater', hair='buzz', hair_col='#1E1A1C', beard=True, beard_col='#1E1A1C', pants='#23252E', shoes='#F1EEE8')
