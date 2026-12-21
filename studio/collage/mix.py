# dark cinematic score + synced SFX, all synthesised. python3 mix.py out.wav dur voice.wav events.json
import sys, json, subprocess, numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve
sr = 44100; out, dur, vf, ev = sys.argv[1], float(sys.argv[2]), sys.argv[3], json.load(open(sys.argv[4])); N = int(sr * dur); rng = np.random.default_rng(4)
T = lambda d: np.arange(int(sr * d)) / sr
def flt(x, f, k='low', o=2): return sosfilt(butter(o, f, k, fs=sr, output='sos'), x)
def add(b, s, x, g=1, pan=0):
    i = int(s * sr)
    if i < 0: x = x[-i:]; i = 0
    n = min(N - i, len(x))
    if n > 0: b[0, i:i + n] += g * x[:n] * min(1, 1 - pan); b[1, i:i + n] += g * x[:n] * min(1, 1 + pan)
f = lambda n: 440 * 2 ** ((n - 69) / 12)
mus, sfx = np.zeros((2, N)), np.zeros((2, N))
t = T(.5); kick = np.sin(2 * np.pi * (46 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 8) + .25 * flt(rng.standard_normal(len(t)), 3000) * np.exp(-t * 180)
t = T(.22); clap = flt(rng.standard_normal(len(t)), [900, 5200], 'band') * (np.exp(-t * 26) + .6 * np.exp(-np.abs(t - .012) * 300))
t = T(.05); hat = flt(rng.standard_normal(len(t)), 7500, 'high') * np.exp(-t * 90)
t = T(.03); tick = np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 220) + .4 * np.sin(2 * np.pi * 3900 * t) * np.exp(-t * 300)
soft = ev.get('mood') == 'soft'; bpm = 72 if soft else 104; b = 60 / bpm; roots = [38, 38, 34, 36]  # D D Bb C minor mood
drop = ev.get('drop', [])
quiet = lambda s: any(a <= s < z for a, z in drop)
for i in range(int(dur / b * 4)):
    s = i * b / 4; st = i % 16; bar = (i // 16) % 4
    if quiet(s): continue
    if soft:
        if st in (0, 1): add(mus, s, kick, .3 if st == 0 else .17)
        if st % 4 == 0 or st == 14:  # felt piano
            m = roots[bar] + 24 + {0: 12, 4: 7, 8: 15, 12: 10, 14: 14}[st]; t = T(2.6); x = sum(np.sin(2 * np.pi * f(m) * k * t) * np.exp(-t * (1.3 + k * .9)) / k ** 1.7 for k in range(1, 8)) * np.minimum(1, t / .006); add(mus, s, flt(x, 2600), .13, .25 if st % 8 else -.25)
        continue
    if st in (0, 6, 10): add(mus, s, kick, .55)
    if st in (4, 12): add(mus, s, clap, .2)
    if st % 2 == 0: add(mus, s, hat, .07, .3 if st % 4 else -.3)
    if st in (0, 3, 6, 8, 11, 14):  # plucked low string ostinato
        t = T(.34); n = f(roots[bar] + 12 + (0 if st in (0, 8) else 7 if st in (3, 11) else 3)); x = sum(np.sin(2 * np.pi * n * k * t) / k for k in range(1, 9)) * np.exp(-t * 11); add(mus, s, flt(x, 1500), .085)
for i in range(int(dur / (b * 4)) + 1):
    r = roots[i % 4]; t = T(b * 4 + .3); e = np.minimum(t / .15, 1) * np.minimum((t[-1] - t) / .3, 1)
    x = sum(np.sin(2 * np.pi * f(r) * k * d * t) / k ** 1.3 for k in range(1, 10) for d in (1, 1.004, .996)); add(mus, i * b * 4, flt(x, 420) * e, .05)
    for m, p in ((24, -.4), (27, .4), (31, 0)): add(mus, i * b * 4, flt(sum(np.sign(np.sin(2 * np.pi * f(r + m) * d * t)) for d in (1, 1.005)), 900) * e, .008, p)
def whoosh(d, lo, hi):
    t = T(d); n = rng.standard_normal(len(t)); e = np.sin(np.pi * np.clip(t / d, 0, 1) ** 1.6) ** 2; o = np.zeros(len(t)); 
    for k in range(6): c = lo * (hi / lo) ** (k / 5); o += flt(n, [c * .8, c * 1.25], 'band') * np.exp(-((t / d * 5 - k) ** 2) / 1.6)
    return o * e
for s in ev['whoosh']:
    w = whoosh(.5, 300, 5000); L = len(w); p = np.linspace(-.7, .7, L); i = int((s - .28) * sr); n = min(N - i, L); sfx[0, i:i + n] += .55 * w[:n] * (1 - p[:n]); sfx[1, i:i + n] += .55 * w[:n] * (1 + p[:n])
for s in ev['boom']:
    t = T(1.5); add(sfx, s, np.tanh(1.8 * np.sin(2 * np.pi * (36 * t + 6 * (1 - np.exp(-t * 14))))) * np.exp(-t * 3.4) + .3 * flt(rng.standard_normal(len(t)), 1800) * np.exp(-t * 16), .5)
for s in ev['riser']:
    t = T(.7); add(sfx, s - .7, flt(rng.standard_normal(len(t)), [1500, 9000], 'band') * (t / .7) ** 3, .22)
for s in ev['tick']: add(sfx, s, tick, .13, rng.uniform(-.4, .4))
for s in ev['shutter']:
    for o in (0, .055): t = T(.04); add(sfx, s + o, flt(rng.standard_normal(len(t)), [1800, 8000], 'band') * np.exp(-t * 130), .5)
for s in ev.get('bell', []): t = T(2.4); add(sfx, s, sum(a * np.sin(2 * np.pi * 620 * k * t) * np.exp(-t * d) for k, a, d in ((1, .6, 1.6), (2.0, .8, 2.2), (2.42, .5, 3), (3.01, .5, 3.6), (4.2, .35, 5))) * np.minimum(1, t / .003), .1)
for s, d in ev.get('ring', []): t = T(d); add(sfx, s, (np.sin(2 * np.pi * 1330 * t) + .7 * np.sin(2 * np.pi * 1670 * t) + .3 * np.sin(2 * np.pi * 3990 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, (d - t) / .08), .06)
for s in ev.get('sting', []):  # metallic shimmer
    t = T(1.3); add(sfx, s, sum(np.sin(2 * np.pi * q * t + q) for q in (2093, 2637, 3136, 4186)) * np.exp(-t * 4.2), .022)
ir = rng.standard_normal((2, int(sr * 1.4))) * np.exp(-T(1.4) * 4.5); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
sfx += .28 * np.stack([fftconvolve(sfx[c], ir[c])[:N] for c in (0, 1)])
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vf, '-f', 's16le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True).stdout, np.int16) / 32768
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]; env = np.convolve(np.abs(voice), np.ones(3000) / 3000, 'same'); duck = 1 - .5 * np.clip(env / .05, 0, 1)
voice = voice / np.abs(voice).max(); m = voice * .95 + mus * duck * .62 + sfx * (1 - .3 * np.clip(env / .05, 0, 1)) * .62
m *= np.clip((dur - np.arange(N) / sr) / .7, 0, 1); m = np.tanh(m * 1.05); m /= np.abs(m).max() / .92
rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print('voice/bed dB', rms(voice * .95), rms(mus * duck * .62 + sfx * .62))
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((m.T * 32767).astype(np.int16).tobytes())
