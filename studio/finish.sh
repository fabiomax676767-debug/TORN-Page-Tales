#!/bin/bash
# finish.sh <story-folder> <1|2>: joins picture and sound, sets the loudness, then prints length and what a speech recognizer hears.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; B="${STUDIO_BUILD:-/home/claude/build}"; S="$(basename "$1")"; O="$B/$S"; F="$O/$S-part-$2.mp4"
ffmpeg -y -loglevel error -i "$O/video$2.mp4" -i "$O/audio$2.wav" -map 0:v -map 1:a -c:v libx264 -preset fast -crf 25 -maxrate 5500k -bufsize 11000k -pix_fmt yuv420p -threads 1 -af "loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.8:level=false" -c:a aac -b:a 192k -movflags +faststart -shortest "$O/tmp-$2.mp4"
mv "$O/tmp-$2.mp4" "$F"; ffmpeg -y -loglevel error -i "$F" -ac 1 -ar 16000 "$O/check$2.wav"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$F"
cd "$HERE" && python3 -c '
import sys; from vox import *
r=asr_(sys.argv[2]); x,sr=sf.read(sys.argv[1],dtype="float32")
for a in range(0,int(len(x)/sr),20): print("heard",a,hear(r,x[a*sr:(a+21)*sr],sr).text)' "$O/check$2.wav" "$(grep -q 'lang="de"' "$HERE/$1/story.py" "$1/story.py" 2>/dev/null && echo de || echo en)" 2>/dev/null
echo "$F"
