# Gemini TTS: python3 gtts.py text.txt out.wav [voice] [model]
# key read from $GEMINI_KEY_FILE (never stored in repo)
import sys, os, json, base64, urllib.request, wave
txt = open(sys.argv[1]).read().strip()
out = sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else 'Zephyr'
model = sys.argv[4] if len(sys.argv) > 4 else 'gemini-3.8-flash-tts'
key = (open(os.environ['GEMINI_KEY_FILE']).read().strip() if os.environ.get('GEMINI_KEY_FILE') else 'proxy-injected')
style = os.environ.get('TTS_STYLE', '')  # leave empty: any style text gets spoken
body = {"contents": [{"parts": [{"text": (style + "\n" + txt) if style else txt}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                             data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
d = json.load(urllib.request.urlopen(req, timeout=300))
pcm = base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data'])
with wave.open(out, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
print(out, len(pcm) / 48000, 's')
