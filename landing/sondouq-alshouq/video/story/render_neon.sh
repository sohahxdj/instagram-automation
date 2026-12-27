# bash render_neon.sh N out.mp4   (run in video/story, after voice_neon.sh and writing scenesN.js)
set -e; N=$1; OUT=$2; T=../styles/naw9/engine/tools; W=${WORK:-/tmp/neonwork}; mkdir -p $W
U="file://$PWD/video.html?n=$N"
node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('$U');await p.waitForTimeout(1500);
const r=await p.evaluate(()=>({T:TOTAL,S:SCN,E:VEND}));const ev=[];let last=null;
r.S.forEach((s,i)=>{if(i)ev.push([+(s.t-.15).toFixed(3),'whoosh']);if(s.f){ev.push([+s.t.toFixed(3),'boom']);last=s.t;}});
if(last!=null)ev.push([last,'riser']);ev.push([r.S[r.S.length-1].t+.05,'ding']);ev.push([r.E+.15,'swoosh']);
require('fs').writeFileSync('$W/ev$N.json',JSON.stringify(ev));require('fs').writeFileSync('$W/T$N',String(r.T));await b.close()})()"
TT=$(cat $W/T$N); NF=$(python3 -c "import math;print(math.ceil($TT*30))"); K=$(( (NF+2)/3 ))
rm -rf $W/o$N && mkdir $W/o$N
node $T/renderT.js "$U" $W/o$N 0 $K >/dev/null & node $T/renderT.js "$U" $W/o$N $K $((2*K)) >/dev/null & node $T/renderT.js "$U" $W/o$N $((2*K)) -1 >/dev/null & wait
BED=pulse MUS=drama STRONG=1 EPIC=1 MUSG=.7 python3 $T/sfx.py $W/a$N.wav $TT $W/ev$N.json voice$N.wav >/dev/null
ffmpeg -y -loglevel error -framerate 30 -i $W/o$N/%05d.png -i $W/a$N.wav -vf format=yuv420p -c:v libx264 -crf 20 -preset slow -af "loudnorm=I=-14:TP=-2" -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart $OUT
rm -rf $W/o$N; ls -la $OUT
