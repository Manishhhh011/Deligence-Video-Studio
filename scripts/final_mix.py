"""Final mix with FFmpeg: put a narration track under a rendered picture and write the deliverable.

Usage:
  .venv\\Scripts\\python.exe scripts\\final_mix.py PICTURE.mp4 VOICE.wav OUT.mp4 [--lead-in 0.4] [--lufs -14] [--peak -1.5]

- The picture stream is copied untouched (no re-encode).
- The voice is delayed by --lead-in, loudness-normalised (EBU R128, measured, applied, then trimmed to the target),
  and padded to the picture's length.
- OUT must be inside output/. Nothing is ever written to raw-footage/.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("picture")
    p.add_argument("voice")
    p.add_argument("out")
    p.add_argument("--lead-in", type=float, default=0.4)
    p.add_argument("--lufs", type=float, default=-14.0)
    p.add_argument("--peak", type=float, default=-1.5)
    a = p.parse_args()

    out = Path(a.out).resolve()
    if (ROOT / "output").resolve() not in out.parents:
        print("OUT must be inside output/", file=sys.stderr)
        return 2
    out.parent.mkdir(parents=True, exist_ok=True)

    norm = f"loudnorm=I={a.lufs}:TP={a.peak}:LRA=11"
    # pass 1: measure
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.voice, "-af", f"highpass=f=70,{norm}:print_format=json",
             "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, flags=re.S)
    if not m:
        print(r.stderr[-2000:], file=sys.stderr)
        return 1
    s = json.loads(m.group(0))
    print(f"voice measured: {s['input_i']} LUFS, true peak {s['input_tp']} dBTP")

    # pass 2: apply the measured values. When the voice peaks too high for a plain gain change, loudnorm
    # switches to its dynamic mode, which tends to land a little under the target, so the result is
    # measured again and topped up with a plain gain that never pushes the peak past --peak.
    shaped = (
        f"highpass=f=70,{norm}:measured_I={s['input_i']}:measured_TP={s['input_tp']}:measured_LRA={s['input_lra']}"
        f":measured_thresh={s['input_thresh']}:offset={s['target_offset']}:linear=true,aresample=48000,aformat=channel_layouts=stereo"
    )
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.voice, "-af", f"{shaped},{norm}:print_format=json",
             "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, flags=re.S)
    trim = 0.0
    if m:
        s2 = json.loads(m.group(0))
        trim = min(a.lufs - float(s2["input_i"]), a.peak - float(s2["input_tp"]))
        print(f"after loudnorm: {s2['input_i']} LUFS, true peak {s2['input_tp']} dBTP -> trim {trim:+.2f} dB")

    # pass 3: delay by the lead-in, pad to the picture's length, write the file
    delay = int(round(a.lead_in * 1000))
    chain = f"{shaped},volume={trim:.2f}dB,adelay={delay}:all=1,apad"
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", a.picture, "-i", a.voice,
             "-filter_complex", f"[1:a]{chain}[a]", "-map", "0:v:0", "-map", "[a]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
             "-movflags", "+faststart", str(out)])
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
        return r.returncode
    print(f"wrote {out}  ({out.stat().st_size / 1e6:.2f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
