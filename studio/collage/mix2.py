# real library score + real cinematic SFX.  python3 mix2.py out.wav dur voice.wav events.json   (events.music = "file prefix", music_at = start second in the track)
import sys, json, glob, os, subprocess, numpy as np, wave
from scipy.ndimage import uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sr = 44100; out, dur, vf, ev = sys.argv[1], float(sys.argv[2]), sys.argv[3], json.load(open(sys.argv[4])); N = int(sr * dur)
def rd(p, ss=0, t=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), *(['-t', str(t)] if t else []), '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).T.astype(float)
def fx(i, peak=1.0):  # trimmed so its loudest instant is known
    x = rd(glob.glob(f'{H}/music/sfx/{i}.*')[0]); x /= np.abs(x).max(); e = uniform_filter1d(np.abs(x).max(0), 400); return x * peak, int(np.argmax(e > .6 * e.max()))
sfx = np.zeros((2, N))
def put(s, f, g, align=True):
    x, pk = f; i = int(s * sr) - (pk if align else 0); x = x[:, max(0, -i):]; i = max(0, i); n = min(N - i, x.shape[1])
    if n > 0: sfx[:, i:i + n] += g * x[:, :n]
W = [fx(i) for i in (1492, 1461, 1471, 1490, 1468)]; big, drum, heart, trailer, rise, shut, glass, bell = (fx(i) for i in (788, 563, 498, 2908, 790, 1438, 172, 619))
for k, s in enumerate(ev['whoosh']): put(s, W[k % 5], .3)
st = ev.get('sting', []); near = lambda s: any(abs(s - q) < .3 for q in st)
for k, s in enumerate(ev['boom']): put(s, big if near(s) else (trailer if s < .1 else drum), .62 if near(s) else .5)
for s in ev['riser']: put(s, rise, .3)
for s in ev['shutter']: put(s, shut, .34)
for s in ev.get('bell', []): put(s, bell, .6)
for s in ev.get('glass', []): put(s, glass, .5)
for s in ev.get('heart', []): put(s, heart, .5)
v = rd(vf).mean(0); voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]; voice /= np.abs(voice).max(); env = uniform_filter1d(np.abs(voice), int(.25 * sr)); talk = uniform_filter1d(np.clip(env / .04, 0, 1), int(.3 * sr))
m = rd(glob.glob(f"{H}/music/{ev['music']}*")[0], ev.get('music_at', 0), dur + 1)[:, :N]; m = np.pad(m, ((0, 0), (0, N - m.shape[1])))
r = lambda x: np.sqrt((x ** 2).mean()); vr = np.sqrt((voice[env > .03] ** 2).mean()); lv = np.sqrt(uniform_filter1d((m ** 2).mean(0), 4 * sr)) + 1e-5; m = m / lv ** .6; m *= vr / r(m)  # gentle levelling, keeps the build
g = 10 ** ((-6 + ev.get('music_db', 0) - 6.5 * talk) / 20); t = np.arange(N) / sr
for a, z in ev.get('drop', []): 
    if z < dur - 1: g *= 1 - .8 * uniform_filter1d(((t > a) & (t < z)).astype(float), int(.12 * sr))
g *= np.clip(t / .25, .35, 1) * np.clip((dur - t) / 2.0, 0, 1) ** .7
bed = m * g; mix = voice * .95 + bed + sfx * (1 - .3 * talk) * .75 * np.clip((dur - t) / .5, 0, 1); mix = np.tanh(mix * 1.02); mix /= np.abs(mix).max() / .92
db = lambda x: round(20 * np.log10(r(x) + 1e-9), 1); print('voice', db(voice[env > .03]), 'music', db(bed), 'sfx', db(sfx))
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix.T * 32767).astype(np.int16).tobytes())
