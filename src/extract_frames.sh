#!/usr/bin/env bash
# Extract frames at 5 fps from training clips A-D (ffmpeg required).
# Usage: bash src/extract_frames.sh   (expects videos/A.mp4 ... videos/D.mp4)
set -euo pipefail
FPS=5
mkdir -p frames
for c in A B C D; do
  mkdir -p "frames/$c"
  ffmpeg -loglevel error -y -i "videos/$c.mp4" -vf "fps=$FPS" -q:v 2 "frames/$c/${c}_%05d.jpg"
  echo "$c: $(ls frames/$c | wc -l) frames"
done
