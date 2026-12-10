"""Silent flat-character reel engine (type 12, dark maroon) — SFX only, no voice, no music.
usage (run from studio/):  VID=../reels/xxx python3 silent_engine.py stills t1 t2 .. | dur | audio | <f0> <f1>
$VID/spec.py defines SCENES = [dict(d=None|sec, lines=[(txt,'c'|'s'[,size])], els=[(off,kind,{..})],
                                     fx=('flash','shake','punch'), snd='hit'|'whoosh'|None, ty=430)]
and optionally FLARE_AT = scene index (glitch + warm flare at that scene's start).
All element times (off, out, open, close, locks, flip[0]) are relative to the scene start."""
import os, sys, math, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import flat, flat_bg

VID = os.environ.get("VID", "f01"); W, H, FPS = 1080, 1920, 30
SPEC = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SPEC)
CREAM, SALMON, GOLD = (225, 195, 158), (233, 134, 102), (226, 182, 98)
FD = "fonts/"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def rd(txt): return clamp(0.55 + 0.055 * len(txt), 1.1, 2.6)

# ---------------------------------------------------------------- timeline
SC = []; T = 0.0
for s in SPEC["SCENES"]:
    lines = s.get("lines", [])
    d = s.get("d") or max(1.3, 0.25 + 0.8 * sum(rd(l[0]) for l in lines) + 0.35 * max(0, len(lines) - 1))
    lo = s.get("lo", 0.38 if d < 1.2 else 0.5)
    s2 = dict(s, t=T, e=T + d, d=d)
    s2["lines"] = [(T + 0.04 + j * lo,) + tuple(l) for j, l in enumerate(lines)]
    els = []
    for off, kind, p in s.get("els", []):
        p = dict(p)
        for k in ("out", "open", "close", "locks"):
            if k in p: p[k] = T + p[k]
        if kind == "qcards" and "flip" in p: p["flip"] = [None if f is None else (T + f[0],) + tuple(f[1:]) for f in p["flip"]]
        els.append((T + off, kind, p))
    s2["els"] = els; SC.append(s2); T += d
DUR = T
FA = SPEC.get("FLARE_AT"); FL = (SC[FA]["t"] - 0.12, SC[FA]["t"] + 0.5) if FA is not None else None

@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
BG = Image.fromarray(flat_bg.make_bg()).convert("RGBA")

# ---------------------------------------------------------------- sprites
def cairo_img(w, h, draw):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); draw(c)
    b = np.ndarray((h, w, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]
    a = b[..., 3:4].astype(np.float32) / 255; rgb = np.where(a > 0, b[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255)
    return Image.fromarray(np.concatenate([rgb, a * 255], 2).astype(np.uint8), "RGBA")
@functools.lru_cache(None)
def person(kind, sc):
    k = 1.875 * sc; w, h = int(130 * k), int(305 * k)
    return cairo_img(w, h, lambda c: flat.person(c, kind, w / 2, h - 2, k))
@functools.lru_cache(None)
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / max(im.size); return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
@functools.lru_cache(None)
def pill(txt, size=34, bg=(196, 38, 34), fg=(255, 240, 230), pad=26):
    f = font("Tajawal-ExtraBold.ttf", size); w = int(f.getlength(txt, direction="rtl")) + pad * 2; h = int(size * 1.75)
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), h // 3, fill=bg + (255,))
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=fg + (255,), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def bubble(txt, size=40, tail="r"):
    f = font("Tajawal-ExtraBold.ttf", size); w = int(f.getlength(txt, direction="rtl")) + 64; h = int(size * 2)
    im = Image.new("RGBA", (w, h + 26)); d = ImageDraw.Draw(im); col = (236, 212, 182, 255)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=col)
    tx = w - 70 if tail == "r" else 70; d.polygon([(tx - 18, h - 2), (tx + 18, h - 2), (tx + (12 if tail == "r" else -12), h + 24)], fill=col)
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=(70, 32, 22, 255), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def notif(sender, msg, icon, app, icol):
    w, h = 940, 230; im = Image.new("RGBA", (w + 80, h + 80)); sh = Image.new("RGBA", im.size)
    ImageDraw.Draw(sh).rounded_rectangle((40, 52, w + 40, h + 52), 44, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((40, 40, w + 40, h + 40), 44, fill=(246, 241, 236, 250))
    ix = w + 40 - 34 - 96; d.rounded_rectangle((ix, 72, ix + 96, 168), 24, fill=icol + (255,))
    e = emoji(icon, 62); im.alpha_composite(e, (ix + 48 - e.width // 2, 120 - e.height // 2))
    rx = ix - 26
    d.text((rx, 84), app, font=font("Tajawal-Bold.ttf", 28), fill=(130, 124, 120, 255), anchor="ra", direction="rtl")
    d.text((80, 84), "الآن", font=font("Tajawal-Bold.ttf", 28), fill=(130, 124, 120, 255), anchor="la", direction="rtl")
    d.text((rx, 128), sender, font=font("Tajawal-ExtraBold.ttf", 40), fill=(20, 16, 14, 255), anchor="ra", direction="rtl")
    f = font("Tajawal-Bold.ttf", 40)
    d.text((rx - f.getlength(msg, direction="rtl") / 2, 207), msg, font=f, fill=(40, 34, 30, 255), anchor="mm", direction="rtl", embedded_color=False)
    # emoji inside message is drawn by tofu-free trick: msg passed without emoji; optional heart drawn by caller
    return im
@functools.lru_cache(None)
def qcard(front=True, icon=None):
    w, h = 210, 290; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    if front:
        d.rounded_rectangle((3, 3, w - 4, h - 4), 26, fill=(58, 14, 10, 255), outline=(196, 120, 98, 255), width=4)
        d.text((w / 2, h / 2), "؟", font=font("Lateef-ExtraBold.ttf", 190), fill=CREAM + (255,), anchor="mm")
    else:
        d.rounded_rectangle((3, 3, w - 4, h - 4), 26, fill=(238, 214, 186, 255))
        e = emoji(icon, 120); im.alpha_composite(e, (w // 2 - e.width // 2, h // 2 - e.height // 2))
    return im
@functools.lru_cache(None)
def stamp_img(txt):
    f = font("Tajawal-ExtraBold.ttf", 64); w = int(f.getlength(txt, direction="rtl")) + 70; h = 120
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((4, 4, w - 5, h - 5), 18, fill=(150, 20, 20, 210), outline=(240, 222, 200, 255), width=6)
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=(250, 236, 220, 255), anchor="mm", direction="rtl"); return im.rotate(-12, expand=True, resample=Image.BICUBIC)
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BOOK = fit(Image.open("assets/book.png").convert("RGBA"), 560); APP = fit(Image.open("assets/app.png").convert("RGBA"), 640)
@functools.lru_cache(None)
def text_img(txt, col, size=108):
    f = font("Lateef-ExtraBold.ttf", size)
    while f.getlength(txt, direction="rtl") > 980 and size > 60: size -= 4; f = font("Lateef-ExtraBold.ttf", size)
    bb = f.getbbox(txt, direction="rtl"); w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 50
    t = Image.new("RGBA", (w, h)); ImageDraw.Draw(t).text((20 - bb[0], 25 - bb[1]), txt, font=f, fill=col + (255,), direction="rtl", stroke_width=2, stroke_fill=col + (255,))
    sh = Image.new("RGBA", (w, h + 10), (10, 2, 0, 0)); a = Image.new("L", (w, h + 10), 0); a.paste(t.getchannel("A"), (0, 8))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.8))); sh.alpha_composite(t, (0, 0)); return sh
@functools.lru_cache(None)
def rays_img():
    im = Image.new("RGBA", (1500, 1500)); d = ImageDraw.Draw(im); c = 750
    for i in range(16):
        a0 = i * 2 * math.pi / 16; a1 = a0 + 0.12
        d.polygon([(c, c), (c + 900 * math.cos(a0), c + 900 * math.sin(a0)), (c + 900 * math.cos(a1), c + 900 * math.sin(a1))], fill=(226, 150, 90, 38))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((150, 150, 1350, 1350), fill=255)
    a = Image.fromarray((np.asarray(im.getchannel("A")).astype(np.float32) * np.asarray(m.filter(ImageFilter.GaussianBlur(160))) / 255).astype(np.uint8))
    im.putalpha(a); return im.filter(ImageFilter.GaussianBlur(3))
def shine(im, v):
    """diagonal light band sweeping across an RGBA sprite, v in 0..1"""
    if v <= 0 or v >= 1: return im
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    pos = -0.3 * (w + h) + v * 1.6 * (w + h); band = np.clip(1 - np.abs(xx + yy * 0.6 - pos) / 70, 0, 1) ** 2
    a = np.asarray(im).astype(np.float32); a[..., :3] += band[..., None] * 150 * (a[..., 3:4] / 255)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")

# ---------------------------------------------------------------- compositing
def paste(img, im, cx, cy, a=1.0, s=1.0, anchor="c"):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 0.999: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x = int(cx - im.width / 2); y = int(cy - im.height / 2) if anchor == "c" else int(cy - im.height)
    l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: img.alpha_composite(im.crop((l, t, r, b)) if (l, t, r, b) != (0, 0, im.width, im.height) else im, (x + l, y + t))

def draw_el(img, t, t0, kind, p):
    u = t - t0
    if u < 0: return
    out = p.get("out"); fa = 1 - eo((t - out) / 0.25) if out and t > out else 1
    if fa <= 0: return
    if kind == "person":
        sp = person(p["k"], p.get("s", 1.0)); x, y = p["x"], p.get("y", 1460)
        a = eo(u / 0.18); x += p.get("slide", 0) * (1 - eo(u / 0.3))
        if p.get("lean"):
            k = eo((u - p.get("ld", 0)) / 0.5); x += p["lean"][0] * k
            sp = sp.rotate(p["lean"][1] * k, expand=True, resample=Image.BICUBIC, center=(sp.width / 2, sp.height))
        if p.get("zoom"): sc2 = 1 + p["zoom"] * eo(u / 0.5); sp = sp.resize((int(sp.width * sc2), int(sp.height * sc2)), Image.BILINEAR)
        if p.get("flip"): sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
        if p.get("jitter"): x += math.sin(t * 60) * 5 * max(0, 1 - u / 0.6)
        paste(img, sp, x, y, a * fa, anchor="b")
    elif kind == "emoji":
        s = back(u / 0.3) * (1 + p.get("pulse", 0) * math.sin(t * 9)); bob = math.sin((t + p.get("ph", 0)) * 3.2) * 7
        paste(img, emoji(p["ch"], p.get("size", 90)), p["x"], p["y"] + bob, fa, s)
    elif kind == "notif":
        k = back(u / 0.28); y = p.get("y", 860) - 420 * (1 - eo(u / 0.2))
        im = notif(p["who"], p["msg"], p.get("icon", "💬"), p.get("app", "رسائل"), p.get("icol", (52, 199, 89)))
        paste(img, im, 540, y, fa * eo(u / 0.08), 1.18 - 0.18 * k)
        if p.get("heart"):
            hx = 30 + 824 - font("Tajawal-Bold.ttf", 40).getlength(p["msg"], direction="rtl") - 38
            paste(img, emoji(p["heart"], 46), hx, y + 55, fa * eo(u / 0.08), back((u - 0.12) / 0.3))
    elif kind == "rain":
        r = random.Random(p.get("seed", 3))
        for i in range(p.get("n", 16)):
            x = r.uniform(60, 1020); sp = r.uniform(700, 1300); dl = r.uniform(0, 0.6); sz = r.randint(60, 110); ph = r.uniform(0, 6)
            y = -80 + sp * (u - dl)
            if u > dl and y < H + 80: paste(img, emoji(p["ch"], sz), x + math.sin(t * 4 + ph) * 18, y, fa)
    elif kind == "qcards":
        for i, (x, y) in enumerate(p["pos"]):
            fl = p.get("flip", [None] * 3)[i]; s = back((u - i * 0.1) / 0.3); sx = 1.0; front = True
            if fl:
                v = clamp((t - fl[0]) / 0.3); sx = abs(math.cos(v * math.pi)); front = v < 0.5
            im = qcard(True) if front else qcard(False, fl[1])
            if sx < 0.999: im = im.resize((max(1, int(im.width * sx)), im.height))
            hl = fl and abs(t - fl[0] - 0.6) < 99 and p.get("hi") == i
            paste(img, im, x, y, 1, s * (1.12 if hl else 1))
            if fl and not front:
                paste(img, pill(fl[2], 32), x, y + 190, eo((t - fl[0] - 0.2) / 0.25), back((t - fl[0] - 0.2) / 0.3))
    elif kind == "bubble":
        paste(img, bubble(p["txt"], p.get("size", 40), p.get("tail", "r")), p["x"], p["y"], fa * eo(u / 0.15), back(u / 0.28))
    elif kind == "pill":
        paste(img, pill(p["txt"], p.get("size", 34)), p["x"], p["y"], fa * eo(u / 0.2), back(u / 0.3))
    elif kind == "stamp":
        k = clamp(u / 0.2); paste(img, stamp_img(p["txt"]), p["x"], p["y"], k * fa, 2.4 - 1.4 * eo(k))
    elif kind == "hearts":
        (x0, y0), (x1, y1) = p["a"], p["b"]
        for i in range(p.get("n", 3)):
            v = clamp((u - i * 0.25) / 0.7)
            if v <= 0: continue
            x = x0 + (x1 - x0) * eo(v); y = y0 + (y1 - y0) * eo(v) - math.sin(v * math.pi) * 110
            paste(img, emoji(p.get("ch", "❤️"), 58), x, y + math.sin(t * 3 + i) * 6, fa, back(v / 0.4))
    elif kind == "halo":
        g = Image.new("RGBA", (560, 560)); ImageDraw.Draw(g).ellipse((60, 60, 500, 500), fill=(220, 60, 40, int(130 * eo(u / 0.4))))
        paste(img, g.filter(ImageFilter.GaussianBlur(45)), p["x"], p["y"], fa)
    elif kind == "product":
        k = eo(u / 0.45); cy = p.get("y", 1020)
        r = rays_img().rotate(t * 12, resample=Image.BILINEAR); paste(img, r, 540, cy, k)
        gl = Image.new("RGBA", (900, 900)); ImageDraw.Draw(gl).ellipse((150, 150, 750, 750), fill=(210, 70, 50, int(120 * k)))
        paste(img, gl.filter(ImageFilter.GaussianBlur(90)), 540, cy)
        v = (u - 0.7) / 0.9; v2 = (u - 3.0) / 0.9
        bk = shine(shine(BOOK, v), v2); ap = shine(shine(APP, v - 0.1), v2 - 0.1)
        fb = math.sin(t * 2.2) * 8
        paste(img, bk, 375 - 260 * (1 - k), cy + 30 + fb, k, 0.85 + 0.15 * k)
        paste(img, ap, 715 + 260 * (1 - k), cy + 10 - fb, k, 0.85 + 0.15 * k)
        rr_ = random.Random(7)
        for i in range(7):
            sx, sy = rr_.uniform(140, 940), rr_.uniform(cy - 380, cy + 360); ph = rr_.uniform(0, 6)
            tw = max(0, math.sin(t * 3 + ph)) * k
            if tw > 0.05: paste(img, emoji("✨", 64), sx, sy, tw, 0.6 + 0.5 * tw)
    elif kind == "link":
        y = p.get("y", 1470); k = back(u / 0.3)
        paste(img, pill(p.get("txt", "الرابط أعلى صفحتي"), 46, bg=(196, 38, 34)), 540, y, eo(u / 0.15), k * (1 + 0.03 * math.sin(t * 7)))
        paste(img, emoji("👆", 92), 540 + p.get("ax", 300), y - 6 - abs(math.sin(t * 6)) * 26, eo((u - 0.2) / 0.2))

def scene_at(t):
    for s in SC:
        if s["t"] <= t < s["e"]: return s
    return SC[-1]

def render(t):
    s = scene_at(t); img = BG.copy()
    for t0, kind, p in s["els"]: draw_el(img, t, t0, kind, p)
    ty = s.get("ty", 430)
    for j, ln in enumerate(s["lines"]):
        t0, txt, c = ln[:3]; size = ln[3] if len(ln) > 3 else 108; u = t - t0
        if u < 0: continue
        k = eo(u / 0.16); im = text_img(txt, SALMON if c == "s" else CREAM, size)
        paste(img, im, W / 2, ty + j * (size + 6) + 14 * (1 - k), k, 1.08 - 0.08 * k)
    ImageDraw.Draw(img).text((W // 2, 1585), "د. مها أحمد", font=font("Tajawal-Bold.ttf", 30), fill=(150, 112, 92, 255), anchor="mm", direction="rtl")
    img = img.convert("RGB"); u = t - s["t"]; fx = s.get("fx", ())
    # camera: punch-in zoom + decaying shake
    z = 1.0; dx = dy = 0
    if "punch" in fx or "shake" in fx: z = 1 + (0.14 if "shake" in fx else 0.06) * (1 - eo(u / 0.25))
    if "shake" in fx and u < 0.45:
        r = random.Random(int(t * 30)); amp = 26 * (1 - u / 0.45); dx, dy = r.uniform(-amp, amp), r.uniform(-amp, amp); z = max(z, 1.05)
    if z > 1.001:
        cw, ch = W / z, H / z; x0 = clamp((W - cw) / 2 + dx, 0, W - cw); y0 = clamp((H - ch) / 2 + dy, 0, H - ch)
        img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    if "flash" in fx and u < 0.3:
        a = np.asarray(img).astype(np.float32); k = (1 - u / 0.3) ** 2
        a = a * (1 - 0.6 * k) + np.array([230, 20, 30]) * 0.6 * k; img = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    if FL and FL[0] <= t < FL[1]: img = flare(img, (t - FL[0]) / (FL[1] - FL[0]), t)
    return img

def flare(im, u, t):
    a = np.asarray(im).astype(np.float32)
    if u < 0.45:
        r = random.Random(int(t * 30)); k = math.sin(u / 0.45 * math.pi)
        for _ in range(int(14 * k) + 2):
            bw, bh = r.randint(60, 260), r.randint(40, 140); x, y = r.randint(0, W - bw), r.randint(0, H - bh); dx = r.randint(-90, 90)
            src = a[y:y + bh, max(0, x + dx):max(0, x + dx) + bw]
            if src.shape[1] == bw: a[y:y + bh, x:x + bw] = src * r.uniform(0.6, 1.3)
        sh = int(12 * k); a[..., 0] = np.roll(a[..., 0], sh, 1); a[..., 2] = np.roll(a[..., 2], -sh, 1)
    else:
        v = (u - 0.45) / 0.55; k = math.sin(v * math.pi)
        yy, xx = np.ogrid[0:H, 0:W]; d = np.sqrt(((xx - W * 0.82) / 700.0) ** 2 + ((yy - H * 0.35) / 1100.0) ** 2)
        g = np.clip(1 - d, 0, 1)[..., None] ** 1.5 * k
        a = a + g * np.array([255, 190, 130]) * 1.1 + k * 40
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ---------------------------------------------------------------- audio: SFX only
def sfx_times():
    ev = []
    for i, s in enumerate(SC):
        if s.get("snd"): ev.append((s["t"], s["snd"]))
        elif i: ev.append((s["t"], "swish"))
        for ln in s["lines"]: ev.append((ln[0], "tick"))
        for t0, kind, p in s["els"]:
            if kind in ("emoji", "bubble", "pill", "hearts"): ev.append((t0, "pop"))
            if kind == "qcards" and not any(f and f[0] < t0 for f in p.get("flip", [])) and t0 >= s["t"]: ev.append((t0, "pop"))
            if kind == "notif": ev.append((t0, "ding"))
            if kind == "stamp": ev.append((t0, "thud"))
            if kind == "rain": ev.append((t0, "coins"))
            if kind == "product": ev += [(t0 - 1.0, "riser"), (t0, "boom"), (t0 + 0.7, "shimmer"), (t0 + 3.0, "shimmer")]
            if kind == "link": ev.append((t0, "ting"))
            if kind == "qcards":
                for fl in p.get("flip", []):
                    if fl and s["t"] <= fl[0] < s["e"]: ev.append((fl[0], "flip"))
    if FL: ev += [(FL[0], "glitch"), (FL[0] + 0.2, "whoosh")]
    return sorted(e for e in ev if e[0] >= 0)

def audio():
    SR = 48000; n = int((DUR + 0.6) * SR); out = np.zeros(n); rng = np.random.default_rng(1)
    def add(t0, x):
        i = int(t0 * SR); x = x[:max(0, n - i)]; out[i:i + len(x)] += x
    def M(d): return np.arange(int(d * SR)) / SR
    def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
    for t0, kd in sfx_times():
        if kd == "pop":
            m = M(.09); f = 700 + 500 * np.exp(-m * 40); add(t0, 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 45))
        elif kd == "tick":
            m = M(.03); add(t0, 0.06 * rng.normal(0, 1, len(m)) * np.exp(-m * 200))
        elif kd == "flip":
            m = M(.14); add(t0, 0.16 * lp(rng.normal(0, 1, len(m)), 4) * np.exp(-m * 35))
        elif kd == "thud":
            m = M(.4); add(t0, 0.5 * np.sin(2 * np.pi * (95 - 50 * m) * m) * np.exp(-m * 11) + 0.12 * rng.normal(0, 1, len(m)) * np.exp(-m * 60))
        elif kd == "hit":   # cinematic impact: sub drop + noise crack
            m = M(1.1); f = 120 * np.exp(-m * 6) + 38
            add(t0, 0.75 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 3.2) + 0.35 * lp(rng.normal(0, 1, len(m)), 3) * np.exp(-m * 28))
        elif kd == "boom":
            m = M(1.8); add(t0, 0.7 * np.sin(2 * np.pi * np.cumsum(60 * np.exp(-m * 2) + 35) / SR) * np.exp(-m * 2.2) + 0.15 * lp(rng.normal(0, 1, len(m)), 12) * np.exp(-m * 5))
        elif kd == "ting":
            m = M(1.4); add(t0, 0.16 * (np.sin(2 * np.pi * 1760 * m) + 0.5 * np.sin(2 * np.pi * 2640 * m)) * np.exp(-m * 3.5))
        elif kd == "ding":
            for k, f in enumerate((1318.5, 1760.0)):
                m = M(.6); add(t0 + k * 0.11, 0.2 * (np.sin(2 * np.pi * f * m) + 0.3 * np.sin(4 * np.pi * f * m)) * np.exp(-m * 7))
        elif kd == "shimmer":
            for k, f in enumerate((2093, 2637, 3136, 4186, 3520)):
                m = M(.5); add(t0 + k * 0.06, 0.05 * np.sin(2 * np.pi * f * m) * np.exp(-m * 8))
        elif kd == "coins":
            for k in range(9):
                m = M(.12); f = rng.uniform(3000, 5200); add(t0 + k * rng.uniform(0.04, 0.09) + k * 0.03, 0.06 * np.sin(2 * np.pi * f * m) * np.exp(-m * 40))
        elif kd == "riser":
            m = M(1.0); e = (m / 1.0) ** 2; x = rng.normal(0, 1, len(m)); add(t0, 0.18 * (x - lp(x, 20)) * e + 0.08 * np.sin(2 * np.pi * np.cumsum(200 + 900 * m) / SR) * e)
        elif kd == "glitch":
            m = M(.45); g = rng.normal(0, 1, len(m)); g = np.repeat(g[::40], 40)[:len(m)]; add(t0, 0.2 * g * (np.sin(m * 70) > 0))
        elif kd in ("whoosh", "swish"):
            d = .7 if kd == "whoosh" else .35; m = M(d); e = np.sin(np.pi * m / d) ** 2; w_ = lp(rng.normal(0, 1, len(m)), 30 if kd == "whoosh" else 12)
            add(t0 - (0.12 if kd == "swish" else 0), (0.6 if kd == "whoosh" else 0.45) * w_ * e)
    out *= 0.9 / max(1e-6, np.abs(out).max())
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    w = wave.open(f"{VID}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "stills":
        for ts in sys.argv[2:]: render(float(ts)).save(f"{VID}/m_{ts}.png")
    elif a == "dur": print(DUR)
    elif a == "scenes":
        for i, s in enumerate(SC): print(i, round(s["t"], 2), round(s["d"], 2), " / ".join(l[1] for l in s["lines"]))
    elif a == "audio": audio(); print("audio ok")
    else:
        f0, f1 = int(sys.argv[1]), int(sys.argv[2])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", f"{VID}/part_{f0:05d}.mp4"], stdin=subprocess.PIPE)
        for fi in range(f0, f1): p.stdin.write(np.asarray(render(fi / FPS)).tobytes())
        p.stdin.close(); p.wait()
