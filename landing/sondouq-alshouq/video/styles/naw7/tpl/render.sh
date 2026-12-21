cd /home/user/instagram-automation/landing/sondouq-alshouq/video/styles; R=naw9/engine/tools/renderT.js
for k in "$@"; do
 while ! grep -q "^voice $k " /tmp/neonwork/v21.log; do sleep 20; done
 python3 naw7/tpl/gen.py $k; F=/tmp/neonwork/f7_$k; rm -rf $F; mkdir $F; U="http://localhost:8766/naw7/tpl/p3.html?c=$k"
 node -e "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('$U');await p.waitForTimeout(1500);require('fs').writeFileSync('/tmp/neonwork/ev7_$k.json',JSON.stringify(await p.evaluate(()=>SFX)));console.log(await p.evaluate(()=>TOTAL));await b.close()})()" > /tmp/neonwork/tot7_$k
 TT=$(cat /tmp/neonwork/tot7_$k); N=$(python3 -c "import math;print(math.ceil($TT*30))"); S=$(( (N+2)/3 ))
 for j in 0 1 2; do node $R "$U" $F $((j*S)) $(((j+1)*S)) >/dev/null 2>&1 & done; wait
 python3 -c "import json;e=json.load(open('/tmp/neonwork/ev7_$k.json'));m={'whoosh':'whoosh','boom':'boom','hit':'boom','riser':'riser','drop':'drop'};json.dump([[t,m[x]] for t,x in e if x in m],open('/tmp/neonwork/ev7_$k.json','w'))"
 BED=pulse MUS=drama STRONG=1 MUSG=.42 python3 tools/sfx.py /tmp/neonwork/a7_$k.wav $TT /tmp/neonwork/ev7_$k.json /tmp/neonwork/n10/f$k.wav >/dev/null

 ffmpeg -y -loglevel error -framerate 30 -i $F/%05d.png -i /tmp/neonwork/a7_$k.wav -vf "scale=1080:1920,format=yuv420p" -c:v libx264 -crf 24 -maxrate 6M -bufsize 12M -af loudnorm=I=-14:TP=-2 -c:a aac -shortest naw7/out/c$k.mp4
 rm -rf $F; echo done $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 naw7/out/c$k.mp4)
done
