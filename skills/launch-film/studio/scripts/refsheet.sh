#!/bin/bash
# Break a reference video into contact sheets at 2 frames per second (step 1: steal the structure).
#   scripts/refsheet.sh reference.mp4 [fps=2]  → build/ref/sheet-01.png … (6×5 tiles = 15 s per sheet at 2 fps)
set -e; cd "$(dirname "$0")/.."
FF=${FFMPEG:-node_modules/ffmpeg-static/ffmpeg}; FPS=${2:-2}; mkdir -p build/ref
"$FF" -v error -y -i "$1" -vf "fps=$FPS,scale=384:-2,tile=6x5:padding=4:color=0x202022" build/ref/sheet-%02d.png
N=$(ls build/ref/sheet-*.png | wc -l | tr -d ' ')
echo "$N sheets in build/ref: tile k (0-based, left to right, top to bottom) of sheet s is at $(( 30 / FPS ))*(s-1) + k/$FPS seconds"
