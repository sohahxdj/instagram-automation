"""Tighten a voiceover: cap every pause at MAXGAP seconds, then speed up slightly (pitch kept).
Writes <dir>/voice_t.wav and <dir>/bps.json (piecewise-linear map raw time -> new time) so a spec
written against the RAW voice timings can be remapped with M(t).
usage (from studio/): python3 tighten.py <dir> [tempo=1.06] [maxgap=0.18]      (reads <dir>/voice_raw.wav)
      python3 tighten.py gap <dir> <tp> <gap>   -> voice.wav = voice_t.wav with <gap>s silence inserted at <tp>"""
import sys, json, subprocess
import numpy as np

def load(path, sr=48000):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True).stdout
    return np.frombuffer(b, np.float32).copy(), sr
def save(path, x, sr):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", path], input=x.astype(np.float32).tobytes())

def tighten(d, tempo=1.06, maxgap=0.18, thr_db=-45, minsil=0.12):
    x, sr = load(f"{d}/voice_raw.wav"); hop = int(0.01 * sr)
    rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop] + 1e-12); quiet = 20 * np.log10(rms) < thr_db
    runs, i = [], 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if (j - i) * 0.01 >= minsil and i > 0 and j < len(quiet): runs.append((i * 0.01, j * 0.01))
            i = j
        else: i += 1
    parts, bps, pos, new = [], [(0.0, 0.0)], 0.0, 0.0
    for a, b in runs:
        if b - a <= maxgap: continue
        h = maxgap / 2; c0, c1 = a + h, b - h            # keep h of silence each side, drop the middle
        parts.append(x[int(pos * sr):int(c0 * sr)]); new += c0 - pos; bps.append((c0, new)); bps.append((c1, new)); pos = c1
    parts.append(x[int(pos * sr):]); dur = len(x) / sr; new += dur - pos; bps.append((dur, new))
    y = np.concatenate(parts); save(f"{d}/_t.wav", y, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/_t.wav", "-af", f"atempo={tempo}", f"{d}/voice_t.wav"]); subprocess.run(["rm", "-f", f"{d}/_t.wav"])
    bps = [(round(o, 4), round(n / tempo, 4)) for o, n in bps]
    json.dump(bps, open(f"{d}/bps.json", "w"))
    print(f"raw {dur:.2f}s -> {bps[-1][1]:.2f}s  ({len(bps) // 2 - 1} pauses trimmed, tempo {tempo})")

def remap(bps, t):
    for (o0, n0), (o1, n1) in zip(bps, bps[1:]):
        if t <= o1: return n0 if o1 == o0 else n0 + (t - o0) * (n1 - n0) / (o1 - o0)
    return bps[-1][1]

def gap(d, tp, g):
    x, sr = load(f"{d}/voice_t.wav"); i = int(tp * sr)
    save(f"{d}/voice.wav", np.concatenate([x[:i], np.zeros(int(g * sr)), x[i:]]), sr)

if __name__ == "__main__":
    if sys.argv[1] == "gap": gap(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    else: tighten(sys.argv[1], *(float(v) for v in sys.argv[2:]))
