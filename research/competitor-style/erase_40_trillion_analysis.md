# Competitor study: "How America Plans to Erase $40 Trillion" (24:00, studied 30 Nov 2026)

Method: Whisper transcript (381 lines) matched to scene cuts (ffmpeg, 324 cuts) and one frame per line. Ad (11:37-13:00)
and end promo skipped. Technique study only; never copy their characters, drawings or compositions.

## What makes it never feel repeated
1. **Something new on every sentence, often in the SAME set.** A set is held for 5-15 lines while each sentence adds an
   element on its key word. E.g. 1:44-2:22: piggy bank on a bank counter ("checking account") -> TAXES pipe pours in
   ("taxes flow in") -> 3 labelled outflow pipes ("paychecks, Medicare, interest") -> pig under a glass dome, battery
   nearly empty ("how much is left?") -> red counter "$22.9B" -> yellow tag "$10-15B / DAY" -> room turns red,
   48:00:00 countdown, dome cracks ("48 hours"). Hard cuts every 3.8 s (median), visual change every 2-3 s.
2. **Every abstract idea is a physical object (metaphor machines):** debt = red brick pile stamped $40T; debt ceiling =
   red beam on a scissor lift with workers; debt coming due = conveyor belt of IOUs with month tags; interest cost =
   gauge dial; rates vs bond price = seesaw with balloons; the auction = theatre with empty VIP seats labelled PENSIONS,
   FOREIGN POWERS, BIG TECH; China selling = its brick stack shrinking by its flag; the 4 ways out = 4 EXIT doors.
3. **Short labels on everything** (TAXES, MEDICARE, 30 YEARS, BILLS <1 YR) and a **date tag** on every time jump
   (THU 1 JUN 2023, MARCH 2023, AUG 2026). The story reads with the sound off.
4. **Callbacks:** the brick pile, the auction theatre and the EXIT doors return later, changed (fewer seats, a door shut).
5. **Q&A dialogue to teach terms** ("Payback under a year?" "Bills." - each answer lights up a jar), 14 s in one set.
6. **Mood per section:** cream/bright = calm explanation, dark navy = danger, red alarm = crisis, sepia = history (1946),
   sunny = ordinary life.
7. **Relatable:** ordinary people's lines ("My mortgage? Up. My groceries? Up. My savings? Down."), kitchens, a supermarket
   checkout as the ending payoff ("it gets paid quietly at the checkout").
8. **Hook:** shock number 0:00 -> real quote 0:32 -> joke reaction 0:48 -> title question 0:56 -> promise 1:15 ->
   flashback with date tag 1:38. Black handwritten text cards only every 1-2 minutes.
9. One recurring host (Uncle Sam). **Owner decision: we do NOT use a host character.** (Changed 8 Dec 2026: the money detective, `CLAUDE.md` 4f.)

## Owner decisions (30 Nov 2026) - all built into the engine and rules
- Points 1-4 adopted: one new element per ~3 s on the key word (`make_video.py beats` -> beats.md, QA `qa_beats.txt`),
  3-5 metaphor objects per video (script.json `"metaphors"`), labels + date tags (`widgets.tag`, `widgets.date_tag`),
  callbacks (beats.md flags every line that mentions a metaphor).
- Section moods allowed: day look for ordinary-life scenes (`day/*` sets), sepia for history flashbacks (`shots.sepia(draw)`).
- No host character.
