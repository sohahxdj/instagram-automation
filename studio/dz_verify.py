"""Transcribe every chunk clip of voice.wav (per timing.json) with Gemini in one request; flag chunks whose transcript
does not match the script (missing first/last word = cut, extra words = boundary in the wrong pause)."""
import os, sys, json, base64, re, io, wave, urllib.request, difflib, time
import numpy as np
KEY = open(os.environ.get("GEMINI_KEY_FILE", "/tmp/claude-0/s/608213599404/scratchpad/.gk")).read().strip()
def norm(s): return re.sub(r"[^\u0621-\u064A ]", "", re.sub(r"[ًٌٍَُِّْـ]", "", s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ة", "ه").replace("ى", "ي"))).split()
def run(rid):
    D = f"../reels/dz/{rid}"; tm = json.load(open(f"{D}/timing.json")); w = wave.open(f"{D}/voice.wav"); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    ch = [c for s in tm["segs"] for c in s["chunks"]]; parts = []
    for i, c in enumerate(ch):
        y = x[int(c["t0"] * sr):int(c["t1"] * sr)]; b = io.BytesIO(); o = wave.open(b, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.tobytes()); o.close()
        parts += [{"text": f"CLIP {i + 1}:"}, {"inline_data": {"mime_type": "audio/wav", "data": base64.b64encode(b.getvalue()).decode()}}]
    parts.append({"text": f"Transcribe each of the {len(ch)} clips above verbatim (Algerian Arabic, Arabic script, include every word you hear, even cut-off fragments). "
                          f"Return ONLY a JSON list of {len(ch)} strings."})
    body = {"contents": [{"parts": parts}], "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    tr = None
    for m in ("gemini-3.5-flash", "gemini-3.5-flash", "gemini-3.8-flash", "gemini-flash-latest", "gemini-3.5-flash"):
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
            d = json.load(urllib.request.urlopen(req, timeout=300)); tr = json.loads(d["candidates"][0]["content"]["parts"][0]["text"]); break
        except Exception as e: print(rid, m, getattr(e, "code", e)); time.sleep(15)
    bad = 0
    for i, (c, t_) in enumerate(zip(ch, tr)):
        a, b = norm(c["txt"]), norm(t_); r = difflib.SequenceMatcher(None, " ".join(a), " ".join(b)).ratio()
        if r < 0.72 or len(b) > len(a) + 2:
            bad += 1; print(f"  {rid} #{i + 1} r={r:.2f}\n     script: {c['txt']}\n     heard : {t_}")
    print(rid, "chunks", len(ch), "suspicious", bad, flush=True)
if __name__ == "__main__":
    for rid in sys.argv[1:]: run(rid)
