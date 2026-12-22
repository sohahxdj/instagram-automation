#!/bin/bash
# contact sheet of final video at each line's spoken midpoint -> $2
V=$(realpath "$1"); id=$(basename $V); S=$(mktemp -d)
ts=$(python3 -c "import json;T=json.load(open('$V/timing.json'));print(' '.join(str(round(s['t1']-0.1,2)) for s in T['segs']))")
i=0; for t in $ts; do ffmpeg -y -loglevel error -ss $t -i $V/$id.mp4 -frames:v 1 -vf scale=216:384 $S/$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -y -loglevel error -pattern_type glob -i "$S/*.jpg" -vf tile=9x2 "$2"; rm -r $S
