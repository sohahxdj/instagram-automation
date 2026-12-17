"""DZ reels engine (Algerian edition, Femme-Elle-style dark maroon reels, pushed further).
Modern Algerian cartoon characters (no abaya) with per-phrase expressions/poses/reactions, word-by-word text in sync
with the Gemini voice (timing.json from dz_tts.py), shock open (slam / flash / glitch), freeze + TV-off pause after the
hook with music cut, whip transitions with whoosh, emoji pops, speech/thought bubbles, red X stamps, step numerals,
locked-secret cliffhanger, product CTA with the DZ book.
usage (from studio/):  RID=dz01-barid python3 dz_engine.py stills 0.5 3.0 | audio | <f0> <f1> | dur"""
import os, sys, math, json, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cartoon as CT, flat_bg
sys.path.insert(0, "../reels/dz"); import scripts as SCR

RID = os.environ["RID"]; D = f"../reels/dz/{RID}"; R = SCR.S[RID]
W, H, FPS = 1080, 1920, 30
TM = json.load(open(f"{D}/timing.json")); DUR = TM["dur"] + 0.5; HOOK_END = TM["hook_end"]
CREAM, PINK, RED, GOLD = (250, 238, 226), (255, 150, 160), (214, 36, 44), (232, 190, 110)
FD = "fonts/"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def eio(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t, c=2.2): t = clamp(t); return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)

# ------------------------------------------------------------------ scenes from spec + timing
SCN = []
for i, (sc, sg) in enumerate(zip(R["scenes"], TM["segs"])):
    acts = []
    for k, ch in enumerate(sg["chunks"]):
        a = {"who": {}, "em": [], "b": [], "t": [], "no": [], "fx": [], "misc": []}
        import re as _re
        for tok in _re.findall(r"b:[^@]+@\w|\S+", sc["acts"][k] if k < len(sc["acts"]) else ""):
            if tok[:2] in ("w:", "m:", "x:", "y:", "c:") and "@" not in tok:
                e, _, p = tok[2:].partition("/"); a["who"][tok[0]] = (e, p or None)
            elif tok.startswith("e:"): ch_, _, w = tok[2:].partition("@"); a["em"].append((ch_, w or "c"))
            elif tok.startswith("b:"): tx, _, w = tok[2:].rpartition("@"); a["b"].append((tx, w))
            elif tok.startswith("t:"): ch_, _, w = tok[2:].partition("@"); a["t"].append((ch_, w))
            elif tok.startswith("no@"): a["no"].append(tok[3:])
            elif tok.startswith("fx:"): a["fx"].append(tok[3:])
            elif tok == "walk": a["misc"].append("walk")
            else: a["misc"].append(tok)
        acts.append(dict(ch, **a))
    t0 = sg["t0"] if i else 0.0
    nxt = TM["segs"][i + 1]["t0"] if i + 1 < len(TM["segs"]) else DUR
    SCN.append(dict(sc, t=t0, e=nxt, acts=acts, i=i))
# hook freeze window: from hook speech end to next scene start
# word reveal times: char fraction mapped onto the chunk's real speaking time (pauses skipped)
def _loud():
    w = wave.open(f"{D}/voice.wav"); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    fr = sr // 100; n = len(x) // fr; r = np.sqrt((x[:n * fr].reshape(n, fr) ** 2).mean(1)); return r > max(10 ** (-40 / 20), r.max() * 10 ** (-32 / 20))
LOUD = _loud()
for s_ in SCN:
    for a_ in s_["acts"]:
        f0, f1 = int(a_["t0"] * 100), max(int(a_["t0"] * 100) + 1, int(a_["t1"] * 100)); fr_ = np.nonzero(LOUD[f0:f1])[0]
        ws = a_["txt"].replace("اللولة:", "").replace("الثانية:", "").replace("الثالثة:", "").split()
        L_ = [len(w_) + 1 for w_ in ws]; cs = np.concatenate([[0], np.cumsum(L_)[:-1]]) / max(1, sum(L_))
        a_["wt"] = [a_["t0"] + (fr_[min(len(fr_) - 1, int(c_ * len(fr_)))] / 100 if len(fr_) else c_ * (a_["t1"] - a_["t0"])) for c_ in cs]
FZ0 = HOOK_END + 0.04; FZ1 = SCN[1]["t"] - 0.02 if len(SCN) > 1 else FZ0

def cast_of(s):
    c = s["cast"]; who = set()
    for a in s["acts"]: who |= set(a["who"])
    base = {"wm": "wm", "w": "w", "m": "m", "c": "c", "wx": "wx", "mx": "mx", "wy": "wy", "my": "my", "lock": "", "product": ""}[c]
    s_ = list(base)
    for k in "wmxyc":
        if k in who and k not in s_: s_.append(k)
    return s_
LAYOUT = {1: [540], 2: [300, 780], 3: [210, 540, 870]}
FEET = 1700; TXT_TOP, TXT_BOT = 175, 690
for s in SCN:
    cs = cast_of(s)
    if s["cast"] in ("lock", "product"): cs = [k for k in cs if k != "c"]
    if s["cast"] == "c" and len(cs) > 1: cs = ["c"] + [k for k in cs if k != "c"]
    big = len(cs) == 1 and s["cast"] not in ("lock", "product")
    xs = LAYOUT.get(len(cs), LAYOUT[3])
    if s["cast"] == "lock": xs = [910, 200, 540][:len(cs)]
    pos = {}
    for k, x in zip(cs, xs):
        pos[k] = dict(x=x, y=FEET, s=(84 if big else 74) if s["cast"] not in ("lock",) else 58)
    s["pos"] = pos
    # expression state timeline per character
    st = {k: [(s["t"], ("smile" if k in "wxc" else ("bored" if k == "m" else "smile"), "down"))] for k in pos}
    for a in s["acts"]:
        for k, (e, p) in a["who"].items():
            if k in st: st[k].append((a["t0"], (e, p or st[k][-1][1][1])))
    s["st"] = st

def scene_at(t):
    j = 0
    for i, s in enumerate(SCN):
        if s["t"] <= t: j = i
    return j

# ------------------------------------------------------------------ characters (modern Algerian)
VAR = {"w": dict(HAIR_W=(46, 28, 22), HAIR_WD=(30, 18, 14), BURG=(150, 22, 44), BURG_D=(118, 14, 32)),
       "x": dict(HAIR_W=(168, 112, 62), HAIR_WD=(140, 88, 46), BURG=(28, 112, 120), BURG_D=(20, 86, 94)),
       "y": dict(HAIR_W=(160, 156, 150), HAIR_WD=(130, 126, 120), BURG=(92, 70, 56), BURG_D=(72, 54, 42)),
       "c": dict(HAIR_W=(26, 18, 16), HAIR_WD=(14, 10, 8), BURG=(34, 32, 40), BURG_D=(22, 20, 26)),
       "m": dict(BURG=(40, 62, 110), HAIR_M=(34, 24, 20), BEARD=(44, 30, 24), CREAM=(236, 232, 224), PANTS=(54, 58, 72))}
DEF = {k: getattr(CT, k) for k in ("HAIR_W", "HAIR_WD", "BURG", "BURG_D", "HAIR_M", "BEARD", "CREAM", "PANTS")}
_face0 = CT.face
def face_dz(c, kind, hx, hy, expr, look, t):
    if expr == "talk":
        _face0(c, kind, hx, hy, "neutral", look, t)
        mx, my = hx + 0.064 * look, hy + 0.55; o = 0.05 + 0.1 * abs(math.sin(t * 13)) * (0.6 + 0.4 * math.sin(t * 5.3))
        CT.ell(c, mx, my + 0.02, 0.14, o); CT.col(c, (110, 24, 36)); c.fill()
    else: _face0(c, kind, hx, hy, expr, look, t)
CT.face = face_dz
def draw_char(c, k, x, y, s, expr, pose, f, look, t, tilt):
    for n, v in DEF.items(): setattr(CT, n, v)
    for n, v in VAR[k].items(): setattr(CT, n, v)
    CT.person(c, "m" if k == "m" else "w", x, y, s, pose=pose or "down", expr=expr, f=f, look=look, t=t, tilt=tilt)
    if k == "y":   # mother-in-law: modern headscarf band + bun
        CT.ell(c, x, y - 8.95 * s, 0.55 * s, 0.4 * s); CT.col(c, (160, 156, 150)); c.fill()
    for n, v in DEF.items(): setattr(CT, n, v)

def cairo_to_pil(sf):
    b = np.ndarray((H, W, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]
    a = b[..., 3:4].astype(np.float32) / 255; rgb = np.where(a > 0, b[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255)
    return Image.fromarray(np.concatenate([rgb, a * 255], 2).astype(np.uint8), "RGBA")

# ------------------------------------------------------------------ sprites
@functools.lru_cache(None)
def emoji(ch, size):
    im = Image.new("RGBA", (180, 180)); ImageDraw.Draw(im).text((90, 90), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    bb = im.getbbox()
    if not bb: return Image.new("RGBA", (2, 2))
    im = im.crop(bb); r = size / max(im.size); return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
@functools.lru_cache(None)
def emoji_badge(ch, size):
    e = emoji(ch, int(size * 0.62)); S = size + 30; im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im)
    g = Image.new("RGBA", (S, S)); ImageDraw.Draw(g).ellipse((10, 14, S - 10, S - 6), fill=(0, 0, 0, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(7)))
    d.ellipse((15, 12, S - 15, S - 18), fill=(252, 246, 240, 255)); im.alpha_composite(e, (S // 2 - e.width // 2, S // 2 - 3 - e.height // 2)); return im
@functools.lru_cache(None)
def bubble(txt, tail):
    f = font("Tajawal-ExtraBold.ttf", 44); tw = int(f.getlength(txt, direction="rtl")); w, h = max(150, tw + 64), 96
    im = Image.new("RGBA", (w + 20, h + 50)); d = ImageDraw.Draw(im)
    g = Image.new("RGBA", im.size); ImageDraw.Draw(g).rounded_rectangle((10, 14, w + 10, h + 14), 34, fill=(0, 0, 0, 110)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)))
    d.rounded_rectangle((10, 6, w + 10, h + 6), 34, fill=(255, 255, 255, 255))
    tx = w * (0.3 if tail < 0 else 0.7) + 10; d.polygon([(tx - 16, h), (tx + 16, h), (tx + 4 * tail * -1 - 0, h + 40)], fill=(255, 255, 255, 255))
    d.text((w / 2 + 10, h / 2 + 8), txt, font=f, fill=(40, 16, 20, 255), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def thought(ch):
    S = 230; im = Image.new("RGBA", (S, S + 90)); d = ImageDraw.Draw(im)
    for (cx, cy, r) in ((115, 110, 100), (40, 250, 16), (70, 220, 24)): d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(252, 246, 240, 255))
    e = emoji(ch, 110); im.alpha_composite(e, (115 - e.width // 2, 110 - e.height // 2)); return im
@functools.lru_cache(None)
def xmark(size):
    S = size; im = Image.new("RGBA", (S + 40, S + 40)); d = ImageDraw.Draw(im)
    g = Image.new("RGBA", im.size); gd = ImageDraw.Draw(g)
    for a, b in (((20, 20), (S + 20, S + 20)), ((S + 20, 20), (20, S + 20))): gd.line((a, b), fill=(255, 30, 40, 200), width=int(S * 0.24))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)))
    for a, b in (((20, 20), (S + 20, S + 20)), ((S + 20, 20), (20, S + 20))): d.line((a, b), fill=(230, 28, 40, 255), width=int(S * 0.17))
    return im
@functools.lru_cache(None)
def pill(txt, size=40, bg=(196, 30, 40), fg=(255, 244, 236)):
    f = font("Tajawal-ExtraBold.ttf", size); w = int(f.getlength(txt, direction="rtl")) + size * 1.4; h = int(size * 1.8)
    im = Image.new("RGBA", (int(w), h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg + (255,))
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=fg + (255,), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def numeral(n):
    S = 340; c = S // 2; im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im)
    d.ellipse((c - 110, c - 110, c + 110, c + 110), outline=RED + (255,), width=16); g = im.filter(ImageFilter.GaussianBlur(20))
    out = Image.new("RGBA", (S, S)); out.alpha_composite(g); out.alpha_composite(g); d = ImageDraw.Draw(out)
    d.ellipse((c - 100, c - 100, c + 100, c + 100), fill=(60, 8, 12, 235), outline=(255, 130, 120, 255), width=6)
    d.text((c, c + 8), n, font=font("Tajawal-ExtraBold.ttf", 150), fill=CREAM + (255,), anchor="mm"); return out
@functools.lru_cache(None)
def secret_card():
    w, h = 560, 320; im = Image.new("RGBA", (w + 160, h + 160)); g = Image.new("RGBA", im.size)
    ImageDraw.Draw(g).rounded_rectangle((80, 80, w + 80, h + 80), 36, fill=(230, 40, 40, 160)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(36)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((80, 80, w + 80, h + 80), 36, fill=(186, 26, 36, 255), outline=(255, 140, 130, 255), width=4)
    ln = Image.new("RGBA", im.size); dl = ImageDraw.Draw(ln)
    for y, xs in ((160, [(140, 300), (330, 470), (500, 620)]), (235, [(160, 340), (370, 560)]), (310, [(130, 250), (280, 420), (450, 600)])):
        for a, b in xs: dl.rounded_rectangle((a + 30, y, b + 30, y + 28), 12, fill=(255, 225, 215, 235))
    im.alpha_composite(ln.filter(ImageFilter.GaussianBlur(6))); return im
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BOOK = fit(Image.open("assets_dz/book.png").convert("RGBA"), 700); APP = fit(Image.open("assets_dz/app.png").convert("RGBA"), 640)
@functools.lru_cache(None)
def glow(r, rgb, a):
    S = int(r * 2.6); g = Image.new("RGBA", (S, S)); ImageDraw.Draw(g).ellipse((S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r), fill=rgb + (a,))
    return g.filter(ImageFilter.GaussianBlur(r * 0.45))
@functools.lru_cache(None)
def raindrop():
    im = Image.new("RGBA", (8, 40)); ImageDraw.Draw(im).line((4, 0, 4, 40), fill=(150, 190, 255, 170), width=3); return im
@functools.lru_cache(None)
def heart_img(sz): return emoji("❤️", sz)
@functools.lru_cache(None)
def name_tag(): return pill("أ. سهام", 30, bg=(196, 30, 40))

BOXES = []
def paste(img, im, cx, cy, a=1.0, s=1.0, rot=0.0, anchor="c", tag=None):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if abs(rot) > 0.3: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if a < 0.999: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x = int(cx - im.width / 2); y = int(cy - im.height / 2) if anchor == "c" else int(cy - im.height)
    l, t_ = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if tag and a > 0.3:
        bb = im.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()
        if bb: BOXES.append((tag, x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
    if r > l and b > t_: img.alpha_composite(im.crop((l, t_, r, b)) if (l or t_ or r < im.width or b < im.height) else im, (x + l, y + t_))

# ------------------------------------------------------------------ text: chunk pairs, word-by-word reveal
TF = "Lalezar-Regular.ttf"; TSZ = 100; MAXW = 940
def clean(t): return t.strip().rstrip(".").replace("اللولة:", "").replace("الثانية:", "").replace("الثالثة:", "").strip()
@functools.lru_cache(None)
def wrap(txt, size):
    f = font(TF, size); lines = [[]]
    for w_ in txt.split():
        cand = " ".join(lines[-1] + [w_])
        if f.getlength(cand, direction="rtl") <= MAXW or not lines[-1]: lines[-1].append(w_)
        else: lines.append([w_])
    return lines
def lh_of(size): return int(size * 1.13)
@functools.lru_cache(None)
def pair_size(txts):
    """largest size so every chunk of the pair has <=2 lines and the pair fits in the text zone"""
    for size in range(TSZ, 54, -4):
        hs = [len(wrap(t_, size - (8 if j % 2 else 0))) * lh_of(size - (8 if j % 2 else 0)) for j, t_ in enumerate(txts)]
        if all(len(wrap(t_, size)) <= 2 for t_ in txts) and sum(hs) + 16 * (len(txts) - 1) <= TXT_BOT - TXT_TOP: return size
    return 56
@functools.lru_cache(None)
def text_img(txt, kind, size, nrev):
    """the chunk with only its first nrev words drawn (each line right-aligned on the full line's right edge -> words never move)"""
    size = size - (8 if kind else 0); f = font(TF, size); lines = wrap(txt, size); lh = lh_of(size); col = CREAM if kind == 0 else PINK
    img = Image.new("RGBA", (W, lh * len(lines) + 30)); d = ImageDraw.Draw(img); left = nrev
    for j, ln in enumerate(lines):
        if left <= 0: break
        full = " ".join(ln); xr = W / 2 + f.getlength(full, direction="rtl") / 2; part = " ".join(ln[:left]); left -= len(ln)
        d.text((xr, 15 + j * lh + lh / 2), part, font=f, fill=col + (255,), anchor="rm", direction="rtl")
    a = img.getchannel("A"); sh = Image.new("RGBA", img.size, (14, 0, 2, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.9)))
    out = Image.new("RGBA", img.size); out.alpha_composite(sh, (0, 5)); out.alpha_composite(img); return out
def draw_text(img, t, s):
    acts = s["acts"]; idx = [k for k, a in enumerate(acts) if a["t0"] <= t + 0.02]
    if not idx: return
    k = idx[-1]; p0 = k - (k % 2); pr = tuple(clean(acts[j]["txt"]) for j in range(p0, min(p0 + 2, len(acts)))); size = pair_size(pr); y = TXT_TOP
    for kk in range(p0, min(p0 + 2, len(acts))):
        a = acts[kk]; u = t - a["t0"] + 0.02
        if u < 0: break
        txt = pr[kk - p0]; nw = len(txt.split())
        wt = a.get("wt") or [a["t0"]]; nrev = max(1, sum(1 for w_ in wt if w_ <= t + 0.03))
        if len(wt) != nw: nrev = max(1, round(nrev * nw / max(1, len(wt))))
        nrev = min(nrev, nw); tn = wt[min(nrev - 1, len(wt) - 1)] if len(wt) == nw else a["t0"]; kn = eo((t - tn + 0.03) / 0.12)
        cur = text_img(txt, kk % 2, size, nrev)
        if kn < 1 and nrev > 1:   # newest word fades in over the previous prefix
            prv = text_img(txt, kk % 2, size, nrev - 1); cur = Image.blend(prv, cur, kn)
        sc = 1.0 + 0.1 * (1 - eo(u / 0.22)) if kk == p0 else 1.0
        paste(img, cur, W / 2, y + cur.height / 2 + 14 * (1 - eo(u / 0.25)), eo(u / 0.15), sc, tag="text")
        y += cur.height - 14

# ------------------------------------------------------------------ background + post
BG = Image.fromarray(flat_bg.make_bg(7)).convert("RGBA")
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.6 * np.clip(np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.6)) ** 2) - 0.3, 0, 1) ** 1.5)[..., None]
GR = np.random.default_rng(5).normal(0, 1, (8, H // 2, W // 2)).astype(np.float32)
DUST = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(1.5, 4.5), random.Random(i + 3).uniform(8, 30)) for i in range(34)]
@functools.lru_cache(None)
def dot(r):
    s = int(r * 6); im = Image.new("RGBA", (s, s)); ImageDraw.Draw(im).ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), fill=(255, 200, 170, 190))
    return im.filter(ImageFilter.GaussianBlur(r * 0.8))

def head_xy(s, k, t):
    p = s["pos"].get(k)
    if not p: return 540, 980
    return p["x"], p["y"] - 9.4 * p["s"]

# ------------------------------------------------------------------ scene drawing
def expr_at(s, k, t):
    cur = s["st"][k][0]
    for tt, v in s["st"][k]:
        if tt <= t + 0.03: cur = (tt, v)
    return cur
def prev_pos(s, k):
    i = s["i"]
    if i and k in SCN[i - 1]["pos"]: return SCN[i - 1]["pos"][k]
    return None
PLAN_MODE = [False]
@functools.lru_cache(None)
def plan(i):
    """free spots for the step numeral and every emoji of scene i (relative to their target head), chosen once per scene"""
    s = SCN[i]; tt = max(s["t"] + 0.5, s["e"] - 0.3)
    PLAN_MODE[0] = True; BOXES.clear(); draw_scene(i, tt); PLAN_MODE[0] = False
    obs = [b[1:] for b in BOXES if b[0] in ("char", "name", "bubble", "thought", "prop")] + [(0, 0, W, TXT_BOT + 12), (0, 1760, W, H)]
    def hit(bx, m=10): return sum(max(0, min(bx[2], o[2]) + m - max(bx[0], o[0])) * max(0, min(bx[3], o[3]) + m - max(bx[1], o[1])) for o in obs)
    def inside(bx): return bx[0] >= 20 and bx[2] <= W - 20
    out = {}
    if s.get("step"):
        r = 96; cands = [(540, 1180), (880, 1180), (200, 1180), (880, 1420), (200, 1420), (880, 850), (200, 850), (540, 850), (540, 1450)]
        best = min(cands, key=lambda c: hit((c[0] - r, c[1] - r, c[0] + r, c[1] + r)) + (0 if inside((c[0] - r, 0, c[0] + r, 0)) else 1e9))
        out["num"] = best; obs.append((best[0] - r, best[1] - r, best[0] + r, best[1] + r))
    for ai, a in enumerate(s["acts"]):
        for j, (ch, w_) in enumerate(a["em"]):
            pp_ = s["pos"].get(w_)
            if pp_: hx, hy = pp_["x"], pp_["y"] - 9.6 * pp_["s"]
            else: hx, hy = 540, (1000 if s["cast"] not in ("lock", "product") else 820)
            r = 80 if (w_ == "c" and not pp_) else 66; side = 1 if hx < 540 else -1
            offs = [(-190 * side, -40), (190 * side, -40), (-200 * side, 120), (200 * side, 120), (-180 * side, -170), (180 * side, -170),
                    (-260 * side, 40), (260 * side, 40), (0, -190), (-220 * side, 260), (220 * side, 260), (-300 * side, -120), (300 * side, -120),
                    (-150 * side, -210), (150 * side, -210), (-320 * side, 200), (320 * side, 200)] if pp_ else \
                   [(0, 0), (260, 60), (-260, 60), (0, 190), (330, -80), (-330, -80), (260, 250), (-260, 250), (400, -150), (-400, -150), (400, 120), (-400, 120), (0, -120), (420, 300), (-420, 300), (-250, 520), (250, 520), (0, 560), (-300, 700), (300, 700), (0, 760)]
            def score(o):
                bx = (hx + o[0] - r, hy + o[1] - r, hx + o[0] + r, hy + o[1] + r); return hit(bx) + (0 if inside(bx) else 1e9)
            o = min(offs, key=lambda o: (score(o) > 0, score(o), offs.index(o)))
            if score(o) > 0: out[(ai, j)] = None; continue   # no free spot: skip this emoji rather than overlap
            out[(ai, j)] = o; obs.append((hx + o[0] - r, hy + o[1] - r, hx + o[0] + r, hy + o[1] + r))
    return out
def draw_scene(i, t):
    s = SCN[i]; u = t - s["t"]; img = BG.copy()
    pulse = 0.5 + 0.5 * math.sin(t * 1.1)
    paste(img, glow(420, (120, 14, 20), 120), 540, 1150, 0.6 + 0.4 * pulse)
    for x, y, r, sp in DUST:
        paste(img, dot(round(r)), x + math.sin(t * 0.7 + r) * 20, (y - sp * t) % H, 0.3 + 0.25 * math.sin(t * 1.3 + x))
    cast = s["cast"]
    # stage props
    if cast == "lock":
        k = eo(u / 0.35); paste(img, secret_card(), 450, 1020 + 40 * (1 - k), k, (0.8 + 0.2 * back(u / 0.4)) * (1 + 0.015 * math.sin(t * 5)), tag="prop")
        paste(img, emoji("🔒", 120), 450 + 250, 1020 - 150, k, back((u - 0.25) / 0.35), rot=8 * math.sin(t * 6), tag="prop")
    if cast == "product":
        k = eo(u / 0.5); paste(img, glow(380, (220, 50, 50), 150), 540, 1100, k)
        paste(img, BOOK, 360, 1120 + 60 * (1 - k), k, 0.92 * (0.82 + 0.18 * back(u / 0.5)) * (1 + 0.01 * math.sin(t * 3)), rot=-3, tag="prop")
        paste(img, APP, 800, 1140 + 60 * (1 - k), eo((u - 0.25) / 0.4), 0.55 * (0.82 + 0.18 * back((u - 0.25) / 0.5)), rot=4, tag="prop")   # side by side: the phone never covers the book
        pa = eo((u - 0.9) / 0.3); paste(img, pill("الكتاب + التطبيق • 1500 دج", 40, bg=(120, 18, 26), fg=(255, 226, 190)), 540, 1560, pa, back((u - 0.9) / 0.35), tag="prop")
        pb = s["acts"][-1]["t0"] - s["t"]; kk = back((u - pb) / 0.35) * (1 + 0.04 * math.sin(t * 7)); paste(img, pill("الرابط في البايو", 50), 540, 1680, eo((u - pb) / 0.25), kk)
        paste(img, emoji("👆", 80), 540 + 250 * kk, 1670 - 12 * abs(math.sin(t * 6)), eo((u - pb) / 0.25), kk)
    # characters (cairo layer)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
    keys = list(s["pos"])
    for k in keys:
        p = s["pos"][k]; pp = prev_pos(s, k); x, y, sc = p["x"], p["y"], p["s"]
        if pp:
            m = eio(u / 0.4); x = pp["x"] + (x - pp["x"]) * m; sc = pp["s"] + (sc - pp["s"]) * m; y = pp["y"] + (y - pp["y"]) * m; ent = 1
        else:
            ent = eo(u / 0.35) if i else 1.0; x += (-1 if p["x"] < 540 else 1) * 260 * (1 - ent) if len(keys) > 1 else 0
            sc *= (0.85 + 0.15 * back(u / 0.4)) if i else 1.0
        ta, (ex, pose) = expr_at(s, k, t); ua = t - ta
        others = [s["pos"][o]["x"] for o in keys if o != k]
        look = (1 if (others and others[0] > p["x"]) else -1) if others else 0
        f = look or 1
        hop = 0.0; tilt = math.sin(t * 1.4 + p["x"]) * 1.2; dx = 0.0; sq = 1.0
        if ua < 0.5 and ta > s["t"] + 0.01 or (ua < 0.5 and not pp):
            if ex in ("shock",): hop = 70 * math.sin(math.pi * clamp(ua / 0.32)); tilt -= 6 * look * (1 - eo(ua / 0.5))
            elif ex in ("angry",): dx = 10 * math.sin(ua * 70) * (1 - ua / 0.5); hop = 18 * math.sin(math.pi * clamp(ua / 0.2))
            elif ex in ("sad", "cry", "worried"): tilt += 5 * look * eo(ua / 0.4)
            elif ex in ("happy", "love"): hop = 40 * abs(math.sin(math.pi * clamp(ua / 0.45) * 2)) * (1 - ua / 0.5)
            else: hop = 22 * math.sin(math.pi * clamp(ua / 0.25))
            sq = 1 + 0.06 * math.sin(math.pi * clamp(ua / 0.25))
        if ex in ("sad", "cry"): tilt += 4 * look
        if "walk" in sum([a["misc"] for a in s["acts"] if a["t0"] <= t], []) and k == "m":
            wk = eo((t - [a["t0"] for a in s["acts"] if "walk" in a["misc"]][0]) / 1.2); x += 230 * wk; tilt += 3 * math.sin(t * 9) * (wk < 1)
        bob = math.sin(t * 2.4 + p["x"] * 0.01) * 4
        c.save(); c.translate(x + dx, y - hop + bob); c.scale(1, sq); c.translate(-(x + dx), -(y - hop + bob))
        draw_char(c, k, x + dx, y - hop + bob, max(sc, 1.0), ex, pose, f, look, t, tilt)
        c.restore()
        p["_x"], p["_y"], p["_s"] = x + dx, y - hop + bob, sc
    cl = cairo_to_pil(sf); bb = cl.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()
    if bb:
        xs_ = sorted(p_.get("_x", p_["x"]) for p_ in s["pos"].values()); cuts = [0] + [int((xs_[j] + xs_[j + 1]) / 2) for j in range(len(xs_) - 1)] + [W]
        al = cl.getchannel("A").point(lambda v: 255 if v > 60 else 0)
        for j in range(len(cuts) - 1):
            b_ = al.crop((cuts[j], 0, cuts[j + 1], H)).getbbox()
            if b_: BOXES.append(("char", cuts[j] + b_[0], b_[1], cuts[j] + b_[2], b_[3]))
    img.alpha_composite(cl)
    if s.get("step") and not PLAN_MODE[0]:
        k = eo(u / 0.25); nx, ny = plan(i)["num"]
        paste(img, numeral(s["step"]), nx, ny + 6 * math.sin(t * 3), k, 0.72 * back(u / 0.35), tag="num")
    if cast == "c" or "c" in keys:
        p = s["pos"]["c"]; paste(img, name_tag(), p.get("_x", p["x"]), p.get("_y", p["y"]) - 11.2 * p.get("_s", p["s"]), eo(u / 0.3), back(u / 0.4), tag="name")
    # per-act overlays
    PL = plan(i) if not PLAN_MODE[0] else {}
    for ai, a in enumerate(s["acts"]):
        ua = t - a["t0"]
        if ua < 0: continue
        for j, (ch, w_) in enumerate(a["em"]):
            if PLAN_MODE[0] or cast == "product": break
            pp_ = s["pos"].get(w_)
            if pp_: hx, hy = pp_.get("_x", pp_["x"]), pp_.get("_y", pp_["y"]) - 9.6 * pp_.get("_s", pp_["s"])
            else: hx, hy = 540, (1000 if cast not in ("lock", "product") else 820)
            if PL.get((ai, j)) is None: continue
            ox, oy = PL[(ai, j)]
            out = s["e"] - 0.15; fa = 1 - eo((t - out) / 0.15) if t > out else 1
            paste(img, emoji_badge(ch, 150 if (w_ == "c" and not pp_) else 118), hx + ox, hy + oy + math.sin(t * 3.3 + j) * 8, fa,
                  back(ua / 0.3, 2.8), rot=12 * math.sin(ua * 9) * math.exp(-ua * 3), tag="emoji")
        for (tx, w_) in a["b"]:
            hx, hy = head_xy(s, w_, t)
            pp_ = s["pos"].get(w_)
            if pp_: hx, hy = pp_.get("_x", hx), pp_.get("_y", pp_["y"]) - 9.6 * pp_.get("_s", pp_["s"])
            else: hx, hy = 540, 1000
            bb = bubble(tx, 1 if hx < 540 else -1)
            bx = clamp(hx + (110 if hx < 540 else -110), bb.width / 2 + 10, W - bb.width / 2 - 10)
            paste(img, bb, bx, hy - 125, eo(ua / 0.15), back(ua / 0.3, 2.6), tag="bubble")
        for (ch, w_) in a["t"]:
            hx, hy = head_xy(s, w_, t); pp_ = s["pos"].get(w_)
            if pp_: hx, hy = pp_.get("_x", hx), pp_.get("_y", pp_["y"]) - 9.6 * pp_.get("_s", pp_["s"])
            paste(img, thought(ch), hx + (170 if hx < 540 else -170), hy - 90 + math.sin(t * 2.5) * 6, eo(ua / 0.2), 0.8 * back(ua / 0.35), tag="thought")
        for w_ in a["no"]:
            pp_ = s["pos"].get(w_)
            hx, hy = (pp_.get("_x", pp_["x"]), pp_.get("_y", pp_["y"]) - 6.5 * pp_.get("_s", pp_["s"])) if pp_ else (540, 1000)
            if w_ == "c" and not pp_: hx, hy = 540, 1000
            if pp_: hy = pp_.get("_y", pp_["y"]) - 4.6 * pp_.get("_s", pp_["s"])
            k_ = clamp(ua / 0.2); fa = 1 - eo((ua - 1.4) / 0.3); paste(img, xmark(150), hx, hy, k_ * fa, 2.0 - 1.0 * eo(k_), rot=-8)
        if "hearts" in a["misc"]:
            for j in range(4):
                v = (ua - j * 0.22) / 1.6
                if 0 < v < 1: paste(img, heart_img(60 + 12 * (j % 2)), 540 + 160 * math.sin(j * 2.1 + v * 3), 1150 - 520 * eo(v), 1 - v ** 3, back(v / 0.2))
        if "rain" in a["misc"]:
            for j in range(26):
                r_ = random.Random(j); xx_ = s["pos"].get("w", {"x": 540})["x"] + r_.uniform(-220, 220); yy_ = 640 + ((ua * 900 + r_.uniform(0, 900)) % 900)
                paste(img, raindrop(), xx_, yy_, 0.8 * eo(ua / 0.3))
    if s["cast"] != "product": draw_text(img, t, s)
    else: draw_text(img, t, s)
    ImageDraw.Draw(img).text((W // 2, 1815), "أ. سهام مقراني", font=font("Tajawal-Bold.ttf", 34), fill=(200, 150, 130, 200), anchor="mm", direction="rtl")
    return img

# ------------------------------------------------------------------ camera + fx
def fx_events():
    ev = []
    for s in SCN:
        for a in s["acts"]:
            for f in a["fx"]: ev.append((a["t0"], f))
    return ev
FX = fx_events()
def camera(t):
    z = 1.035 + 0.025 * math.sin(t * 0.45); dx = dy = 0.0; rot = 0.0
    for t0, f in FX:
        u = t - t0
        if u < 0 or u > 0.6: continue
        if f == "slam": z += 0.22 * (1 - eo(u / 0.35)); r = random.Random(int(t * 60)); a = 34 * (1 - clamp(u / 0.45)); dx += r.uniform(-a, a); dy += r.uniform(-a, a)
        elif f == "punch": z += 0.12 * (1 - eo(u / 0.25))
        elif f == "shake": r = random.Random(int(t * 60)); a = 22 * (1 - clamp(u / 0.45)); dx += r.uniform(-a, a); dy += r.uniform(-a, a); rot += r.uniform(-1, 1) * a * 0.05
    return z, dx, dy, rot
def post(img, t, i):
    z, dx, dy, rot = camera(t)
    out = img.convert("RGB")
    if abs(rot) > 0.05: out = out.rotate(rot, resample=Image.BILINEAR)
    cw, ch = W / z, H / z; x0 = clamp((W - cw) / 2 + dx, 0, W - cw); y0 = clamp((H - ch) / 2 + dy, 0, H - ch)
    out = out.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    a = np.asarray(out).astype(np.float32)
    for t0, f in FX:
        u = t - t0
        if 0 <= u < 0.3 and f in ("slam", "flash"): a = a + np.array([255, 60, 60]) * (1 - u / 0.3) ** 2 * (0.5 if f == "slam" else 0.4)
        if 0 <= u < 0.35 and f in ("slam", "glitch"):   # RGB split + slice glitch
            k = 1 - u / 0.35; sh = int(26 * k); a[..., 0] = np.roll(a[..., 0], sh, 1); a[..., 2] = np.roll(a[..., 2], -sh, 1)
            r = random.Random(int(t * 60))
            for _ in range(5):
                y_ = r.randrange(0, H - 80); h_ = r.randrange(20, 80); a[y_:y_ + h_] = np.roll(a[y_:y_ + h_], r.randrange(-60, 60), 1)
    a = a * VIG; g = np.repeat(np.repeat(GR[int(t * 24) % 8], 2, 0), 2, 1)[:H, :W, None]; a = a + g * 6
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

OFF_K = [(.92, .86, .35), (.6, .3, .6), (1.0, .03, .85), (1.0, .004, .9), (.45, .004, .9), (.05, .004, .9)]
def tv_off(out, k):
    sx, sy, wh = OFF_K[min(k, 5)]; a = np.asarray(out).astype(np.float32); a = a * (1 - wh) + 235 * wh
    w_, h_ = max(2, int(W * sx)), max(3, int(H * sy)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((w_, h_), Image.BILINEAR)
    bg = Image.new("RGB", (W, H), (3, 1, 1)); bg.paste(im, ((W - w_) // 2, (H - h_) // 2)); return bg
@functools.lru_cache(None)
def frozen():
    im = render_core(FZ0 - 0.001); g = np.asarray(im.convert("L")).astype(np.float32)
    a = np.stack([g * 1.05, g * 0.9, g * 0.9], 2); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
@functools.lru_cache(None)
def rec_overlay():
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); f = font("Tajawal-ExtraBold.ttf", 46)
    d.rectangle((60, 120, 92, 180), fill=(255, 255, 255, 230)); d.rectangle((108, 120, 140, 180), fill=(255, 255, 255, 230))
    d.text((170, 150), "PAUSE", font=f, fill=(255, 255, 255, 230), anchor="lm")
    for y in range(0, H, 6): d.line((0, y, W, y), fill=(0, 0, 0, 40))
    for (x, y) in ((40, 80), (W - 40, 80), (40, H - 80), (W - 40, H - 80)):
        sx = 1 if x < W / 2 else -1; sy = 1 if y < H / 2 else -1
        d.line((x, y, x + 90 * sx, y), fill=(255, 255, 255, 200), width=6); d.line((x, y, x, y + 90 * sy), fill=(255, 255, 255, 200), width=6)
    return im
def render_core(t):
    i = scene_at(t); s = SCN[i]; u = t - s["t"]; img = draw_scene(i, t)
    WH = 0.26
    if i > 1 and u < WH and SCN[i - 1]["cast"] != s["cast"]:   # whip pan transition
        prev = draw_scene(i - 1, t); k = eio(u / WH); off = int(W * k)
        a1 = np.asarray(prev.convert("RGB")).astype(np.float32); a2 = np.asarray(img.convert("RGB")).astype(np.float32)
        out = np.zeros_like(a1); out[:, :W - off] = a1[:, off:]; out[:, W - off:] = a2[:, :off] if off else out[:, W - off:]
        bl = sum(np.roll(out, d_, 1) for d_ in (-48, -24, 0, 24, 48)) / 5; m = math.sin(math.pi * k)
        img = Image.fromarray((out * (1 - m) + bl * m).clip(0, 255).astype(np.uint8)).convert("RGBA")
    return post(img, t, i)
def render(t):
    if FZ0 <= t < FZ1 and FZ1 - FZ0 > 0.2:
        u = t - FZ0; FRZ = 0.3
        if u < FRZ:   # camera stop: frozen desaturated frame + pause HUD + slight zoom
            im = frozen().copy().convert("RGBA"); im.alpha_composite(rec_overlay())
            z = 1 + 0.04 * eo(u / FRZ); cw, ch = W / z, H / z
            return im.convert("RGB").resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
        k = int((u - FRZ) * FPS)
        return tv_off(frozen(), k) if k < 6 else Image.new("RGB", (W, H), (0, 0, 0))
    out = render_core(t)
    if 0 <= t - FZ1 < 0.18:
        a = np.asarray(out).astype(np.float32); k = 0.7 * (1 - (t - FZ1) / 0.18) ** 1.4
        out = Image.fromarray((a * (1 - k) + 240 * k).clip(0, 255).astype(np.uint8))
    return out

# ------------------------------------------------------------------ audio: music (3s rise, cut at hook freeze) + sfx
SR = 48000
def wr(path, x):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def music(n, tt):
    r = random.Random(11); bpm = 88; beat = 60 / bpm; bar = beat * 4; mu = np.zeros(n)
    prog = [([57, 60, 64, 69], 45), ([53, 57, 60, 65], 41), ([48, 52, 55, 60], 36), ([55, 59, 62, 67], 43)]   # Am F C G
    def note(t0, m, amp, dec=2.0, ln=2.5, bright=0.4):
        f = 440 * 2 ** ((m - 69) / 12); i0 = max(0, int(t0 * SR)); L = min(int(ln * SR), n - i0)
        if L <= 0: return
        x = np.arange(L) / SR
        y = np.sin(2 * np.pi * f * x) + bright * np.sin(4 * np.pi * f * x) * np.exp(-x * 3) + 0.15 * np.sin(6 * np.pi * f * x) * np.exp(-x * 6)
        mu[i0:i0 + L] += amp * y * np.exp(-x * dec) * np.minimum(1, x / 0.005)
    tq, bi = 0.0, 0
    while tq < DUR + 2:
        ch, bass = prog[bi % 4]
        note(tq, bass - 12, 0.7, 0.8, bar + 0.5, 0.2); note(tq, bass, 0.3, 1.0, bar)
        for j in range(8):
            note(tq + j * beat / 2 + r.uniform(-0.006, 0.006), ch[[0, 2, 1, 3, 2, 1, 3, 2][j]] + 12, (0.3 if j % 2 == 0 else 0.2) * r.uniform(0.85, 1.05), 2.6, 1.8, 0.5)
        tq += bar; bi += 1
    # soft kick + clap pulse (tension)
    for b in np.arange(0, DUR + 2, beat):
        i0 = int(b * SR); m = np.arange(int(0.3 * SR)) / SR; k = np.sin(2 * np.pi * (52 + 90 * np.exp(-m * 30)) * m) * np.exp(-m * 14)
        mu[i0:i0 + len(m)] += 0.8 * k[:max(0, n - i0)]
    nz = np.random.default_rng(2).normal(0, 1, n)
    for b in np.arange(beat, DUR + 2, beat * 2):
        i0 = int(b * SR); L = int(0.18 * SR); m = np.arange(L) / SR; mu[i0:i0 + L] += 0.18 * nz[i0:i0 + L][:max(0, n - i0)] * np.exp(-m * 30)[:max(0, n - i0)]
    D_ = int(0.28 * SR); rv = mu.copy()
    for k in range(1, 4): rv[D_ * k:] += mu[:-D_ * k] * (0.3 ** k)
    return rv / np.abs(rv).max()
def audio():
    n = int((DUR + 1) * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(3)
    mu = music(n, tt)
    env = np.ones(n)
    rise = np.clip(tt / 3.0, 0, 1) ** 1.6 * 0.85 + 0.15 * np.clip(tt / 0.15, 0, 1)   # first 3 s: rises gradually
    env = np.where(tt < 3.0, rise, 1.0)
    bed = np.where(tt < FZ0, 1.0, 0.42)   # after the hook the music sits under the voice
    gate = np.ones(n); a_, b_ = int(FZ0 * SR), int(FZ1 * SR); f_ = int(0.02 * SR)
    gate[a_:b_] = 0; gate[a_ - f_:a_] *= np.linspace(1, 0, f_); gate[b_:b_ + int(0.4 * SR)] = np.linspace(0, 1, int(0.4 * SR))
    mu = mu * env * bed * gate * np.minimum(1, np.maximum(0, DUR + 0.6 - tt) / 1.2)
    # tape-stop on the music at freeze: pitch-dropping copy of last 0.35 s
    seg = mu[a_ - int(0.35 * SR):a_] if a_ > int(0.35 * SR) else np.zeros(1)
    if len(seg) > 10:
        idx = np.cumsum(np.linspace(1, 0.15, int(0.45 * SR))); idx = idx[idx < len(seg) - 1].astype(int)
        ts = seg[idx] * np.linspace(1, 0, len(idx)); mu[a_:a_ + len(ts)] += ts
    wr(f"{D}/music.wav", mu * 0.9)
    sx = np.zeros(n); M = lambda d: np.arange(int(d * SR)) / SR
    def add(t0, x):
        i = int(max(0, t0) * SR); x = x[:max(0, n - i)]; sx[i:i + len(x)] += x
    def whoosh(t0, d=0.45, a=0.5):
        m = M(d); e = np.sin(np.pi * m / d) ** 2; nz = np.convolve(rng.normal(0, 1, len(m)), np.ones(18) / 18, "same")
        add(t0 - d * 0.55, a * nz * e * (1 + 0.5 * np.sin(2 * np.pi * (200 + 900 * m / d) * m)))
    def boom(t0, a=0.9):
        m = M(1.6); add(t0, a * np.sin(2 * np.pi * np.cumsum(60 * np.exp(-m * 2) + 30) / SR) * np.exp(-m * 2.4) + 0.25 * np.convolve(rng.normal(0, 1, len(m)), np.ones(8) / 8, "same") * np.exp(-m * 10))
    def pop(t0, a=0.22): m = M(.1); f = 500 + 900 * np.exp(-m * 50); add(t0, a * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 40))
    def thud(t0, a=0.5): m = M(.4); add(t0, a * np.sin(2 * np.pi * (110 - 60 * m) * m) * np.exp(-m * 11) + 0.15 * rng.normal(0, 1, len(m)) * np.exp(-m * 40))
    def ding(t0, a=0.2): m = M(1.4); add(t0, a * (np.sin(2 * np.pi * 1568 * m) + 0.5 * np.sin(2 * np.pi * 2352 * m)) * np.exp(-m * 3.2))
    def riser(t0, d, a=0.25):
        m = M(d); nz = np.convolve(rng.normal(0, 1, len(m)), np.ones(6) / 6, "same"); add(t0, a * nz * (m / d) ** 2 * (1 + 0.3 * np.sin(2 * np.pi * (300 + 2400 * (m / d) ** 2) * m)))
    def click(t0, a=0.5): m = M(.06); add(t0, a * rng.normal(0, 1, len(m)) * np.exp(-m * 120))
    def glitch(t0, a=0.18): m = M(.35); g = np.repeat(rng.normal(0, 1, len(m) // 40 + 1), 40)[:len(m)]; add(t0, a * g * (np.sin(m * 90) > 0))
    def heartbeat(t0, d):
        for b in np.arange(t0, t0 + d, 0.85):
            for off, amp in ((0, 0.55), (0.22, 0.35)): m = M(.25); add(b + off, amp * np.sin(2 * np.pi * (60 - 20 * m) * m) * np.exp(-m * 20))
    boom(0.02, 1.0); glitch(0.0, 0.25); riser(0.0, 0.5, 0.0)
    click(FZ0, 0.7); whoosh(FZ1 + 0.05, 0.5, 0.55)
    for s in SCN:
        if s["i"] > 1 and SCN[s["i"] - 1]["cast"] != s["cast"]: whoosh(s["t"] + 0.08, 0.42, 0.45)
        elif s["i"] > 1: whoosh(s["t"], 0.25, 0.18)
        if s.get("step"): ding(s["t"] + 0.05, 0.22); thud(s["t"], 0.35)
        if s["cast"] == "lock": heartbeat(s["t"], s["e"] - s["t"]); riser(s["t"], 0.8, 0.12)
        if s["cast"] == "product": riser(s["t"] - 0.8, 0.8, 0.22); ding(s["t"] + 0.3, 0.3); ding(s["t"] + 0.45, 0.2)
        for a in s["acts"]:
            for j, _ in enumerate(a["em"]):
                if s["cast"] != "product": pop(a["t0"] + 0.02 + j * 0.06)
            for _ in a["b"]: pop(a["t0"], 0.18)
            for _ in a["no"]: thud(a["t0"], 0.55)
            for f in a["fx"]:
                if f == "punch": thud(a["t0"], 0.45)
                elif f == "shake": boom(a["t0"], 0.55)
                elif f == "flash": boom(a["t0"], 0.6); whoosh(a["t0"] + 0.1, 0.4, 0.3)
                elif f == "glitch": glitch(a["t0"])
            if "hearts" in a["misc"]: ding(a["t0"] + 0.1, 0.12)
    sx *= 0.8 / max(1e-6, np.abs(sx).max()); wr(f"{D}/sfx.wav", sx)

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "stills":
        for ts in sys.argv[2:]: render(float(ts)).save(f"{D}/still_{ts}.png")
    elif a == "check":   # overlap audit: text vs everything, and overlays vs each other, sampled through every phrase
        bad = 0
        for s in SCN:
            for a_ in s["acts"]:
                for tt in (a_["t0"] + 0.3, (a_["t0"] + a_["t1"]) / 2, a_["t1"] - 0.05):
                    if tt >= s["e"] or (FZ0 <= tt < FZ1): continue
                    BOXES.clear(); draw_scene(s["i"], tt); bx = list(BOXES)
                    def ov(p, q, m=6): return p[1] < q[3] + m and q[1] < p[3] + m and p[2] < q[4] + m and q[2] < p[4] + m
                    for i_, p_ in enumerate(bx):
                        for q_ in bx[i_ + 1:]:
                            pair = {p_[0], q_[0]}
                            if p_[0] == q_[0] and p_[0] != "emoji": continue
                            if pair & {"text"} or pair <= {"name", "bubble", "emoji", "num", "thought"} or pair in ({"char", "num"}, {"prop", "emoji"}, {"prop", "num"}):
                                if ov(p_, q_): bad += 1; print(f"{RID} t={tt:.2f} scene{s['i']} {p_[0]}x{q_[0]} {p_[1:]} {q_[1:]} | {a_['txt'][:30]}")
                    for p_ in bx:
                        if p_[0] == "text" and p_[4] > TXT_BOT + 20: bad += 1; print(f"{RID} t={tt:.2f} text too low {p_[4]}")
        print(RID, "overlaps:", bad)
    elif a == "dur": print(DUR)
    elif a == "audio": audio(); print("audio ok")
    else:
        f0, f1 = int(sys.argv[1]), int(sys.argv[2])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", f"{D}/part_{f0:05d}.mp4"], stdin=subprocess.PIPE)
        for fi in range(f0, f1): p.stdin.write(np.asarray(render(fi / FPS)).tobytes())
        p.stdin.close(); p.wait()
