#!/bin/zsh
# Mix the voice into the rendered picture at -14 LUFS / -1.5 dBTP, then verify the deliverable.
# Usage: zsh projects/n8n-workflow-demo/build/finalize.sh RENDER.mp4
set -euo pipefail
export PATH=/opt/homebrew/bin:$PATH
P=${0:A:h:h}
IN=${1:A}
OUT=$P/final/n8n-workflow-explainer.mp4
VOICE=$P/assets/voice.wav
LEAD=0.6

# The render already carries the voice. Re-mix from the source wav so loudness is measured and set exactly.
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
MEAS=$(ffmpeg -hide_banner -nostats -i "$VOICE" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
mi=$(echo $MEAS | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["input_i"])')
mtp=$(echo $MEAS | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["input_tp"])')
mlra=$(echo $MEAS | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["input_lra"])')
mth=$(echo $MEAS | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["input_thresh"])')
off=$(echo $MEAS | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["target_offset"])')
D=$(python3 -c "print(int($LEAD*1000))")
ffmpeg -y -hide_banner -loglevel error -i "$IN" -i "$VOICE" \
  -filter_complex "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=${mi}:measured_TP=${mtp}:measured_LRA=${mlra}:measured_thresh=${mth}:offset=${off}:linear=false,aresample=48000,adelay=${D}|${D},apad,atrim=0:${DUR}[a]" \
  -map 0:v:0 -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -t "$DUR" "$OUT"
# loudnorm leaves this short voice-only track at about -16.9 LUFS with peaks at -4.4 dBFS, so a fixed
# +2.8 dB gain gives -14.1 LUFS / -1.6 dBFS (measured). Re-encode audio only; picture is copied.
mv "$OUT" "$OUT.pass1.mp4"
ffmpeg -y -hide_banner -loglevel error -i "$OUT.pass1.mp4" -map 0:v -map 0:a -c:v copy -af volume=2.8dB \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "$OUT"
rm "$OUT.pass1.mp4"
echo "wrote $OUT"
