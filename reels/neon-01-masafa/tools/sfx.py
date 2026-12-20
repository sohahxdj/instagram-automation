# بناء صوت تصميم نوع 4: موسيقى خفيفة بإيقاع + مؤثرات على كل قطع (whoosh/pop/ding/send) + الصوت (اختياري)
# python3 sfx.py out.wav seconds events.json [voice.wav]
# كل الأصوات مولدة بالكامل (بدون حقوق)
import numpy as np, wave, sys, json, subprocess
sr = 44100
out, dur, evf = sys.argv[1], float(sys.argv[2]), sys.argv[3]
voice = sys.argv[4] if len(sys.argv) > 4 else None
N = int(sr * dur); t = np.arange(N) / sr
rng = np.random.default_rng(7)
f = lambda n: 440 * 2 ** ((n - 69) / 12)

# ---------- music bed (95 bpm, soft pluck + sub + light beat)
bpm = 95; beat = 60 / bpm
mus = np.zeros(N)
prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
def add(arr, start, sig):
    i = int(start * sr)
    if i >= len(arr): return
    j = min(len(arr), i + len(sig)); arr[i:j] += sig[:j - i]
for b in range(int(dur / (4 * beat)) + 2):
    ch = prog[b % 4]; t0 = b * 4 * beat
    for k in range(8):  # eighth-note pluck arpeggio
        n = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[0] + 12, ch[1], ch[2] + 12][k] + 12
        L = int(sr * .9); tt = np.arange(L) / sr; env = np.exp(-tt * 6) * np.minimum(tt / .004, 1)
        add(mus, t0 + k * beat / 2, .06 * env * (np.sin(2 * np.pi * f(n) * tt) + .35 * np.sin(4 * np.pi * f(n) * tt)))
    L = int(sr * 4 * beat); tt = np.arange(L) / sr
    add(mus, t0, .05 * np.minimum(tt / .05, 1) * np.exp(-tt * .6) * np.sin(2 * np.pi * f(ch[0] - 24) * tt))
    for k in range(4):  # soft kick on beats, shaker on off-beats
        L = int(sr * .25); tt = np.arange(L) / sr
        add(mus, t0 + k * beat, .22 * np.exp(-tt * 18) * np.sin(2 * np.pi * (55 + 90 * np.exp(-tt * 40)) * tt))
        L = int(sr * .06); tt = np.arange(L) / sr
        add(mus, t0 + k * beat + beat / 2, .03 * np.exp(-tt * 60) * rng.standard_normal(L))
import os
if os.environ.get('BED') == 'pulse':  # dark electronic pulse (type 7)
    mus = np.zeros(N); bpm = 100; beat = 60 / bpm; roots = [45, 45, 41, 43]
    for b in range(int(dur / (4 * beat)) + 2):
        r = roots[b % 4]; t0 = b * 4 * beat
        for k in range(8):
            L = int(sr * beat / 2); tt = np.arange(L) / sr; env = np.exp(-tt * 9)
            ph = 2 * np.pi * f(r - 12) * tt
            add(mus, t0 + k * beat / 2, .16 * env * (np.sin(ph) + .3 * np.sin(2 * ph) + .12 * np.sin(3 * ph)))
        for k in range(4):
            L = int(sr * .3); tt = np.arange(L) / sr
            add(mus, t0 + k * beat, .3 * np.exp(-tt * 14) * np.sin(2 * np.pi * (45 + 110 * np.exp(-tt * 35)) * tt))
        L = int(sr * 4 * beat); tt = np.arange(L) / sr
        pad = sum(np.sin(2 * np.pi * f(n) * tt) for n in (r + 12, r + 15, r + 19))
        add(mus, t0, .018 * np.sin(np.pi * tt / tt[-1]) * pad)
if os.environ.get('MUS') == 'drama':  # cinematic minor: strings pad + piano + cello + soft timpani
    mus = np.zeros(N); bpm = 92 if os.environ.get('EPIC') else 72; beat = 60 / bpm; bar = 4 * beat
    prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
    for b in range(int(dur / bar) + 2):
        ch = prog[b % 4]; t0 = b * bar; L = int(sr * (bar + 1.5)); tt = np.arange(L) / sr
        env = np.minimum(tt / 1.2, 1) * np.minimum(np.maximum(bar + 1.5 - tt, 0) / 1.5, 1)
        pad = sum(np.sin(2 * np.pi * f(n) * (1 + d) * tt + d * 50) * (1 + .15 * np.sin(2 * np.pi * 5 * tt)) * .5
                  for n in ch for d in (-.003, .003))
        add(mus, t0, (.034 if os.environ.get('STRONG') else .022) * env * pad)
        cel = np.sin(2 * np.pi * f(ch[0] - 24) * tt) + .4 * np.sin(4 * np.pi * f(ch[0] - 24) * tt)
        add(mus, t0, .07 * env * cel)
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24 - 12]
        for k in range(4):
            n = arp[k]; Lp = int(sr * 2.2); tp = np.arange(Lp) / sr
            e = np.exp(-tp * 2.6) * np.minimum(tp / .006, 1)
            add(mus, t0 + k * beat, .07 * e * (np.sin(2 * np.pi * f(n) * tp) + .35 * np.sin(4 * np.pi * f(n) * tp) + .12 * np.sin(6 * np.pi * f(n) * tp)))
        if os.environ.get('EPIC'):  # driving pulse: kick each beat + 8th bass ostinato
            for k in range(4):
                Lk = int(sr * .35); tk = np.arange(Lk) / sr
                add(mus, t0 + k * beat, .32 * np.exp(-tk * 11) * np.sin(2 * np.pi * (44 + 120 * np.exp(-tk * 30)) * tk))
            for k in range(8):
                Lb = int(sr * beat / 2); tb = np.arange(Lb) / sr
                add(mus, t0 + k * beat / 2, .09 * np.minimum(tb / .005, 1) * np.exp(-tb * 7) * np.sin(2 * np.pi * f(ch[0] - 12) * tb))
        if b % (1 if os.environ.get('STRONG') else 2) == 0:
            Lt = int(sr * 1.4); tq = np.arange(Lt) / sr
            add(mus, t0, .16 * np.exp(-tq * 3) * np.sin(2 * np.pi * np.cumsum(55 + 25 * np.exp(-tq * 8)) / sr))
if os.environ.get('MUS') == 'ambient':  # downtempo underscore: muffled synth bass pulses, soft e-piano, subtle beat
    mus = np.zeros(N); bpm = 82; beat = 60 / bpm; bar = 4 * beat
    prog = [[50, 53, 57, 60], [46, 50, 53, 57], [53, 57, 60, 64], [48, 52, 55, 59]]  # Dm7 Bbmaj7 F Cmaj7
    for b in range(int(dur / bar) + 2):
        ch = prog[b % 4]; t0 = b * bar
        for k in range(8):  # muffled bass 8ths
            L = int(sr * beat / 2); tt = np.arange(L) / sr; env = np.minimum(tt / .01, 1) * np.exp(-tt * 6)
            add(mus, t0 + k * beat / 2, .11 * env * np.sin(2 * np.pi * f(ch[0] - 12) * tt))
        for k in (0, 2.5):  # e-piano chord stabs
            L = int(sr * 2.4); tt = np.arange(L) / sr; env = np.minimum(tt / .008, 1) * np.exp(-tt * 1.6) * (1 + .12 * np.sin(2 * np.pi * 4.5 * tt))
            add(mus, t0 + k * beat, .028 * env * sum(np.sin(2 * np.pi * f(n) * tt) + .25 * np.sin(2 * np.pi * f(n) * 4.01 * tt) * np.exp(-tt * 5) for n in ch))
        for k in range(4):  # soft kick + rim
            L = int(sr * .3); tt = np.arange(L) / sr
            if k in (0, 2): add(mus, t0 + k * beat, .18 * np.exp(-tt * 16) * np.sin(2 * np.pi * (48 + 80 * np.exp(-tt * 40)) * tt))
            else:
                L2 = int(sr * .08); t2 = np.arange(L2) / sr; add(mus, t0 + k * beat, .05 * np.exp(-t2 * 70) * np.sin(2 * np.pi * 1650 * t2))
        L = int(sr * (bar + 1)); tt = np.arange(L) / sr; env = np.minimum(tt / 1.5, 1) * np.minimum(np.maximum(bar + 1 - tt, 0), 1)
        add(mus, t0, .012 * env * sum(np.sin(2 * np.pi * f(n + 12) * tt) for n in ch[1:]))
mus *= np.minimum(t / 1.0, 1) * np.minimum((dur - t) / 2.0, 1)

# ---------- sfx
def whoosh():
    L = int(sr * .38); tt = np.arange(L) / sr; n = rng.standard_normal(L)
    y = np.zeros(L); a = 0.0
    for i in range(L):  # sweeping one-pole lowpass
        c = .02 + .5 * np.sin(np.pi * tt[i] / tt[-1]) ** 2; a += c * (n[i] - a); y[i] = a
    return .55 * y * np.sin(np.pi * tt / tt[-1]) ** 1.5
def pop():
    L = int(sr * .09); tt = np.arange(L) / sr
    return .45 * np.exp(-tt * 45) * np.sin(2 * np.pi * np.cumsum(300 + 700 * np.exp(-tt * 60)) / sr)
def ding():
    L = int(sr * .9); tt = np.arange(L) / sr; e = np.exp(-tt * 5)
    return .22 * e * (np.sin(2 * np.pi * 1318.5 * tt) + .6 * np.sin(2 * np.pi * 1975.5 * tt) + .3 * np.sin(2 * np.pi * 2637 * tt))
def send():
    L = int(sr * .14); tt = np.arange(L) / sr
    return .3 * np.exp(-tt * 20) * np.sin(2 * np.pi * np.cumsum(500 + 1400 * tt / tt[-1]) / sr)
def boom():
    L = int(sr * 1.2); tt = np.arange(L) / sr
    return .7 * np.exp(-tt * 3.5) * np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-tt * 9)) / sr) + .15 * np.exp(-tt * 30) * rng.standard_normal(L)
def hit():
    L = int(sr * .35); tt = np.arange(L) / sr
    return .55 * np.exp(-tt * 12) * np.sin(2 * np.pi * np.cumsum(60 + 160 * np.exp(-tt * 40)) / sr) + .12 * np.exp(-tt * 50) * rng.standard_normal(L)
def glitch():
    L = int(sr * .22); y = rng.standard_normal(L) * .25
    y *= (np.floor(np.arange(L) / 400) % 2); return y * np.sign(np.sin(2 * np.pi * 180 * np.arange(L) / sr))
def shutter():
    L = int(sr * .12); tt = np.arange(L) / sr; n = rng.standard_normal(L)
    return .4 * (np.exp(-tt * 80) + .6 * np.exp(-np.maximum(tt - .05, 0) * 90) * (tt > .05)) * n
def riser():
    L = int(sr * 2.2); tt = np.arange(L) / sr; e = (tt / tt[-1]) ** 2
    return .3 * e * (np.sin(2 * np.pi * np.cumsum(200 + 1400 * e) / sr) * .5 + rng.standard_normal(L) * .5)
def drop():
    L = int(sr * 1.8); tt = np.arange(L) / sr
    return .9 * np.exp(-tt * 2.2) * np.sin(2 * np.pi * np.cumsum(32 + 90 * np.exp(-tt * 6)) / sr)
S = {'boom': boom(), 'hit': hit(), 'glitch': glitch(), 'shutter': shutter(), 'riser': riser(), 'drop': drop(), 'whoosh': whoosh(), 'pop': pop(), 'ding': ding(), 'send': send()}
if os.environ.get('BED') == 'pulse':  # clean tonal versions: no hiss/crackle
    def sweep(L, f0, f1, a, att=.15):
        tt = np.arange(int(sr * L)) / sr; fr = f0 + (f1 - f0) * (tt / tt[-1]) ** 1.5
        env = np.minimum(tt / att, 1) * np.exp(-np.maximum(tt - att, 0) * 7)
        return a * env * np.sin(2 * np.pi * np.cumsum(fr) / sr)
    def thump(a, f0=48, d=6):
        tt = np.arange(int(sr * .7)) / sr
        return a * np.exp(-tt * d) * np.sin(2 * np.pi * np.cumsum(f0 + 60 * np.exp(-tt * 25)) / sr) * np.minimum(tt / .004, 1)
    hb = thump(.35, 50, 14); hb[int(sr * .22):] += thump(.25, 46, 14)[:len(hb) - int(sr * .22)]
    S['heart'] = hb
    S['zap'] = sweep(.32, 1900, 70, .3, .004)
    def bandnoise(L, lo, hi):
        n = rng.standard_normal(int(sr * L)); F = np.fft.rfft(n); fr = np.fft.rfftfreq(len(n), 1 / sr)
        F[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(F, len(n)); return y / np.max(np.abs(y))
    tt = np.arange(int(sr * .65)) / sr
    S['static'] = .55 * bandnoise(.65, 1200, 9000) * (.55 + .45 * tt / tt[-1]) * (1 + .25 * np.sin(2 * np.pi * 31 * tt)) * np.minimum(tt / .03, 1)
    tt = np.arange(int(sr * .95)) / sr
    S['hisstail'] = .035 * bandnoise(.95, 2500, 9000) * np.power(10, -tt * 15 / 20)
    tt = np.arange(int(sr * .14)) / sr
    S['glitchn'] = .22 * bandnoise(.14, 3000, 11000) * (np.floor(tt * 90) % 2) * np.exp(-tt * 8)
    po = thump(1.0, 38, 3.0); z = sweep(.45, 2400, 55, .45, .003); po[:len(z)] += z
    ck = np.zeros(int(sr * .02)); ck[:30] = .9; ck[30:60] = -.6; po[:len(ck)] += ck
    S['poweroff'] = po
    tt = np.arange(int(sr * .5)) / sr  # 1: old TV: high whine + pop
    S['off1'] = .18 * np.sin(2 * np.pi * 7800 * tt) * np.exp(-tt * 9) + np.concatenate([[.8, -.7, .5, -.3], np.zeros(len(tt) - 4)]) + thump(.5, 70, 22)[:len(tt)]
    tt = np.arange(int(sr * 2.2)) / sr  # 2: cinematic braam boom with long tail
    S['off2'] = (.8 * np.exp(-tt * 1.6) * (np.sin(2 * np.pi * 41 * tt) + .5 * np.sin(2 * np.pi * 82.4 * tt) + .25 * np.sign(np.sin(2 * np.pi * 41.3 * tt)) * np.exp(-tt * 4))) * np.minimum(tt / .01, 1)
    tt = np.arange(int(sr * .35)) / sr  # 3: electric buzz then cut
    S['off3'] = .35 * np.sign(np.sin(2 * np.pi * 100 * tt)) * (1 + .5 * np.sin(2 * np.pi * 7 * tt)) * np.minimum(tt / .01, 1) * (tt < .3) + np.concatenate([np.zeros(int(sr * .3)), thump(.6, 55, 16)])[:len(tt)]
    tt = np.arange(int(sr * .6)) / sr  # 4: digital glitch shutdown (stutter + falling)
    g = bandnoise(.6, 800, 9000) * (np.floor(tt * 40) % 2) * np.exp(-tt * 3) * .3 + .3 * np.sin(2 * np.pi * np.cumsum(1200 * np.exp(-tt * 6) + 40) / sr) * np.exp(-tt * 3)
    S['off4'] = np.round(g * 8) / 8
    tt = np.arange(int(sr * .7)) / sr  # 5: device power-down whoop + sub drop
    S['off5'] = .4 * np.sin(2 * np.pi * np.cumsum(900 * np.exp(-tt * 4.5) + 30) / sr) * np.exp(-tt * 2.5) + thump(.7, 36, 3)[:len(tt)]
    S['swoosh'] = sweep(.5, 500, 1400, .12, .35)
    S.update({'whoosh': sweep(.45, 700, 160, .18), 'boom': thump(.5, 40, 3.5), 'hit': thump(.32), 'glitch': sweep(.12, 1200, 900, .05, .01),
              'shutter': sweep(.1, 2200, 1800, .08, .005), 'riser': sweep(2.2, 180, 900, .14, 2.0), 'drop': thump(.6, 34, 2.4)})
fx = np.zeros(N)
for at, kind in json.load(open(evf)):
    sig = S.get(kind, S['pop'])
    add(fx, max(0, at - (.12 if kind == 'whoosh' else len(sig) / sr if kind == 'riser' else 0)), sig)

if os.environ.get('MUTE'):
    a, b = map(float, os.environ['MUTE'].split(',')); g = np.ones(N)
    i, j = int(a * sr), int(b * sr); g[i:j] = 0; r = int(.25 * sr); g[j:j + r] = np.linspace(0, 1, len(g[j:j + r]))
    mus = mus * g
mix = fx * (.55 if os.environ.get('BED') == 'pulse' else .8)
if voice:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voice, '-af', 'loudnorm=I=-14:TP=-1.5', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.int16).astype(float) / 32768
    vv = np.zeros(N); vv[:min(N, len(v))] = v[:N]
    # duck music under voice
    env = np.convolve(np.abs(vv), np.ones(2205) / 2205, 'same'); duck = 1 - (.3 if os.environ.get('MUS') == 'drama' else .55) * np.clip(env * 12, 0, 1)
    mix += vv + mus * (float(os.environ.get('MUSG', .55))) * duck
else:
    mix += mus * 1.0
mix = mix / max(1e-6, np.max(np.abs(mix))) * .92
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('ok', out, dur)
