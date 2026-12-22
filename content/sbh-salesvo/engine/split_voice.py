# Split a one-take voice into the script's lines (DP over speech bursts vs character length), squeeze pauses, write voice.wav + timing.json
import json, wave, numpy as np, os, sys
D = sys.argv[1]; V = json.load(open(f"{D}/video.json")); L = [x["say"] for x in V["scenes"]]; P = [bool(x.get("pause")) for x in V["scenes"]]
GAP = float(os.environ.get("GAP", "0.22")); TH = float(os.environ.get("TH", "0.035"))
w = wave.open(f"{D}/voice_raw.wav"); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
fr = sr // 100; n = len(x) // fr; rms = np.array([np.sqrt(np.mean(x[i*fr:(i+1)*fr]**2)) for i in range(n)])
def bursts(th, gapf):
    loud = rms > th; B = []; i = 0
    while i < n:
        if loud[i]:
            j = i; last = i
            while j < n and (loud[j] or j - last < gapf):
                if loud[j]: last = j
                j += 1
            B.append([i, last + 1]); i = j
        else: i += 1
    return [b for b in B if b[1] - b[0] >= 8]
for gapf in (28, 22, 17, 13, 10, 8):
    B = bursts(TH, gapf)
    if len(B) >= len(L) + 2: break
  # drop clicks < 80ms
dur = np.array([b[1]-b[0] for b in B]) / 100; chars = np.array([len(l) for l in L], float)
rate = dur.sum() / chars.sum(); exp = chars * rate; K, M = len(L), len(B)
INF = 1e9; dp = np.full((K+1, M+1), INF); bk = np.zeros((K+1, M+1), int); dp[0][0] = 0
cum = np.concatenate([[0], np.cumsum(dur)])
for k in range(1, K+1):
    for m in range(k, M+1):
        for p in range(k-1, m):
            c = dp[k-1][p] + ((cum[m]-cum[p]) - exp[k-1])**2
            if c < dp[k][m]: dp[k][m] = c; bk[k][m] = p
groups = []; m = M
for k in range(K, 0, -1): p = bk[k][m]; groups.append((p, m)); m = p
groups.reverse()
if M < K: print("BAD split: too few bursts", M, K); sys.exit(2)
out = [np.zeros(int(0.3*sr), np.float32)]; t = 0.3; tim = []
for k, (p, m) in enumerate(groups):
    seg = []
    for q in range(p, m):
        a, b = B[q]; a = max(0, a-3); b = min(n, b+6); seg.append(x[a*fr:b*fr])
        if q < m-1: seg.append(np.zeros(int(0.12*sr), np.float32))
    y = np.concatenate(seg); tim.append({"i": k, "t0": t, "t1": t+len(y)/sr, "say": L[k]})
    out += [y, np.zeros(int((0.45 if P[k] else GAP)*sr), np.float32)]; t += len(y)/sr + (0.45 if P[k] else GAP)
bad = [s["say"] for s in tim if (s["t1"]-s["t0"]) < len(s["say"])/45]
if bad: print("BAD split", bad); sys.exit(2)
y = np.concatenate(out); y = y / np.abs(y).max() * 0.9
with wave.open(f"{D}/voice.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((y*32767).astype(np.int16).tobytes())
json.dump({"total": len(y)/sr, "segs": tim}, open(f"{D}/timing.json", "w"), indent=1)
print("bursts", M, "total", round(len(y)/sr, 2)); [print(round(s["t0"],2), round(s["t1"]-s["t0"],2), s["say"]) for s in tim]
