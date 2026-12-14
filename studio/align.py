"""Rough phrase timing: split script at ، . : and map char-proportion onto speech time, snapping to pause ends.
usage: python3 align.py <dir>   (needs voice.wav, script.txt)"""
import sys, re, subprocess
d = sys.argv[1]; txt = open(f"{d}/script.txt", encoding="utf-8").read().strip()
import os
sp = f"{d}/phrases.txt"
ph = [p.strip() for p in (open(sp, encoding="utf-8").read().split("|") if os.path.exists(sp) else re.split(r"[،.:]", txt)) if p.strip()]
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{d}/voice.wav", "-af", "silencedetect=n=-35dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{d}/voice.wav"], capture_output=True, text=True).stdout)
speech = []; prev = 0.0
for a, b in zip(st, en): speech.append((prev, a)); prev = b
speech.append((prev, dur)); speech = [(a, b) for a, b in speech if b - a > 0.05]
tot = sum(b - a for a, b in speech)
def at(frac):
    acc = frac * tot
    for a, b in speech:
        if acc <= b - a: return a + acc
        acc -= b - a
    return dur
L = [len(p.replace(" ", "")) for p in ph]; C = sum(L); c = 0
starts = [a for a, b in speech]
for p, l in zip(ph, L):
    t = at(c / C); sn = min(starts, key=lambda s: abs(s - t)); t2 = sn if abs(sn - t) < 0.7 else t
    print(f"{t2:6.2f}  {p}"); c += l
print("DUR", dur)
