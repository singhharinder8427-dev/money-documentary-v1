"""Bridge to the flat-vector library (engine upgrade 3, Dec 2026). The flat-vector look (LOCKED for "Who's Still Lending America
$40 Trillion?") lives in videos/national-debt (flat_sets.py, bglife.py, nd_props.py, assets_preview1-4.py) and
experiments/style-looks (detailed.py, flat_more.py, flat_assets.py). Nothing is moved or changed: this module only makes
those files importable from any video, under their existing names, so the National Debt render stays exactly as approved.
When the owner makes flat-vector the standard look, the files move into the engine for real.

Use in a new video's shots.py:
    from engine import flatlib as FL          # registers the 25 'flat/*' sets
    FL.sets.L_birds, FL.life.walker(...), FL.props.flag(...)
    FL.living()                               # + default light/air life on flat sets that have none (see LIVING)
"""
import sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
for _p in (REPO / 'videos' / 'national-debt', REPO / 'experiments' / 'style-looks'):
    if str(_p) not in sys.path: sys.path.insert(0, str(_p))
import flat_sets as sets          # noqa: E402  (registers every flat/* set with engine.sets)
import bglife as life             # noqa: E402  street, people + vehicles, rooftops + sky, nature, indoor pieces
import nd_props as props          # noqa: E402
from engine import ambience       # noqa: E402

# Default light + air for flat sets that ship with no moving life. Only applied when a video calls living(); each entry is
# a suggestion to check on the QA sheet the first time a set is used (coordinates are in the set's 1920x1080 picture).
LIVING = {
    'flat/trading':  [('sweep', dict(rect=(0, 0, 1920, 420), period=8.0, a=26)), ('flicker', dict(rect=(560, 120, 1360, 470), v='#9FC4FF', a=16))],
    'flat/treasury': [('sweep', dict(rect=(780, 560, 1020, 780), period=6.5, a=34))],
    # other flat sets: add an entry the first time a video uses the set, after looking at it on the QA sheet
}

def living(on=True):
    """Switch on background life + the LIVING defaults (only for sets that have no life of their own)."""
    ambience.enable(on)
    for k, v in LIVING.items():
        if k not in ambience.AMBIENCE: ambience.AMBIENCE[k] = list(v)
