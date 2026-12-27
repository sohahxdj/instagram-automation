# neon reel audio: dark ambient pad + slow pulse + whooshes on scene cuts + hits; all synthesized (no copyrighted music)
# python3 neonmix.py out.wav total_seconds voice.wav cuts_csv hits_csv
import numpy as np, wave, sys, subprocess
sr = 44100
out, dur, vf = sys.argv[1], float(sys.argv[2]), sys.argv[3]
cuts = [float(x) for x in sys.argv[4].split(',')]; hits = [float(x) for x in sys.argv[5].split(',')]
N = int(sr * dur); t = np.arange(N) / sr; rng = np.random.default_rng(3)
f = lambda n: 440 * 2 ** ((n - 69) / 12)
def add(a, s, sig):
    i = int(s * sr); j = min(len(a), i + len(sig))
    if i < len(a): a[i:j] += sig[:j - i]
mus = np.zeros(N)
chords = [[45, 52, 60], [41, 48, 57], [43, 50, 59], [40, 47, 55]]  # Am F G Em (dark)
bar = 4.8
for b in range(int(dur / bar) + 1):
    ch = chords[b % 4]; L = int(sr * (bar + 1.5)); tt = np.arange(L) / sr
    env = np.minimum(tt / 1.2, 1) * np.exp(-np.maximum(tt - bar, 0) * 3)
    sig = sum(np.sin(2 * np.pi * f(n) * tt + .3 * np.sin(2 * np.pi * .2 * tt)) + .5 * np.sin(2 * np.pi * f(n) * 1.003 * tt) for n in ch)
    add(mus, b * bar, .028 * env * sig)
    add(mus, b * bar, .05 * env * np.sin(2 * np.pi * f(ch[0] - 12) * tt))
beat = 60 / 84
for k in range(int(dur / beat)):  # soft heartbeat-like pulse
    L = int(sr * .3); tt = np.arange(L) / sr
    add(mus, k * beat, .16 * np.exp(-tt * 14) * np.sin(2 * np.pi * (50 + 60 * np.exp(-tt * 30)) * tt))
    if k % 2: add(mus, k * beat + .22, .08 * np.exp(-tt * 18) * np.sin(2 * np.pi * (48 + 40 * np.exp(-tt * 30)) * tt))
sfx = np.zeros(N)
for c in cuts:  # whoosh
    L = int(sr * .55); tt = np.arange(L) / sr; n = rng.standard_normal(L)
    n = np.convolve(n, np.ones(12) / 12, 'same'); env = np.sin(np.pi * tt / .55) ** 2
    add(sfx, c - .3, .22 * env * n)
for h in hits:  # cinematic hit
    L = int(sr * 1.6); tt = np.arange(L) / sr
    add(sfx, h, .5 * np.exp(-tt * 4) * np.sin(2 * np.pi * (40 + 80 * np.exp(-tt * 20)) * tt) + .08 * np.exp(-tt * 9) * rng.standard_normal(L))
v = subprocess.run(['ffmpeg', '-v', 'error', '-i', vf, '-f', 's16le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True).stdout
v = np.frombuffer(v, np.int16).astype(float) / 32768
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
# duck music under voice
e = np.convolve(np.abs(voice), np.ones(2205) / 2205, 'same'); duck = 1 - .45 * np.clip(e / .05, 0, 1)
mix = voice * 1.0 + mus * duck * 1.5 + sfx * .8
mix *= np.minimum(1, (dur - t) / 1.2)  # fade out
mix = mix / max(1e-9, np.max(np.abs(mix))) * .9
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('ok', out)
