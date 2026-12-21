#!/bin/bash
# remux.sh projectdir : rebuild the audio only (after changing events.json music) and swap it into final.mp4
D=$1; H=$(dirname "$(realpath "$0")"); T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/final.mp4)
python3 $H/mix2.py $D/a.wav $T $D/v.wav $D/events.json
ffmpeg -y -v error -i $D/final.mp4 -i $D/a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "loudnorm=I=-14:TP=-2,alimiter=limit=0.75:level=false" -ar 44100 -movflags +faststart -shortest $D/n.mp4 && mv $D/n.mp4 $D/final.mp4
echo $D $(ffmpeg -nostats -hide_banner -i $D/final.mp4 -af loudnorm=print_format=summary -vn -f null - 2>&1 | grep -E "Input (Int|True)")
