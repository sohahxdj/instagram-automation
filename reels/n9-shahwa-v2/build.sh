# bash build.sh out.mp4   (run from engine/, after voice.sh and clips.sh)
set -e; E=$(pwd); OUT=${1:-$E/out.mp4}; mkdir -p work; W=$E/work
cd tpl && python3 base.py $E/clips $W/base.mp4 >/dev/null; cd $E
T=$(node tools/n4ev.js "file://$E/tpl/p.html" $W/ev.json)
read TC NX <<< $(python3 -c "import json;j=json.load(open('voice/t1.json'));print(j['blackout'][0]-.05, j['words'][j.get('hook_last',11)+1]['t'])")
MUTE="$TC,$(python3 -c "print($NX-.1)")" BED=pulse MUS=drama STRONG=1 EPIC=1 MUSG=.7 python3 tools/sfx.py $W/a.wav $T $W/ev.json voice/v1.wav >/dev/null
rm -rf $W/o && mkdir $W/o; N=$(python3 -c "import math;print(math.ceil($T*30))"); K=$(( (N+2)/3 ))
(node tools/renderT.js "file://$E/tpl/p.html" $W/o 0 $K & node tools/renderT.js "file://$E/tpl/p.html" $W/o $K $((2*K)) & node tools/renderT.js "file://$E/tpl/p.html" $W/o $((2*K)) -1 & wait) >/dev/null
ffmpeg -y -loglevel error -i $W/base.mp4 -framerate 30 -i $W/o/%05d.png -filter_complex "[1:v]format=rgba[o];[0:v][o]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 16 -preset veryfast $W/comp.mp4
T0=$(python3 -c "print(round($TC-.1,3))"); ffmpeg -y -loglevel error -ss $T0 -i $W/comp.mp4 -frames:v 1 $W/last.png
(cd $W && rm -rf sq && mkdir sq && python3 $E/tools/sq9.py)
ffmpeg -y -loglevel error -i $W/comp.mp4 -framerate 30 -itsoffset $T0 -i $W/sq/%03d.png -i $W/a.wav -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 23 -preset slow -af "loudnorm=I=-14:TP=-2" -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart $OUT
rm -f $W/comp.mp4; ls -la $OUT
