"""Type-12 CINEMATIC voiceover reels (dark maroon flat characters) — bigger clear text, Ken-Burns camera,
crossfades, vignette + grain + floating dust, chapter cards with big glowing numerals, light leaks,
low mysterious music under the voice.
usage (from studio/): VID=../reels/x python3 flat_cine.py stills t.. | dur | audio | <f0> <f1>
spec.py: DUR, SCENES=[dict(t=, lines=[(t, txt, 'c'|'s'|'h')], els=[...flat_engine kinds...], chap=('١','اختبار الرفض')|None,
         ty=430, zoom=0.05, shake=bool, leak=bool)]"""
import os, sys, math, functools, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import flat_engine as FE

VID, W, H, FPS = FE.VID, FE.W, FE.H, FE.FPS
SC, DUR = FE.SC, FE.DUR
CREAM, SALMON, RED, GOLD = (240, 220, 196), (240, 140, 108), (210, 40, 36), (226, 182, 98)
BOOK = FE.THEME == "book"
if BOOK: CREAM, SALMON, RED = (18, 16, 16), (160, 14, 22), (160, 14, 22)   # main text black, sub text + pill blood red
HTXT = (255, 255, 255) if BOOK else (44, 10, 8)
if FE.SPEC.get("TXT"): CREAM = tuple(FE.SPEC["TXT"])   # main caption colour for dark/colour backgrounds
SHC, SHK = ((150, 140, 140), 0.45) if BOOK else ((8, 0, 0), 0.8)
if FE.SPEC.get("TXT"): SHC, SHK = (0, 0, 0), 0.7
clamp, eo, back, paste, font = FE.clamp, FE.eo, FE.back, FE.paste, FE.font

# ---------------------------------------------------------------- text (bigger, clearer)
TF = "Lateef-ExtraBold.ttf"; TS = 136; MAXW = 930
def wrap(txt, f):
    words = txt.split(" "); lines = [""]
    for w_ in words:
        tt = (lines[-1] + " " + w_).strip()
        if f.getlength(tt, direction="rtl") <= MAXW or not lines[-1]: lines[-1] = tt
        else: lines.append(w_)
    return lines
@functools.lru_cache(None)
def text_img(txt, kind):
    size = TS if kind != "h" else TS - 6; f = font(TF, size); lines = wrap(txt, f)
    while len(lines) > 1 and size > 112: size -= 4; f = font(TF, size); lines = wrap(txt, f)
    while len(lines) > 2 and size > 90: size -= 6; f = font(TF, size); lines = wrap(txt, f)
    lh = int(size * 0.98); tw = int(max(f.getlength(l, direction="rtl") for l in lines)); w, h = tw + 90, lh * len(lines) + 70
    col = SALMON if kind == "s" else (CREAM if kind == "c" else HTXT)
    t = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(t)
    if kind == "h":
        for j, l in enumerate(lines):
            lw_ = f.getlength(l, direction="rtl") + 56; y0 = 35 + j * lh
            d.rounded_rectangle((w / 2 - lw_ / 2, y0 + 8, w / 2 + lw_ / 2, y0 + lh + 4), 14, fill=SALMON + (255,))
    for j, l in enumerate(lines):
        d.text((w / 2, 35 + j * lh + lh / 2), l, font=f, fill=col + (255,), anchor="mm", direction="rtl", stroke_width=2, stroke_fill=col + (255,))
    sh = Image.new("RGBA", (w, h), SHC + (0,)); a = t.getchannel("A").filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * SHK))
    sh.putalpha(a); sh.alpha_composite(t); return sh
@functools.lru_cache(None)
@functools.lru_cache(None)
def big_bubble(txt):
    f = font("Tajawal-Bold.ttf", 46); w = int(f.getlength(txt, direction="rtl")) + 70; h = 92
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    if BOOK: d.rounded_rectangle((0, 0, w - 1, h - 1), 28, fill=(255, 255, 255, 255), outline=RED + (255,), width=4)
    else: d.rounded_rectangle((0, 0, w - 1, h - 1), 28, fill=(236, 212, 182, 255))
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=(18, 16, 16, 255) if BOOK else (70, 32, 22, 255), anchor="mm", direction="rtl"); return im
FE.bubble = big_bubble
@functools.lru_cache(None)
def numeral(n):
    S = 420; c = S // 2; im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im)
    d.ellipse((c - 120, c - 120, c + 120, c + 120), outline=RED + (255,), width=14); g = im.filter(ImageFilter.GaussianBlur(22))
    out = Image.new("RGBA", (S, S)); out.alpha_composite(g); out.alpha_composite(g); d = ImageDraw.Draw(out)
    d.ellipse((c - 112, c - 112, c + 112, c + 112), fill=(160, 14, 22, 255) if BOOK else (40, 6, 6, 200), outline=(110, 8, 14, 255) if BOOK else (255, 120, 100, 255), width=5)
    d.text((c, c + 10), n, font=font("Tajawal-ExtraBold.ttf", 170), fill=(255, 255, 255, 255) if BOOK else CREAM + (255,), anchor="mm"); return out

# ---------------------------------------------------------------- cinematic post
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - (0.18 if BOOK else 0.62) * np.clip(np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.6)) ** 2) - 0.35, 0, 1) ** 1.6)[..., None]
GR = np.random.default_rng(5).normal(0, 1, (8, H // 2, W // 2)).astype(np.float32)
DUST = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(1.5, 4.5), random.Random(i + 3).uniform(8, 30)) for i in range(38)]
@functools.lru_cache(None)
def dot(r):
    s = int(r * 6); im = Image.new("RGBA", (s, s)); ImageDraw.Draw(im).ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), fill=(160, 14, 22, 70) if BOOK else (255, 210, 170, 200))
    return im.filter(ImageFilter.GaussianBlur(r * 0.8))

def scene_idx(t): return max([j for j, s in enumerate(SC) if s["t"] <= t] or [0])
@functools.lru_cache(None)
def badge_img(txt):
    p = FE.pill(txt, 34, bg=(160, 14, 22), fg=(255, 240, 230)); bk = FE.BOOK.resize((max(1, FE.BOOK.width * 92 // FE.BOOK.height), 92))
    im = Image.new("RGBA", (p.width + bk.width + 14, max(p.height, bk.height))); im.alpha_composite(p, (0, (im.height - p.height) // 2)); im.alpha_composite(bk, (p.width + 14, 0)); return im
def draw_scene(i, t):
    s = SC[i]; u = t - s["t"]; img = FE.BG.copy(); st = {}
    if s.get("chap"):
        n, _ = s["chap"]; k = eo(u / 0.35) * (1 - eo((u - 1.6) / 0.6)); paste(img, numeral(n), 540, 1120, k, back(u / 0.45) * (1 - 0.35 * eo((u - 1.3) / 0.5)))
    many = sum(text_img(x_, k_).height - 22 for _, x_, k_ in s.get("lines", [])) > 380   # 3 text lines -> shrink actors so heads stay clear of the text
    for t0, kind, p in s.get("els", []):
        if many and kind == "actor" and p.get("s", 1) < 2: p = dict(p, s=p.get("s", 1) * 0.84)
        FE.draw_el(img, t, t0, kind, p, st)
    for x, y, r, sp in DUST:   # floating dust
        yy_ = (y - sp * t) % H; xx_ = x + math.sin(t * 0.7 + r) * 20; paste(img, dot(round(r)), xx_, yy_, 0.35 + 0.3 * math.sin(t * 1.3 + x))
    y = s.get("ty", 420)
    for t0, txt, kind in s.get("lines", []):
        im = text_img(txt, kind); uu = t - t0
        if uu >= 0:
            k = 1.0 if (t0 < 0.01 and FE.SPEC.get("XF") is not None) else eo(uu / 0.35); im2 = im if k > 0.98 else im.filter(ImageFilter.GaussianBlur(6 * (1 - k)))
            paste(img, im2, W / 2, y + im.height / 2 + 14 * (1 - k), k, 1.06 - 0.06 * k)
        y += im.height - 22
    if FE.SPEC.get("BADGE") and not any(e[1] == "product" for e in s.get("els", [])):   # persistent book badge (top)
        paste(img, badge_img(FE.SPEC["BADGE"]), W / 2, 268, min(1, max(0, (t - 0.5) / 0.3)))
    ImageDraw.Draw(img).text((W // 2, 1600), "د. مها أحمد", font=font("Tajawal-Bold.ttf", 32), fill=(160, 14, 22, 255) if BOOK else (170, 128, 104, 255), anchor="mm", direction="rtl")
    out = img.convert("RGB")
    z = 1 + s.get("zoom", 0.045) * eo(u / max(0.1, s["e"] - s["t"])); dx = dy = 0
    if s.get("shake") and u < 0.5:
        r = random.Random(int(t * 30)); a = 22 * (1 - u / 0.5); dx, dy = r.uniform(-a, a), r.uniform(-a, a); z += 0.05 * (1 - u / 0.5)
    if z > 1.001:
        cw, ch = W / z, H / z; x0 = clamp((W - cw) / 2 + dx, 0, W - cw); y0 = clamp((H - ch) / 2 + dy, 0, H - ch)
        out = out.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    return out

OFF = FE.SPEC.get("OFF")   # (tp, gap): CRT "TV switch-off" hook pause -> black + full silence, next scene washes in
OFF_K = [(.9, .85, .35), (.55, .3, .6), (1.0, .03, .85), (1.0, .004, .9), (.45, .004, .9), (.05, .004, .9)]   # (sx, sy, white) per frame
def tv_off(out, k):
    sx, sy, wh = OFF_K[min(k, 5)]; a = np.asarray(out).astype(np.float32); a = a * (1 - wh) + 235 * wh
    w_, h_ = max(2, int(W * sx)), max(3, int(H * sy)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((w_, h_), Image.BILINEAR)
    bg = Image.new("RGB", (W, H), (4, 2, 2)); bg.paste(im, ((W - w_) // 2, (H - h_) // 2))
    if sy < 0.05: bg = Image.fromarray(np.maximum(np.asarray(bg), 0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    return bg
if OFF:   # next scene appears (with a bright wash) 0.25s before speech resumes; black before that
    _j = min(j for j, s_ in enumerate(SC) if s_["t"] >= OFF[0] - 0.05 and j > 0); _ns = SC[_j]["t"]; WS = max(OFF[0] + 0.25, _ns - 0.25)
    SC[_j]["t"] = WS; SC[_j - 1]["e"] = WS
    SC[_j]["lines"] = [(WS if abs(t0 - _ns) < 0.02 else t0, x, k) for t0, x, k in SC[_j].get("lines", [])]
    SC[_j]["els"] = [(WS if abs(e[0] - _ns) < 0.02 else e[0],) + tuple(e[1:]) for e in SC[_j].get("els", [])]
def render(t):
    wash = None
    if OFF:
        c0 = OFF[0] - 0.1
        if c0 <= t < WS:
            fk = int(round(t * FPS)) - math.ceil(c0 * FPS - 1e-6)
            return tv_off(render_core(c0 - 0.001), fk) if fk < 6 else Image.new("RGB", (W, H), (0, 0, 0))
        if 0 <= t - WS < 0.16: wash = t - WS
    out = render_core(t)
    if wash is not None:
        a = np.asarray(out).astype(np.float32); k = 0.62 * (1 - wash / 0.16) ** 1.4
        out = Image.fromarray((a * (1 - k) + np.array([205, 190, 190]) * k * VIG).clip(0, 255).astype(np.uint8))
    return out
def render_core(t):
    i = scene_idx(t); s = SC[i]; u = t - s["t"]; out = draw_scene(i, t)
    XF = 0 if (OFF and abs(s["t"] - WS) < 1e-6) else FE.SPEC.get("XF", 0.32)
    if i and u < XF: out = Image.blend(draw_scene(i - 1, t), out, eo(u / XF))
    a = np.asarray(out).astype(np.float32)
    if (s.get("chap") or s.get("leak")) and u < 0.9:   # warm light leak sweep
        v = u / 0.9; k = math.sin(v * math.pi); cx = W * (1.2 - 1.4 * v)
        d = np.sqrt(((xx - cx) / 650.0) ** 2 + ((yy - H * 0.38) / 1000.0) ** 2); g = np.clip(1 - d, 0, 1)[..., None] ** 1.6 * k
        a = a * (1 - 0.18 * g) + g * np.array([160, 14, 22]) * 0.18 if BOOK else a + g * np.array([255, 150, 100]) * 0.9
    if s.get("flash") and u < 0.25: a = a + (1 - u / 0.25) ** 2 * 140
    a = a * VIG
    g = np.repeat(np.repeat(GR[int(t * 24) % 8], 2, 0), 2, 1)[:H, :W, None]; a = a + g * 7
    if FE.FL and FE.FL[0] <= t < FE.FL[1]: return FE.flare(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (t - FE.FL[0]) / (FE.FL[1] - FE.FL[0]), t)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ---------------------------------------------------------------- audio: sfx + mysterious music bed
SR = 48000
def wr(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16); w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
def piano_dm(n, tt):
    """soft sad piano in D minor (Bb - F - A7 - Dm), 72 bpm eighth-note arpeggios over a low D/A pad.
    Output RMS fixed at -44.5 dBFS so after mixing with a -16 LUFS voice it sits ~23 dB under (measured) the voice like the reference."""
    r = random.Random(9); eighth = 60 / 72 / 2; bar = eighth * 8
    prog = [([46, 53, 58, 62, 65], 34), ([41, 48, 53, 57, 60], 29), ([45, 52, 57, 61, 64], 33), ([50, 57, 62, 65, 69], 38)]
    mu = np.zeros(n); tq = 0.2; bi = 0
    def note(t0, m, amp, dec=2.2, ln=3.0):
        f = 440 * 2 ** ((m - 69) / 12); i0 = int(t0 * SR); L = min(int(ln * SR), n - i0)
        if L <= 0: return
        x = np.arange(L) / SR
        y = (np.sin(2 * np.pi * f * x) + 0.45 * np.sin(4 * np.pi * f * x) * np.exp(-x * 3) + 0.18 * np.sin(6 * np.pi * f * x) * np.exp(-x * 5))
        mu[i0:i0 + L] += amp * y * np.exp(-x * dec) * np.minimum(1, x / 0.006)
    pat = [0, 2, 3, 4, 3, 2, 1, 2]
    while tq < DUR + 1:
        ch, bass = prog[bi % 4]
        note(tq, bass, 0.55, 0.9, bar + 1.5); note(tq, bass + 12, 0.25, 1.2, bar + 1)
        for j, pi in enumerate(pat):
            note(tq + j * eighth + r.uniform(-0.01, 0.01), ch[pi] + 12, (0.32 if j == 0 else 0.22) * r.uniform(0.85, 1.05), 2.4, 2.2)
        tq += bar; bi += 1
    pad = np.zeros(n)
    for f, a in ((73.42, .5), (110.0, .25), (146.83, .2)): pad += a * np.sin(2 * np.pi * f * tt) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * tt))
    mu += 0.25 * pad
    D = int(0.3 * SR); rv = mu.copy()
    for k in range(1, 5): rv[D * k:] += mu[:-D * k] * (0.35 ** k)
    mu = rv * np.minimum(1, tt / 1.0) * np.minimum(1, np.maximum(0, DUR + 0.6 - tt) / 1.5)
    act = mu[int(SR):int(DUR * SR)]; return mu * (10 ** (-44.5 / 20) / np.sqrt((act ** 2).mean()))
def audio():
    n = int((DUR + 1) * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(3)
    # music: A-minor drone + wind + heartbeat pulse + sparse echoing piano (harmonic minor)
    mu = np.zeros(n)
    for f, a in ((55.0, .5), (110.0, .3), (164.81, .14), (130.81, .1)):
        mu += a * (0.6 + 0.4 * np.sin(2 * np.pi * 0.04 * tt + f)) * (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 1.004 * tt))
    nz = rng.normal(0, 1, n); k = np.exp(-np.arange(3000) / 700); wind = np.convolve(nz, k / k.sum(), "same")
    mu += wind * 2.2 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * tt))
    hb = np.zeros(n)
    for b in np.arange(0.4, DUR + 1, 1.6):
        for off, amp in ((0, 1), (0.28, 0.6)):
            i0 = int((b + off) * SR); m = np.arange(int(0.25 * SR)) / SR; x = amp * np.sin(2 * np.pi * (58 - 20 * m) * m) * np.exp(-m * 22)
            hb[i0:i0 + len(x)] += x[:max(0, n - i0)]
    mu += 0.55 * hb
    notes = [69, 72, 76, 77, 80, 81, 76, 72, 71, 68, 69, 64]; pn = np.zeros(n); r = random.Random(4); tq = 1.0
    while tq < DUR:
        f = 440 * 2 ** ((r.choice(notes) - 69) / 12); m = np.arange(int(2.6 * SR)) / SR
        x = (np.sin(2 * np.pi * f * m) + 0.3 * np.sin(4 * np.pi * f * m) + 0.1 * np.sin(6 * np.pi * f * m)) * np.exp(-m * 1.8) * np.minimum(1, m / 0.01)
        i0 = int(tq * SR); pn[i0:i0 + len(x)] += x[:max(0, n - i0)] * 0.22; tq += r.choice((1.6, 2.4, 3.2))
    D = int(0.42 * SR); ech = pn.copy()
    for k_ in range(1, 4): ech[D * k_:] += pn[:-D * k_] * (0.4 ** k_)
    mu += ech
    mu *= np.minimum(1, tt / 2.0) * np.minimum(1, np.maximum(0, DUR + 0.8 - tt) / 2.0); mu *= 0.8 / np.abs(mu).max()
    if FE.SPEC.get("MUSIC") == "piano": mu = piano_dm(n, tt)
    gate = np.ones(n)
    if OFF and FE.SPEC.get("OFF_MUTE", True):   # full silence (music + sfx) through the switch-off pause (OFF_MUTE=False keeps the bed)
        a_, b_ = int(OFF[0] * SR), int((OFF[0] + OFF[1]) * SR); f_ = int(0.03 * SR)
        gate[a_:b_] = 0; gate[a_ - f_:a_] = np.linspace(1, 0, f_); gate[b_:b_ + f_] = np.linspace(0, 1, f_)
    mu *= gate
    wr(f"{VID}/music.wav", mu)
    # sfx
    sx = np.zeros(n)
    def add(t0, x):
        i = int(t0 * SR); x = x[:max(0, n - i)]; sx[i:i + len(x)] += x
    M = lambda d: np.arange(int(d * SR)) / SR
    def whoosh(t0, d=0.6, a=0.45):
        m = M(d); e = np.sin(np.pi * m / d) ** 2; add(max(0, t0 - d * 0.6), a * np.convolve(rng.normal(0, 1, len(m)), np.ones(25) / 25, "same") * e)
    def boom(t0, a=0.7):
        m = M(2.0); add(t0, a * np.sin(2 * np.pi * np.cumsum(55 * np.exp(-m * 1.5) + 32) / SR) * np.exp(-m * 2) + 0.1 * np.convolve(rng.normal(0, 1, len(m)), np.ones(12) / 12, "same") * np.exp(-m * 4))
    for i, s in enumerate(SC):
        if i: whoosh(s["t"], 0.5, 0.28)
        if s.get("chap"): boom(s["t"]); whoosh(s["t"], 0.9, 0.5)
        if s.get("shake") or s.get("flash"): boom(s["t"], 0.5)
    for t0, kd in FE.sfx_times():
        if kd == "pop": m = M(.09); f = 700 + 500 * np.exp(-m * 40); add(t0, 0.14 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 45))
        elif kd == "ting": m = M(1.4); add(t0, 0.12 * (np.sin(2 * np.pi * 1760 * m) + 0.5 * np.sin(2 * np.pi * 2640 * m)) * np.exp(-m * 3.5))
        elif kd == "thud": m = M(.35); add(t0, 0.35 * np.sin(2 * np.pi * (90 - 40 * m) * m) * np.exp(-m * 12))
        elif kd == "whoosh": whoosh(t0, 0.45, 0.4)
        elif kd == "glitch":
            m = M(.45); g = rng.normal(0, 1, len(m)); g = np.repeat(g[::40], 40)[:len(m)]; add(t0, 0.14 * g * (np.sin(m * 70) > 0))
    sx *= 0.85 / max(1e-6, np.abs(sx).max()); sx *= gate
    if OFF:   # CRT switch-off sound: falling whine + static zap + low thump, synced to the collapse
        t0 = OFF[0] - 0.1; sd = FE.SPEC.get("OFF_SFXD", 0.45); k_ = 0.45 / sd; m = M(sd); f = 200 + 2600 * np.exp(-m * 14 * k_)
        z = 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 9 * k_)
        z += 0.45 * np.convolve(rng.normal(0, 1, len(m)), np.ones(6) / 6, "same") * np.exp(-m * 30 * k_)
        z += 0.6 * np.sin(2 * np.pi * (70 - 30 * m) * m) * np.exp(-m * 14 * k_)
        add(t0, 0.75 * z / np.abs(z).max())
    wr(f"{VID}/sfx.wav", sx)

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "stills":
        for ts in sys.argv[2:]: render(float(ts)).save(f"{VID}/m_{ts}.png")
    elif a == "dur": print(DUR)
    elif a == "audio": audio(); print("audio ok")
    else:
        f0, f1 = int(sys.argv[1]), int(sys.argv[2])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", f"{VID}/part_{f0:05d}.mp4"], stdin=subprocess.PIPE)
        for fi in range(f0, f1): p.stdin.write(np.asarray(render(fi / FPS)).tobytes())
        p.stdin.close(); p.wait()
