# bash tools/voice.sh VOICE_NAME TEMPO   (run from engine/)  -> voice/v1.wav, voice/t1.json, tpl/w1.js
# needs GEMINI_KEY_FILE env = path to a file holding the Gemini API key (never commit the key)
set -e; V=${1:-Laomedeia}; TP=${2:-1.1}
python3 tools/gtts.py voice/v1.txt voice/v1raw.wav $V gemini-3.8-flash-tts
ffmpeg -y -loglevel error -i voice/v1raw.wav -af "highpass=f=60,lowpass=f=12000,silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.4:stop_threshold=-45dB:stop_silence=0.28,atempo=$TP,afade=t=in:d=0.02" -ar 44100 voice/v1.wav
ffmpeg -y -loglevel error -i voice/v1.wav -ar 16000 -ac 1 voice/check.mp3 && python3 tools/asr.py voice/check.mp3
python3 tools/al.py voice/v1.txt voice/v1.wav voice/t1.json
python3 tools/blackout.py ${HOOK_LAST:-11}
