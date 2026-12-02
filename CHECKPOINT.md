# Checkpoint - 1 Dec 2026 (read this right after START_HERE.md)

## LATEST (2 Dec 2026) - flat-vector test video DONE in the cloud, merged into main, owner renders the final on the PC
- `videos/national-debt/` "Who's Still Lending America $40 Trillion?" (English, 10:55, flat vector + soft shading look).
  v2 = owner feedback applied: night + day only (no rain / snow / blossoms / sunset, no rain sound), no clouds over the flag,
  charts inside their screens, fewer longer shots (same-place lines merged, smooth joins), channel end screen A.
- Channel end screen A "The Coin" LOCKED for every video (`branding/end_screens.py`, BRAND.md, CLAUDE.md step 4).
- Owner's narration: `videos/national-debt/narration.mp3` (5 ElevenLabs parts joined). n118 "four hundred one k" kept (owner).
- Owner watched the PC render (2 Dec): FINAL, do not change. youtube.md + thumbnail_prompts.md done (test A vs B).
- Still open: owner liked the style; "make flat-vector the standard look" not said yet. Next-video upgrades (transitions,
  camera, character motion, more elements + script checklist) to propose at the start of the next video.

### Render on the PC (PowerShell, one command at a time)
```
cd D:\money-documentary-v1
git pull
cd videos\national-debt
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py voices
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py render
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py audio
D:\pyenv\Scripts\python.exe ..\..\.claude\skills\documentary-animator\make_video.py final
```
`voices` cuts narration.mp3 into line clips + makes the Kokoro character lines (needs the Kokoro model in D:\models).
First run builds the 25 flat-vector sets into `.cache\flat_sets` (a few minutes). If a render is ever repeated after
changes, add FORCE=1 (`$env:FORCE=1` before `render`) - otherwise old shot files are reused. Result: `out\final.mp4`.
