"""Word-timed transcript with faster-whisper (CPU, int8).

Usage:
  .venv\\Scripts\\python.exe scripts\\transcribe.py input.(wav|mp4|...) out.json [--model small] [--language en]

Writes [{"id": "w0", "text": "Hello", "start": 0.0, "end": 0.5}, ...]. The input is only read.
"""
import argparse
import json
import sys
import time
from pathlib import Path

from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "models" / "whisper"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("out")
    p.add_argument("--model", default="small")
    p.add_argument("--language", default="en")
    a = p.parse_args()

    out = Path(a.out).resolve()
    if (ROOT / "raw-footage").resolve() in out.parents:
        print("refusing to write into raw-footage/", file=sys.stderr)
        return 2
    out.parent.mkdir(parents=True, exist_ok=True)

    t = time.time()
    model = WhisperModel(a.model, device="cpu", compute_type="int8", download_root=str(MODELS), local_files_only=True)
    segments, info = model.transcribe(a.input, language=a.language, word_timestamps=True, vad_filter=True)
    words = []
    for seg in segments:
        for w in seg.words or []:
            text = w.word.strip()
            if text:
                words.append({"id": f"w{len(words)}", "text": text, "start": round(w.start, 3), "end": round(w.end, 3)})
    out.write_text(json.dumps(words, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}  {len(words)} words  audio {info.duration:.2f}s  took {time.time() - t:.1f}s")
    print(" ".join(w["text"] for w in words))
    return 0


if __name__ == "__main__":
    sys.exit(main())
