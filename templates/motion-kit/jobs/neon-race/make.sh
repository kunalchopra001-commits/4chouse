#!/usr/bin/env bash
# Neon race reel. Run any step on its own; "film" does the render, music and checks.
#   ./make.sh stills <outdir> 5.0,9.5,20.3    quick look at chosen seconds
#   ./make.sh film <out.mp4>                  full render with music (about 10 minutes, 4 cores)
#   ./make.sh bake                            only after changing gen.py (camera, road, gate timing); needs bpy
# PY = python with numpy + scipy (and bpy for bake). NODE_PATH must reach three and playwright: see ../../README.md
set -euo pipefail
cd "$(dirname "$0")"; J=$PWD; KIT=$(cd ../.. && pwd); PY=${PY:-python3}
case "${1:-}" in
  stills) O=$(realpath -m "$2"); cd "$KIT"; TIMES=$3 node render.js "$J" film.html "$O" ;;
  bake) "$PY" gen.py; cd "$KIT"; node check.js "$J/shot.json"; "$PY" -W ignore block.py "$J" --no-video ;;
  film) O=$(realpath -m "$2"); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
    "$PY" audio.py "$T/raw.wav"; ffmpeg -v error -y -i "$T/raw.wav" -af loudnorm=I=-14:TP=-1.3:LRA=9 -ar 48000 "$T/a.wav"
    (cd "$KIT"; WORKERS=${WORKERS:-4} node render.js "$J" film.html "$T/v.mp4")
    ffmpeg -v error -y -i "$T/v.mp4" -i "$T/a.wav" -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$O"
    "$PY" flash.py "$O"; "$PY" "$KIT/../../.claude/skills/motion-video/tools/film-gate/film_gate.py" "$O" || echo "film gate did not pass or could not run: check above" ;;
  *) sed -n 2,6p "$0"; exit 1 ;;
esac
