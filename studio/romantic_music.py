"""Soft romantic background music (felt piano + warm pad + music-box sparkles), synthesized.
usage: python3 romantic_music.py out.wav duration_seconds [variant 1|2|3]"""
import sys, wave
import numpy as np

SR = 48000
def note(m): return 440.0 * 2 ** ((m - 69) / 12)
VARIANTS = {   # (bpm, key root midi, progression as chord tones relative to root)
    "1": (72, 60, [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]]),          # Cmaj7 Am7 Fmaj7 G7
    "2": (68, 63, [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12, 16], [2, 5, 9, 12], [7, 11, 14, 17], [0, 4, 7, 14]]),
    "3": (76, 58, [[5, 9, 12, 16], [7, 11, 14, 17], [4, 7, 11, 14], [9, 12, 16, 19]]),          # IV V iii vi
}

def piano(f, d, vel=0.5):
    t = np.arange(int(d * SR)) / SR
    env = np.exp(-t * (2.2 + f / 900)) * (1 - np.exp(-t * 300))
    x = sum(a * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k)) for k, a in ((1, 1), (2, 0.42), (3, 0.18), (4, 0.08), (5, 0.04)))
    return vel * env * x

def build(dur, var="1"):
    bpm, root, prog = VARIANTS.get(var, VARIANTS["1"]); beat = 60 / bpm; bar = beat * 4
    n = int((dur + 3) * SR); out = np.zeros(n); rng = np.random.default_rng(int(var))
    def add(t0, x):
        i = int(t0 * SR)
        if i >= n: return
        x = x[:n - i]; out[i:i + len(x)] += x
    t = 0.0; bi = 0
    melody_pool = [12, 14, 16, 19, 21, 24]
    while t < dur + bar:
        ch = prog[bi % len(prog)]; base = root - 12
        add(t, piano(note(base + ch[0] - 12), bar * 1.2, 0.35))                       # bass
        add(t, piano(note(base + ch[0]), bar, 0.18))
        arp = [ch[0], ch[1], ch[2], ch[3], ch[2], ch[1], ch[2], ch[3]]
        for k, iv in enumerate(arp):                                                  # gentle arpeggio in 8ths
            add(t + k * beat / 2 + rng.normal(0, 0.006), piano(note(root + iv), beat * 2.5, 0.16 + 0.04 * (k % 4 == 0)))
        if bi % 2 == 1 or rng.random() < 0.5:                                         # sparse melody
            for k in range(rng.integers(1, 3)):
                m = root + ch[rng.integers(0, 4)] + 12
                add(t + beat * (1 + 2 * k) + rng.normal(0, 0.01), piano(note(m), beat * 3, 0.22))
        if bi % 4 == 3:                                                               # music-box sparkle
            for k in range(3): add(t + beat * 2 + k * beat / 3, 0.05 * piano(note(root + ch[k] + 36), 1.0, 1.0))
        # warm pad
        tt = np.arange(int(bar * SR * 1.15)) / SR; pad = np.zeros(len(tt))
        for iv in ch[:3]:
            f = note(root + iv)
            pad += np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.004 * tt) + 0.3 * np.sin(2 * np.pi * f * 2 * tt)
        env = np.minimum(1, tt / 0.8) * np.minimum(1, (tt[-1] - tt) / 0.8)
        add(t, 0.022 * pad * env)
        t += bar; bi += 1
    # simple reverb: convolve with decaying noise tail
    ir_t = np.arange(int(2.2 * SR)) / SR; ir = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t * 2.6); ir[0] = 0; ir /= np.sqrt((ir ** 2).sum())
    wet = np.fft.irfft(np.fft.rfft(out, 2 * n) * np.fft.rfft(ir, 2 * n))[:n]
    mix = out * 0.75 + wet * 0.35
    mix = mix[:int(dur * SR)]; tt = np.arange(len(mix)) / SR
    mix *= np.minimum(1, tt / 1.5) * np.minimum(1, (dur - tt) / 2.0)
    return mix / max(1e-6, np.abs(mix).max()) * 0.85

if __name__ == "__main__":
    out, dur = sys.argv[1], float(sys.argv[2]); var = sys.argv[3] if len(sys.argv) > 3 else "1"
    x = build(dur, var); w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print("music ok", out)
