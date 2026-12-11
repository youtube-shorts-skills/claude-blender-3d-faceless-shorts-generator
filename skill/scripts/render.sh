#!/usr/bin/env bash
# Render a plan to MP4: render.sh plan.json salida/ [--muestra]
# Frames with Blender (EEVEE), then FFmpeg (H.264, yuv420p, ready for Shorts/YouTube).
set -euo pipefail
PLAN="$1"; OUT="$2"; shift 2
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v blender >/dev/null || { echo "Falta Blender (blender.org) en el PATH"; exit 1; }
command -v ffmpeg >/dev/null || { echo "Falta FFmpeg en el PATH"; exit 1; }
rm -rf "$OUT/cuadros"
blender -b -P "$DIR/escena.py" -- "$PLAN" "$OUT" "$@" 2>&1 | grep -E "LISTO|Error|Traceback" || true
FPS=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('fps',30))" "$PLAN")
ffmpeg -y -loglevel error -framerate "$FPS" -i "$OUT/cuadros/f_%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart "$OUT/video.mp4"
echo "✓ $OUT/video.mp4"
