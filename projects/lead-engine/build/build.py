"""Build the Lead Engine Short's narration, timings and generated composition files.

  .venv\\Scripts\\python.exe projects\\lead-engine\\build\\build.py audio     # Kokoro voice + faster-whisper timing
  .venv\\Scripts\\python.exe projects\\lead-engine\\build\\build.py compose   # captions.html, index.html, beats in world.html

Caption text always comes from script.json; Whisper is used only for word timing.
Nothing here reads or writes raw-footage/.
"""
import difflib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent
ROOT = PROJ.parent.parent
SCRIPT = json.loads((HERE / "script.json").read_text(encoding="utf-8"))
TIMING = HERE / "timing.json"
FPS = 30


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
            # Whisper heard these words differently (a name, or one word split in two):
            # spread the time it gave that stretch across the script's words by length.
            t0 = hw[j1][1] if j1 < j2 else (hw[j1 - 1][2] if j1 > 0 else 0.0)
            t1 = hw[j2 - 1][2] if j1 < j2 else (hw[j2][1] if j2 < len(hw) else dur)
            lens = [max(len(x), 1) for x in a[i1:i2]]
            c = t0
            for d, n in enumerate(lens):
                e = c + (t1 - t0) * n / sum(lens)
                out[i1 + d] = [c, e]
                c = e
    out[0][0] = max(out[0][0], onset)  # Whisper puts the first word at 0.0 even after silence
    prev_end = 0.0
    for w in out:
        w[0] = min(max(w[0], prev_end), dur)
        w[1] = min(max(w[1], w[0] + 0.06), dur)
        prev_end = w[0] + 0.01
    return out


def build_audio():
    """One continuous read of the whole script (natural pacing), then word timings from Whisper.

    Silence is only ever added, never removed, and the voice is never sped up: where the pause
    between two sentences is shorter than MIN_GAP it is lengthened to GAP.
    """
    import numpy as np
    import soundfile as sf
    from faster_whisper import WhisperModel
    from kokoro_onnx import Kokoro

    MIN_GAP, GAP, HOP = 0.32, 0.42, 0.01
    kokoro = Kokoro(str(ROOT / "models/kokoro/kokoro-v1.0.onnx"), str(ROOT / "models/kokoro/voices-v1.0.bin"))
    whisper = WhisperModel("small", device="cpu", compute_type="int8",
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

    # Whisper often starts a word inside the silence before it: move each start to where sound begins.
    hop = int(HOP * rate)
    env = np.sqrt(np.array([np.mean(audio[i:i + hop] ** 2) for i in range(0, len(audio), hop)]))
    quiet = 0.04 * env.max()

    def loud(t):
        return env[min(int(t / HOP), len(env) - 1)] > quiet

    for w in times:
        while w[0] < w[1] - 0.08 and not loud(w[0]):
            w[0] += HOP

    # sentence boundaries, and a longer pause where the read ran two sentences together
    bounds, i = [], 0
    for x in sents:
        n = len(x["caption"].split())
        bounds.append((i, i + n))
        i += n
    cuts = []  # (time in the original read, seconds of silence to add)
    for si in range(1, len(bounds)):
        qb = times[bounds[si][0]][0]
        qa = qb - HOP
        while qa > 0 and not loud(qa):
            qa -= HOP
        qa += HOP
        gap = qb - qa
        note = ""
        if 0.03 <= gap < MIN_GAP:
            cuts.append(((qa + qb) / 2, GAP - gap))
            note = f"  -> lengthened to {GAP:.2f}s"
        elif gap < 0.03:
            note = "  (no clear pause found; left as read)"
        print(f"pause before sentence {si + 1}: {gap:.2f}s{note}")

    pieces, last = [], 0
    for at, extra in cuts:
        k = int(at * rate)
        pieces += [audio[last:k], np.zeros(int(extra * rate), dtype="float32")]
        last = k
    pieces.append(audio[last:])
    voice = np.concatenate(pieces)

    def shifted(t):
        return t + sum(extra for at, extra in cuts if t >= at)

    sentences = []
    for x, (a, b) in zip(sents, bounds):
        ws = [{"text": w, "start": round(shifted(t0), 3), "end": round(shifted(t1), 3)}
              for w, (t0, t1) in zip(words[a:b], times[a:b])]
        sentences.append({"caption": x["caption"], "start": ws[0]["start"], "end": ws[-1]["end"], "words": ws})
        print(f"{ws[0]['start']:6.2f}-{ws[-1]['end']:6.2f}  {x['caption']}")
    print("heard:", " ".join(h[0] for h in heard))
    (PROJ / "assets").mkdir(exist_ok=True)
    sf.write(str(PROJ / "assets" / "voice.wav"), voice, rate)
    TIMING.write_text(json.dumps({"voice_duration": round(len(voice) / rate, 3), "sentences": sentences}, indent=2),
                      encoding="utf-8")
    print(f"voice.wav {len(voice) / rate:.2f}s, {len(words)} caption words")


# ---------------------------------------------------------------------------------------------

def caption_groups(timing, lead_in):
    """2-3 words a group; break at punctuation and at about 16 characters."""
    groups, cur = [], []

    def clean(text):
        return text.rstrip(",.:")

    def chars(ws):
        return len(" ".join(clean(w["text"]) for w in ws))

    for sent in timing["sentences"]:
        for w in sent["words"]:
            w = {"text": w["text"], "start": w["start"] + lead_in, "end": w["end"] + lead_in}
            if cur and (len(cur) >= 3 or chars(cur + [w]) > 16):
                groups.append(cur)
                cur = []
            cur.append(w)
            if w["text"][-1] in ",.:?":
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
            cur = []
    out = []
    for i, g in enumerate(groups):
        start = g[0]["start"] - 0.05
        if out:
            start = max(start, out[-1]["end"])
        nxt = groups[i + 1][0]["start"] - 0.05 if i + 1 < len(groups) else None
        end = nxt if nxt is not None and nxt - g[-1]["end"] < 0.5 else g[-1]["end"] + (0.3 if nxt is not None else 0.6)
        n = chars(g)
        out.append({"start": round(start, 3), "end": round(end, 3), "size": 80 if n <= 14 else 74 if n <= 16 else 66,
                    "words": [{"text": clean(w["text"]), "start": round(w["start"], 3), "end": round(w["end"], 3)} for w in g]})
    return out


def frame_ceil(seconds):
    import math

    return math.ceil(seconds * FPS - 1e-6) / FPS


def build_compose():
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    lead_in, tail = SCRIPT["lead_in"], SCRIPT["tail"]
    voice_dur = timing["voice_duration"]
    total = round(frame_ceil(lead_in + voice_dur + tail), 4)

    # 1. captions.html: every group written out as its own timed element
    groups = caption_groups(timing, lead_in)
    rows, g_js, w_js, k = [], [], [], 0
    for gi, g in enumerate(groups):
        spans = []
        for wi, w in enumerate(g["words"]):
            spans.append(f'<span id="cw{k}">{html.escape(w["text"])}</span>')
            until = g["words"][wi + 1]["start"] if wi + 1 < len(g["words"]) else w["end"]
            w_js.append(f'["#cw{k}", {w["start"]}, {round(until, 3)}]')
            k += 1
        dur = round(g["end"] - g["start"], 3)
        rows.append(
            f'    <div id="cg{gi}" class="clip cap" data-start="{g["start"]}" data-duration="{dur}">'
            f'<span id="cg{gi}-in" class="cap-in" style="font-size: {g["size"]}px">{" ".join(spans)}</span></div>')
        g_js.append(f'["#cg{gi}-in", {g["start"]}]')
    captions = (HERE / "captions.template.html").read_text(encoding="utf-8")
    captions = captions.replace("<!--GROUPS-->", "\n".join(rows))
    captions = captions.replace("/*G*/", ",\n      ".join(g_js)).replace("/*W*/", ",\n      ".join(w_js))
    (PROJ / "compositions").mkdir(exist_ok=True)
    (PROJ / "compositions" / "captions.html").write_text(captions, encoding="utf-8", newline="\n")

    # 2. beats for the animation: sentence starts and every word's start and end, in film seconds
    beats = {
        "total": total,
        "S": [round(s["start"] + lead_in, 3) for s in timing["sentences"]],
        "E": [round(s["end"] + lead_in, 3) for s in timing["sentences"]],
        "W": [[round(w["start"] + lead_in, 3) for w in s["words"]] for s in timing["sentences"]],
        "WE": [[round(w["end"] + lead_in, 3) for w in s["words"]] for s in timing["sentences"]],
    }
    world_path = PROJ / "compositions" / "world.html"
    world = world_path.read_text(encoding="utf-8")
    world, n = re.subn(r"/\*BEATS\*/.*?/\*END\*/", lambda m: "/*BEATS*/" + json.dumps(beats) + "/*END*/", world, flags=re.S)
    assert n == 1, "world.html must contain one /*BEATS*/.../*END*/ marker"
    world_path.write_text(world, encoding="utf-8", newline="\n")

    # 3. index.html
    index = (HERE / "index.template.html").read_text(encoding="utf-8")
    index = index.replace("{{TOTAL}}", str(total)).replace("{{LEAD_IN}}", str(lead_in)).replace("{{VOICE}}", str(voice_dur))
    (PROJ / "index.html").write_text(index, encoding="utf-8", newline="\n")
    print(f"film {total}s  ({lead_in}s lead-in + {voice_dur}s voice + {tail}s hold), {len(groups)} caption groups, {k} words")


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step == "audio":
        build_audio()
    elif step == "compose":
        build_compose()
    else:
        sys.exit(__doc__)
