"""Synthesize a chat-story reel's narration segment by segment (edge-tts, Gulf voice) with word timings.
Every segment is trimmed of leading/trailing silence and joined with a short gap (no dead air > ~0.2 s),
writes $VID/voice.wav + $VID/timing.json  ([{t0, t1, words:[[w, a, b], ..]}, ..]).
usage (from studio/): VID=../reels/x python3 tts_segs.py"""
import os, sys, json, ssl, asyncio, subprocess, re
import numpy as np, wave
import edge_tts, edge_tts.communicate as C
C.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
VID = os.environ["VID"]; SP = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SP)
VOICE = SP.get("VOICE", "ar-KW-NouraNeural"); RATE = SP.get("RATE", "+6%"); SR = 48000
async def synth(text, path):
    c = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
    words = []
    with open(path, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary": words.append([ch["text"], ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7])
    return words
def pcm(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
out, tim, t = [], [], 0.0
os.makedirs(f"{VID}/tts", exist_ok=True)
for i, sg in enumerate(SP["SEGS"]):
    p = f"{VID}/tts/s{i:02d}.mp3"
    for k in range(3):
        try: words = asyncio.run(synth(sg["say"], p)); break
        except Exception as e: print("retry", i, e); words = None
    x = pcm(p); env = np.abs(x) > 0.012; idx = np.nonzero(env)[0]
    a = max(0, idx[0] - int(0.03 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR)); x = x[a:b]; off = a / SR
    # editing rhythm: squeeze every inner silence longer than MAXS down to MAXS, remap word times
    MAXS = sg.get("maxs", 0.26); fr = int(0.01 * SR); n = len(x) // fr
    loud = np.array([np.abs(x[j * fr:(j + 1) * fr]).max() > 0.012 for j in range(n)])
    keep = np.ones(len(x), bool); cuts = []; j = 0
    while j < n:
        if not loud[j]:
            k = j
            while k < n and not loud[k]: k += 1
            run = (k - j) * 0.01
            if run > MAXS:
                c0 = j * fr + int(MAXS / 2 * SR); c1 = k * fr - int(MAXS / 2 * SR); keep[c0:c1] = False; cuts.append((c0 / SR, (c1 - c0) / SR))
            j = k
        else: j += 1
    x = x[keep]
    def remap(tt):
        tt = tt - off; s = 0.0
        for c0, d in cuts:
            if tt > c0 + d: s += d
            elif tt > c0: s += tt - c0
        return tt - s
    words = [[w, remap(wa + 0) + off, remap(wb) + off] for w, wa, wb in words]
    gap = sg.get("gap", 0.14)
    tim.append(dict(t0=t, t1=t + len(x) / SR, words=[[w, t + wa - off, t + wb - off] for w, wa, wb in words]))
    out.append(x); out.append(np.zeros(int(gap * SR))); t += len(x) / SR + gap
v = np.concatenate(out); v = v / max(1e-6, np.abs(v).max()) * 0.9
w = wave.open(f"{VID}/voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes()); w.close()
json.dump(tim, open(f"{VID}/timing.json", "w"), ensure_ascii=False, indent=0)
print("voice", round(t, 2), "s,", len(tim), "segments")
