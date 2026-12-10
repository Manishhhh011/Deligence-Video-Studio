#!/usr/bin/env bash
# Cloud setup for the Deligence video studio.
# Run from the repo root at the start of every cloud session:  bash scripts/cloud-setup.sh
# Safe to run twice: it skips anything already in place.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

HF_VERSION="0.10.29"
KOKORO_URL="https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"

say() { printf '\n== %s\n' "$*"; }

# 1. System tools (ffmpeg for audio and loudness; libsndfile for soundfile)
say "System tools"
if ! command -v ffmpeg >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
    $SUDO apt-get update -qq
    $SUDO apt-get install -y -qq ffmpeg libsndfile1
  else
    echo "ffmpeg missing and apt-get not available" >&2; exit 1
  fi
fi
ffmpeg -version | head -1

# 2. Python environment (.venv in the repo root, same path the scripts expect)
say "Python environment"
if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
fi
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q \
  kokoro-onnx==0.6.1 \
  soundfile==0.14.0 \
  faster-whisper==1.2.1 \
  onnxruntime==1.32.0 \
  numpy==2.5.5

# 3. Kokoro voice models (not in git: too large)
say "Kokoro voice models"
mkdir -p models/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  if [ ! -s "models/kokoro/$f" ]; then
    curl -fL --retry 3 -o "models/kokoro/$f.part" "$KOKORO_URL/$f"
    mv "models/kokoro/$f.part" "models/kokoro/$f"
  fi
  ls -lh "models/kokoro/$f"
done

# 4. Whisper base model (optional: transcribe.py loads it offline from models/whisper).
#    Needs huggingface.co. If that host is blocked, carry on: word times are then
#    estimated inside the measured line times, as CLAUDE.md §6 allows.
say "Whisper model (optional)"
mkdir -p models/whisper
if .venv/bin/python - <<'PY'
from faster_whisper import WhisperModel
WhisperModel("base", device="cpu", compute_type="int8", download_root="models/whisper")
print("whisper base ready")
PY
then :
else
  echo "WARNING: Whisper model not downloaded (huggingface.co blocked?)."
  echo "         Skip scripts/transcribe.py; estimate word times from the line timings."
fi

# 5. HyperFrames CLI and the Chrome it renders with
say "HyperFrames"
npx --yes "hyperframes@$HF_VERSION" --version
npx --yes "hyperframes@$HF_VERSION" browser ensure

# 6. Smoke test: one voice line
say "Voice test"
mkdir -p output/tests
.venv/bin/python scripts/tts.py "Setup check. The studio is ready." output/tests/cloud-setup-check.wav \
  --voice am_michael --speed 1.1
ls -lh output/tests/cloud-setup-check.wav

say "Cloud setup done"
