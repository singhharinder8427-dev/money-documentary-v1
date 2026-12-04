"""Shared settings for the documentary animator: frame size, locked palette, locked fonts.
Fonts come from <repo>/fonts (run fetch_fonts.sh in the repo root) or $DOCANIM_FONTS."""
import os, pathlib, skia

W, H, FPS = 1920, 1080, 30
VIDEO_BITRATE = '24M'                       # locked: 1920x1080, 30 fps, 24 Mbps
REPO = pathlib.Path(__file__).resolve().parents[4]
FONT_DIR = os.environ.get('DOCANIM_FONTS', str(REPO / 'fonts')) + '/'

# ---- locked palette (BRAND.md). Gold = money/brand, orange = losses only (with a minus or down arrow), no green.
NAVY, NAVY2, NAVY3 = '#14213D', '#1E3157', '#2B4A7A'
BLACK, WHITE, GREY = '#000000', '#FFFFFF', '#E5E5E5'
GOLD, GOLD_D = '#FCA311', '#D68408'

# ---- THE THEME: every gold / amber / warm-yellow colour lives here and nowhere else (owner, 4 Dec 2026).
# scripts/qa_check.py fails on any gold-like hex or rgb written anywhere outside this file.
# Brand gold (graphics: text, counters, borders, stamps, tags, cursors, underlines, transitions, money props) - ONE token
# plus named shades for depth only, used the same way everywhere:
GOLD_SHADOW = GOLD_D            # shaded side / under-edge of a gold shape
GOLD_HI = '#FFD266'             # highlight face of a gold shape (gold bar top, coin shine)
GOLD_DEEP = '#B07A0A'           # inner ring / engraving on coins and medals
GOLD_DEEPER = '#9A6A08'         # '$' engraved in a coin
GOLD_EDGE = '#14213D'           # thin navy edge under gold letters on cream / light paper, so brand gold stays readable
# Real-object colours (CLAUDE.md 3d: places and props keep their real colours) - named so no raw value hides in the code:
JEWEL = '#F2C14E'               # character jewellery, stars, chains (locked cast, kit.py)
RIM_WARM = '#FFC06A'            # warm rim light on characters under gold lamps
LAMP_WARM = '#FFC060'           # lamp light / lit window (BRAND.md night palette)
LAMP_GLOW = '#FFD58A'           # soft lamp glow (BRAND.md night palette)
WINDOW_LIT = '#FFC85C'          # lit skyline windows
BULB = '#FFD34E'                # bare bulbs, marquee lights, neon
BRASS = '#E6B54A'               # brass fittings, frames, handles, trophies
BRASS_OLD = '#C9A227'           # aged brass / old gold leaf
WARM_YELLOW = '#F4C430'         # yellow objects (taxis, signs, hard hats)
STICKY_SHADE = '#FFD95E'        # shaded edge of the yellow sticky note
FLAG_MY_YELLOW = '#FFCC00'      # Malaysia flag star + crescent (real flag colour)
FLAG_NAURU_GOLD = '#FFC61E'     # Nauru flag stripe (real flag colour)
FLAG_DE_GOLD = '#FFCE00'        # German flag (real flag colour)
# wood, leather, tan and amber shades of real objects in the locked flat / print sets (value kept exactly as approved):
OBJ_AMBER_9A6A34 = '#9A6A34'
OBJ_AMBER_9A7A30 = '#9A7A30'
OBJ_AMBER_A27748 = '#A27748'
OBJ_AMBER_A58147 = '#A58147'
OBJ_AMBER_A8781E = '#A8781E'
OBJ_AMBER_AB854B = '#AB854B'
OBJ_AMBER_AD854C = '#AD854C'
OBJ_AMBER_B8861E = '#B8861E'
OBJ_AMBER_B8862A = '#B8862A'
OBJ_AMBER_B8864A = '#B8864A'
OBJ_AMBER_B88650 = '#B88650'
OBJ_AMBER_B8892E = '#B8892E'
OBJ_AMBER_B88F1C = '#B88F1C'
OBJ_AMBER_B8902E = '#B8902E'
OBJ_AMBER_B8964E = '#B8964E'
OBJ_AMBER_B9771F = '#B9771F'
OBJ_AMBER_B9800F = '#B9800F'
OBJ_AMBER_B98F4A = '#B98F4A'
OBJ_AMBER_C08A3A = '#C08A3A'
OBJ_AMBER_C08C4C = '#C08C4C'
OBJ_AMBER_C2984D = '#C2984D'
OBJ_AMBER_C97A10 = '#C97A10'
OBJ_AMBER_C98A10 = '#C98A10'
OBJ_AMBER_C98A2A = '#C98A2A'
OBJ_AMBER_C9902A = '#C9902A'
OBJ_AMBER_C99A10 = '#C99A10'
OBJ_AMBER_C99A2E = '#C99A2E'
OBJ_AMBER_C99A3A = '#C99A3A'
OBJ_AMBER_C99A58 = '#C99A58'
OBJ_AMBER_C9A040 = '#C9A040'
OBJ_AMBER_C9A04A = '#C9A04A'
OBJ_AMBER_C9A24A = '#C9A24A'
OBJ_AMBER_D88A06 = '#D88A06'
OBJ_AMBER_D9A810 = '#D9A810'
OBJ_AMBER_E1B162 = '#E1B162'
OBJ_AMBER_E39A12 = '#E39A12'
OBJ_AMBER_E7B964 = '#E7B964'
OBJ_AMBER_E8A33D = '#E8A33D'
OBJ_AMBER_E8B33A = '#E8B33A'
OBJ_AMBER_E8B92E = '#E8B92E'
OBJ_AMBER_E9A93A = '#E9A93A'
OBJ_AMBER_F2A23A = '#F2A23A'
OBJ_AMBER_F2B640 = '#F2B640'
OBJ_AMBER_F2C230 = '#F2C230'
OBJ_AMBER_F39A3A = '#F39A3A'
OBJ_AMBER_F6D23A = '#F6D23A'
OBJ_AMBER_F6D46A = '#F6D46A'
OBJ_AMBER_FCD34E = '#FCD34E'
OBJ_AMBER_FFB347 = '#FFB347'
OBJ_AMBER_FFB86A = '#FFB86A'
OBJ_AMBER_FFE14A = '#FFE14A'
ORANGE = '#F35B04'
PAPER = '#F6EFE2'
INK = (24, 22, 27)

def _tf(name):
    t = skia.Typeface.MakeFromFile(FONT_DIR + name)
    if t is None: raise FileNotFoundError(f'font {name} missing in {FONT_DIR} - run fetch_fonts.sh in the repo root')
    return t
# ---- locked fonts
F_COUNTER = _tf('DSEG7Classic-Bold.ttf')        # number counters (digits and . only)
F_TITLE = _tf('AlfaSlabOne-Regular.ttf')        # titles, chapter names, stamps
F_TYPE = _tf('SpecialElite-Regular.ttf')        # text cards, documents, quotes (typed word by word)
F_LABEL = _tf('BarlowCondensed-Bold.ttf')       # labels, name tags, sticky notes, place tags
F_LABEL2 = _tf('BarlowCondensed-SemiBold.ttf')
F_HAND = _tf('CaveatBrush-Regular.ttf')         # handwriting on paper props only (BRAND.md) - never for typed text
F_KALAM = _tf('Kalam-Bold.ttf')                 # handwriting, second hand (older sets)
F_MARKER = _tf('PermanentMarker-Regular.ttf')   # marker on boards / signs (older sets)
TYPE_FONT = F_TYPE                              # EVERY typed / typewriter text, on every stage (owner D1, 4 Dec 2026)
FONTS_BY_FILE = {'DSEG7Classic-Bold.ttf': F_COUNTER, 'AlfaSlabOne-Regular.ttf': F_TITLE, 'SpecialElite-Regular.ttf': F_TYPE,
                 'BarlowCondensed-Bold.ttf': F_LABEL, 'BarlowCondensed-SemiBold.ttf': F_LABEL2, 'CaveatBrush-Regular.ttf': F_HAND,
                 'Kalam-Bold.ttf': F_KALAM, 'PermanentMarker-Regular.ttf': F_MARKER}
def typeface(name):
    """The channel typeface for a font file name (older code asks by file name). Unknown names fail loudly - no fallback."""
    return FONTS_BY_FILE[name]
_RUPEE = {}
def rupee_face(weight):
    """Hindi videos only: our fonts have no rupee sign, so just that one glyph comes from a system font of the same weight."""
    if weight not in _RUPEE: _RUPEE[weight] = skia.FontMgr().matchFamilyStyleCharacter('', skia.FontStyle(weight, 5, skia.FontStyle.kUpright_Slant), [], 0x20B9)
    return _RUPEE[weight]
# Fonts load here at import (a missing file stops the run), so no fallback font can ever flash in on the first frame.
# scripts/qa_check.py fails on any font file / system font loaded outside this file.
