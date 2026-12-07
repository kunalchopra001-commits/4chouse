#!/usr/bin/env bash
# 4C House particle-face template: one command from job folder to finished reel.
# usage: ./make.sh <job_dir> [out.mp4]
# The job folder needs face.png, vo.mp3, words.json, config.json and (optional) music.mp3. See README.md.
set -euo pipefail
TPL="$(cd "$(dirname "$0")" && pwd)"; JOB="$(cd "$1" && pwd)"; OUT="${2:-$JOB/particle-face.mp4}"
DUR=$(python3 -c "import json;print(json.load(open('$JOB/config.json'))['duration'])")
VOFF=$(python3 -c "import json;print(json.load(open('$JOB/config.json')).get('vo_offset',1.0))")
END=5.5; XF=0.5
echo "1/4 prep"; python3 "$TPL/prep.py" "$JOB" 2>&1 | grep -E '^(particles|downloading|no face)' || true
echo "2/4 face ($DUR s)"; node "$TPL/render.js" "$JOB" face.html "$JOB/face.mp4" "$DUR" 24
echo "3/4 end card"; node "$TPL/render.js" "$JOB" endcard.html "$JOB/end.mp4" "$END" 24
echo "4/4 mix"
OFF=$(python3 -c "print($DUR-$XF)"); TOT=$(python3 -c "print($DUR+$END-$XF)"); DMS=$(python3 -c "print(int($VOFF*1000))")
if [ -f "$JOB/music.mp3" ]; then
  ffmpeg -v error -y -i "$JOB/face.mp4" -i "$JOB/end.mp4" -i "$JOB/vo.mp3" -i "$JOB/music.mp3" -filter_complex \
  "[0][1]xfade=transition=fade:duration=$XF:offset=$OFF,format=yuv420p[v];[2]adelay=$DMS|$DMS[vo];[vo]asplit[vo1][vo2];[3]volume=0.55[m];[m][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];[vo2][md]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map "[v]" -map "[a]" -t "$TOT" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -i "$JOB/face.mp4" -i "$JOB/end.mp4" -i "$JOB/vo.mp3" -filter_complex \
  "[0][1]xfade=transition=fade:duration=$XF:offset=$OFF,format=yuv420p[v];[2]adelay=$DMS|$DMS,apad,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map "[v]" -map "[a]" -t "$TOT" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
fi
echo "done: $OUT"
