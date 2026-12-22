#!/bin/bash
# usage: build.sh <videoDir>  — Gemini TTS -> split (re-take TTS if split is bad) -> bg montage -> mix -> overlay render
set -e; V=$(realpath "$1"); E=$(dirname "$(realpath "$0")"); export GKEY_FILE=${GKEY_FILE:-/tmp/claude-0/s/154017513998/scratchpad/.gk}
for try in 1 2 3; do
  [ -f "$V/voice_raw.wav" ] || python3 "$E/gtts.py" "$V"
  if python3 "$E/split_voice.py" "$V" > "$V/split.log"; then head -1 "$V/split.log"; break; fi
  cat "$V/split.log" | tail -2; rm -f "$V/voice_raw.wav"; [ $try = 3 ] && exit 1
done
python3 "$E/bg.py" "$V"; python3 "$E/mix.py" "$V"; node "$E/overlay.js" "$V"
node "$E/cover.js" "$V"
