#!/bin/bash
# usage (from studio/): bash build_cine.sh ../reels/<name>   (needs spec.py + voice.wav) — type-12 cinematic voiceover
set -e
V=$1; D=$(VID=$V python3 flat_cine.py dur); N=$(python3 -c "print(int($D*30))"); B=$((N/6)); rm -f $V/part_*.mp4
for k in 0 1 2 3 4 5; do a=$((k*B)); e=$((a+B)); [ $k -eq 5 ] && e=$N; VID=$V python3 flat_cine.py $a $e > $V/r_$k.log 2>&1 & done; wait
VID=$V python3 flat_cine.py audio
ls $V/part_*.mp4 | sort | sed "s#^#file '#;s/\$/'/;s#file '$V/#file '#" > $V/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $V/parts.txt -c copy $V/video_only.mp4
NF=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $V/video_only.mp4); [ "$NF" -eq "$N" ] || { echo "FRAMES $NF != $N in $V"; cat $V/r_*.log; exit 1; }
ffmpeg -y -loglevel error -i $V/voice.wav -i $V/music.wav -i $V/sfx.wav -filter_complex \
 "[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11,asplit=2[va][vb];[1]aresample=48000,aformat=channel_layouts=stereo,volume=0.16[m];[2]aresample=48000,aformat=channel_layouts=stereo,volume=0.35[s];[m][vb]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[md];[va][md][s]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 $V/mix.wav 2>&1 | grep -v "^$" || true
ffmpeg -y -loglevel error -i $V/video_only.mp4 -i $V/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $V/final.mp4
rm -f $V/part_*.mp4 $V/video_only.mp4 $V/parts.txt
grep -l Traceback $V/r_*.log && exit 1; rm -f $V/r_*.log
echo BUILT $V $(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/final.mp4)
