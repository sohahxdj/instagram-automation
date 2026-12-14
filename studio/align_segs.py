"""Fit a recorded / pro voice-over onto a chat-story spec (same segments as tts_segs.py).
Finds the pauses between the spec's segments (DP over detected silences vs character-proportional speech time),
squeezes inner silences > 0.26 s, joins segments with short gaps, spreads word times by characters over the
speech inside each segment. Writes $VID/voice.wav + $VID/timing.json (same format as tts_segs.py).
usage (from studio/): VID=../reels/x python3 align_segs.py <recorded.wav>"""
import os, sys, json, subprocess, wave
import numpy as np
VID = os.environ["VID"]; SP = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SP)
SEGS = SP["SEGS"]; SR = 48000; FR = 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; x = x / max(1e-6, np.abs(x).max())
n = len(x) // FR; rms = np.array([np.sqrt(np.mean(x[j * FR:(j + 1) * FR] ** 2)) for j in range(n)])
loud = rms > 10 ** (-38 / 20)
def runs(mask, val, minlen):
    out = []; j = 0
    while j < len(mask):
        if mask[j] == val:
            k = j
            while k < len(mask) and mask[k] == val: k += 1
            if k - j >= minlen: out.append((j, k))
            j = k
        else: j += 1
    return out
first = np.argmax(loud); last = len(loud) - np.argmax(loud[::-1])
sil = [(a, b) for a, b in runs(loud, False, 18) if a > first and b < last]          # >= 0.18 s inner silences
speech_before = lambda f: loud[first:f].sum()
tot = loud[first:last].sum()
chars = [len(s["say"].replace("…", "").replace(" ", "")) for s in SEGS]; cum = np.cumsum(chars) / sum(chars)
K = len(SEGS) - 1; M = len(sil)
exp = [cum[k] * tot for k in range(K)]
pos = [speech_before(a) for a, b in sil]; dur = [(b - a) / 100 for a, b in sil]
INF = 1e18; dp = np.full((K + 1, M + 1), INF); bk = np.zeros((K + 1, M + 1), int); dp[0, :] = 0
for k in range(1, K + 1):
    best, arg = INF, -1
    for m in range(1, M + 1):
        if dp[k - 1, m - 1] < best: best, arg = dp[k - 1, m - 1], m - 1
        c = ((pos[m - 1] - exp[k - 1]) / 100) ** 2 * 1.0 - 0.8 * dur[m - 1]
        dp[k, m] = best + c; bk[k, m] = arg
m = int(np.argmin(dp[K, 1:])) + 1; picks = []
for k in range(K, 0, -1): picks.append(m - 1); m = bk[k, m]
picks = picks[::-1]
bounds = [first] + [x_ for p in picks for x_ in sil[p]] + [last]
for item in filter(None, os.environ.get("BREAKS", "").split(",")):   # manual fix: k:a-b = pause after segment k
    k, ab = item.split(":"); a_, b_ = ab.split("-"); bounds[2 * int(k) + 1] = int(float(a_) * 100); bounds[2 * int(k) + 2] = int(float(b_) * 100)
segs = [(bounds[2 * i], bounds[2 * i + 1]) for i in range(len(SEGS))]
out, tim, t = [], [], 0.0
for i, ((a, b), sg) in enumerate(zip(segs, SEGS)):
    seg = x[a * FR:b * FR]; L = loud[a:b].copy()
    keep = np.ones(len(L), bool)
    for ra, rb in runs(L, False, 27):   # squeeze inner silences > 0.26 s
        keep[ra + 13:rb - 13] = False
    seg = np.concatenate([seg[j * FR:(j + 1) * FR] for j in range(len(L)) if keep[j]]); L = L[keep]
    words = [w for w in sg["say"].replace("…", " ").split() if w.strip("،.!؟:")]
    wl = np.array([len(w) for w in words], float); sp = np.nonzero(L)[0]; ns = len(sp)
    acc = np.concatenate([[0], np.cumsum(wl)]) / wl.sum() * ns
    wt = [[w, t + sp[min(int(acc[j]), ns - 1)] / 100, t + sp[min(int(acc[j + 1]), ns - 1)] / 100] for j, w in enumerate(words)]
    tim.append(dict(t0=t, t1=t + len(seg) / SR, words=wt))
    gap = sg.get("gap", 0.14); out += [seg, np.zeros(int(gap * SR))]; t += len(seg) / SR + gap
    print(f"{i:2d} {a / 100:6.2f}-{b / 100:6.2f}  -> {tim[-1]['t0']:6.2f}  {sg['say'][:50]}")
v = np.concatenate(out) * 0.9
w = wave.open(f"{VID}/voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes()); w.close()
json.dump(tim, open(f"{VID}/timing.json", "w"), ensure_ascii=False, indent=0)
print("voice", round(t, 2))
