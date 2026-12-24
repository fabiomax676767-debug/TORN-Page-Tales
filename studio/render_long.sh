#!/bin/bash
# render_long.sh <story-folder> <1|2> [chunk seconds]: renders in chunks, two at a time, and joins them. For 3D stories (about 25 minutes per video). Finished chunks are kept, so it can be started again after a stop.
# Start it in the background with a long timeout, or run it again until it prints "joined".
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE"; O="${STUDIO_BUILD:-/home/claude/build}/$(basename "$1")"; L=${3:-10}
T=$(python3 -c "import json;print(json.load(open('$O/tl$2.json'))['total'])")
# throw away chunks of another length or older than the story
[ "$(cat "$O/chunks$2.txt" 2>/dev/null)" = "$L" ] || rm -f "$O"/video$2_[0-9]*.mp4; echo "$L" > "$O/chunks$2.txt"
for f in "$O"/video$2_[0-9]*.mp4; do for g in "$1"/world.js "$1"/direct.py "$O/v$2.json" world3d/kit.js; do [ -e "$f" ] && [ -e "$g" ] && [ "$g" -nt "$f" ] && rm -f "$f"; done; done || true
python3 -c "
import math;n=math.ceil($T/$L)
for i in range(n): print(f'{i*$L},{(i+1)*$L}')" | xargs -P 2 -I{} bash -c 'a={}; f=$(printf "%s/video%s_%05d.mp4" "$1" "$2" $((${a%%,*}*30))); [ -s "$f" ] || python3 render.py "$0" "$2" range=$a >/dev/null; echo "chunk $a ready"' "$1" "$O" "$2"
ls "$O"/video$2_[0-9]*.mp4 | sort | sed "s/.*/file '&'/" > "$O/list$2.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$O/list$2.txt" -c copy "$O/video$2.mp4"; echo joined "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/video$2.mp4")" of "$T"
