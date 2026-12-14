#!/bin/bash
# usage (from studio/): bash build_v1.sh ../reels/<name>  — type-11 «first release» clone, music from the 400K original
set -e
V=$1; N=$(python3 -c "print(int($(VID=$V python3 cart11_v1.py dur)*30))"); B=$((N/4)); rm -f $V/part_*.mp4
for a in 0 $B $((2*B)) $((3*B)); do e=$((a+B)); [ $a -eq $((3*B)) ] && e=$N; VID=$V python3 cart11_v1.py $a $e > $V/r_$a.log 2>&1 & done; wait
ls $V/part_*.mp4 | sort | sed "s#^#file '#;s/\$/'/;s#file '$V/#file '#" > $V/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $V/parts.txt -c copy $V/video_only.mp4
ffmpeg -y -loglevel error -i $V/video_only.mp4 -i ../reels/cart11v1-template/music.m4a -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $V/final.mp4
rm -f $V/part_*.mp4 $V/video_only.mp4 $V/parts.txt $V/r_*.log
echo BUILT $V $(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/final.mp4)
