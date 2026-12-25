#!/bin/bash
# One-time setup in a fresh workspace: libraries, fonts, voice models. About 1.2 GB, a few minutes.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; B="${STUDIO_BUILD:-/home/claude/build}"; mkdir -p "$B/fonts" "$B/models"
pip install --break-system-packages -q kokoro-onnx soundfile sherpa-onnx pyworld librosa scipy opencv-python-headless pillow fonttools brotli 2>&1 | grep -v WARNING || true
gcc -O3 -march=native -shared -fPIC -o "$B/blend.so" "$HERE/blend.c"
if [ ! -f "$B/fonts/special-elite.ttf" ]; then
  cd "$B/fonts" && npm init -y >/dev/null 2>&1 && npm i --silent @fontsource/alfa-slab-one @fontsource/homemade-apple @fontsource/special-elite @fontsource/baloo-2 >/dev/null 2>&1 && cp node_modules/@fontsource/baloo-2/files/baloo-2-latin-800-normal.woff2 .
  python3 -c '
from fontTools.ttLib import TTFont
import glob
for n in ["alfa-slab-one","homemade-apple","special-elite"]:
    f=TTFont(glob.glob(f"node_modules/@fontsource/{n}/files/*-latin-400-normal.woff2")[0]); f.flavor=None; f.save(n+".ttf")'
fi
# 3D stories: three.js and headless Chromium
[ -d "$B/three/node_modules/three" ] || (mkdir -p "$B/three" && cd "$B/three" && npm init -y >/dev/null 2>&1 && npm i --silent three@0.170.0 >/dev/null 2>&1)
python3 -c "import playwright" 2>/dev/null || pip install --break-system-packages -q playwright 2>&1 | grep -v WARNING || true
python3 -c "
from playwright.sync_api import sync_playwright as s
with s() as p: p.chromium.launch().close()" 2>/dev/null || python3 -m playwright install chromium || echo "no Chromium: 3D stories are not possible here, make paper-cut stories"
cd "$B/models"; K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0; S=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ "$1" != english ] || [ -e voices-v1.0.bin ] || curl -sSfL -o voices-v1.0.bin $K/voices-v1.0.bin
[ "$1" != english ] || [ -e kokoro-v1.0.onnx ] || curl -sSfL -o kokoro-v1.0.onnx $K/kokoro-v1.0.onnx
# German voices and German speech check. The English ones (kokoro, pocket, supertonic 2, parakeet v2) are only needed for English stories: ./setup.sh english
L="tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"; [ "$1" = english ] && L="$L tts-models/sherpa-onnx-pocket-tts-2026-01-26 tts-models/sherpa-onnx-supertonic-tts-int8-2026-03-06 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8"
for u in $L; do [ -e "$(basename $u)" ] || curl -sSfL $S/$u.tar.bz2 | tar xj --no-same-owner; done
echo "studio ready in $B"
