"""Estimate word times (no Whisper): inside each measured line, find internal pauses in the voice and
assign them to the line's punctuation breaks, then spread words by spoken length inside each phrase."""
import json, re
from pathlib import Path
import numpy as np, soundfile as sf
P = Path(__file__).resolve().parent.parent
lines = json.loads((P / "build/lines.json").read_text())
x, sr = sf.read(str(P / "assets/voice.wav"))
hop = int(0.01 * sr)
env = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
SPOKEN = {"4.": "four", "3.": "three", "1": "one", "hoa": "h o a", "crm.": "c r m", "listing's": "listings"}
def wlen(c):
    s = SPOKEN.get(c.lower(), c)
    return len(re.sub(r"[^a-z]", "", s.lower())) + 2
OVERRIDE = {"L5": [(0, 9.48, 9.53)], "L17": [(5, 42.25, 42.62)]}
out = []
for ln in lines:
    toks = [c for c in ln["cap"].split() if c != "|"]
    a, b = ln["start"], ln["end"]
    seg = env[int(a / 0.01):int(b / 0.01)]
    quiet = seg < 0.012
    gaps, i = [], 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if j - i >= 9 and i > 5 and j < len(quiet) - 5:
                gaps.append((j - i, a + i * 0.01, a + j * 0.01))
            i = j
        else: i += 1
    brk = [k for k, c in enumerate(toks[:-1]) if c[-1] in ",.?:"]
    if ln["id"] in OVERRIDE:  # checked by hand: the auto pick landed on a pause inside a word ("H O A") or the wrong comma
        use = [o[0] for o in OVERRIDE[ln["id"]]]; gaps = [(0, o[1], o[2]) for o in OVERRIDE[ln["id"]]]
        brk = None
    if brk is None: pass
    elif (gaps := sorted(sorted(gaps, reverse=True)[:len(brk)], key=lambda g: g[1])) is not None and len(gaps) == len(brk): use = brk
    else:  # fewer pauses than breaks: give each pause the break nearest its uniform-estimate time
        ws_all = [wlen(c) for c in toks]; tot_all = sum(ws_all)
        est = {k: a + (b - a) * sum(ws_all[:k + 1]) / tot_all for k in brk}
        pairs = []
        for g in gaps:
            k = min(brk, key=lambda kk: abs(est[kk] - (g[1] + g[2]) / 2))
            if k not in [q[0] for q in pairs]: pairs.append((k, g))
        pairs.sort(); use = [q[0] for q in pairs]; gaps = [q[1] for q in pairs]
    # phrases
    bounds, s0, gi = [], a, 0
    start_tok = 0
    for k in use:
        g = gaps[gi]; gi += 1
        bounds.append((start_tok, k + 1, s0, g[1])); s0 = g[2]; start_tok = k + 1
    bounds.append((start_tok, len(toks), s0, b))
    for t0, t1, pa, pb in bounds:
        ws = [wlen(c) for c in toks[t0:t1]]; tot, acc = sum(ws), 0
        for c, w in zip(toks[t0:t1], ws):
            out.append({"text": c, "start": round(pa + (pb - pa) * acc / tot, 3), "end": round(pa + (pb - pa) * (acc + w) / tot, 3)}); acc += w
    print(ln["id"], f"{len(use)} breaks" + (" (override)" if brk is None else f" of {len(brk)} from pauses"))
(P / "build/words.raw.json").write_text(json.dumps(out, indent=0))
