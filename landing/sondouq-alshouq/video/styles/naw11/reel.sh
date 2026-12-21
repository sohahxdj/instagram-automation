#!/bin/bash
# bash reel.sh in.png music.wav out.mp4 [duration=12] [music offset]
D=${4:-12}; O=${5:-20}
ffmpeg -y -loglevel error -loop 1 -framerate 30 -i "$1" -ss $O -i "$2" -t $D \
 -filter_complex "[0:v]scale=1080:1920,format=yuv420p[v];[1:a]afade=t=in:d=1,afade=t=out:st=$(echo "$D-1.5"|bc):d=1.5,loudnorm=I=-16:TP=-2[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 20 -tune stillimage -r 30 -c:a aac -b:a 160k -shortest "$3"
