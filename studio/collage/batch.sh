#!/bin/bash
# batch.sh dir... : for every reel that has raw.wav but no cover.jpg: align, mix, render, remux, burn cover (serial; ~4 min each). Transcribe raw.wav first and cut spoken tone tags.
cd "$(dirname "$0")"
for d in "$@"; do d=$(realpath "$d"); [ -f $d/raw.wav ] || { echo "NO VOICE $d"; continue; }; [ -f $d/cover.jpg ] && continue
 ./finish.sh $d && ./remux.sh $d && ./cover.sh $d && echo "DONE $d" || echo "FAILED $d"; done; echo ALLDONE
