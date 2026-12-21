# Gemini TTS: one take of the whole script -> voice_raw.wav (key read from scratchpad, never stored in repo)
import json, base64, urllib.request, os, wave, sys
D = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(f"{D}/script.json"))
key = open(os.environ["GKEY_FILE"]).read().strip(); voice = os.environ.get("VOICE", S["voice"])
text = S["style"] + "\n\n" + "\n\n".join(S["lines"])
body = {"contents":[{"parts":[{"text":text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent",
      data=json.dumps(body).encode(), headers={"x-goog-api-key":key,"Content-Type":"application/json"})
try: d = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e: print("ERR", e.code, e.read()[:300]); sys.exit(1)
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
out = sys.argv[1] if len(sys.argv) > 1 else f"{D}/voice_raw.wav"
with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
print("ok", out, len(pcm)/48000, "s")
