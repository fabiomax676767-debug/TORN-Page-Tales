#!/bin/bash
# One-time setup in a fresh workspace: libraries, fonts, voice models. About 1.2 GB, a few minutes.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; B="${STUDIO_BUILD:-/home/claude/build}"; mkdir -p "$B/fonts" "$B/models"
pip install --break-system-packages -q kokoro-onnx soundfile sherpa-onnx librosa scipy opencv-python-headless pillow fonttools brotli 2>&1 | grep -v WARNING || true
gcc -O3 -march=native -shared -fPIC -o "$B/blend.so" "$HERE/blend.c"
if [ ! -f "$B/fonts/special-elite.ttf" ]; then
  cd "$B/fonts" && npm init -y >/dev/null 2>&1 && npm i --silent @fontsource/alfa-slab-one @fontsource/homemade-apple @fontsource/special-elite >/dev/null 2>&1
  python3 -c '
from fontTools.ttLib import TTFont
import glob
for n in ["alfa-slab-one","homemade-apple","special-elite"]:
    f=TTFont(glob.glob(f"node_modules/@fontsource/{n}/files/*-latin-400-normal.woff2")[0]); f.flavor=None; f.save(n+".ttf")'
fi
cd "$B/models"; K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0; S=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -e voices-v1.0.bin ] || curl -sSfL -o voices-v1.0.bin $K/voices-v1.0.bin
[ -e kokoro-v1.0.onnx ] || curl -sSfL -o kokoro-v1.0.onnx $K/kokoro-v1.0.onnx
for u in tts-models/sherpa-onnx-pocket-tts-2026-01-26 tts-models/sherpa-onnx-supertonic-tts-int8-2026-03-06 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8; do [ -e "$(basename $u)" ] || curl -sSfL $S/$u.tar.bz2 | tar xj --no-same-owner; done
echo "studio ready in $B"
