#!/bin/bash
# usage (from studio/): bash build_silent.sh ../reels/<name>   (needs <dir>/spec.py)
set -e
V=$1; D=$(VID=$V python3 ${ENGINE:-silent_engine.py} dur); N=$(python3 -c "print(int($D*30))"); B=$((N/4)); rm -f $V/part_*.mp4
for a in 0 $B $((2*B)) $((3*B)); do e=$((a+B)); [ $a -eq $((3*B)) ] && e=$N; VID=$V python3 ${ENGINE:-silent_engine.py} $a $e > $V/r_$a.log 2>&1 & done; wait
VID=$V python3 ${ENGINE:-silent_engine.py} audio
ls $V/part_*.mp4 | sort | sed "s#^#file '#;s/\$/'/;s#file '$V/#file '#" > $V/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $V/parts.txt -c copy $V/video_only.mp4
if [ -n "$VOICE" ] && [ "$MUSIC" = "0" ]; then
  ffmpeg -y -loglevel error -i "$VOICE" -i $V/sfx.wav -filter_complex "[0]aresample=48000,aformat=channel_layouts=stereo[v];[1]aresample=48000,aformat=channel_layouts=stereo,volume=0.9[s];[v][s]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 $V/mix.wav
elif [ -n "$VOICE" ]; then
  python3 romantic_music.py $V/music.wav $D ${MUSIC:-1}
  ffmpeg -y -loglevel error -i "$VOICE" -i $V/music.wav -i $V/sfx.wav -filter_complex "[0]aresample=48000,aformat=channel_layouts=stereo,volume=1.0[v];[1]volume=0.22[m];[2]volume=0.45[s];[v][m][s]amix=inputs=3:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 $V/mix.wav
elif [ -n "$MUSIC" ]; then
  python3 romantic_music.py $V/music.wav $D $MUSIC
  ffmpeg -y -loglevel error -i $V/music.wav -i $V/sfx.wav -filter_complex "[0]volume=0.55[m];[1]volume=0.8[s];[m][s]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 $V/mix.wav
else
  ffmpeg -y -loglevel error -i $V/sfx.wav -af "loudnorm=I=-15:TP=-1.5:LRA=14" -ar 48000 $V/mix.wav
fi
ffmpeg -y -loglevel error -i $V/video_only.mp4 -i $V/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $V/final.mp4
rm -f $V/part_*.mp4 $V/video_only.mp4 $V/parts.txt
echo BUILT $V $(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/final.mp4)
