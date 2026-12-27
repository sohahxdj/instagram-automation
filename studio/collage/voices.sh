#!/bin/bash
# voices.sh dir... : make raw.wav (Leda) for every reel that lacks one, trying each TTS model once.  Needs GEMINI_KEY_FILE.
cd "$(dirname "$0")/../.."; export TRIES=1
for f in "$@"; do for m in gemini-3.8-flash-lite-tts gemini-3.8-flash-tts gemini-3.1-flash-tts-preview; do [ -f $f/raw.wav ] && break; TTS_MODEL=$m timeout 110 python3 studio/collage/tts.py $f/tts.txt $f/raw.wav Leda | cut -c1-160; sleep 21; done; [ -f $f/raw.wav ] && echo "OK $f" || echo "MISSING $f"; done
