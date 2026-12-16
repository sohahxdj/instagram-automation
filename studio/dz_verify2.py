"""Final check of voice.wav vs timing.json: beep at every chunk boundary, transcribe with '|' marks, compare each part to its chunk text."""
import sys, json, re, difflib, wave, io, base64, subprocess
import numpy as np
from dz_verify import norm
from dz_beep import ask
def run(rid):
    D = f"../reels/dz/{rid}"; tm = json.load(open(f"{D}/timing.json")); w = wave.open(f"{D}/voice.wav"); SR = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; ch = [c for s in tm["segs"] for c in s["chunks"]]
    beep = 0.5 * np.sin(2 * np.pi * 1000 * np.arange(int(0.25 * SR)) / SR); out = []
    for i, c in enumerate(ch):
        out.append(x[int(c["t0"] * SR):int(c["t1"] * SR)])
        if i < len(ch) - 1: out += [np.zeros(int(0.08 * SR)), beep, np.zeros(int(0.08 * SR))]
    y = np.concatenate(out); b = io.BytesIO(); o = wave.open(b, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
    mp = base64.b64encode(subprocess.run(["ffmpeg", "-v", "error", "-f", "wav", "-i", "-", "-b:a", "96k", "-f", "mp3", "-"], input=b.getvalue(), capture_output=True).stdout).decode()
    txt, m = ask([{"inline_data": {"mime_type": "audio/mp3", "data": mp}}, {"text": f"This recording contains {len(ch) - 1} beep tones. Transcribe the speech verbatim in Arabic script (Algerian Darja), writing the character | exactly where each beep sounds. Output only words and |."}])
    parts = [p.strip() for p in txt.split("|")]; bad = 0
    print(f"{rid}: {len(ch)} chunks, {len(parts)} parts heard ({m})")
    if len(parts) != len(ch): print("   !! beep count differs, per-chunk comparison may shift")
    for i, (c, p) in enumerate(zip(ch, parts)):
        a, h = norm(c["txt"]), norm(p); r = difflib.SequenceMatcher(None, " ".join(a), " ".join(h)).ratio()
        if r < 0.7: bad += 1; print(f"   #{i + 1} r={r:.2f} script: {c['txt']} | heard: {p}")
    print(f"   suspicious: {bad}", flush=True); return bad
if __name__ == "__main__":
    for rid in sys.argv[1:]: run(rid)
