# sfx (whoosh on every cut, sub-boom on punch lines) + music bed ducked under voice -> mix.wav
import json, numpy as np, wave, subprocess, os, sys
D = sys.argv[1]; V = json.load(open(f"{D}/video.json")); T = json.load(open(f"{D}/timing.json")); sr = 48000; dur = T["total"] + 1.0
n = int(dur*sr); fx = np.zeros(n, np.float32); rng = np.random.default_rng(7)
def add(sig, t):
    i = int(t*sr); j = min(n, i+len(sig)); fx[i:j] += sig[:j-i]
def whoosh(L=0.38):
    m = int(L*sr); x = rng.standard_normal(m).astype(np.float32); env = np.sin(np.linspace(0, np.pi, m))**2
    # sweep a one-pole low-pass from dark to bright
    a = np.linspace(0.02, 0.35, m); y = np.zeros(m, np.float32); s = 0
    for k in range(m): s += a[k]*(x[k]-s); y[k] = s
    return y*env*0.9
def boom(L=1.1):
    m = int(L*sr); t = np.arange(m)/sr; f = 55*np.exp(-t*3)+38
    return (np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*4.5)*1.1).astype(np.float32)
PUNCH = {i for i, x in enumerate(V["scenes"]) if x.get("punch")}
for k, s in enumerate(T["segs"]):
    if k: add(whoosh(), s["t0"]-0.3)
    if k in PUNCH or k == 0: add(boom(), s["t0"])
fx /= max(1, np.abs(fx).max()/0.8)
with wave.open(f"{D}/sfx.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((fx*32767).astype(np.int16).tobytes())
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../music", V.get("music", "Impact_Prelude") + ".mp3")
fc = (f"[0:a]aresample=48000,volume=1.0,asplit=2[v][vk];[1:a]aresample=48000,volume=0.30,afade=t=in:d=0.6,afade=t=out:st={dur-1.4:.2f}:d=1.4[m];"
      f"[m][vk]sidechaincompress=threshold=0.04:ratio=6:attack=15:release=300[md];[2:a]volume=0.55[s];[v][md][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:{dur:.2f},loudnorm=I=-14:TP=-1:LRA=9[o]")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{D}/voice.wav","-stream_loop","-1","-i",M,"-i",f"{D}/sfx.wav","-filter_complex",fc,"-map","[o]","-ar","48000","-ac","2",f"{D}/mix.wav"], check=True)
print("mix ok", dur)
