# bash voice_neon.sh N   (run in video/story; needs scriptN.txt)  -> voiceN.wav timingN.json/js, prints ASR + word indices
# key: proxy injects it for generativelanguage.googleapis.com (or set GEMINI_KEY_FILE)
set -e; N=$1; T=../styles/naw9/engine/tools; W=${WORK:-/tmp/neonwork}; mkdir -p $W
for k in 1 2 3 4; do python3 $T/gtts.py script$N.txt $W/v${N}raw.wav Laomedeia gemini-3.8-flash-tts && break; sleep 40; done
ffmpeg -y -loglevel error -i $W/v${N}raw.wav -af "highpass=f=60,lowpass=f=12000,silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.4:stop_threshold=-45dB:stop_silence=0.28,atempo=1.08,afade=t=in:d=0.02" -ar 44100 $W/v$N.wav
python3 $T/al.py script$N.txt $W/v$N.wav $W/t$N.json >/dev/null
python3 prep_voice.py $N $W/t$N.json $W/v$N.wav ${HOOK_LAST:-}
ffmpeg -y -loglevel error -i $W/v$N.wav -ar 16000 -ac 1 $W/c$N.mp3
for k in 1 2 3; do python3 $T/asr.py $W/c$N.mp3 > $W/asr$N.txt; grep -q ERR $W/asr$N.txt || break; sleep 25; done; echo "== ASR"; cat $W/asr$N.txt
