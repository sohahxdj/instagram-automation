#!/bin/bash
# كاروسيل → فيديو لتيك توك (منشورات الصور تفشل في تيك توك عبر Buffer)
# الاستخدام: slideshow.sh مجلد_الصور(k1..k7.jpg) out.mp4
set -e; IN=$(cd "$1"; pwd); OUT=$2; W=$(mktemp -d); T=$(dirname "$0")/../naw9/engine/tools
for i in 1 2 3 4 5 6 7; do echo "file '$IN/k$i.jpg'"; echo "duration ${D:-2.8}"; done > $W/l.txt; echo "file '$IN/k7.jpg'" >> $W/l.txt
python3 -c "import json;json.dump([[round(i*${D:-2.8}-.1,2),'whoosh'] for i in range(1,7)]+[[round(7*${D:-2.8}-1,2),'ding']],open('$W/ev.json','w'))"
MUS=ambient MUSG=.9 python3 $T/sfx.py $W/a.wav $(python3 -c "print(7*${D:-2.8})") $W/ev.json >/dev/null
ffmpeg -y -loglevel error -f concat -safe 0 -i $W/l.txt -i $W/a.wav -vf "scale=1080:1350,pad=1080:1920:0:285:color=0xF0EBE6,format=yuv420p,fps=30" -c:v libx264 -crf 20 -af loudnorm=I=-14:TP=-2 -c:a aac -shortest "$OUT"
