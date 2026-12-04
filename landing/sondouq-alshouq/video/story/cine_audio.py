"""أدوات الصوت للقالب السينمائي.
shift:  python3 cine_audio.py shift N EXTRA   -> voiceNc.wav + timingNc.js (سكتة أطول بعد أول جملة)
mix:    python3 cine_audio.py mix N events.json out.wav -> صوت + موسيقى داكنة + مؤثرات (وميض/قطع)
"""
import sys, json, wave, numpy as np
SR = 24000
def rd(p):
    w = wave.open(p); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    if sr != SR: a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
    return a
def wr(p, a):
    a = np.clip(a, -1, 1); w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()

def shift(n, extra):
    d = json.load(open(f'timing{n}.json')); W = d['words']
    # نهاية أول جملة = أول كلمة تنتهي بنقطة/علامة استفهام بعد الكلمة الثالثة
    k = next(i for i, w in enumerate(W) if i >= 3 and w['w'][-1] in '.؟?!')
    gap0, gap1 = W[k]['t'] + W[k]['d'], W[k + 1]['t']; at = (gap0 + gap1) / 2
    v = rd(f'voice{n}.wav'); i = int(at * SR)
    v = np.concatenate([v[:i], np.zeros(int(extra * SR)), v[i:]]); wr(f'voice{n}c.wav', v)
    for w in W[k + 1:]: w['t'] += extra
    d['duration'] += extra
    open(f'timing{n}c.js', 'w').write('window.TIMING=' + json.dumps(d, ensure_ascii=False) + ';')
    print('pause', round(gap0, 2), '->', round(gap1 + extra, 2))

def env(n, a, r):  # attack/release
    e = np.ones(n); A, R = int(a * SR), int(r * SR); e[:A] = np.linspace(0, 1, A) if A else 1; e[-R:] *= np.linspace(1, 0, R); return e
def noise(n, seed=0): return np.random.default_rng(seed).standard_normal(n)
def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y

def mix(n, events, out):
    E = json.load(open(events)); v = rd(f'voice{n}c.wav'); T = E['total'] + .2; N = int(T * SR); t = np.arange(N) / SR
    v = np.concatenate([v, np.zeros(max(0, N - len(v)))])[:N]
    # موسيقى داكنة: درون + باد يتنفس + نبض خفيف
    m = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in [(55, .5, 0), (110, .35, 1), (164.8, .18, 2), (220, .1, 3)])
    m *= .6 + .4 * np.sin(2 * np.pi * .12 * t)
    pad = sum(np.sin(2 * np.pi * f * t) for f in (261.6, 311.1, 392)) * (.5 + .5 * np.sin(2 * np.pi * .07 * t)) * .12
    beat = np.zeros(N)
    for b in np.arange(.4, T, 1.05):
        i = int(b * SR); L = int(.25 * SR); k = np.arange(min(L, N - i)) / SR
        beat[i:i + len(k)] += np.sin(2 * np.pi * (60 - 30 * k / .25) * k) * np.exp(-k * 18)
    mus = (m * .5 + pad + beat * .6) * .09
    ps, pe = E['pause']; fl = E['flash']
    sfx = np.zeros(N)
    def add(at, x, g):
        i = int(at * SR); x = x[:max(0, N - i)]; sfx[i:i + len(x)] += x * g
    # سكتة: الموسيقى تنخفض، صوت "رايزر" يتصاعد حتى الوميض
    duck = np.ones(N); i0, i1 = int(ps * SR), int((pe + .25) * SR); duck[i0:i1] = .45
    L = int((fl - ps) * SR)
    if L > 0:
        r = lowpass(noise(L, 1), 1800) * np.linspace(0, 1, L) ** 2; add(ps, r, .5)
    # انطفاء الكاميرا: طقة بروجكتر + ووش + بوم
    add(fl, noise(int(.012 * SR), 2) * env(int(.012 * SR), .001, .008), .9)
    add(fl + .05, noise(int(.01 * SR), 3) * env(int(.01 * SR), .001, .007), .6)
    L = int(.4 * SR); k = np.arange(L) / SR
    add(fl - .05, lowpass(noise(L, 4), 3000) * np.sin(np.pi * k / .4) ** 2, .45)
    L = int(.9 * SR); k = np.arange(L) / SR
    add(pe, np.sin(2 * np.pi * (70 - 35 * k) * k) * np.exp(-k * 4.5), .8)
    # ووش خفيف عند كل قطع
    for c in E['cuts'][1:]:
        L = int(.3 * SR); k = np.arange(L) / SR; add(c - .12, lowpass(noise(L, int(c * 10)), 2500) * np.sin(np.pi * k / .3) ** 2, .12)
    a = v * 1.0 + mus * duck + sfx
    a /= max(1, np.abs(a).max() / .97); wr(out, a); print('mixed', out, round(T, 2))

if __name__ == '__main__':
    if sys.argv[1] == 'shift': shift(sys.argv[2], float(sys.argv[3]))
    else: mix(sys.argv[2], sys.argv[3], sys.argv[4])
