# Gemini TTS, one take of all lines -> voice_raw.wav. Key from GKEY_FILE (outside the repo).
import json, base64, urllib.request, os, wave, sys, time
import numpy as np
D = sys.argv[1]; V = json.load(open(f"{D}/video.json"))
STYLE = ("Read this as a gripping, cinematic American female narrator: low, intimate, intense, like a true-crime documentary voice-over "
         "speaking to one woman at night. Confident, not robotic. Leave a clear short pause after every line.")
text = STYLE + "\n\n" + "\n\n".join(x["say"] for x in V["scenes"])
body = {"contents":[{"parts":[{"text":text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":V.get("voice","Kore")}}}}}
key = open(os.environ["GKEY_FILE"]).read().strip()
chars = sum(len(x["say"]) for x in V["scenes"]); expect = chars / 15.0  # rough spoken seconds
def call():
    for attempt in range(4):
        req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent",
              data=json.dumps(body).encode(), headers={"x-goog-api-key":key,"Content-Type":"application/json"})
        try: return json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            print("ERR", e.code, e.read()[:300])
            if e.code in (429, 500, 503) and attempt < 3: time.sleep(40); continue
            sys.exit(1)
for take in range(4):
    d = call(); pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; fr = 240
    rms = np.sqrt(np.mean(x[:len(x)//fr*fr].reshape(-1, fr)**2, axis=1)); voiced = (rms > 0.02).sum() / 100; raw = len(x) / 24000
    print(f"take {take}: raw {raw:.1f}s voiced {voiced:.1f}s expect~{expect:.1f}s")
    if voiced >= 0.6*expect and raw <= expect*2.2 + 8: break
else: print("bad TTS after 4 takes"); sys.exit(1)
with wave.open(f"{D}/voice_raw.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
print("tts ok", round(raw, 1), "s")
