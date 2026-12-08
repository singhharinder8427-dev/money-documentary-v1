# Owner feedback from the first test render (Ponzi test, "50% in 45 Days")

The owner watched the test (`videos/ponzi-test/`, rendered on their PC) and called it "a banger - with a few tweaks
it hits mind-blowing". These are the owner's instructions. **Apply all of them in the engine / shot rules before the
next render** (the full-length Ponzi video). Do not re-render the test video.

## Sound (rules from now on)
1. **Music level is perfect** - keep the current music gain and ducking exactly as they are.
2. **Sound effects are too loud** - lower all SFX (stamp, cash, coin, whoosh, pop, paper, ticks, ding / low tone).
3. **Typed text = a real typewriter sound, by default, in every video.** The current synthetic click does not fit.
   Use a believable typewriter (key strike + typebar clack, slight variation per key, a carriage "ding"/return at the
   end of a card), quieter than now, timed to each word as it appears.

## Picture
4. **Opening shot looks like a long shot.** Too wide: people and buildings look tiny and far. Start closer (medium shot
   on the line) and travel along the line to the building. Check every shot for the same problem: prefer medium and
   close shots; use full-width wides only as short establishing beats.
5. **Say where the line is going.** In the opening, highlight the building the people are queuing for (Ponzi's
   Securities Exchange Co.): big readable sign, lit doorway, the line ending at that door.
6. **Buildings and road too small next to the characters.** Fix the scale of the street sets (taller buildings, wider
   road) or the characters, so people and places feel real together.
7. **Tables / objects not visible in the dark navy (night print) shots.** In several shots the desk and things are not
   clear. Known cause found during review: in `engine/sets.py` the light map's ambient value is computed wrongly
   (`skia.Color4f(kit.hx(amb))` gives ~0), so the whole room counts as half-lit and the dotted lit/dark dither covers
   everything. Also in `engine/looks.py` very dark navy fills are mistaken for ink lines (detect ink by low saturation,
   not darkness), and lit areas carry too many dots. Fix so rooms are properly dark, lamp/window areas clean and
   readable, desks and props clearly visible. Show the owner before/after before changing the locked look.
8. **Diagram / "plain navy" shots get a frame** - like the owner's reference for the coupon scene: navy background
   with a soft dotted vignette, a double rounded light-navy border around the whole frame, big Alfa Slab labels
   ("EUROPE" -> "UNITED STATES"), a big gold arrow, and a large paper card ("POSTAL REPLY" heading + rule +
   "INTERNATIONAL POSTAGE COUPON" in Special Elite). Use this framed style for all diagram, document and newspaper
   shots.
9. **Don't repeat the same wide shot.** The office wide was used 4 times in a row - vary angles: medium shot,
   close-up, desk close-up, push-in on the face.
10. **No empty first frames.** Text cards started black with only the cursor, the title card started tiny, chapter
    cards started blank - the first frame of every shot must already show something.
11. **Documents / newspapers bigger and readable** (fill the frame, framed style from 8).
12. **Ending street:** closer framing; phones big and glowing so "it moved online" reads instantly.
13. **Small text too small** (name tag, labels like "pleaded guilty - mail fraud", place tag): make them bigger for
    phone screens.
14. **Lesson board:** the presenter stood far left and small - put them closer to the board and bigger.

## Keep / add (owner's notes after watching)
15. **Keep the red-flags board - the owner loved it.** Make it a standard segment of the lesson part (Ch5) in every
    video: a whiteboard (or the framed style) where the warning signs / takeaways **pop in one by one, timed to the
    narrator**, each with a soft pop (quiet). Reuse as "Red flags", "How to spot it", "What to do", etc.
16. **Make the ending obvious.** The test ended so suddenly the owner couldn't tell it was over. The music resolves on a
    clear final note (no fade to nothing), the final question card holds longer with a soft sting, then a short outro
    card in the channel look, then an end-screen section (~15-20 s) laid out for YouTube's "next video" + "subscribe"
    elements, quiet music under it.
17. **More relevant animation - it will make our videos stand out.** Add to the toolkit and use them often:
    - Hands + desk (top-down): a hand **slams a stack of cash / notes / a document on the table** (thud, papers bounce,
      small camera shake, dust puffs); a hand stamps a document; hands slide papers, count bills, tap a key line;
      coins dropped that bounce and spin.
    - Charts + numbers: line charts that draw on / crash (orange arrow for losses), bar charts that grow, pie charts,
      money stacks growing / shrinking, a **pyramid diagram** (new money at the bottom paying the top - ideal for
      Ponzi), scales tipping.
    - Story props: tear-off calendar countdown ("45 DAYS"), receipts unrolling, ledger pages flipping, envelopes
      opening, newspapers spinning in, phone ringing with ring lines, handcuffs closing, map with a dotted route
      (e.g. Europe -> United States).
    - Always in the locked style (navy, gold = money, orange = losses only, the framed look from item 8), quiet SFX.

## Status (engine work done; owner to approve before saving)
- DONE in the engine: 1-3 (music kept, SFX -45%, real typewriter + carriage ding), 5-6 (1920s street: hero building with
  gold sign + lit door, lamp moved, people at s .36 so the scale reads), 7 (root cause: one light-map value differed
  between Linux and Windows - pinned so every machine renders the approved clean night look), 8 (framed stage,
  paper card, big labels, arrow), 10 (no empty first frames), 13 (bigger name tag / place tag / labels), 16 (final
  hold + outro + end screen + music resolve), 17 (anim.py: hand slams, pyramid, calendar, map route, handcuffs,
  newspaper, phone, ledger, envelope, prison bars).
- APPLY IN EACH SHOT LIST: 4 (start closer), 9 (vary angles), 11 (documents fill the frame), 12 (ending phones big),
  14 (presenter close to the board), 15 (red-flags board in every lesson part).

## Round 2 - owner feedback on the full Ponzi video ("just loved it, insane animation" - with fixes)
18. **Claude creative quality check is mandatory** (most important). At the stills stage Claude reviews 3 frames per
    shot (start / middle / end) on one compact sheet, fixes every problem AND asks for each shot: "would adding
    something make this more interesting, immersive or eye-catching?" - then adds it. Only after this pass does the
    owner render. See SKILL.md "Creative quality check". Keep usage low: one compact sheet per round; re-check only
    the shots that changed.
19. **Typewriter sound too fast and not like a typewriter.** Type at a believable speed (~6-8 keys per second) and
    sync the sound to the letters actually appearing (the card text must type at that speed too). Make it sound like
    a real manual typewriter; if code-made sound can't get there, use a free CC0 typewriter recording (owner to approve
    this exception to "all sound in code").
20. **Blue dots too dominant** - make the halftone dots lighter / subtler in both looks.
21. **No vignette** - add a cinematic vignette (darker edges) to every scene shot.
22. **Table parts still dark blue / not visible in some places** - tables, desks, props must always read clearly.
23. **Paper animations can be better** - paper slides with a shadow, flutters, flips, lands with a small bounce.
24. **0-8 s looked like the same frame repeated** - never repeat the same composition; a NEW picture every 2-3 s,
    especially in the hook (cut to close-ups, details, different angles, moving elements).
25. **Arrest scene: a 1920s police car with a sweeping spotlight** onto Ponzi when he is captured (siren lights in
    navy/orange, no green). Small touches like this make the video more engaging.
26. **Be more creative everywhere** - every shot should have something alive and story-specific happening.

## Round 3 - The Nvidia Files Part 1 (owner feedback, 21-22 Nov 2026)
27. **Read the whole repo and follow the QA step every time** - Claude skipped the repo's QA once. Now: `make_video.py qa`
    (3 frames per shot, real camera) + `QA_CHECKLIST.md` before every render and again on the finished video.
28. **Props must be real and held/grounded** - Jensen's phone was missing from his hand; monitors sat on the floor; props
    floated. Every prop is BUILT in `engine/props.py`, held or standing on something, and listed in the library.
29. **Every movement has a sound** - calendar pages turn with a flip sound, a vibrating phone rings, footsteps on walks.
30. **Sounds stay soft under the voice** - ring, text pops, chapter-card boom and card typing were too loud (lowered).
31. **No repeated plain backdrop** - the same white-frame card again and again is boring: use charts, the company's office,
    its logo, people reacting. Stage shots on a desk or a blurred real set.
32. **Camera must never crop a graphic** - labels/animations live in the HUD or are framed inside the zoom.
33. **Faces match the line** - no grin on serious lines (talking mouth now follows the base emotion).
34. **Stamps are always gold**, never white.
35. **Pronunciation** - write "United States", not "U.S." (the voice read it wrongly); add names to MANUAL_LEX. After ANY
    script text change delete `voices/` first (the voices step reuses old clips) and check every clip with speech-to-text.
36. **Company logos** - a rough 2D version of every real company's logo, drawn fresh in its real colours (Nvidia = green eye).
37. **Use the asset library** - maps and other library modules should be used where the story fits (e.g. Singapore ->
    Malaysia route map).
38. **NEW LOOK FOR ALL NEW ASSETS (biggest change)** - places / offices / streets / company buildings / props are drawn in
    flat 2D with their REAL colours, then `looks.real_night` adds our brand: navy night, dots, light only from real sources,
    gold lamps, true logo colours, dark-navy dotted vignette from the BOTTOM edge only. No more monochrome line-art
    recreations. Owner: "this increases our production quality a lot". CLAUDE.md 3d, BRAND.md.
39. **Empty hand at the head = missing phone (repeated, owner 25 Nov)** - The Manager (Trillion Morning n022) used the
    'facepalm' pose: hand at his cheek, nothing in it, so it read as a phone call with no phone - the same mistake as
    Jensen's missing phone (28). Fix: n022 now uses the 'phone' pose (phone drawn in the hand). Rule in QA_CHECKLIST.md 1:
    every hand-at-head frame is checked for a real prop.

## Round 4 - The Nvidia Files, Part 3 (owner feedback, 28 Nov 2026)

The owner approved the Part 3 render and asked to apply this feedback starting with the next video. Part 3 stays open
for thumbnail review. The production rules are in `CLAUDE.md` §4a and the review steps are in `QA_CHECKLIST.md`.

40. **Ground background motion.** Outdoor pedestrians appeared to walk across the office floor. Keep them on exterior
    ground behind the windows and clip the movement to the visible glass.
41. **Lengthen chapter titles.** Give the title a longer fully visible hold so viewers have time to read it.
42. **Change story visuals every 3 to 3.5 seconds.** Use each background composition or graphic once and pull more
    distinct, relevant visuals from the script. A six-second line needs more than one visual beat.
43. **Pad the digital counters.** Center the orange number inside its border and keep clear space on all sides.
44. **Act out the dialogue.** Match expressions to emotional changes and time subtle hand and body movements to the line.

45. **Engine upgrades 1-4 approved (2 Dec 2026).** Camera that leads and tracks with subtle push-ins ("looks awesome"),
    smooth transitions, natural character motion ("everything on point"), depth + foreground, live graphics. Use them in every
    new video (SKILL.md, "Engine upgrades 1-4").
46. **Rack focus never blurs the podium.** Props that stand with the characters (podiums, desks, tables) stay sharp; only the
    room behind them softens.
47. **Foreground passer-by: small, see-through, quick.** A full-size dark figure read as a black bar over the subject; it now
    crosses in about 1.3 s as a soft head-and-shoulders shadow. One or two foreground pieces per shot, at the edges.
48. **Counters land exactly and stay centred.** A rolling counter must land on the exact final value (22.9, not 22.8) and the
    number stays centred in its panel while it rolls.

## National debt video review (owner, 3 Dec 2026) - rule `CLAUDE.md` 4c "Watch on mute"
Owner: "you have given animation everywhere, the overall scenes look good, but there is no logic in most of the scenes."
Checked against `videos/national-debt/out/final.mp4` - all true.
49. **Slow opening.** 0:00-0:06.6 and 0:12.3-0:20 were the same Treasury building (14 of the first 20 s). First 6 s: new
    element every 1-1.5 s; no place longer than 3 s before 0:20. Every word should feel like it happens on screen.
50. **Too much in one frame.** Revolving doors + counter + date + $40T water tower (same number twice) in one frame confuses.
    One idea per frame, in sequence: calendar, rising graph, counter.
51. **Floating numbers.** 0:07-0:12 "$117K per person" hung as tags on shop signs. A number sits on the thing it belongs to.
52. **Odd labels.** A "ROLLOVER" tag on the Treasury door (0:13-0:20). Never label our own metaphor; never this kind of thing.
53. **Picture must explain the line.** 0:20 "ten trillion comes due within a year" = a vault room and a navy box counting. Muted,
    nothing showed "due" or "borrow again". Every scene must make sense with the sound off.
54. **Counter digits touched the border** (0:04) and sat off-centre in the vault box (0:21), again and again through the video,
    although rule 43 already existed. Fixed in `widgets.counter` (ink-centred, padding, `box=`) and checked by `qa`.
55. **Floor shadow beside the feet** (owner, 3 Dec 2026, preview `still8_2`): the Saver's shadow sat to the side of her feet,
    so she looked like she was floating. A shadow always sits directly under the feet (QA_CHECKLIST section 7). Never repeat this.

## Jho Low full fix pass (owner, 4 Dec 2026) - CLAUDE.md 4d "Visual QA Checklist"
56. **Stray white light at 0:00 and 0:02.** It came from two places: a leftover `flash` helper (white circles pulsing in the
    lower-left corner) and random corner flashes in the premiere set. Camera flashes now come only from visible photographers.
    Check the first and last 10 frames of every shot.
57. **Same slide + same whoosh, again and again, in the opening.** Use motivated, seamless joins (match cut, push-through, whip
    pan, object wipe, flash) on a budget (`transitions.auto`). Each kind has its own sound, and no file plays more than 2 times
    in a row or 3 times in 15 s (`engine/sfxmix.py`). Keep the gold wipe into typed cards.
58. **Dialogue = one room, the camera moves.** Both speakers in one shared set, shot / reverse-shot inside one continuous shot,
    the listener reacts, no slide between speakers (`dialogue()` in `videos/jho-low/shots.py`).
59. **Numbers and diagrams on calm backgrounds.** Use the parchment stage or `calm=True` (soft room + navy wash), never the
    busy set at full detail.
60. **Scale and grounding.** Use `SCALE_REFERENCE.md`. Feet go on the floor line, with a contact shadow under the feet. A big
    document is an insert or held as a metaphor, never floating at twice a person's height.
61. **No on/off slideshow.** Every element enters and exits with motion. Every stretch over 2.5 s gets a new element or a
    camera move (`steady()`). Information goes to its real place, not the same FBI room again.
62. **One gold, channel fonts.** Every gold is a token from `engine/core.py`, and every font loads there. Typed text is always
    Special Elite. Overlays never sit on top of graphics (that is what darkened the gold).

63. **QA catches the small mistakes itself (owner, 4 Dec 2026: "none of these small mistakes can happen again").** The QA stills run the
    layout probe (`engine/layout_probe.py` -> `out/qa_layout.txt`: covered faces, hidden / overlapping tags, piled-up props, props over
    typed text, items cut at the frame edge or under the caption) and `scripts/qa_check.py` adds A10 (a tag naming a person needs a person
    on screen) and A11 (an object the line names must be drawn). Fix every finding and re-check before showing the owner; never leave a
    seen flaw for the owner to decide. Generic silhouettes have no faces; real people use their locked cast character.
64. **Sizes must be true to life (owner, 4 Dec 2026: "cars bigger than character").** The layout probe also measures cars, taxis, buses,
    trucks, furniture props and people (drawn ones AND cars painted into a set picture, `layout_probe.BAKED`) and flags SCALE OFF when two
    things standing at the same depth are more than 1.5x off their real height ratio (person 170 cm, car 145, taxi 150, bus 300...).
    Background traffic is checked for scale only (it may drive off the frame edge). Fix by moving the background thing back (smaller,
    higher), or by a quiet variant of the set (e.g. `flat/jl_street_close`, the same street with the cars taken out).

65. **"Why can't we make videos like theirs?" (owner, 4 Dec 2026, competitor "MEGASPEED" video, 193 shots / 10.6 min studied).**
    Their camera travels INTO 3D rooms and through doors / windows / photos, one hero object (a door) carries the story, frames are
    simple, the sound bed never stops. Ours slid over flat pictures and stacked many elements. Fix: `engine3d` (Remotion + three.js)
    with `bridge3d.py` for our locked cast / papers / tags / sound; through-object hand-overs between every place; a hero object per
    video; CLAUDE.md 4e. First test: `videos/jho-low/scenes3d/hook.py` + `engine3d/src/scenes/JhoLowHook.tsx`.

66. **First engine3d test, owner review (4 Dec 2026: "mind blowing", the stamp-table angles and the 25 s camera move are perfect).**
    Fixed in code (not rendered yet): (a) the cinema doors opened onto a dark box and a brown blur -> the real auditorium is built
    behind the doors and the camera arrives on the Cinema place's first framing (seamless). (b) The turn to the projector beam "has
    no meaning" -> FOLLOW THE MONEY: a banknote flutters out of the screen, the camera chases it over the audience into the booth and
    it lands on the film's budget sheet before the gold stamp (sets up "We followed the money"). (c) Red flicker at ~25 s -> thicker,
    unlit red strings; no shadow stripes on the cork board. (d) Name tags leave before the camera turns away from that person; the
    rise to the vault photo goes high first so no head pokes into the frame. Rule: every through-object move must MEAN something in
    the story (follow the money, the photo, the door), never motion for its own sake.

67. **Dialogue people looked "lame" (owner, 4 Dec 2026).** Our generic pairs (THE AGENT / THE ANALYST, pit boss / dealer...) stood
    still in front of a board and commented, each with a "THE <ROLE> - Dramatised" tag, and a new pair came every scene. The
    MEGASPEED study found ~20 exchanges (45 lines) done differently: speakers inside the action (reporter knocking, banker at the
    loans desk, inspector counting), the same few people returning, 1-6 word lines where the answer is the fact, people busy
    while they talk, no tags on generic people. New rule: CLAUDE.md section 2 "Dialogue moments" points 1-5; name tags only for
    real people (section 4); QA M6 updated; the script skill writes a recurring `"cast"` into script.json.
68. **A tree leaked out of the window (owner, 5 Dec 2026, Elon Ch1 at 0:06: "the tree is leaking inside window ... it can't happen
    again").** The jacaranda seen through the bedroom window was drawn without a clip, so its blossoms spilled onto the wall and the
    trunk ran below the sill. Rule from now on: everything seen THROUGH a window, door, screen or frame (sky, moon, stars, trees,
    street, people outside) is drawn only inside the glass - flat 2.5D: `flat25.window_view(c, rect, draw)`, then the frame, bars and
    curtains on top; 2D engine: `c.clipRect` on the glass. Checked on every still (QA_CHECKLIST M2, CLAUDE.md grounding check).
69. **Chapter / title card background (owner, 5 Dec 2026: "the chapter title bg with stars, I don't like it, choose something good").**
    The drifting white dust read as stars. Now (`flat25.cine_bg(c, t, t0, behind, blur)`): the NEXT place, out of focus (blur 24),
    under a deep navy grade with a soft gold light behind the title; the card then pulls focus into that place (Ch1: Pretoria street).
    The title card sits over the blurred price screen it came from. No stars, dust or particles on cards.
70. **Stamps are RED, not the brand orange (owner, 5 Dec 2026: "use red instead, it looks perfect").** `paper.STAMP_RED = '#C8102E'`
    Owner follow-up (5 Dec 2026: "the red stamp is still not visible... use a circular one"): story stamps on paper are now the CIRCULAR rubber stamp `paper.round_stamp(c, ring_top, word, x, y, r=..)` - double red ring, ring text on top, three stars at the bottom, a solid red band across the middle with the word in cream, worn-ink speckles. Keep it fully on the paper and clear of the typed text.
    is the default colour of `paper.stamp()` (coral stays only for underlines / loss marks on paper).

## Next
- Make the **full-length Ponzi video** (full Template A script, ~10 min) with the `documentary-script` skill, then
  animate it with all fixes above applied. Ask the owner PC or cloud before rendering.

## 71. Elon video, whole video in flat 2.5D (5 Dec 2026)
Owner: "render the whole video at once, don't repeat the mistakes." `flat_ch2/3/4.py` + `flat_full.py`. Every rule from 66-70 applied to all chapters: window views clipped,
chapter pages = next place blurred, round red stamps, `cam()` clamps, front layer for furniture, numbers sit on their objects (TV, contract, sign, plate, tag cards).
Sound cues are placed on real word times (`wo()` in `scenes3d/full.py`); re-mix without the 3D cast with the bridge3d wrapper (load_scene patched: CAST/TAGS/papers empty).

## 72. Crowd silhouettes: no joints visible (owner, 6 Dec 2026, GTA 6 video)
Owner: "we need silhouettes for crowd, keep in mind no joints visible." Crowd people are ONE smooth filled outline (head flowing
into the neck and shoulders, arms part of the body shape, legs one tapered shape), drawn opaque into one layer and faded once. Never
separate stick limbs, round line caps, a gap between head and body, or darker overlaps at elbows / knees / hips. Faceless, small, in
crowds and behind glass only; never close-ups, never talking (no-characters videos). The Elon `sil()` (stick limbs) is not used for crowds.

## 73. The money detective - brand character (owner, 8 Dec 2026, after the GTA 6 video)
Owner: "it still lacks something... I need someone getting to conclusions during the video, like a fixed character to use as brand
identity." Choices (question tool): money detective; key moments (hook, chapter ends, ending, 6-10 per video); the narrator is him;
design now, use from the next video. Design rounds: 3 trench looks -> A (camel) -> + black square glasses (A1) -> Sherlock style tried
(deerstalker + Inverness cape, kept in the kit as CREATED) -> owner picked A1-B: matte black trench, brown fedora, gold band, square
glasses. Kit additions (every existing character re-drawn pixel-identical): outfit 'trench' + 'inverness', hat_style 'fedora' +
'deerstalker', spec 'belt' / 'check' / 'check2', kit.magnifier(), kit.notebook(). Rule: CLAUDE.md 4f.

## 74. THE DIRTY DOLLAR FILES format + no spoken dialogue + detective emotions (owner, 8 Dec 2026)
Owner chose "research first" (study: research/CHANNEL_FORMAT_STUDY.md), then: "go with Dirty Dollar Files ... skip the dialogue
characters, just the detective. We will show different characters like analyst, clerk, teacher, police but no dialogue - just like
they're murmuring something with facial expression change and hand gestures. We present it like the detective is showing us."
Kit additions (existing looks pixel-identical): eyes 'happy', mouths 'frown' / 'wavy', draw_char(brow_lift=, tear=).
Emotion sheet: characters/detective_emotions.py (12 emotions). Next: logo + banner, both drawn in code and as ChatGPT prompts.

## 75. Chapter titles need time to read (owner, 8 Dec 2026, after GTA 6)
Owner: "The audio in GTA 6 was fabulous, without pauses, but when the chapter title came we need it at least 2.5 s so that we can read."
GTA 6's chapter card (`gta_core.chap`, d=2.0) held the full title only about 1.1 s. Rule from the next video: the full title is held
still for at least 2.5 s (card about 3.5 s in total: 0.6 s in, 2.5 s hold, 0.4 s out), longer for long titles; the narration keeps
flowing under it with no pause. The GTA 6 video stays as it is. Written into CLAUDE.md 4a "Chapter titles".
