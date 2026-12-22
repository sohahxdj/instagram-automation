W=${W:-/tmp/neonwork/n10}; cd $W; export GEMINI_KEY_FILE=/tmp/claude-0/-home-user-instagram-automation/a41df7ae-fbed-5611-96fa-f5ec93ba7d36/scratchpad/.gk; T=/home/user/instagram-automation/landing/sondouq-alshouq/video/styles/naw9/engine/tools; D=/home/user/instagram-automation/landing/sondouq-alshouq/video/styles/naw10
for k in "$@"; do for M in gemini-3.8-flash-tts gemini-3.8-flash-lite-tts gemini-2.5-flash-preview-tts; do timeout 280 python3 $T/gtts.py s$k.txt raw$k.wav Sulafat $M >/dev/null 2>e$k.txt && break; sleep 10; done
ffmpeg -y -loglevel error -i raw$k.wav -af "highpass=f=60,lowpass=f=12000,silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.5:stop_threshold=-45dB:stop_silence=0.35,atempo=1.04,afade=t=in:d=0.02" -ar 44100 v$k.wav && python3 $T/al.py s$k.txt v$k.wav t$k.json >/dev/null && python3 $D/chunks.py d$k.txt t$k.json c$k.json
ffmpeg -y -loglevel error -i v$k.wav -af atempo=1.07 f$k.wav
python3 -c "
import json;c=json.load(open('c$k.json'))
def sc(o):
  if isinstance(o,dict): return {k:(v/1.07 if isinstance(v,(int,float)) and k in('t','s','e','start','end','duration','t0','t1') else sc(v)) for k,v in o.items()}
  if isinstance(o,list): return [sc(x) for x in o]
  return o
json.dump(sc(c),open('cf$k.json','w'),ensure_ascii=False)"
echo voice $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 f$k.wav) $(tail -c 100 e$k.txt); done
