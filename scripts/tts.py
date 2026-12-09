"""Local voiceover with Kokoro (offline, free).

Usage:
  .venv\\Scripts\\python.exe scripts\\tts.py "Text to speak" out.wav [--voice af_heart] [--speed 1.0] [--lang en-us]
"""
import argparse
import sys
import time
from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "models" / "kokoro" / "kokoro-v1.0.onnx"
VOICES = ROOT / "models" / "kokoro" / "voices-v1.0.bin"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("text")
    p.add_argument("out")
    p.add_argument("--voice", default="af_heart")
    p.add_argument("--speed", type=float, default=1.0)
    p.add_argument("--lang", default="en-us")
    a = p.parse_args()

    out = Path(a.out).resolve()
    if (ROOT / "raw-footage").resolve() in out.parents:
        print("refusing to write into raw-footage/", file=sys.stderr)
        return 2
    out.parent.mkdir(parents=True, exist_ok=True)

    t = time.time()
    kokoro = Kokoro(str(MODEL), str(VOICES))
    samples, rate = kokoro.create(a.text, voice=a.voice, speed=a.speed, lang=a.lang)
    sf.write(str(out), samples, rate)
    print(f"wrote {out}  {len(samples) / rate:.2f}s @ {rate} Hz  voice={a.voice}  took {time.time() - t:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
