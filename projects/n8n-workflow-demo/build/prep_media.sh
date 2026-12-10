#!/bin/bash
# Prepare cropped, privacy-safe media from the raw recording. The raw file is only read.
# Crop x290 y132 1554x874 removes browser chrome, URL, taskbar and the account name.
set -e
export PATH=/opt/homebrew/bin:$PATH
HERE="$(cd "$(dirname "$0")" && pwd)"; P="$(dirname "$HERE")"; ROOT="$(cd "$P/../.." && pwd)"
SRC="$ROOT/raw-footage/n8n-workflow-original.mp4"
VF="crop=1554:874:290:132,scale=1920:1080:flags=lanczos"
ENC="-c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -an -r 30"
# stills (S-numbers match analysis/stills)
i=1; for t in 6.0 17.0 23.0 29.0 35.0 45.0 54.0 60.0 65.5 71.0 81.0 85.0 91.0 100.0; do
  ffmpeg -v error -y -ss $t -i "$SRC" -frames:v 1 -vf "$VF" "$P/assets/stills/S$(printf %02d $i).png"; i=$((i+1)); done
# hook background: live pan across the AI section
ffmpeg -v error -y -ss 25 -t 3.5 -i "$SRC" -vf "$VF" $ENC "$P/assets/clips/hook_pan.mp4"
# overview: every live (moving) span, idle holds removed, 4x speed
ffmpeg -v error -y -i "$SRC" -filter_complex "\
[0:v]trim=5.75:18.83,setpts=PTS-STARTPTS[a];[0:v]trim=20.77:42.23,setpts=PTS-STARTPTS[b];\
[0:v]trim=49.45:58.33,setpts=PTS-STARTPTS[c];[0:v]trim=62.0:64.57,setpts=PTS-STARTPTS[d];\
[0:v]trim=66.67:79.17,setpts=PTS-STARTPTS[e];[0:v]trim=83.52:97.6,setpts=PTS-STARTPTS[f];\
[a][b][c][d][e][f]concat=n=6:v=1:a=0,setpts=PTS/4,$VF[v]" -map "[v]" $ENC "$P/assets/clips/overview_4x.mp4"
# real zoom-in of the recording (dedupe + AI section)
ffmpeg -v error -y -ss 31.9 -t 6.1 -i "$SRC" -vf "$VF" $ENC "$P/assets/clips/zoom_in.mp4"
# pan into the email section, and the pan into the drafting section (1.5x)
ffmpeg -v error -y -ss 49.45 -t 8.8 -i "$SRC" -vf "$VF" $ENC "$P/assets/clips/pan_email.mp4"
ffmpeg -v error -y -ss 83.52 -t 14.0 -i "$SRC" -vf "setpts=PTS/1.5,$VF" $ENC "$P/assets/clips/pan_drafts.mp4"
echo "media ready"
