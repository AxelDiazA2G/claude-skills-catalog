#!/bin/bash
# The studio. Every stage reads film.html (the one source of truth for picture, beat map and sound cues).
#   ./make.sh setup            npm ci, measure audio/sfx, analyse audio/music.* (once, and after adding sounds)
#   ./make.sh stills [args]    stills at the beat map's named moments → build/stills/sheet.png (seconds)
#   ./make.sh audio            cues from the film → build/mix.wav (-14 LUFS)
#   ./make.sh preview          960 wide, 30 fps, no blur, with sound → out/preview.mp4 (about a minute)
#   ./make.sh final            W×H, 60 fps, SUB subframes (default 8), with sound → out/$NAME.mp4, then a pop scan
#   ./make.sh check <video>    pop scan of any render
# Needs Node, python3 with numpy (Pillow for contact sheets) and Google Chrome (or `npx playwright install chromium`).
set -e; cd "$(dirname "$0")"
export FFMPEG=${FFMPEG:-$PWD/node_modules/ffmpeg-static/ffmpeg}
NAME=${NAME:-$(basename "$PWD")}
mkdir -p build out
case "$1" in
  setup)
    [ -d node_modules ] || npm ci || npm install
    [ -d audio/sfx ] && python3 scripts/sfx.py measure audio/sfx
    for m in audio/music.*; do case "$m" in *.json) ;; *) [ -f "$m" ] && python3 scripts/beats.py "$m";; esac; done ;;
  stills) shift; node scripts/stills.mjs "$@" ;;
  audio) node scripts/cues.mjs && python3 scripts/mix.py build/cues.json build/mix.wav ;;
  preview)
    node scripts/cues.mjs && python3 scripts/mix.py build/cues.json build/mix.wav
    node scripts/render.mjs --preview
    "$FFMPEG" -v error -y -i build/preview-silent.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/preview.mp4
    echo "DONE out/preview.mp4" ;;
  final)
    node scripts/cues.mjs && python3 scripts/mix.py build/cues.json build/mix.wav
    node scripts/render.mjs --sub ${SUB:-8} ${WORKERS:+--workers $WORKERS}
    "$FFMPEG" -v error -y -i build/silent.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "out/$NAME.mp4"
    python3 scripts/pops.py "out/$NAME.mp4" || true
    echo "DONE out/$NAME.mp4" ;;
  check) python3 scripts/pops.py "$2" ;;
  *) sed -n '2,10p' "$0"; exit 1 ;;
esac
