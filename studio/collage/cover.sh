#!/bin/bash
# cover.sh projectdir : render its cover (lib/covers.js) and burn it into the first 5 frames of final.mp4 (auto-publish uses frame 1 as the cover)
set -e; D=$(realpath "$1"); H=$(dirname "$(realpath "$0")"); export NODE_PATH=$(npm root -g); k=$(basename $D)
T=$(mktemp -d); node $H/cover.js $T $k; ffmpeg -y -v error -i $T/$k.png -q:v 2 $D/cover.jpg
ffmpeg -y -v error -i $D/final.mp4 -i $D/cover.jpg -filter_complex "[0:v][1:v]overlay=enable='lt(n,5)',format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 19 -maxrate 16M -bufsize 24M -c:a copy -movflags +faststart $D/c.mp4 && mv $D/c.mp4 $D/final.mp4; rm -rf $T; ls -la $D/final.mp4
