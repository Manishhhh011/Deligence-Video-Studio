"""Build the n8n workflow explainer's narration, timings and generated composition files.

  .venv/bin/python projects/n8n-workflow-demo/build/build.py audio     # Kokoro voice + faster-whisper word timing
  .venv/bin/python projects/n8n-workflow-demo/build/build.py compose   # captions.html, index.html, beats in every scene
  .venv/bin/python projects/n8n-workflow-demo/build/build.py srt       # final/captions.srt from the same timings

Adapted from a copy of projects/lead-engine/build/build.py (that project is not touched).
Caption text always comes from script.json; Whisper is used only for word timing.
Nothing here reads or writes raw-footage/.
"""
import difflib
import html
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent
ROOT = PROJ.parent.parent
SCRIPT = json.loads((HERE / "script.json").read_text(encoding="utf-8"))
TIMING = HERE / "timing.json"
FPS = 30
SCENE_LEAD = 0.45  # a scene cuts in this long before its first word


def norm(word: str) -> str:
    return re.sub(r"[^a-z0-9]", "", word.lower())


def trim(audio, rate, threshold=0.008, pad=0.04):
    import numpy as np

    loud = np.flatnonzero(np.abs(audio) > threshold)
    if loud.size == 0:
        return audio
    a = max(int(loud[0] - pad * rate), 0)
    b = min(int(loud[-1] + pad * rate), len(audio))
    out = audio[a:b].copy()
    fade = int(0.005 * rate)
    ramp = np.linspace(0.0, 1.0, fade, dtype=out.dtype)
    out[:fade] *= ramp
    out[-fade:] *= ramp[::-1]
    return out


def align(script_words, heard, dur, onset=0.04):
    """Give every script word a start and end from Whisper's words, matching by position."""
    a = [norm(w) for w in script_words]
    hw = [h for h in heard if norm(h[0])]
    b = [norm(h[0]) for h in hw]
    out = [None] * len(a)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if tag == "equal":
            for d in range(i2 - i1):
                out[i1 + d] = [hw[j1 + d][1], hw[j1 + d][2]]
        elif i2 > i1:
            t0 = hw[j1][1] if j1 < j2 else (hw[j1 - 1][2] if j1 > 0 else 0.0)
            t1 = hw[j2 - 1][2] if j1 < j2 else (hw[j2][1] if j2 < len(hw) else dur)
            lens = [max(len(x), 1) for x in a[i1:i2]]
            c = t0
            for d, n in enumerate(lens):
                e = c + (t1 - t0) * n / sum(lens)
                out[i1 + d] = [c, e]
                c = e
    out[0][0] = max(out[0][0], onset)
    prev_end = 0.0
    for w in out:
        w[0] = min(max(w[0], prev_end), dur)
        w[1] = min(max(w[1], w[0] + 0.06), dur)
        prev_end = w[0] + 0.01
    return out


def build_audio():
    """One continuous read of the whole script, then word timings from Whisper.

    The voice is never sped up. Every pause between sentences is set to GAP (scene_gap where the
    scene changes): a shorter one is lengthened, a longer one is trimmed from its middle.
    """
    import numpy as np
    import soundfile as sf
    from faster_whisper import WhisperModel
    from kokoro_onnx import Kokoro

    MIN_GAP, GAP, HOP = 0.2, SCRIPT.get("gap", 0.28), 0.01
    SCENE_GAP = SCRIPT.get("scene_gap", 0.85)
    kokoro = Kokoro(str(ROOT / "models/kokoro/kokoro-v1.0.onnx"), str(ROOT / "models/kokoro/voices-v1.0.bin"))
    whisper = WhisperModel("base", device="cpu", compute_type="int8",
                           download_root=str(ROOT / "models/whisper"), local_files_only=True)
    tmp = HERE / "tmp"
    tmp.mkdir(exist_ok=True)
    sents = SCRIPT["sentences"]
    audio, rate = kokoro.create(" ".join(x["tts"] for x in sents), voice=SCRIPT["voice"],
                                speed=SCRIPT["speed"], lang=SCRIPT["lang"])
    audio = trim(audio.astype("float32"), rate)
    dur = len(audio) / rate
    sf.write(str(tmp / "full.wav"), audio, rate)

    segs, _ = whisper.transcribe(str(tmp / "full.wav"), language="en", word_timestamps=True,
                                 vad_filter=False, condition_on_previous_text=False)
    heard = [(w.word.strip(), w.start, w.end) for seg in segs for w in (seg.words or [])]
    words = [w for x in sents for w in x["caption"].split()]
    times = align(words, heard, dur)

    hop = int(HOP * rate)
    env = np.sqrt(np.array([np.mean(audio[i:i + hop] ** 2) for i in range(0, len(audio), hop)]))
    quiet = 0.04 * env.max()

    def loud(t):
        return env[min(int(t / HOP), len(env) - 1)] > quiet

    for w in times:
        while w[0] < w[1] - 0.08 and not loud(w[0]):
            w[0] += HOP

    bounds, i = [], 0
    for x in sents:
        n = len(x["caption"].split())
        bounds.append((i, i + n))
        i += n
    cuts = []
    for si in range(1, len(bounds)):
        qb = times[bounds[si][0]][0]
        qa = qb - HOP
        while qa > 0 and not loud(qa):
            qa -= HOP
        qa += HOP
        gap = qb - qa
        want = SCENE_GAP if sents[si]["scene"] != sents[si - 1]["scene"] else GAP
        floor = SCENE_GAP if want == SCENE_GAP else MIN_GAP
        note = ""
        if 0.03 <= gap < floor:
            cuts.append(((qa + qb) / 2, want - gap))
            note = f"  -> lengthened to {want:.2f}s"
        elif gap < 0.03:
            # no clear pause: insert the whole gap just before the sentence's first word
            cuts.append((qb - 0.005, want))
            note = f"  (no clear pause; inserted {want:.2f}s)"
        elif gap > want + 0.04:
            cuts.append(((qa + qb) / 2, want - gap))  # negative: silence removed
            note = f"  -> trimmed to {want:.2f}s"
        print(f"pause before sentence {si + 1}: {gap:.2f}s{note}")

    pieces, last = [], 0
    for at, extra in cuts:
        if extra >= 0:
            k = int(at * rate)
            pieces += [audio[last:k], np.zeros(int(extra * rate), dtype="float32")]
            last = k
        else:  # drop -extra seconds of silence centred on `at`
            k0 = int((at + extra / 2) * rate)
            pieces.append(audio[last:k0])
            last = k0 + int(-extra * rate)
    pieces.append(audio[last:])
    voice = np.concatenate(pieces)

    def shifted(t):
        return t + sum(extra for at, extra in cuts if t >= at)

    sentences = []
    for x, (a, b) in zip(sents, bounds):
        ws = [{"text": w, "start": round(shifted(t0), 3), "end": round(shifted(t1), 3)}
              for w, (t0, t1) in zip(words[a:b], times[a:b])]
        sentences.append({"scene": x["scene"], "caption": x["caption"], "start": ws[0]["start"],
                          "end": ws[-1]["end"], "words": ws})
        print(f"{ws[0]['start']:7.2f}-{ws[-1]['end']:7.2f}  [{x['scene']}] {x['caption']}")
    print("heard:", " ".join(h[0] for h in heard))
    (PROJ / "assets").mkdir(exist_ok=True)
    sf.write(str(PROJ / "assets" / "voice.wav"), voice, rate)
    TIMING.write_text(json.dumps({"voice_duration": round(len(voice) / rate, 3), "sentences": sentences}, indent=2),
                      encoding="utf-8")
    print(f"voice.wav {len(voice) / rate:.2f}s, {len(words)} caption words")


# ---------------------------------------------------------------------------------------------

def caption_groups(timing, lead_in, max_words=6, max_chars=40):
    """Calm 4-6 word groups; break at sentence ends, at punctuation after 2+ words, and at max_chars."""
    groups, cur = [], []

    def chars(ws):
        return len(" ".join(w["text"] for w in ws))

    for sent in timing["sentences"]:
        for w in sent["words"]:
            w = {"text": w["text"], "start": w["start"] + lead_in, "end": w["end"] + lead_in}
            if cur and (len(cur) >= max_words or chars(cur + [w]) > max_chars):
                groups.append(cur)
                cur = []
            cur.append(w)
            if w["text"][-1] in ".?!" or (w["text"][-1] in ",:" and len(cur) >= 3):
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
            cur = []
    out = []
    for i, g in enumerate(groups):
        start = g[0]["start"] - 0.08
        if out:
            start = max(start, out[-1]["end"])
        nxt = groups[i + 1][0]["start"] - 0.08 if i + 1 < len(groups) else None
        end = nxt if nxt is not None and nxt - g[-1]["end"] < 0.6 else g[-1]["end"] + 0.35
        out.append({"start": round(start, 3), "end": round(end, 3),
                    "words": [{"text": w["text"], "start": round(w["start"], 3), "end": round(w["end"], 3)} for w in g]})
    return out


def frame_ceil(seconds):
    return math.ceil(seconds * FPS - 1e-6) / FPS


def frame_round(seconds):
    return round(seconds * FPS) / FPS


def scene_windows(timing, lead_in, total):
    order = []
    for s in timing["sentences"]:
        if not order or order[-1] != s["scene"]:
            order.append(s["scene"])
    starts = {}
    for name in order:
        first = next(s for s in timing["sentences"] if s["scene"] == name)
        starts[name] = 0.0 if name == order[0] else frame_round(first["start"] + lead_in - SCENE_LEAD)
    wins = []
    for i, name in enumerate(order):
        end = starts[order[i + 1]] if i + 1 < len(order) else total
        wins.append((name, starts[name], round(end - starts[name], 4)))
    return wins


def build_compose():
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    lead_in, tail = SCRIPT["lead_in"], SCRIPT["tail"]
    voice_dur = timing["voice_duration"]
    total = round(frame_ceil(lead_in + voice_dur + tail), 4)

    # 1. captions.html
    groups = caption_groups(timing, lead_in)
    rows, g_js, w_js, k = [], [], [], 0
    for gi, g in enumerate(groups):
        spans = []
        for wi, w in enumerate(g["words"]):
            spans.append(f'<span id="cw{k}" class="cw">{html.escape(w["text"])}</span>')
            w_js.append(f'["#cw{k}", {w["start"]}]')
            k += 1
        dur = round(g["end"] - g["start"], 3)
        rows.append(f'    <div id="cg{gi}" class="clip cap" data-start="{g["start"]}" data-duration="{dur}">'
                    f'<span id="cg{gi}-in" class="cap-in">{" ".join(spans)}</span></div>')
        g_js.append(f'["#cg{gi}-in", {g["start"]}, {g["end"]}]')
    captions = (HERE / "captions.template.html").read_text(encoding="utf-8")
    captions = captions.replace("<!--GROUPS-->", "\n".join(rows))
    captions = captions.replace("/*G*/", ",\n      ".join(g_js)).replace("/*W*/", ",\n      ".join(w_js))
    (PROJ / "compositions" / "captions.html").write_text(captions, encoding="utf-8", newline="\n")

    # 2. scene windows and local beats injected into each scene file
    wins = scene_windows(timing, lead_in, total)
    hosts = []
    for ti, (name, start, dur) in enumerate(wins):
        sents = [s for s in timing["sentences"] if s["scene"] == name]
        beats = {
            "D": dur,
            "S": [round(s["start"] + lead_in - start, 3) for s in sents],
            "E": [round(s["end"] + lead_in - start, 3) for s in sents],
            "W": [[round(w["start"] + lead_in - start, 3) for w in s["words"]] for s in sents],
            "T": [[norm(w["text"]) for w in s["words"]] for s in sents],
        }
        path = PROJ / "compositions" / f"{name}.html"
        src = (HERE / "scenes" / f"{name}.html").read_text(encoding="utf-8")
        # wrap the scene's content in #drift so common.js can give every shot a slow, continuous push-in
        src, n = re.subn(r'(<div id="root"[^>]*>)', r'\1\n    <div id="drift">', src, count=1)
        assert n == 1, f"{name}: no root div"
        cut = src.rfind("</div>", 0, src.rfind("<script>"))
        src = src[:cut] + "</div></div>" + src[cut + len("</div>"):]
        src = src.replace("/*COMMON_CSS*/", (HERE / "scenes" / "common.css").read_text(encoding="utf-8"))
        src = src.replace("/*COMMON_JS*/", (HERE / "scenes" / "common.js").read_text(encoding="utf-8"))
        src, n = re.subn(r"/\*BEATS\*/.*?/\*END\*/", lambda m: "/*BEATS*/" + json.dumps(beats) + "/*END*/", src, flags=re.S)
        assert n == 1, f"{path.name} must contain one /*BEATS*/.../*END*/ marker"
        path.write_text(src, encoding="utf-8", newline="\n")
        hosts.append(
            f'      <div id="{name}" data-composition-id="{name}" data-composition-src="compositions/{name}.html"\n'
            f'        data-start="{start}" data-duration="{dur}" data-track-index="0" data-track-kind="graphics"\n'
            f'        data-width="1920" data-height="1080" style="z-index: 1"></div>')

    # 3. index.html
    index = (HERE / "index.template.html").read_text(encoding="utf-8")
    index = (index.replace("{{TOTAL}}", str(total)).replace("{{LEAD_IN}}", str(lead_in))
             .replace("{{VOICE}}", str(voice_dur)).replace("<!--SCENES-->", "\n".join(hosts)))
    (PROJ / "index.html").write_text(index, encoding="utf-8", newline="\n")
    (HERE / "scenes.json").write_text(json.dumps([{"scene": n, "start": s, "duration": d} for n, s, d in wins], indent=2))
    for n, s, d in wins:
        print(f"  {n:9s} {s:7.2f} +{d:6.2f}")
    print(f"film {total}s ({lead_in}s lead-in + {voice_dur}s voice + {tail}s hold), {len(groups)} caption groups, {k} words")


def build_srt():
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    groups = caption_groups(timing, SCRIPT["lead_in"], max_words=10, max_chars=84)

    def ts(t):
        ms = int(round(t * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

    out = []
    for i, g in enumerate(groups, 1):
        text = " ".join(w["text"] for w in g["words"])
        out.append(f"{i}\n{ts(g['start'])} --> {ts(g['end'])}\n{text}\n")
    (PROJ / "final").mkdir(exist_ok=True)
    (PROJ / "final" / "captions.srt").write_text("\n".join(out), encoding="utf-8")
    print(f"final/captions.srt  {len(groups)} cues")


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    {"audio": build_audio, "compose": build_compose, "srt": build_srt}.get(step, lambda: sys.exit(__doc__))()
