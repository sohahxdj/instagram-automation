"""DZ reels voice: Gemini TTS (Kore), one request per line, cached; validates length, trims, tempo, squeezes pauses,
aligns '..'-chunks to detected pauses.  Writes reels/dz/<id>/voice.wav + timing.json
usage (from studio/):  GEMINI_KEY_FILE=... python3 dz_tts.py dz01-barid [..]   (no args = all)"""
import os, sys, json, base64, time, subprocess, wave, re, urllib.request, concurrent.futures as cf
import numpy as np
sys.path.insert(0, "../reels/dz"); import scripts as SC
KEY = open(os.environ.get("GEMINI_KEY_FILE", "/tmp/claude-0/s/608213599404/scratchpad/.gk")).read().strip()
MODEL = "gemini-3.8-flash-tts"; VOICE = "Kore"; SR = 48000; TEMPO = 1.07
STYLE = ("Read aloud EXACTLY the text after TEXT:, word for word, in Algerian Darja with a natural Algiers accent. "
         "Add nothing before or after it, no greeting, no extra words. Voice: a confident, expert female relationship coach, "
         "warm but firm and assertive, fast punchy TikTok-reel pace, energetic delivery, no long pauses; a short clear pause only at '..'. "
         "French loanwords written in Arabic letters (like باسكو، نورمال، أوكي، بريسيون، الكونفيونس) are pronounced the Algerian way.\nTEXT: ")
def gen(text, out):
    body = {"contents": [{"parts": [{"text": STYLE + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    d = json.load(urllib.request.urlopen(req, timeout=180))
    raw = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
    return len(x) / 24000
def nchars(t): return len(re.sub(r"[^\w]", "", t))
def synth(text, out):
    exp = 0.072 * nchars(text) + 0.6
    if os.path.exists(out): return
    best = None
    for k in range(6):
        try:
            tmp = out + f".try{k}.wav"; d = gen(text, tmp)
            r = d / exp; print(f"  {os.path.basename(out)} try{k} {d:.1f}s (x{r:.2f})", flush=True)
            if best is None or abs(np.log(r)) < abs(np.log(best[1])): best = (tmp, r)
            if 0.55 < r < 1.6: break
        except Exception as e:
            code = getattr(e, "code", None); print("  retry", os.path.basename(out), code or e, flush=True); time.sleep(8 * (k + 1))
    os.replace(best[0], out)
    for k in range(6):
        if os.path.exists(out + f".try{k}.wav"): os.remove(out + f".try{k}.wav")
def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-af", f"atempo={TEMPO}", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def process(x, chunks):
    """trim, find pauses, squeeze long pauses, return audio + chunk (t0,t1) list"""
    fr = int(0.01 * SR); n = len(x) // fr
    rms = np.array([np.sqrt(np.mean(x[j * fr:(j + 1) * fr] ** 2)) for j in range(n)])
    thr = max(10 ** (-40 / 20), rms.max() * 10 ** (-30 / 20)); loud = rms > thr
    idx = np.nonzero(loud)[0]; a, b = max(0, idx[0] - 3), min(n, idx[-1] + 6)
    loud = loud[a:b]; x = x[a * fr:b * fr]; n = len(loud)
    sil = []; j = 0   # silent runs (start, end) in frames
    while j < n:
        if not loud[j]:
            k = j
            while k < n and not loud[k]: k += 1
            if k - j >= 6: sil.append((j, k))
            j = k
        else: j += 1
    # choose len(chunks)-1 pauses as chunk boundaries (DP: match char proportion, favour long pauses)
    L = [nchars(c) for c in chunks]; cum = np.cumsum(L)[:-1] / sum(L); need = len(chunks) - 1
    speech_t = lambda f: (f - sum(min(e, f) - s for s, e in sil if s < f)) / max(1, n - sum(e - s for s, e in sil))
    cand = [((s + e) / 2, e - s, speech_t((s + e) / 2)) for s, e in sil]
    bounds = []
    if need:
        if len(cand) >= need:
            INF = 1e9; m = len(cand); D = np.full((need + 1, m + 1), INF); P = {}; D[0, :] = 0
            for i in range(1, need + 1):
                for jj in range(i, m + 1):
                    c = cand[jj - 1]; cost = abs(c[2] - cum[i - 1]) * 3 - min(c[1], 40) * 0.01
                    best = min(range(i - 1, jj), key=lambda q: D[i - 1, q]); D[i, jj] = D[i - 1, best] + cost; P[i, jj] = best
            jj = int(np.argmin(D[need, need:])) + need
            for i in range(need, 0, -1): bounds.append(cand[jj - 1][0]); jj = P[i, jj]
            bounds = sorted(bounds)
        else:
            sp = [i for i in range(n) if loud[i]]; bounds = [sp[min(len(sp) - 1, int(f * len(sp)))] for f in cum]
    # squeeze: every pause > MAX frames reduced (boundary pauses keep 0.2s, inner 0.12s)
    keep = np.ones(n, bool)
    for s, e in sil:
        isb = any(s <= bb <= e for bb in bounds); mx = 20 if isb else 12
        if e - s > mx: keep[s + mx // 2: e - mx // 2] = False
    newf = np.cumsum(keep) - 1
    t_of = lambda f: newf[min(n - 1, int(f))] * 0.01
    xs = np.concatenate([x[j * fr:(j + 1) * fr] for j in range(n) if keep[j]])
    edges = [0.0] + [t_of(bb) for bb in bounds] + [len(xs) / SR]
    return xs, [(edges[i], edges[i + 1]) for i in range(len(chunks))]
def build(rid):
    R = SC.S[rid]; D = f"../reels/dz/{rid}"; os.makedirs(f"{D}/tts", exist_ok=True)
    scenes = R["scenes"]
    with cf.ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda ip: synth(ip[1]["say"].replace("..", "... "), f"{D}/tts/s{ip[0]:02d}.wav"), enumerate(scenes)))
    out, tim, t = [], [], 0.0
    for i, sc in enumerate(scenes):
        chunks = [c.strip() for c in sc["say"].split("..") if c.strip()]
        x, cb = process(load(f"{D}/tts/s{i:02d}.wav"), chunks)
        tim.append(dict(t0=t, t1=t + len(x) / SR, chunks=[dict(t0=t + a, t1=t + b, txt=c) for (a, b), c in zip(cb, chunks)]))
        gap = 0.6 if i == 0 else (0.22 if sc.get("cast") in ("lock", "product") or scenes[min(i + 1, len(scenes) - 1)].get("cast") in ("lock", "product") else 0.14)
        out += [x, np.zeros(int(gap * SR))]; t += len(x) / SR + gap
    v = np.concatenate(out); v = v / max(1e-6, np.abs(v).max()) * 0.92
    w = wave.open(f"{D}/voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(dur=t, hook_end=tim[0]["t1"], segs=tim), open(f"{D}/timing.json", "w"), ensure_ascii=False, indent=0)
    print(rid, "voice", round(t, 1), "s", flush=True)


# ---------------------------------------------------------------- whole-script mode (1 request per reel: free-tier quota)
MODELS = os.environ.get("TTS_MODELS", "gemini-2.5-flash-preview-tts,gemini-3.1-flash-tts-preview,gemini-3.8-flash-lite-tts,gemini-2.5-pro-preview-tts,gemini-3.8-flash-tts").split(",")
def gen_any(text, out):
    global MODEL
    last = None
    for m in MODELS:
        MODEL = m
        for k in range(2):
            try:
                d = gen(text, out); print(f"  {m}: {d:.1f}s", flush=True); return d, m
            except Exception as e:
                last = e; code = getattr(e, "code", None); print("  ", m, code, flush=True)
                if code == 429: break
                time.sleep(5)
    raise last
def split_segments(x, segs_chunks):
    """cut whole-script audio into per-line pieces at the best pauses (DP, prefers long pauses)."""
    fr = int(0.01 * SR); n = len(x) // fr
    rms = np.array([np.sqrt(np.mean(x[j * fr:(j + 1) * fr] ** 2)) for j in range(n)])
    loud = rms > max(10 ** (-40 / 20), rms.max() * 10 ** (-30 / 20))
    sil = []; j = 0
    while j < n:
        if not loud[j]:
            k = j
            while k < n and not loud[k]: k += 1
            if k - j >= 8: sil.append((j, k))
            j = k
        else: j += 1
    tot_sil = sum(e - s for s, e in sil)
    def sp_frac(f): return (f - sum(min(e, f) - s for s, e in sil if s < f)) / max(1, n - tot_sil)
    flat = [(nchars(c), j == len(ch) - 1) for ch in segs_chunks for j, c in enumerate(ch)]
    L = [f[0] for f in flat]; cum = np.cumsum(L)[:-1] / sum(L); need = len(L) - 1; isseg = [f[1] for f in flat[:-1]]
    cand = [((s + e) // 2, e - s, sp_frac((s + e) / 2)) for s, e in sil]
    m = len(cand); INF = 1e9; Dp = np.full((need + 1, m + 1), INF); P = {}; Dp[0, :] = 0
    for i in range(1, need + 1):
        for jj in range(i, m + 1):
            c = cand[jj - 1]; cost = abs(c[2] - cum[i - 1]) * 4 - min(c[1], 60) * (0.012 if isseg[i - 1] else 0.004)
            q = min(range(i - 1, jj), key=lambda q: Dp[i - 1, q]); Dp[i, jj] = Dp[i - 1, q] + cost; P[i, jj] = q
    jj = int(np.argmin(Dp[need, need:])) + need; cuts = []
    for i in range(need, 0, -1):
        if isseg[i - 1]: cuts.append(cand[jj - 1][0] * fr)
        jj = P[i, jj]
    cuts = [0] + sorted(cuts) + [len(x)]
    return [x[cuts[i]:cuts[i + 1]] for i in range(len(segs_chunks))]
def build_whole(rid):
    R = SC.S[rid]; D = f"../reels/dz/{rid}"; os.makedirs(D, exist_ok=True); scenes = R["scenes"]
    raw = f"{D}/whole.wav"
    if not os.path.exists(raw):
        text = "\n".join(sc["say"].replace("..", "... ") for sc in scenes)
        exp = 0.072 * nchars(text) + 0.4 * len(scenes)
        for k in range(2):
            d, m = gen_any(text, raw); r = d / exp; print(f"  {rid} {d:.1f}s x{r:.2f} ({m})", flush=True)
            if 0.6 < r < 1.5: break
        open(f"{D}/tts_model.txt", "w").write(MODEL)
    x = load(raw)
    segs_chunks = [[c.strip() for c in sc["say"].split("..") if c.strip()] for sc in scenes]
    pieces = split_segments(x, segs_chunks)
    out, tim, t = [], [], 0.0
    for i, (sc, piece, chunks) in enumerate(zip(scenes, pieces, segs_chunks)):
        xs, cb = process(piece, chunks)
        tim.append(dict(t0=t, t1=t + len(xs) / SR, chunks=[dict(t0=t + a, t1=t + b, txt=c) for (a, b), c in zip(cb, chunks)]))
        gap = 0.6 if i == 0 else (0.22 if sc.get("cast") in ("lock", "product") or scenes[min(i + 1, len(scenes) - 1)].get("cast") in ("lock", "product") else 0.14)
        out += [xs, np.zeros(int(gap * SR))]; t += len(xs) / SR + gap
    v = np.concatenate(out); v = v / max(1e-6, np.abs(v).max()) * 0.92
    w = wave.open(f"{D}/voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(dur=t, hook_end=tim[0]["t1"], segs=tim), open(f"{D}/timing.json", "w"), ensure_ascii=False, indent=0)
    print(rid, "voice", round(t, 1), "s", flush=True)

if __name__ == "__main__":
    ids = sys.argv[1:] or list(SC.S)
    for rid in ids: (build_whole if os.environ.get("WHOLE", "1") == "1" else build)(rid)


# ---------------------------------------------------------------- v2: gentle edit + combined alignment (pauses + text length + Gemini prior)
def build_aligned(rid):
    R = SC.S[rid]; D = f"../reels/dz/{rid}"; scenes = R["scenes"]
    x = load(f"{D}/whole.wav"); fr = int(0.01 * SR); n = len(x) // fr
    rms = np.sqrt((x[:n * fr].reshape(n, fr) ** 2).mean(1))
    loud = rms > max(10 ** (-50 / 20), rms.max() * 10 ** (-36 / 20))
    idx = np.nonzero(loud)[0]; A0, A1 = max(0, idx[0] - 8), min(n, idx[-1] + 20)
    sil = []; j = A0
    while j < A1:
        if not loud[j]:
            k = j
            while k < A1 and not loud[k]: k += 1
            if k - j >= 6: sil.append((j, k))
            j = k
        else: j += 1
    segs_chunks = [[c.strip() for c in sc["say"].split("..") if c.strip()] for sc in scenes]
    flat = [(c, si, j == len(ch) - 1) for si, ch in enumerate(segs_chunks) for j, c in enumerate(ch)]
    L = [nchars(f[0]) for f in flat]; cum = np.cumsum(L)[:-1] / sum(L); need = len(flat) - 1; isseg = [f[2] for f in flat[:-1]]
    gem = json.load(open(f"{D}/align.json")); gst = [g[0] for g in gem[1:]]   # Gemini start of chunk i+1 (s)
    tot = sum(e - s for s, e in sil); sp = lambda f: (f - A0 - sum(min(e, f) - s for s, e in sil if s < f)) / max(1, A1 - A0 - tot)
    cand = [((s + e) / 2, e - s, sp((s + e) / 2)) for s, e in sil]; m = len(cand)
    INF = 1e9; Dp = np.full((need + 1, m + 1), INF); P = {}; Dp[0, :] = 0
    for i in range(1, need + 1):
        for jj in range(i, m + 1):
            c = cand[jj - 1]
            cost = abs(c[2] - cum[i - 1]) * 3 + min(abs(c[0] / 100 - gst[i - 1]), 1.5) * 0.9 - min(c[1], 50) * (0.012 if isseg[i - 1] else 0.005)
            q = min(range(i - 1, jj), key=lambda q: Dp[i - 1, q]); Dp[i, jj] = Dp[i - 1, q] + cost; P[i, jj] = q
    jj = int(np.argmin(Dp[need, need:])) + need; B = []
    for i in range(need, 0, -1): B.append(cand[jj - 1]); jj = P[i, jj]
    B = sorted(B)   # boundary silences (mid, len, frac) between flat chunks
    try:   # exact boundaries from the beep transcription where available
        import dz_seg; eb, _ = dz_seg.boundaries2(rid); nfix = 0
        bad_ = [eb[i_] is not None and any(e2 is not None and ((j2 < i_ and e2 >= eb[i_]) or (j2 > i_ and e2 <= eb[i_])) for j2, e2 in enumerate(eb)) for i_ in range(len(eb))]
        eb = [None if b_ else e_ for e_, b_ in zip(eb, bad_)]   # exact points must be strictly increasing: drop any that collide
        fixed = [None] * len(eb)
        for i_, e_ in enumerate(eb):
            if e_ is not None:
                c_ = sorted(cand, key=lambda c: abs(c[0] - e_))[:1]
                if c_ and abs(c_[0][0] - e_) <= 1:
                    fixed[i_] = c_[0]
                    if abs(c_[0][0] / 100 - gst[i_]) > 1.6: print(f"   ! {rid} boundary {i_ + 1}: exact {c_[0][0] / 100:.2f}s vs gemini {gst[i_]:.2f}s", flush=True)
        for i_ in range(len(fixed)):   # fill the rest: DP choice if it fits between the neighbours, else best pause in that window
            if fixed[i_] is not None: continue
            lo = max([f[0] for f in fixed[:i_] if f is not None] + [-1]); hi = min([f[0] for f in fixed[i_ + 1:] if f is not None] + [1e9])
            if lo < B[i_][0] < hi: fixed[i_] = B[i_]
            else:
                win = [c for c in cand if lo < c[0] < hi]
                fixed[i_] = min(win, key=lambda c: abs(c[2] - cum[i_]) * 3 - min(c[1], 50) * 0.01) if win else B[i_]
            if i_ and fixed[i_ - 1] is not None and fixed[i_][0] <= fixed[i_ - 1][0]:
                later = [c for c in cand if c[0] > fixed[i_ - 1][0]]; fixed[i_] = later[0] if later else fixed[i_]
        nfix = sum(1 for a_, b_ in zip(fixed, B) if a_ != b_); B = fixed
        assert all(B[k][0] < B[k + 1][0] for k in range(len(B) - 1)), "boundaries not increasing"
        print(f"  {rid}: exact boundaries {sum(e is not None for e in eb)}/{len(eb)}, changed {nfix}", flush=True)
    except FileNotFoundError: pass
    bsil = []
    for b in B:
        s_ = [q for q in sil if q[0] <= b[0] <= q[1]][0]; bsil.append(s_)
    # walk the audio, building output; keep word edges intact (pad inside silences), squeeze long pauses smoothly
    fade = lambda y, d=0.012: (y * np.minimum(1, np.minimum(np.arange(len(y)), np.arange(len(y))[::-1]) / (d * SR))) if len(y) else y
    out, tim, t = [], [], 0.0
    starts = [A0] + [s_[1] - min(9, (s_[1] - s_[0]) // 2) for s_ in bsil]   # chunk speech start (frames, with 120 ms lead-in)
    ends = [s_[0] + min(15, (s_[1] - s_[0]) // 2) for s_ in bsil] + [A1]      # chunk speech end (180 ms tail kept)
    ci = 0
    for si, ch in enumerate(segs_chunks):
        seg = dict(t0=t, chunks=[])
        for j, c in enumerate(ch):
            a, b = starts[ci], ends[ci]; y = x[a * fr:b * fr]
            # squeeze inner pauses > 0.34 s down to 0.24 s (cut in the middle with fades)
            parts, p0 = [], a
            for s_, e_ in sil:
                if a < s_ and e_ < b and e_ - s_ > 34:
                    parts.append(fade(x[p0 * fr:(s_ + 12) * fr])); p0 = e_ - 12
            parts.append(fade(x[p0 * fr:b * fr])); y = np.concatenate(parts)
            if not re.sub(r"[^\w]", "", c): y = np.zeros(int(0.55 * SR))   # word-less chunk (e.g. «؟» bubble): silence, not whatever the TTS said
            seg["chunks"].append(dict(t0=t, t1=t + len(y) / SR, txt=c)); out.append(y); t += len(y) / SR
            if j < len(ch) - 1:
                g = 0.06; out.append(np.zeros(int(g * SR))); t += g
            ci += 1
        seg["t1"] = t; tim.append(seg)
        sc = scenes[si]; nx = scenes[min(si + 1, len(scenes) - 1)]
        gap = 0.6 if si == 0 else (0.25 if sc.get("cast") in ("lock", "product") or nx.get("cast") in ("lock", "product") else 0.16)
        out.append(np.zeros(int(gap * SR))); t += gap
    v = np.concatenate(out); v = v / max(1e-6, np.abs(v).max()) * 0.92
    w = wave.open(f"{D}/voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(dur=t, hook_end=tim[0]["t1"], segs=tim), open(f"{D}/timing.json", "w"), ensure_ascii=False, indent=0)
    dev = [round(b[0] / 100 - g, 2) for b, g in zip(B, gst)]
    print(rid, "voice", round(t, 1), "s  | max |pause-gemini| =", max(map(abs, dev)), flush=True)
