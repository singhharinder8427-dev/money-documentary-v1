"""QA before the narration exists: silent placeholder clips with each line's ESTIMATED length (155 words/min) in voices_estimate/.
Run from the video folder, then:  VOICES_DIR=voices_estimate python ../../.claude/skills/documentary-animator/make_video.py qa
Never copy these into voices/ - the real `voices` step skips any line that already has a clip."""
import json, re, pathlib, numpy as np, soundfile as sf
V = pathlib.Path(__file__).resolve().parent; D = V / 'voices_estimate'; D.mkdir(exist_ok=True); res = {}
for l in json.load(open(V / 'script.json'))['lines']:
    w = len(re.findall(r"[A-Za-z0-9'\-]+", l['text'])); d = round(w / 2.58 + .35, 2); p = D / f"{l['id']}.wav"
    sf.write(str(p), np.zeros(int(d * 24000), np.float32), 24000); res[l['id']] = [str(p), d]
json.dump(res, open(D / 'clips.json', 'w'), indent=1); print(len(res), 'estimate clips,', round(sum(v[1] for v in res.values()), 1), 's of speech')
