import json, subprocess, numpy as np, wave, os
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000
segs = json.load(open(f"{D}/segs.json")); raw = json.load(open(f"{D}/tts/raw.json"))
def pcm(p):
    b = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32)/32768
t = 0.45; parts = [np.zeros(int(t*SR), np.float32)]; tim = []
for i, s in enumerate(segs):
    x = pcm(f"{D}/tts/s{i:02d}.mp3"); idx = np.nonzero(np.abs(x) > 0.01)[0]
    a = max(0, idx[0]-int(0.02*SR)); b = min(len(x), idx[-1]+int(0.05*SR)); x = x[a:b]; off = a/SR
    words = [[w, t+wa-off, t+wb-off] for w, wa, wb in raw[i]["words"]]
    tim.append({"i": i, "t0": t, "t1": t+len(x)/SR, "say": s["say"], "words": words})
    parts += [x, np.zeros(int(s["gap"]*SR), np.float32)]; t += len(x)/SR + s["gap"]
y = np.concatenate(parts); y = y/np.abs(y).max()*0.89
with wave.open(f"{D}/voice.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes())
json.dump({"total": len(y)/SR, "segs": tim}, open(f"{D}/timing.json","w"), indent=1)
print(round(len(y)/SR,2), [(round(s["t0"],2)) for s in tim])
