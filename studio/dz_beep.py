"""Exact chunk alignment without timestamps: put a beep in every pause of the tempo'd whole.wav, have Gemini transcribe
with '|' at every beep, map pauses to script word positions, choose chunk boundaries = pauses right after each chunk's last word."""
import os, sys, json, base64, io, wave, re, time, difflib, urllib.request, subprocess
import numpy as np
sys.path.insert(0, "../reels/dz"); import scripts as SC
from dz_verify import norm, KEY
import dz_tts as T
MODELS = ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-flash-latest", "gemini-3.6-flash", "gemini-3.5-flash", "gemini-pro-latest"]
def pauses(x, fr):
    n = len(x) // fr; rms = np.sqrt((x[:n * fr].reshape(n, fr) ** 2).mean(1))
    loud = rms > max(10 ** (-50 / 20), rms.max() * 10 ** (-36 / 20)); sil = []; j = 0
    while j < n:
        if not loud[j]:
            k = j
            while k < n and not loud[k]: k += 1
            if k - j >= 6 and j > 0 and k < n: sil.append((j, k))
            j = k
        else: j += 1
    return sil, loud
def ask(parts):
    body = {"contents": [{"parts": parts}], "generationConfig": {"temperature": 0}}
    for m in MODELS:
        for k in range(2):
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY}), timeout=300))
                return d["candidates"][0]["content"]["parts"][0]["text"], m
            except Exception as e:
                c = getattr(e, "code", e); print("   ", m, c, flush=True)
                if c in (429, 404): break
                time.sleep(10)
def beeped(rid, x, sil, fr, SR):
    beep = (0.5 * np.sin(2 * np.pi * 1000 * np.arange(int(0.25 * SR)) / SR)).astype(np.float32)
    out, p = [], 0
    for s, e in sil:
        mid = (s + e) // 2 * fr; out += [x[p:mid], np.zeros(int(0.05 * SR)), beep, np.zeros(int(0.05 * SR))]; p = mid
    out.append(x[p:]); y = np.concatenate(out)
    b = io.BytesIO(); w = wave.open(b, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    mp = subprocess.run(["ffmpeg", "-v", "error", "-f", "wav", "-i", "-", "-b:a", "96k", "-f", "mp3", "-"], input=b.getvalue(), capture_output=True).stdout
    return base64.b64encode(mp).decode()
def align(rid):
    D = f"../reels/dz/{rid}"; x = T.load(f"{D}/whole.wav"); SR = T.SR; fr = int(0.01 * SR)
    sil, loud = pauses(x, fr)
    script_chunks = [c.strip() for sc in SC.S[rid]["scenes"] for c in sc["say"].split("..") if c.strip()]
    prompt = (f"This recording contains {len(sil)} short beep tones. Transcribe the speech verbatim in Arabic script (Algerian Darja), and write the "
              "character | exactly where each beep sounds. Output every word and every | in order, nothing else.")
    txt, m = ask([{"inline_data": {"mime_type": "audio/mp3", "data": beeped(rid, x, sil, fr, SR)}}, {"text": prompt}])
    toks = re.findall(r"\||[^\s|]+", txt); nb = toks.count("|")
    heard, beep_after = [], []   # beep_after[i] = number of heard words before beep i
    for tk in toks:
        if tk == "|": beep_after.append(len(heard))
        else: heard += norm(tk)
    words, wchunk = [], []
    for ci, c in enumerate(script_chunks):
        for w_ in norm(c): words.append(w_); wchunk.append(ci)
    sm = difflib.SequenceMatcher(None, words, heard, autojunk=False)
    h2s = {}   # heard index -> script index (count of script words before)
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        for k in range(b1 - b0 + 1): h2s[b0 + k] = a0 + round(k * (a1 - a0) / max(1, b1 - b0))
    ends = np.cumsum([len(norm(c)) for c in script_chunks])[:-1]   # script word count at each chunk boundary
    print(f"  {rid}: {len(sil)} pauses, {nb} beeps heard ({m}), words script {len(words)} heard {len(heard)} match {sm.ratio():.2f}", flush=True)
    res = {"n_sil": len(sil), "n_beep": nb, "sil": sil, "beep_words": [h2s.get(b, None) for b in beep_after], "ends": ends.tolist(), "model": m, "raw": txt}
    json.dump(res, open(f"{D}/beep.json", "w"), ensure_ascii=False)
    return res
if __name__ == "__main__":
    for rid in sys.argv[1:]:
        r = align(rid); bw = r["beep_words"]
        ok = [e in bw for e in r["ends"]]; print("   boundaries found exactly:", sum(ok), "/", len(ok), " missing at script word", [e for e, o in zip(r["ends"], ok) if not o])

def boundaries(rid):
    """frame-midpoints of the pauses that end each chunk (len = n_chunks-1), from beep.json; None where unsure"""
    D = f"../reels/dz/{rid}"; r = json.load(open(f"{D}/beep.json")); sil = [tuple(s) for s in r["sil"]]; bw = r["beep_words"]
    nwords = r["ends"][-1] + 1 if r["ends"] else 1
    words_total = max([w for w in bw if w is not None] + [nwords])
    x = T.load(f"{D}/whole.wav"); fr = int(0.01 * T.SR); _, loud = pauses(x, fr)
    sp = np.cumsum(loud) / loud.sum()                                   # speech fraction at frame
    fs = [sp[min(len(sp) - 1, (s + e) // 2)] for s, e in sil]
    fb = [(w if w is not None else np.nan) / words_total for w in bw]
    N, K = len(fs), len(fb); INF = 1e9; Dp = np.full((K + 1, N + 1), INF); Dp[0, :] = 0; Dp[:, 0] = np.arange(K + 1) * 0.15; P = {}
    for i in range(1, K + 1):
        for j in range(1, N + 1):
            c = abs(fb[i - 1] - fs[j - 1]) if not np.isnan(fb[i - 1]) else 0.05
            opts = [(Dp[i - 1, j - 1] + c, (i - 1, j - 1)), (Dp[i, j - 1] + 0.02, (i, j - 1)), (Dp[i - 1, j] + 0.15, (i - 1, j))]
            Dp[i, j], P[i, j] = min(opts, key=lambda o: o[0])
    i, j = K, N; match = {}
    if K == N: i = 0; match = {k: k for k in range(K)}   # every beep heard: beep k is pause k
    while i > 0 and j > 0:
        pi, pj = P[i, j]
        if pi == i - 1 and pj == j - 1: match[i - 1] = j - 1
        i, j = pi, pj
    out = []
    for e in r["ends"]:
        cs = [match[b] for b, w in enumerate(bw) if w == e and b in match]
        if cs:
            s_ = max((sil[k] for k in cs), key=lambda q: q[1] - q[0]); out.append((s_[0] + s_[1]) / 2)
        else: out.append(None)
    return out
