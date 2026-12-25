#!/bin/bash
# pov/render_long.sh <story-folder> [chunk seconds]: first-person films, two pieces at a time, then joined. Finished pieces are kept, so it can be started again after a stop. Do not edit world.js or pov.js while it runs.
set -e
HERE="$(cd "$(dirname "$0")/.." && pwd)"; cd "$HERE"; O="${STUDIO_BUILD:-/home/claude/build}/$(basename "$1")"; L=${2:-8}; python3 pov/render.py "$1" >/dev/null
T=$(python3 -c "import json;print(json.load(open('$O/tl1.json'))['total'])"); rm -f "$O"/tmp1_*.mp4
for f in "$O"/video1_[0-9]*.mp4; do for g in "$1"/world.js "$O/v1.json" pov/pov.js; do [ -e "$f" ] && [ "$g" -nt "$f" ] && rm -f "$f"; done; done || true
python3 -c "
import math
for i in range(math.ceil($T/$L)): print(f'{i*$L},{(i+1)*$L}')" | xargs -P 2 -I{} bash -c 'a={}; f=$(printf "%s/video1_%05d.mp4" "$1" $((${a%%,*}*30))); [ -s "$f" ] || python3 pov/render.py "$0" range=$a >/dev/null; [ -s "$f" ] && echo "piece $a ready $(date +%H:%M)"' "$1" "$O"
ls "$O"/video1_[0-9]*.mp4 | sort | sed "s/.*/file '&'/" > "$O/list1.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$O/list1.txt" -c copy "$O/video1.mp4"; echo joined "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/video1.mp4")" of "$T"
