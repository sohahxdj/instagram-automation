"""Exact chunk boundaries: transcribe every piece between two pauses separately (one request each, cached),
align the heard words to the script, and pick for each chunk end the pause right after its last word."""
import os, sys, json, base64, io, wave, time, difflib, urllib.request, subprocess, concurrent.futures as cf, threading
import numpy as np
sys.path.insert(0, "../reels/dz"); import scripts as SC
from dz_verify import norm, KEY
import dz_tts as T, dz_beep as B
MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-flash-lite-latest", "gemini-2.5-flash-lite", "gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-flash-latest"]
dead = set(); lock = threading.Lock()
def tr(y, SR):
    b = io.BytesIO(); w = wave.open(b, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    data = base64.b64encode(b.getvalue()).decode()
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/wav", "data": data}},
            {"text": "Transcribe this short Algerian Arabic (Darja) audio clip verbatim in Arabic script. Output only the words you hear, including partial words. If there is no speech output nothing."}]}],
            "generationConfig": {"temperature": 0}}
    for rep in range(6):
        for m in MODELS:
            if m in dead: continue
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY}), timeout=120))
                return "".join(p.get("text", "") for p in d["candidates"][0]["content"].get("parts", []))
            except Exception as e:
                c = getattr(e, "code", None)
                if c in (404, 400):
                    with lock: dead.add(m)
                elif c == 429: continue
                else: time.sleep(2)
        time.sleep(10 * (rep + 1))
    return None
def run(rid):
    D = f"../reels/dz/{rid}"; x = T.load(f"{D}/whole.wav"); SR = T.SR; fr = int(0.01 * SR)
    sil, loud = B.pauses(x, fr); mids = [0] + [(s + e) // 2 for s, e in sil] + [len(x) // fr]
    cache = f"{D}/seg.json"; old = json.load(open(cache)) if os.path.exists(cache) else {}
    if old.get("mids") != mids: old = {"mids": mids, "txt": [None] * (len(mids) - 1)}
    todo = [i for i, t in enumerate(old["txt"]) if t is None]
    def job(i): old["txt"][i] = tr(x[mids[i] * fr:mids[i + 1] * fr], SR)
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(job, todo))
    json.dump(old, open(cache, "w"), ensure_ascii=False)
    miss = sum(t is None for t in old["txt"]); print(f"  {rid}: {len(mids) - 1} pieces, failed {miss}", flush=True)
    return old
def boundaries(rid):
    """for each chunk end: pause midpoint (frames) or None"""
    D = f"../reels/dz/{rid}"; c = json.load(open(f"{D}/seg.json")); mids = c["mids"]
    script_chunks = [ch.strip() for sc in SC.S[rid]["scenes"] for ch in sc["say"].split("..") if ch.strip()]
    words = [w for ch in script_chunks for w in norm(ch)]; ends = np.cumsum([len(norm(ch)) for ch in script_chunks])[:-1]
    heard, cnt = [], []
    for t in c["txt"]: heard += norm(t or ""); cnt.append(len(heard))   # cnt[k] = heard words before pause k+1
    sm = difflib.SequenceMatcher(None, words, heard, autojunk=False); h2s = {}
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        for k in range(b1 - b0 + 1): h2s[b0 + k] = a0 + round(k * (a1 - a0) / max(1, b1 - b0))
    pw = [h2s.get(n, None) for n in cnt[:-1]]   # script words before pause k (k = 0..len(sil)-1)
    out = []
    for e in ends:
        ks = [k for k, w in enumerate(pw) if w == e]
        out.append(mids[ks[0] + 1] if ks else None)
    return out, sm.ratio()
if __name__ == "__main__":
    for rid in sys.argv[1:]:
        run(rid); b, r = boundaries(rid); print(f"  {rid}: match {r:.2f}, exact boundaries {sum(x is not None for x in b)}/{len(b)}", [round(x / 100, 2) if x else None for x in b], flush=True)

def boundaries2(rid):
    """piece-level DP: pause k gets script word position w_k (non-decreasing); each piece scores its similarity to the
    script slice it covers, so hallucinated words in tiny/silent pieces just score low instead of shifting everything."""
    D = f"../reels/dz/{rid}"; c = json.load(open(f"{D}/seg.json")); mids = c["mids"]
    script_chunks = [ch.strip() for sc in SC.S[rid]["scenes"] for ch in sc["say"].split("..") if ch.strip()]
    words = [w for ch in script_chunks for w in norm(ch)]; N = len(words); ends = np.cumsum([len(norm(ch)) for ch in script_chunks])[:-1]
    x = T.load(f"{D}/whole.wav"); _, loud = B.pauses(x, int(0.01 * T.SR)); sp = np.cumsum(loud) / max(1, loud.sum())
    speech = [int(loud[mids[i]:mids[i + 1]].sum()) for i in range(len(mids) - 1)]
    pcs = [" ".join(norm(t or "")) if speech[i] >= 15 else "" for i, t in enumerate(c["txt"])]; n = len(pcs); MAXW = 16   # <150 ms of speech: ignore (hallucinations)
    frac = [sp[min(len(sp) - 1, m)] for m in mids]   # speech fraction at each piece start
    pre = [0]
    for w in words: pre.append(pre[-1] + len(w) + 1)
    @functools_cache
    def sc(i, a, b):
        s = " ".join(words[a:b]); p = pcs[i]
        if not p and not s: return 0.0
        M = sum(bl.size for bl in difflib.SequenceMatcher(None, p, s, autojunk=False).get_matching_blocks())
        return M - 0.15 * (len(p) - M) - 0.45 * (len(s) - M)
    NEG = -1e9; best = np.full((n + 1, N + 1), NEG); arg = {}; best[0, 0] = 0
    for i in range(n):
        for a in range(N + 1):
            if best[i, a] == NEG: continue
            for b in range(a, min(N, a + MAXW) + 1):
                v = best[i, a] + sc(i, a, b) - 40 * abs(b / N - frac[i + 1])
                if v > best[i + 1, b]: best[i + 1, b] = v; arg[i + 1, b] = a
    w = [N]; b = N
    for i in range(n, 0, -1): b = arg[i, b]; w.append(b)
    w = w[::-1]   # w[k] = script words before piece k  (pause k-1 sits between piece k-1 and k)
    out = []
    for i, e in enumerate(ends):
        ks = [k for k in range(1, n) if w[k] == e]
        if not ks: out.append(None); continue
        prev_same = i > 0 and ends[i - 1] == e; next_same = i + 1 < len(ends) and ends[i + 1] == e
        k = ks[0] if (next_same and not prev_same) else ks[-1]   # a word-less chunk («؟») takes the pieces between
        out.append(mids[k])
    return out, float(best[n, N])
import functools; functools_cache = functools.lru_cache(None)
