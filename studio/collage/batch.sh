#!/bin/bash
# batch.sh dir... : for every reel that has raw.wav but no cover.jpg: align, mix, render, remux, burn cover (serial; ~4 min each). Transcribe raw.wav first and cut spoken tone tags.
H=$(dirname "$(realpath "$0")")
for d in "$@"; do d=$(realpath "$d"); [ -f $d/raw.wav ] || { echo "NO VOICE $d"; continue; }; [ -f $d/cover.jpg ] && continue
 $H/finish.sh $d && $H/remux.sh $d && $H/cover.sh $d && echo "DONE $d" || echo "FAILED $d"; done; echo ALLDONE
