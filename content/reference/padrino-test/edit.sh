#!/usr/bin/env bash
# Usage: edit.sh <out.mp4> <graded:0|1>
# Cuts clips/NN.mp4 to the original's shot durations, joins them, adds the violin score.
set -euo pipefail
cd "$(dirname "$0")"
OUT=$1; GRADE=$2
# shot: duration in-point (seconds into our 4-5 s clip)
SHOTS="01:2.83:0.6 02:2.59:0.8 03:1.46:1.2 04:2.87:0.9 05:4.46:0.3 06:2.00:1.0 07:1.75:1.0 08:3.79:0.1 09:2.92:0.8 10:1.54:1.2 11:2.29:1.6"
[ -f inpoints.txt ] && SHOTS=$(cat inpoints.txt)
# One look over every shot: milky lifted blacks, rolled-off highlights, less saturation,
# warm mids with teal shadows, film grain and a slight softness (the original's murky 35mm feel).
G="curves=all='0/0.075 0.25/0.23 0.5/0.47 0.8/0.76 1/0.9',eq=saturation=0.7,colorbalance=rs=-0.02:bs=0.03:rm=0.05:gm=0.015:bm=-0.04:rh=0.05:gh=0.02:bh=-0.05,split[g0][g1];[g1]gblur=sigma=14[g2];[g0][g2]blend=all_mode=screen:all_opacity=0.28,gblur=sigma=0.7,noise=alls=10:allf=t"
mkdir -p cut; : > cut/list.txt
for s in $SHOTS; do IFS=: read n d i <<<"$s"
  VF="scale=854:480:force_original_aspect_ratio=increase,crop=854:480,fps=24,setsar=1"
  [ "$GRADE" = 1 ] && VF="$VF,$G"
  [ "$n" = 01 ] && VF="$VF,fade=t=in:st=0:d=0.8"
  [ "$n" = 11 ] && VF="$VF,fade=t=out:st=$(echo "$d-0.5"|bc):d=0.5"
  T=$d; [ "$n" = 06 ] && { T=4.0; VF="setpts=0.5*PTS,$VF"; }
  ffmpeg -nostdin -hide_banner -loglevel error -y -ss "$i" -t "$T" -i clips/$n.mp4 -t "$d" -an -filter_complex "[0:v]$VF[v]" -map "[v]" -c:v libx264 -crf 18 -pix_fmt yuv420p cut/$n.mp4
  echo "file '$n.mp4'" >> cut/list.txt
done
ffmpeg -nostdin -hide_banner -loglevel error -y -f concat -safe 0 -i cut/list.txt -c copy cut/joined.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 cut/joined.mp4)
ffmpeg -nostdin -hide_banner -loglevel error -y -i cut/joined.mp4 -i violin.mp3 \
  -filter_complex "[1:a]atrim=0:$D,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st=$(echo "$D-1.8"|bc):d=1.8[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
