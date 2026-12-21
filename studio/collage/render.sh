#!/bin/bash
# render.sh projectdir  (needs p.html scenes.js wt.js a.wav) -> final.mp4
D=$(realpath "$1"); T=$(mktemp -d); H=$(dirname "$(realpath "$0")"); export NODE_PATH=$(npm root -g)
for k in 0 1 2 3; do node $H/shoot.js file://$D/p.html $T $k 4 & done; wait
python3 $H/blend.py $T $D/a.wav $D/final.mp4; rm -rf $T; ls -la $D/final.mp4
