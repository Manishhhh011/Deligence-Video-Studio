"""Kokoro voice, one clip per script line, joined with gaps -> assets/voice.wav + build/lines.json."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

P = Path(__file__).resolve().parent.parent
ROOT = P.parent.parent
S = json.loads((P / "build/script.json").read_text())
k = Kokoro(str(ROOT / "models/kokoro/kokoro-v1.0.onnx"), str(ROOT / "models/kokoro/voices-v1.0.bin"))
out, t, lines, rate, prev = [], 0.0, [], 24000, None
def trim(x, thr=0.004):
    idx = np.where(np.abs(x) > thr)[0]
    return x if len(idx) == 0 else x[max(0, idx[0] - 240): idx[-1] + 480]
for ln in S["lines"]:
    gap = S["lead_in"] if prev is None else (S["gap_line"] if ln["beat"] == prev else S["gap_beat"])
    out.append(np.zeros(int(gap * rate), np.float32)); t += gap
    x, rate = k.create(ln["say"], voice=S["voice"], speed=S["speed"], lang="en-us")
    x = trim(x.astype(np.float32))
    lines.append({**ln, "start": round(t, 3), "end": round(t + len(x) / rate, 3)})
    out.append(x); t += len(x) / rate; prev = ln["beat"]
out.append(np.zeros(int(1.2 * rate), np.float32)); t += 1.2
sf.write(str(P / "assets/voice.wav"), np.concatenate(out), rate)
(P / "build/lines.json").write_text(json.dumps(lines, indent=1))
for l in lines: print(f'{l["id"]:4} {l["start"]:6.2f}-{l["end"]:6.2f} {l["beat"]}')
print("total", round(t, 2))
