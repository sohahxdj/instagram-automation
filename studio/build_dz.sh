#!/bin/bash
# usage (from studio/): ./build_dz.sh dz01-barid [..]
set -e
for RID in "$@"; do
  D=../reels/dz/$RID
  export RID
  DUR=$(python3 dz_engine.py dur); N=$(python3 -c "print(int($DUR*30))")
  python3 dz_engine.py audio
  rm -f $D/part_*.mp4; Q=$(( (N + 3) / 4 ))
  for k in 0 1 2 3; do a=$((k*Q)); b=$(( (k+1)*Q < N ? (k+1)*Q : N )); python3 dz_engine.py $a $b & done; wait
  ls $D/part_*.mp4 | sort | sed "s|^|file '$(pwd)/|; s|$|'|" > $D/parts.txt
  ffmpeg -y -v error -f concat -safe 0 -i $D/parts.txt -c copy $D/video.mp4
  ffmpeg -y -v error -i $D/video.mp4 -i $D/voice.wav -i $D/music.wav -i $D/sfx.wav -filter_complex \
   "[1:a]aresample=48000,volume=1.0[v];[2:a]volume=0.30[m];[3:a]volume=0.55[s];[v][m][s]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.2:LRA=9[a]" \
   -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $D/final.mp4
  rm -f $D/part_*.mp4 $D/parts.txt $D/video.mp4 $D/still_*.png
  echo "$RID done $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/final.mp4)s"
done
