# Checkpoint - The $4.5 Billion Heist That Paid for The Wolf of Wall Street (3 Dec 2026, evening IST)

English, US audience, 8-10 min (~9:45 with cards + 10 s end screen), render on the **owner's Windows PC**. Nothing rendered.

## Done
- **Script LOCKED** (owner, 3 Dec 2026): Outline A "Follow the money", 114 lines, 1334 words, 27 dialogue (24%), 18 cards,
  10 counters, motif "Just like in the movie" x3. End screen YES (style A 'The Coin', names the Ponzi video). Committed 6e0c610.
- **Assets built - ALL LOCKED (owner OK 3 Dec 2026, "all looks good awesome lock and save"). Previews in `previews/` (local only, gitignored):
  1. Characters (`engine/cast.py` PENDING block, `character_preview.py` -> `pv_real.png`, `pv_roles.png`): jholow, najib (+ songkok
     hat, new kit option `hat_style='songkok'`), leissner, rogerng, pras | pitboss, dealer, bartender, mypolice, spokesman.
     Kit change (opt-in, locked cast unchanged): `vest_stripes=False` turns off hi-vis stripes on vests.
  2. Places (`jl_sets.py`, flat-vector, brand vignette automatic): 20 sets `flat/jl_*` - premiere, kl, fund (vault), penang (day),
     lounge, strip, casino (+ baccarat table fg), ballroom, goldman, sea (yacht), bali (day), fbi (+ desk fg), doj, polling (day),
     raid, klcourt (day), studio (day), desert (day), court (+ dock fg), cell -> `sets_1..3.jpg`.
  3. Props (`jl_props.py`): film reel + strip, ticket, blueprint (plan -> loot), big IOU, 1MDB bond + stack (+DUE), chips, cake
     (burst), party invite, oil rig, PetroSaudi sign, GOOD STAR mailbox, name plates (flip), bank tray, money pipe, gift box,
     statuette, jewelry case, handbags, evidence cart + SEIZED tag, WANTED poster, pardon form, asset list, ballot box, shredder,
     1MDB sign, film-frame border, world map, flags (MY UAE SA ID US CN), logos (Goldman, 1MDB, Red Granite) -> `props_1..3.jpg`.
- **Beats plan filled**: `beats.md` (114 lines, ~250 beats, MUTE line per beat, stage rotation, counters on objects). Times are
  estimates (`make_estimate_clips.py` -> `voices_estimate/`, 155 wpm).
- Fix: skia's `Image.save` won't overwrite an existing file - `jl_sets.make` now deletes the cached PNG first.

## Next (wait for the owner)
1. Owner reviews character sheets, place sheets, prop sheets and `beats.md` -> changes -> approval -> lock (cast/sets/props
   comments -> LOCKED + rows in `ASSET_LIBRARY.md`).
2. Code `shots.py` from `beats.md` (template/shots.py; TRANSITIONS='auto', AC.MOTION, Wd.LIVE), then `make_video.py qa`
   with `VOICES_DIR=voices_estimate` + QA_CHECKLIST.
3. Narration from the owner (ElevenLabs) -> delete `voices_estimate/`, run `voices`, re-run beats + qa -> ask to render (PC).
4. Before render: verify 1MDB + PetroSaudi logo colours, Red Granite red, yacht $250M, the rest of the sources.md uncertain list.
5. Thumbnails last (thumbnail-prompt skill, ask for reference thumbnails).
