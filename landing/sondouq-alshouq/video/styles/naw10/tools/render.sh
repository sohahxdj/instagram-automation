MUS=/home/user/instagram-automation/landing/sondouq-alshouq/video/styles/naw10/music
W=${W:-/tmp/neonwork/n10}; cd $W; R=/home/user/instagram-automation/landing/sondouq-alshouq/video/styles/naw9/engine/tools; OUT=/home/user/instagram-automation/landing/sondouq-alshouq/video/styles/naw10/out
for k in "$@"; do rm -rf fr$k; mkdir fr$k; U="http://localhost:8765/page.html?c=cf$k.json&bg=b$k.jpg"
 TT=$(python3 -c "import json;print(json.load(open('cf$k.json'))['duration']+0.8)"); N=$(python3 -c "import math;print(math.ceil($TT*30))"); S=$(( (N+2)/3 ))
 for j in 0 1 2; do node $R/renderT.js "$U" fr$k $((j*S)) $(((j+1)*S)) >/dev/null 2>&1 & done; wait
 M=$(( (k-1)%3 + 1 )); python3 mix.py f$k.wav $MUS/m$M.mp3 a$k.wav $TT
 ffmpeg -y -loglevel error -framerate 30 -i fr$k/%05d.png -i a$k.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-2 -c:a aac -shortest $OUT/naw10-$k.mp4
 echo done $k $(ls fr$k | wc -l) $(ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT/naw10-$k.mp4); rm -rf fr$k
done
