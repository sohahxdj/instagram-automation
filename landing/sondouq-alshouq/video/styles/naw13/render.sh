cd /home/user/instagram-automation/landing/sondouq-alshouq/video/styles; R=naw9/engine/tools/renderT.js; F=/tmp/neonwork/fr13; rm -rf $F; mkdir $F; U="http://localhost:8766/naw13/page.html?c=$1.json"
node -e "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('$U');await p.waitForTimeout(1500);require('fs').writeFileSync('/tmp/neonwork/ev13.json',JSON.stringify(await p.evaluate(()=>EV)));console.log(await p.evaluate(()=>TOTAL));await b.close()})()" > /tmp/neonwork/tot13
TT=$(cat /tmp/neonwork/tot13); N=$(python3 -c "import math;print(math.ceil($TT*30))"); S=$(( (N+2)/3 ))
for j in 0 1 2; do node $R "$U" $F $((j*S)) $(((j+1)*S)) >/dev/null 2>&1 & done; wait
ffmpeg -y -loglevel error -stream_loop -1 -i /tmp/neonwork/mx/$2.mp4 -t $TT -vf "crop=405:720:$3:0,scale=1080:1920,gblur=sigma=5,eq=brightness=-0.18:saturation=0.85,fps=30" -an /tmp/neonwork/bg13.mp4
python3 tools/sfx.py /tmp/neonwork/sfx13.wav $TT /tmp/neonwork/ev13.json
python3 naw10/mix.py /tmp/neonwork/sfx13.wav naw10/music/m$4.mp3 /tmp/neonwork/a13.wav $TT
ffmpeg -y -loglevel error -i /tmp/neonwork/bg13.mp4 -framerate 30 -i $F/%05d.png -i /tmp/neonwork/a13.wav -filter_complex "[1:v]scale=1080:1920[o];[0:v][o]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 20 -af loudnorm=I=-14:TP=-2 -c:a aac -shortest naw13/out/$1.mp4
echo done $(ls $F|wc -l) $(ffprobe -v error -show_entries format=duration -of csv=p=0 naw13/out/$1.mp4)
