"""Kids' 2D cartoon engine (lake + forest, rabbit + frog), 1080x1920@30.
Needs: pycairo, edge-tts, numpy, Pillow(raqm), ffmpeg.   From studio/:
  VID=../reels/x python3 kids_cartoon.py voice|audio|still OUT.png|part A B|build"""
import os, sys, json, math, random, subprocess, asyncio, wave
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
VID = os.environ["VID"]; SP = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SP)
SEGS = SP["SEGS"]; W, H, FPS, SR = 1080, 1920, 30, 48000
TMP = os.environ.get("KTMP", f"{VID}/tmp"); os.makedirs(TMP, exist_ok=True)
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/BalooBhaijaan2.ttf")
OUT = (43, 30, 38); PI = math.pi

# ---------- audio ----------
def pcm(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32) / 32768
def wav(p, x):
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def voice():
    import ssl, edge_tts, edge_tts.communicate as C
    ca = "/root/.ccr/ca-bundle.crt"
    if os.path.exists(ca): C.SSL_CTX = ssl.create_default_context(cafile=ca)
    async def one(i, s):
        v, r, p = SP["VOICES"][s[1]]
        for k in range(4):
            try: await asyncio.wait_for(edge_tts.Communicate(s[2], v, rate=r, pitch=p, proxy=os.environ.get("HTTPS_PROXY")).save(f"{TMP}/s{i}.mp3"), 30); return
            except Exception as e:
                if k == 3: raise
                await asyncio.sleep(1 + k)
    async def go(): await asyncio.gather(*[one(i, s) for i, s in enumerate(SEGS)])
    asyncio.run(go())
    out, tl, t = [], [], 0.0
    for i, s in enumerate(SEGS):
        x = pcm(f"{TMP}/s{i}.mp3"); ix = np.nonzero(np.abs(x) > 0.012)[0]; x = x[max(0, ix[0] - 1400):ix[-1] + 2500]
        x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)) + 1e-6) * 0.16
        pre = 0.25; n = math.ceil((pre + len(x) / SR + s[4]) * FPS) * SR // FPS
        y = np.zeros(n, np.float32); a = int(pre * SR); y[a:a + len(x)] = x; out.append(y)
        tl.append(dict(id=s[0], who=s[1], t0=t, t1=t + n / SR, v0=t + pre, v1=t + pre + len(x) / SR)); t += n / SR
    v = np.concatenate(out); wav(f"{TMP}/voice.wav", v); hop = SR // FPS
    env = np.array([np.sqrt(np.mean(v[k * hop:(k + 1) * hop] ** 2)) for k in range(len(v) // hop)])
    json.dump(dict(tl=tl, env=[round(float(min(1, e / 0.2)), 3) for e in env], dur=t), open(f"{TMP}/tl.json", "w"))
    print("dur", round(t, 2), [(q["id"], round(q["t0"], 1)) for q in tl])
def note(f, d, kind="pluck"):
    t = np.arange(int(d * SR)) / SR
    if kind == "bell": return (np.sin(2*PI*f*t) + .4*np.sin(2*PI*f*2.76*t)*np.exp(-9*t) + .25*np.sin(2*PI*f*2*t)) * np.exp(-4.5*t)
    if kind == "bass": return (np.sin(2*PI*f*t) + .3*np.sin(4*PI*f*t)) * np.exp(-5*t) * np.minimum(1, t*200)
    return sum(np.sin(2*PI*f*k*t) * np.exp(-(5+3*k)*t) / k for k in (1, 2, 3, 4)) * np.minimum(1, t*400)
def audio():
    T = json.load(open(f"{TMP}/tl.json")); N = int(T["dur"] * SR); m = np.zeros(N + SR * 3); fx = np.zeros(N + SR * 3)
    def add(b, t, x, g):
        a = int(t * SR)
        if 0 <= a < N: x = x[:len(b) - a]; b[a:a + len(x)] += x * g
    mf = lambda n: 440 * 2 ** ((n - 69) / 12); seg = {q["id"]: q for q in T["tl"]}
    beat = 60 / 112; bars = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])]
    tune = [[76, 79, 84, 79], [76, 72, 76, 0], [77, 81, 84, 81], [79, 77, 74, 0], [76, 76, 79, 84], [81, 79, 76, 0], [77, 76, 74, 77], [79, 83, 79, 0]]
    k = 0
    while k * 4 * beat < T["dur"]:
        b, ch = bars[k % 4]; t0 = k * 4 * beat
        slow = seg["lie"]["t0"] - .3 < t0 + beat < seg["sorry"]["t1"]
        for j in range(4):
            add(m, t0 + j * beat, note(mf(b if j % 2 == 0 else b + 7), .5, "bass"), .30)
            if not slow:
                for q, n in enumerate(ch): add(m, t0 + (j + .5) * beat + q * .012, note(mf(n), .4), .13)
            n = tune[k % 8][j]
            if n and not (slow and j % 2): add(m, t0 + j * beat, note(mf(n - (12 if slow else 0)), .9, "bell"), .16)
        k += 1
    m = m[:N]; m[-int(1.0 * SR):] *= np.linspace(1, 0, int(1.0 * SR))
    sweep = lambda a, b, d: np.sin(2 * PI * np.cumsum(np.linspace(a, b, int(d * SR))) / SR) * np.sin(np.linspace(0, PI, int(d * SR)))
    rng = np.random.default_rng(1)
    def crunch():
        d = int(.13 * SR); x = rng.normal(size=d) * np.exp(-np.arange(d) / SR * 30); return x * (rng.random(d) > .6)
    for h in range(3): add(fx, seg["intro"]["t0"] + .05 + h * HOP, sweep(260, 620, .22), .22)
    add(fx, seg["title"]["t0"] + .05, sweep(300, 900, .3), .25)
    add(fx, seg["find"]["t0"] + 1.0, sweep(700, 1300, .25), .2)
    for b in range(5): add(fx, bite_t(seg["eat"], b), crunch(), .5)
    for h in range(2): add(fx, seg["ask"]["t0"] + h * HOP * .7, sweep(170, 420, .2), .3)
    add(fx, seg["lie"]["t0"] + .02, sweep(800, 300, .3), .16)
    for q, n in enumerate([84, 88, 91, 96]): add(fx, seg["forgive"]["t0"] + .05 + q * .08, note(mf(n), .8, "bell"), .2); add(fx, seg["happy"]["t0"] + .05 + q * .08, note(mf(n), .8, "bell"), .2)
    v = pcm(f"{TMP}/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
    e = np.convolve(np.abs(v), np.ones(9600) / 9600, "same"); duck = 1 - .55 * np.clip(e / .05, 0, 1)
    wav(f"{TMP}/mix0.wav", v + m * .42 * duck + fx[:N] * .6)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{TMP}/mix0.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), f"{TMP}/mix.wav"], check=True)

# ---------- drawing primitives ----------
def col(c, rgb, a=1): c.set_source_rgba(rgb[0]/255, rgb[1]/255, rgb[2]/255, a)
def ell(c, x, y, rx, ry, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2*PI); c.restore()
def fs(c, rgb, lw=8, shade=True):
    x0, y0, x1, y1 = c.path_extents()
    if shade:
        g = cairo.LinearGradient(0, y0, 0, y1); d = [v * .84 for v in rgb]
        for p, q in ((0, [min(255, v * 1.05) for v in rgb]), (.55, rgb), (1, d)): g.add_color_stop_rgb(p, *[v/255 for v in q])
        c.set_source(g)
    else: col(c, rgb)
    c.fill_preserve(); col(c, OUT); c.set_line_width(lw); c.stroke()
def fill(c, rgb, a=1): col(c, rgb, a); c.fill()
def line(c, pts, lw, rgb=OUT):
    c.set_line_cap(1); c.set_line_join(1); c.move_to(*pts[0])
    if len(pts) == 4: c.curve_to(*pts[1], *pts[2], *pts[3])
    elif len(pts) == 3: c.curve_to(*pts[1], *pts[1], *pts[2])
    else: c.line_to(*pts[1])
    col(c, rgb); c.set_line_width(lw); c.stroke()
def limb(c, a, b, d, w, rgb):
    line(c, [a, b, d], w + 16); line(c, [a, b, d], w, rgb)
def heart(c, x, y, r, a=1):
    c.move_to(x, y + r*.9); c.curve_to(x - r*1.6, y - r*.2, x - r*.7, y - r*1.4, x, y - r*.5); c.curve_to(x + r*.7, y - r*1.4, x + r*1.6, y - r*.2, x, y + r*.9); c.close_path(); fill(c, (240, 70, 95), a)
def star(c, x, y, r, rot, rgb, a=1):
    for k in range(10):
        q = r if k % 2 == 0 else r*.45; an = rot + k*PI/5 - PI/2; (c.move_to if k == 0 else c.line_to)(x + q*math.cos(an), y + q*math.sin(an))
    c.close_path(); fill(c, rgb, a)
ease = lambda x: (lambda u: u*u*(3 - 2*u))(max(0, min(1, x)))

# ---------- background ----------
def bush(c, x, y, w, h, rgb, seed):
    R = random.Random(seed)
    for lay, (dy, k) in enumerate(((0, .80), (.16, .93), (.36, 1.08))):
        q = [min(255, v*k) for v in rgb]; n = max(6, int(w/70))
        for j in range(n + 1):
            u = j/n*2 - 1; top = y - h*(1 - dy)*math.sqrt(max(0, 1 - u*u*.85)); r = h*.2*(.8 + .5*R.random())
            ell(c, x + u*w/2*(1 - dy*.35), top + r*.6, r*1.15, r); 
        c.new_sub_path(); fill(c, q)
        c.save(); c.translate(x, y); c.scale(w/2*(1 - dy*.35), h*(1 - dy)*.93); c.arc(0, 0, 1, PI, 2*PI); c.restore(); c.close_path(); fill(c, q)
def flower(c, x, y, r, rgb):
    line(c, [(x, y), (x + 2, y + r*3)], r*.35, (60, 140, 50))
    for k in range(5): ell(c, x + r*.85*math.cos(k*2*PI/5 - .3), y + r*.85*math.sin(k*2*PI/5 - .3), r*.62, r*.62)
    fill(c, rgb); ell(c, x, y, r*.5, r*.5); fill(c, (255, 214, 70))
BS = 1.5; _bg = None
def background():
    global _bg
    if _bg: return _bg
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(1500*BS), int(2100*BS)); c = cairo.Context(s); c.scale(BS, BS); c.translate(210, 90)
    g = cairo.LinearGradient(0, -90, 0, 900); g.add_color_stop_rgb(0, .36, .78, .97); g.add_color_stop_rgb(1, .84, .97, 1); c.set_source(g); c.paint()
    ell(c, 890, 190, 170, 170); fill(c, (255, 244, 170), .35); ell(c, 890, 190, 105, 105); fill(c, (255, 222, 80))
    c.move_to(-300, 830); c.curve_to(0, 610, 300, 640, 560, 770); c.curve_to(800, 610, 1100, 610, 1400, 800); c.line_to(1400, 1100); c.line_to(-300, 1100); fill(c, (150, 215, 130))
    for tx, th in ((40, 470), (1010, 430)):
        c.move_to(tx - 34, 1000); c.curve_to(tx - 20, 850, tx - 22, 760, tx - 60, 1000 - th); c.line_to(tx + 40, 1000 - th); c.curve_to(tx + 14, 760, tx + 26, 850, tx + 44, 1000); fill(c, (140, 94, 62))
        for k in range(6): ell(c, tx - 175 + k*70, 1000 - th + 105, 62, 48 + 14*(k % 2))
        fill(c, (56, 142, 60)); bush(c, tx, 1000 - th + 110, 470, 300, (70, 172, 72), tx)
        for k in range(5): ell(c, tx - 140 + k*70, 1000 - th + 100, 52, 36)
        fill(c, (75.6, 185.8, 77.8))
    for q in ((-80, 1010, 520, 250, 1), (330, 1010, 430, 190, 2), (720, 1010, 460, 210, 3), (1150, 1010, 520, 270, 4)): bush(c, *q[:4], (52, 158, 70), q[4])
    c.rectangle(-300, 985, 1800, 75); fill(c, (122, 200, 72))
    c.move_to(-300, 1040); [c.curve_to(x + 30, 1030, x + 70, 1058, x + 100, 1040) for x in range(-300, 1400, 100)]; c.line_to(1400, 1110); c.line_to(-300, 1110); fill(c, (224, 142, 86))
    for x in range(-280, 1400, 105): line(c, [(x, 1050), (x + 24, 1070), (x + 14, 1100)], 5, (186, 108, 62))
    g = cairo.LinearGradient(0, 1090, 0, 1420); g.add_color_stop_rgb(0, .16, .80, .82); g.add_color_stop_rgb(1, .05, .62, .78); c.rectangle(-300, 1090, 1800, 400); c.set_source(g); c.fill()
    for x, y, r in ((170, 1200, 80), (900, 1180, 66), (640, 1250, 60)): ell(c, x, y + 6, r, r*.3); fill(c, (20, 120, 110)); ell(c, x, y, r, r*.3); fill(c, (96, 180, 70)); line(c, [(x, y), (x + r*.8, y - r*.1)], 5, (60, 140, 60))
    c.move_to(-300, 1345); c.curve_to(100, 1270, 500, 1330, 760, 1300); c.curve_to(1000, 1275, 1200, 1330, 1400, 1300); c.line_to(1400, 2100); c.line_to(-300, 2100); c.close_path()
    g = cairo.LinearGradient(0, 1300, 0, 1900); g.add_color_stop_rgb(0, .55, .85, .32); g.add_color_stop_rgb(1, .28, .66, .26); c.set_source(g); c.fill_preserve(); col(c, (62, 140, 56)); c.set_line_width(7); c.stroke()
    R = random.Random(5)
    for _ in range(60):
        x, y = R.uniform(-200, 1280), R.uniform(1390, 1980)
        for d in (-10, 0, 10): line(c, [(x, y), (x + d*1.4, y - R.uniform(18, 32))], 5, (70, 160, 62))
    for x, y, r, q in ((70, 1410, 17, 0), (1010, 1420, 18, 1), (150, 1730, 22, 1), (930, 1740, 22, 0), (520, 1800, 20, 2), (-80, 1560, 20, 2), (1170, 1580, 20, 2)): flower(c, x, y, r, [(255, 112, 120), (255, 255, 255), (190, 130, 240)][q])
    _bg = s; return s
def scene_bg(c, t):
    c.save(); c.translate(-210, -90); c.scale(1/BS, 1/BS); c.set_source_surface(background(), 0, 0); c.paint(); c.restore()
    for k, (x, y, s) in enumerate(((150, 330, 1.0), (760, 480, .75), (420, 130, .6))):
        x = (x + t*14*(1 + k*.4) + 300) % 1700 - 300
        for dx, dy, r in ((-70, 10, 46), (0, -18, 66), (75, 8, 50), (0, 20, 60)): ell(c, x + dx*s, y + dy*s, r*s*1.15, r*s*.85)
        fill(c, (255, 255, 255), .93)
    for k in range(9):
        x = (k*167 + 40*math.sin(t*.9 + k)) % 1300 - 110; y = 1125 + (k*53) % 150; a = .3 + .3*math.sin(t*2 + k*1.7); line(c, [(x, y), (x + 35, y - 7), (x + 80, y)], 5, (int(190 + 60*a), 250, 250))
    for k in range(2):   # butterflies
        x = 540 + 430*math.sin(t*.5 + k*2.6); y = 900 + 70*math.sin(t*1.3 + k) - k*130; f = .35 + .65*abs(math.sin(t*13 + k))
        for d in (-1, 1): ell(c, x + d*13*f, y - 6, 14*f, 17); ell(c, x + d*10*f, y + 13, 9*f, 11)
        fill(c, [(255, 150, 60), (235, 110, 200)][k]); line(c, [(x, y - 14), (x, y + 18)], 5)

# ---------- characters (feet at 0,0) ----------
def eye(c, x, y, rx, ry, look, blink, mood, side):
    if mood == "happy" or blink > .75:
        up = 1 if mood == "happy" else -.5; line(c, [(x - rx, y + 8*up), (x, y - ry*.75*up), (x + rx, y + 8*up)], 9); return
    c.save(); ell(c, x, y, rx, ry); c.clip_preserve(); fill(c, (255, 255, 255))
    px, py = x + look[0]*rx*.35, y + look[1]*ry*.3 + 4
    ell(c, px, py, rx*.68, ry*.68); fill(c, (92, 58, 40)); ell(c, px, py, rx*.46, ry*.48); fill(c, (20, 14, 20))
    ell(c, px - rx*.22, py - ry*.28, rx*.24, ry*.22); fill(c, (255, 255, 255)); ell(c, px + rx*.24, py + ry*.26, rx*.11, ry*.1); fill(c, (255, 255, 255)); c.restore()
    ell(c, x, y, rx, ry); col(c, OUT); c.set_line_width(7); c.stroke()
def brow(c, x, y, w, mood, side, rgb):
    d = {"sad": 16, "worry": 18, "angry": -14}.get(mood, 0); up = 12 if mood in ("wow", "worry") else 0
    inn, out = (x - side*w, y - d - up), (x + side*w, y + d*.6 - up); line(c, [inn, (x, y - 16 - up), out], 10, rgb)
def mouth(c, x, y, w, op, mood, teeth=False):
    if op > .12:
        h = 14 + 46*op; w2 = w*(.62 if mood in ("wow", "worry", "sad") else .85)
        c.save(); c.move_to(x - w2, y); c.curve_to(x - w2*.4, y + 9, x + w2*.4, y + 9, x + w2, y); c.curve_to(x + w2*.8, y + h*1.3, x - w2*.8, y + h*1.3, x - w2, y); c.close_path(); p = c.copy_path(); fill(c, (140, 30, 50))
        c.append_path(p); c.clip(); ell(c, x, y + h*1.05, w2*.65, h*.5); fill(c, (245, 120, 130))
        if teeth: c.rectangle(x - 17, y, 34, 24); fill(c, (255, 255, 255)); line(c, [(x, y), (x, y + 22)], 3)
        c.restore(); c.append_path(p); col(c, OUT); c.set_line_width(7); c.stroke()
    elif mood in ("sad", "worry"): line(c, [(x - w*.5, y + 18), (x, y - 6), (x + w*.5, y + 18)], 8)
    else:
        line(c, [(x - w*.75, y), (x - w*.3, y + 26), (x + w*.3, y + 26), (x + w*.75, y)], 8)
def blink_at(t, k): u = (t + k) % 2.9; return 1 if u < .12 else 0
def arms(c, sh, pose, t, w, rgb, wide):
    P = {"down": ((wide+28, 70), (wide+6, 120)), "wave": ((wide+85, 25), (wide+135 + 22*math.sin(t*11), -95)), "up": ((wide+80, 15), (wide+125, -100)), "chest": ((wide+20, 62), (-wide+52, 42)),
         "hold": ((wide+30, 62), (22, 40)), "ask": ((wide+55, 40), (wide+85, -28)), "back": ((wide+30, 60), (wide-20, 105))}
    for sd, p in ((-1, pose[0]), (1, pose[1])):
        e, h = P[p]; a, b, d = (sd*wide*.8, sh), (sd*e[0], sh + e[1]), (sd*h[0], sh + h[1]); limb(c, a, b, d, w, rgb); ell(c, *d, w*.72, w*.68); fs(c, rgb, 7, False)
def rabbit(c, x, y, s, t, mood="smile", op=0, pose=("down", "down"), look=(0, 0), sq=0, crumbs=0, tilt=0, sweat=False, carrot=None):
    F, B, PK = (236, 170, 110), (255, 238, 214), (255, 160, 165)
    ell(c, x, 1490 if y < 1490 else y, 130*s, 22*s); fill(c, (20, 70, 20), .28)
    br = math.sin(t*3)*.012; c.save(); c.translate(x, y); c.scale(s*(1 + sq*.5 - br), s*(1 - sq + br))
    ell(c, 88, -70, 34, 34); fs(c, (255, 250, 240))
    for d in (-1, 1): ell(c, d*52, -16, 56, 26); fs(c, F)
    ell(c, 0, -130, 98, 122); fs(c, F); ell(c, 0, -112, 62, 86); fill(c, B)
    if pose[0] != "hold" : arms(c, -205, pose, t, 32, F, 78)
    c.save(); c.translate(0, -230); c.rotate(tilt); c.translate(0, 230)
    droop = {"sad": .75, "worry": .4}.get(mood, 0); wig = .05*math.sin(t*4)
    for d in (-1, 1):
        c.save(); c.translate(d*62, -430); c.rotate(d*(.16 + droop*1.4 + wig)); ell(c, 0, -115, 42, 140); fs(c, F); ell(c, 0, -110, 22, 105); fill(c, PK); c.restore()
    ell(c, 0, -345, 156, 130); fs(c, F)
    for d in (-1, 0, 1): line(c, [(d*14, -468), (d*22, -500), (d*34, -505 + abs(d)*8)], 9)
    ell(c, 0, -288, 84, 58); fill(c, B)
    for d in (-1, 1):
        ell(c, d*112, -300, 28, 19); fill(c, (255, 125, 115), .55); eye(c, d*60, -368, 40, 50, look, blink_at(t, 0), mood, d); brow(c, d*62, -438, 26, mood, d, (150, 92, 54))
        for q in (-6, 12): line(c, [(d*92, -285 + q), (d*150, -290 + q*2.2)], 4)
    mouth(c, 0, -290, 50, op, mood, True)
    c.move_to(-22, -326); c.curve_to(-10, -336, 10, -336, 22, -326); c.curve_to(14, -304, -14, -304, -22, -326); c.close_path(); fs(c, (240, 105, 120), 6)
    if crumbs:
        for q, (a, b) in enumerate(((-64, -262), (58, -256), (-40, -240), (74, -280), (30, -236))): ell(c, a, b, 7 + q % 2*3, 6); fill(c, (255, 130, 30))
    if sweat:
        for k in range(2): u = (t*.9 + k*.5) % 1; a, b = (-128 if k else 132), -420 + u*110; c.move_to(a, b - 22); c.curve_to(a + 16, b, a + 12, b + 14, a, b + 14); c.curve_to(a - 12, b + 14, a - 16, b, a, b - 22); fill(c, (110, 200, 250), 1 - u*.7)
    c.restore()
    c.save(); ell(c, 0, -222, 92, 26); fs(c, (52, 128, 220), 7)
    c.move_to(38, -212); c.line_to(86, -150); c.line_to(48, -134); c.line_to(18, -204); c.close_path(); fs(c, (52, 128, 220), 7); c.restore()
    if pose[0] == "hold":
        if carrot: c.save(); c.translate(0, -168 ); c.rotate(PI + .12); carrot_(c, 0, 0, .72, carrot); c.restore()
        arms(c, -205, pose, t, 32, F, 78)
    c.restore()
def carrot_(c, x, y, s, left=1.0):
    """tip points down; `left` = remaining share, eaten from the tip."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for a, l in ((-.45, 95), (0, 120), (.45, 95)): c.save(); c.translate(0, -95); c.rotate(a); ell(c, 0, -l/2, 20, l/2); fs(c, (84, 186, 74), 7); c.restore()
    L = -100 + 290*max(.08, left); c.save(); c.rectangle(-200, -200, 400, 200 + L); c.clip()
    c.move_to(-62, -80); c.curve_to(-50, -125, 50, -125, 62, -80); c.curve_to(64, 20, 26, 150, 0, 190); c.curve_to(-26, 150, -64, 20, -62, -80); c.close_path(); fs(c, (255, 138, 36))
    for a, yy in ((-1, -40), (1, 5), (-1, 60)): line(c, [(a*50*(1 - (yy + 60)/330), yy), (a*14, yy + 6)], 6, (214, 100, 20))
    c.restore()
    if left < 1:
        w = max(8, 62*(1 - (L + 80)/290)**.75) if L > -80 else 58; line(c, [(-w, L), (-w/3, L - 14), (w/3, L + 8), (w, L - 4)], 8)
    c.restore()
def frog(c, x, y, s, t, mood="smile", op=0, pose=("down", "down"), look=(0, 0), sq=0):
    F, B = (104, 196, 78), (226, 246, 170)
    ell(c, x, 1490 if y < 1490 else y, 135*s, 22*s); fill(c, (20, 70, 20), .28)
    br = math.sin(t*3.3 + 1)*.014; c.save(); c.translate(x, y); c.scale(s*(1 + sq*.5 - br), s*(1 - sq + br))
    for d in (-1, 1):
        ell(c, d*92, -52, 46, 58, d*.35); fs(c, F)
        for q in (-1, 0, 1): ell(c, d*86 + q*26, -10, 20, 15)
        fs(c, F, 7, False); ell(c, d*86, -18, 40, 14); fill(c, F)
    ell(c, 0, -100, 98, 100); fs(c, F); ell(c, 0, -84, 66, 74); fill(c, B); arms(c, -150, pose, t, 26, F, 76)
    for d in (-1, 1): ell(c, d*78, -335, 58, 60); fs(c, F)
    ell(c, 0, -255, 156, 96); fs(c, F); 
    for d in (-1, 1): ell(c, d*78, -325, 46, 44); fill(c, F)
    ell(c, 0, -222, 112, 46); fill(c, B, .75)
    for d in (-1, 1):
        ell(c, d*122, -248, 26, 17); fill(c, (255, 130, 120), .6); eye(c, d*78, -338, 38, 42, look, blink_at(t, 1.3), mood, d); brow(c, d*80, -405, 24, mood, d, (48, 120, 44)); ell(c, d*13, -272, 5, 4); fill(c, (50, 110, 44))
    mouth(c, 0, -240, 84, op, mood)
    for d in (-1, 1): c.move_to(0, -165); c.line_to(d*52, -192); c.line_to(d*52, -138); c.close_path(); fs(c, (250, 92, 92), 7)
    ell(c, 0, -165, 14, 14); fs(c, (250, 92, 92), 7); c.restore()

# ---------- story ----------
HOP = .55
def hop(t, n, d=HOP, h=130):
    """-> (progress 0..1, height, squash) for n hops of length d"""
    if t < 0 or t >= n*d:
        q = t - n*d; return (0 if t < 0 else 1), 0, (.12*math.exp(-q*9)*math.cos(q*22) if t > 0 else 0)
    u = t/d; k = int(u); f = u - k; return (k + f)/n, h*4*f*(1 - f), -.06*math.sin(PI*f)
def bite_t(q, b): return q["t0"] + .35 + b*.46
def frame(c, T, t):
    q = next((z for z in T["tl"] if t < z["t1"] - 1e-6), T["tl"][-1]); i = T["tl"].index(q); u = t - q["t0"]; D = q["t1"] - q["t0"]; p = u/D
    e = T["env"]; k = int(t*FPS + .5); op = (e[min(k, len(e)-1)] + e[max(0, min(k, len(e)) - 1)])/2; op = min(1, op*1.25); R = op if q["who"] == "r" else 0; Fg = op if q["who"] == "f" else 0
    S = q["id"]; G = 1490
    cam = {"title": (1.0, 1.05, 540, 1100), "intro": (1.0, 1.06, 540, 1150), "find": (1.0, 1.1, 560, 1200), "eat": (1.05, 1.15, 540, 1200), "ask": (1.0, 1.05, 560, 1200), "lie": (1.12, 1.22, 500, 1170),
           "sad": (1.0, 1.08, 540, 1200), "sorry": (1.1, 1.2, 520, 1180), "forgive": (1.1, 1.18, 580, 1190), "happy": (1.0, 1.06, 540, 1150), "end": (1.0, 1.06, 570, 1130)}[S]
    z = cam[0] + (cam[1] - cam[0])*ease(p); cx, cy = cam[2], cam[3]; m = 540/z; cx = min(max(cx, m - 200), 1280 - m)
    c.save(); c.translate(540, 1130); c.scale(z, z); c.translate(-cx, -cy); scene_bg(c, t); hp = lambda a, w=6: abs(math.sin(a*w))
    if S == "title": s = ease(u/.35); s = s + .12*math.sin(min(1, u/.6)*PI); rabbit(c, 540, G, 1.3*max(.02, s), t, "smile" if u < 1 else "happy", 0.0, ("back", "wave"))
    elif S == "intro":
        a, h, sq = hop(u - .05, 3); rabbit(c, -200 + 740*a, G - h, 1.25, t, "smile", .5 if h else 0, ("up", "up") if h else ("back", "wave"), (.6*(1 - a), 0), sq)
    elif S == "find":
        carrot_(c, 800, G - 105 + (0 if u < 1 else -6*hp(u, 8)), 1.0 + .06*math.sin(t*6))
        for j in range(5): an = j*1.26 + t; star(c, 800 + 150*math.cos(an), G - 140 + 170*math.sin(an), 17 + 8*math.sin(t*7 + j), an, (255, 236, 90))
        a, h, sq = hop(u - 1.1, 1, .5, 90); rabbit(c, 540 - 240 + 90*a, G - h, 1.25, t, "wow" if u > .7 else "smile", .75 if .9 < u else 0, ("up", "up") if u > 1 else ("down", "down"), (.9, .3), sq)
    elif S == "eat":
        b = sum(t >= bite_t(q, j) for j in range(5)); last = u > .35 + 5*.46 + .1
        rabbit(c, 540, G, 1.25, t, "happy" if (b % 2 or last) else "smile", 0 if last else .15 + .5*hp(u - .35, PI/.46), ("chest", "chest") if last else ("hold", "hold"), (0, .5), .015*math.sin(t*14), b, 0, carrot=max(.1, 1 - b*.2))
        for j in range(b):
            v = t - bite_t(q, j)
            if v < .6:
                for g in range(5): an = -PI/2 + (g - 2)*.55; ell(c, 540 + math.cos(an)*300*v, 1140 + math.sin(an)*330*v + 900*v*v, 9, 8); fill(c, (255, 138, 36))
    elif S == "ask":
        a, h, sq = hop(u, 2, HOP*.7, 100); rabbit(c, 300, G, 1.15, t, "wow", 0, ("back", "back"), (.9, 0), 0, 1); frog(c, 1330 - 560*a, G - h, 1.12, t, "wow" if u > .8 else "smile", Fg, ("ask", "ask") if u > .7 else ("up", "up"), (-.8, 0), sq)
    elif S == "lie": rabbit(c, 340, G, 1.15, t, "worry", R, ("ask", "ask"), (-.8*math.sin(t*5), -.2), 0, 1, .07*math.sin(t*13), True); frog(c, 780, G, 1.12, t, "wow", 0, look=(-.9, 0))
    elif S == "sad":
        rabbit(c, 300, G, 1.15, t, "worry" if u < 1.2 else "sad", 0, ("back", "chest") if u > 1.2 else ("back", "back"), (.8 if u < 1.2 else 0, .7), 0, 1, .05); frog(c, 770, G, 1.12, t, "sad", 0, ("down", "down"), (.3, .9), .04)
    elif S == "sorry": rabbit(c, 330, G, 1.15, t, "sad", R, ("back", "chest"), (.8, 0), 0, 1, .05*math.sin(t*2)); frog(c, 780, G, 1.12, t, "sad" if u < 2 else "wow", 0, look=(-.9, 0))
    elif S == "forgive":
        rabbit(c, 330, G, 1.15, t, "smile", 0, ("back", "chest"), (.9, 0)); frog(c, 770, G - 26*hp(u, 7), 1.12, t, "happy" if Fg < .1 or p > .6 else "smile", Fg, ("ask", "wave"), (-.6, 0))
    elif S == "happy":
        rabbit(c, 300, G - 120*hp(u, 5.7), 1.15, t, "happy", .6, ("up", "up")); frog(c, 780, G - 110*hp(u + .28, 5.7), 1.12, t, "happy", .6, ("up", "up"))
        for j in range(8): v = (u*.45 + j*.13) % 1; heart(c, 100 + j*126 + 25*math.sin(t*3 + j), 1400 - 700*v, 22 + j % 3*8, min(1, 3*(1 - v), v*6))
    else:
        rabbit(c, 370, G, 1.2, t, "happy" if u > q["v1"] - q["t0"] else "smile", R, ("wave", "back"), (0, 0)); frog(c, 800, G, .95, t, "happy", 0, ("back", "wave"))
    c.restore()
    return q, u
def rtext(txt, size, fillc, stroke, sw, wght=800):
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    x0, y0, x1, y1 = f.getbbox(txt, stroke_width=sw, direction="rtl", language="ar"); P = 24
    im = Image.new("RGBA", (x1 - x0 + 2*P, y1 - y0 + 2*P), (0, 0, 0, 0)); sh = im.copy(); at = (P - x0, P - y0)
    ImageDraw.Draw(sh).text((at[0], at[1] + 8), txt, font=f, fill=(20, 30, 60, 130), stroke_width=sw, stroke_fill=(20, 30, 60, 130), direction="rtl", language="ar"); sh = sh.filter(ImageFilter.GaussianBlur(5))
    ImageDraw.Draw(im).text(at, txt, font=f, fill=stroke, stroke_width=sw, stroke_fill=stroke, direction="rtl", language="ar"); ImageDraw.Draw(im).text(at, txt, font=f, fill=fillc, direction="rtl", language="ar")
    sh.alpha_composite(im); return sh
_tx = {}
def texts(i):
    if i not in _tx:
        s = SEGS[i]
        if s[0] == "title": L = [rtext("أرنوب والجزرة", 172, (255, 214, 60), (120, 50, 20), 14), rtext("قصة عن الصدق", 84, (255, 255, 255), (40, 100, 170), 10)]
        else:
            cc = {"n": (40, 80, 150), "r": (176, 78, 20), "f": (36, 112, 40)}[s[1]]; L = []
            for l in s[3].split("|"):
                z = 104
                while True:
                    im = rtext(l, z, (255, 255, 255), cc, 11)
                    if im.width <= 960: break
                    z -= 4
                L.append(im)
        _tx[i] = [cairo.ImageSurface.create_for_data(bytearray(np.asarray(im.convert("RGBa"))[..., [2, 1, 0, 3]].tobytes()), cairo.FORMAT_ARGB32, im.width, im.height) for im in L]
    return _tx[i]
def render(T, t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); q, u = frame(c, T, t); i = T["tl"].index(q); L = texts(i); y = 235
    share = [0] if len(L) == 1 else [0, len(SEGS[i][3].split("|")[0])/max(1, len(SEGS[i][3]))]
    for j, im in enumerate(L):
        d = u - .18 - (j*.35 if q["id"] == "title" else share[j]*(q["v1"] - q["v0"])); w, h = im.get_width(), im.get_height()
        if d > 0: k = 1 + .25*math.exp(-d*9)*math.cos(d*20) - math.exp(-d*22); k = max(.02, k); c.save(); c.translate(540, y + h/2); c.scale(k, k); c.set_source_surface(im, -w/2, -h/2); c.paint(); c.restore()
        y += h - 34
    if i and u < .1: pass
    s.flush(); return s
def load(): return json.load(open(f"{TMP}/tl.json"))
def part(a, b):
    T = load(); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "1", f"{TMP}/part_{a:05d}.mp4"], stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(bytes(render(T, k/FPS).get_data()))
    p.stdin.close(); assert p.wait() == 0
def still(out):
    T = load(); sh = Image.new("RGB", (1620, 1440)); n = 0
    for q in T["tl"] + [T["tl"][3]]:
        f = .62 if n < 11 else .95; s = render(T, q["t0"] + f*(q["t1"] - q["t0"])); im = Image.frombuffer("RGB", (W, H), bytes(s.get_data()), "raw", "BGRX").resize((270, 480)) if False else Image.frombuffer("RGB", (W, H), bytes(s.get_data()), "raw", "BGRX").resize((405, 720)); 
        if n < 8 and PAGE == 0 or n >= 8 and PAGE == 1: sh.paste(im, ((n % 8) % 4*405, (n % 8)//4*720))
        n += 1
    sh.save(out)
PAGE = int(os.environ.get("PAGE", 0))
def build():
    T = load(); N = round(T["dur"]*FPS); n = os.cpu_count() or 2; b = [N*i//n for i in range(n + 1)]
    ps = [subprocess.Popen([sys.executable, __file__, "part", str(b[i]), str(b[i+1])]) for i in range(n)]; assert all(p.wait() == 0 for p in ps)
    open(f"{TMP}/parts.txt", "w").write("".join(f"file 'part_{b[i]:05d}.mp4'\n" for i in range(n)))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/parts.txt", "-i", f"{TMP}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{VID}/final.mp4"], check=True); print("BUILT", f"{VID}/final.mp4", N)
if __name__ == "__main__":
    a = sys.argv[1:]; {"voice": voice, "audio": audio, "still": lambda: still(a[1]), "part": lambda: part(int(a[1]), int(a[2])), "build": build}[a[0]]()
