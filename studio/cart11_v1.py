"""Type-11 «first release» edition — clone of the 400K reel: calm crossfades, small text, timed items (txt, kind, off), 60s, ref music.
usage (from studio/):  VID=../reels/x python3 cart11_engine.py stills t.. | dur | scenes | audio | <f0> <f1>
$VID/spec.py: SCENES = [dict(d=sec, bg='dark'|'cream', cam='wide'|'close'|'push'|'pan',
      chars=[dict(k='w'|'m', x=, pose=, expr=, f=1|-1, look=, extra=)], items=[('n'|'h'|'b'|'t'|'num', txt)],
      els=[(off, 'emoji'|'hearts'|'rain'|'stamp'|'notif', {...})], fx=('flash','shake','punch'), snd='hit'|'whoosh'|None,
      kind=None|'tvoff'|'product'|'end')]"""
import os, sys, math, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cartoon as CT

VID = os.environ.get("VID", "c01"); W, H, FPS = 1080, 1920, 30
SPEC = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SPEC)
WHITE, BURG, GOLD, INK = (252, 246, 238), (128, 26, 48), (226, 182, 98), (70, 10, 24)
FD = "fonts/"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 2.0; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

SC = []; T = 0.0
for s in SPEC["SCENES"]:
    d = s.get("d", 2.0); s2 = dict(s, t=T, e=T + d, d=d)
    stg = s.get("stg", 0.25)
    s2["items"] = [(T + (it[2] if len(it) > 2 else 0.05 + j * stg), it[0], it[1]) for j, it in enumerate(s.get("items", []))]
    s2["els"] = [(T + off, k, dict(p)) for off, k, p in s.get("els", [])]
    SC.append(s2); T += d
DUR = T

@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)

# ---------------------------------------------------------------- backgrounds
def _grad(c0, c1, cy=0.42):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.clip(np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * cy) / (H * 0.62)) ** 2), 0, 1)[..., None]
    return np.array(c0, np.float32) * (1 - d) + np.array(c1, np.float32) * d
DARK = _grad((54, 12, 26), (10, 3, 7)); CREAMBG = _grad((250, 242, 228), (222, 204, 180))
rng0 = np.random.default_rng(4)
SMOKE = np.array(Image.fromarray((rng0.random((60, 34)) * 255).astype(np.uint8)).resize((W, H * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(60))).astype(np.float32) / 255
STARS = [(rng0.uniform(30, W - 30), rng0.uniform(60, H - 60), rng0.uniform(2, 5), rng0.uniform(0, 6)) for _ in range(46)]
def bg_img(kind, t):
    if kind == "cream":
        a = CREAMBG.copy()
    else:
        off = int(t * 40) % H; sm = SMOKE[off:off + H][..., None]
        a = DARK + (sm - 0.5) * np.array([60, 22, 34], np.float32) * 0.9
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    if kind != "cream":
        d = ImageDraw.Draw(im)
        for x, y, r, ph in STARS:
            k = 0.35 + 0.65 * max(0, math.sin(t * 2.2 + ph)); rr = r * (0.6 + 0.4 * k)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=GOLD + (int(200 * k),))
    return im

# ---------------------------------------------------------------- sprites
@functools.lru_cache(None)
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / max(im.size); return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
def wrap(txt, f, maxw):
    if "\n" in txt: return [l for part in txt.split("\n") for l in wrap(part, f, maxw)]
    words = txt.split(" "); lines = [""]
    for w_ in words:
        tt = (lines[-1] + " " + w_).strip()
        if f.getlength(tt, direction="rtl") <= maxw or not lines[-1]: lines[-1] = tt
        else: lines.append(w_)
    return lines
@functools.lru_cache(None)
def item_img(kind, txt, dark):
    fg = WHITE if dark else BURG
    if kind == "num":
        im = Image.new("RGBA", (72, 72)); d = ImageDraw.Draw(im); d.ellipse((4, 4, 68, 68), fill=GOLD + (255,) if dark else BURG + (255,))
        d.text((36, 39), txt, font=font("Tajawal-ExtraBold.ttf", 42), fill=(INK if dark else WHITE) + (255,), anchor="mm"); return im
    size = {"t": 76, "n": 62, "h": 62, "b": 52, "s": 58}[kind]; f = font("Tajawal-ExtraBold.ttf", size)
    maxw = 940 if kind != "b" else 900
    while False: size -= 4; f = font("Tajawal-ExtraBold.ttf", size)
    lines = wrap(txt, f, maxw); lh = int(size * 1.28); tw = max(f.getlength(l, direction="rtl") for l in lines)
    if kind == "h":   # gold highlight bar(s), one per line, tight
        w = int(tw) + 60; h = lh * len(lines) + 6
        im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
        for j, l in enumerate(lines):
            lw_ = f.getlength(l, direction="rtl") + 52; y0 = j * lh
            d.rectangle((w / 2 - lw_ / 2, y0 + 2, w / 2 + lw_ / 2, y0 + lh - 4), fill=GOLD + (255,))
            d.text((w / 2, y0 + lh / 2), l, font=f, fill=INK + (255,), anchor="mm", direction="rtl")
        return im
    if kind == "b":
        w, h = int(tw) + 80, lh * len(lines) + 44
        im = Image.new("RGBA", (w + 12, h + 12)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((6, 6, w + 6, h + 6), 22, fill=(46, 8, 20, 150) if dark else (255, 250, 242, 230), outline=GOLD + (255,), width=4)
        for j, l in enumerate(lines): d.text((w / 2 + 6, 6 + 22 + lh * j + lh / 2), l, font=f, fill=fg + (255,), anchor="mm", direction="rtl")
        return im
    w, h = int(tw) + 40, lh * len(lines) + 16
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    for j, l in enumerate(lines): d.text((w / 2, 8 + lh * j + lh / 2), l, font=f, fill=fg + (255,), anchor="mm", direction="rtl")
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); a = Image.new("L", (w, h), 0); a.paste(im.getchannel("A"), (0, 4))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * (0.55 if dark else 0.15)))); sh.alpha_composite(im); return sh
@functools.lru_cache(None)
def pill(txt, size=50):
    f = font("Tajawal-ExtraBold.ttf", size); w = int(f.getlength(txt, direction="rtl")) + 80; h = int(size * 1.9)
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=GOLD + (255,))
    d.text((w / 2, h / 2 + 3), txt, font=f, fill=INK + (255,), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def stamp_img(txt):
    f = font("Tajawal-ExtraBold.ttf", 70); w = int(f.getlength(txt, direction="rtl")) + 80; h = 130
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((4, 4, w - 5, h - 5), 18, fill=(190, 24, 40, 230), outline=WHITE + (255,), width=7)
    d.text((w / 2, h / 2 + 3), txt, font=f, fill=WHITE + (255,), anchor="mm", direction="rtl"); return im.rotate(-10, expand=True, resample=Image.BICUBIC)
@functools.lru_cache(None)
def notif(who, msg):
    w, h = 940, 220; im = Image.new("RGBA", (w + 80, h + 80)); sh = Image.new("RGBA", im.size)
    ImageDraw.Draw(sh).rounded_rectangle((40, 52, w + 40, h + 52), 44, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((40, 40, w + 40, h + 40), 44, fill=(246, 241, 236, 250))
    ix = w + 40 - 34 - 96; d.rounded_rectangle((ix, 70, ix + 96, 166), 24, fill=(52, 199, 89, 255))
    e = emoji("💬", 60); im.alpha_composite(e, (ix + 48 - e.width // 2, 118 - e.height // 2)); rx = ix - 26
    d.text((rx, 80), "رسائل", font=font("Tajawal-Bold.ttf", 28), fill=(130, 124, 120, 255), anchor="ra", direction="rtl")
    d.text((80, 80), "الآن", font=font("Tajawal-Bold.ttf", 28), fill=(130, 124, 120, 255), anchor="la", direction="rtl")
    d.text((rx, 124), who, font=font("Tajawal-ExtraBold.ttf", 40), fill=(20, 16, 14, 255), anchor="ra", direction="rtl")
    d.text((rx, 178), msg, font=font("Tajawal-Bold.ttf", 40), fill=(40, 34, 30, 255), anchor="ra", direction="rtl"); return im
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BOOK = fit(Image.open("assets/book.png").convert("RGBA"), 600); APP = fit(Image.open("assets/app.png").convert("RGBA"), 660)
LOGO = fit(Image.open("assets/logo.png").convert("RGBA"), 300)
@functools.lru_cache(None)
def rays_img():
    im = Image.new("RGBA", (1500, 1500)); d = ImageDraw.Draw(im); c = 750
    for i in range(18):
        a0 = i * 2 * math.pi / 18; a1 = a0 + 0.11
        d.polygon([(c, c), (c + 900 * math.cos(a0), c + 900 * math.sin(a0)), (c + 900 * math.cos(a1), c + 900 * math.sin(a1))], fill=GOLD + (40,))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((150, 150, 1350, 1350), fill=255)
    a = (np.asarray(im.getchannel("A")).astype(np.float32) * np.asarray(m.filter(ImageFilter.GaussianBlur(160))) / 255).astype(np.uint8)
    im.putalpha(Image.fromarray(a)); return im
def shine(im, v):
    if v <= 0 or v >= 1: return im
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    band = np.clip(1 - np.abs(xx + yy * 0.6 - (-0.3 * (w + h) + v * 1.6 * (w + h))) / 70, 0, 1) ** 2
    a = np.asarray(im).astype(np.float32); a[..., :3] += band[..., None] * 150 * (a[..., 3:4] / 255)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")

def paste(img, im, cx, cy, a=1.0, s=1.0):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 0.999: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x = int(cx - im.width / 2); y = int(cy - im.height / 2)
    l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: img.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

# ---------------------------------------------------------------- characters
def chars_layer(s, t):
    cam = s.get("cam", "wide"); u = t - s["t"]
    sc, fy = (128, 2060) if cam == "close" else (80, 1790)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
    st = s.get("set")
    if st == "sofa": CT.sofa(c, 540, fy - 0.6 * sc, sc)
    if st == "cafe":
        for ch in s.get("chars", []): CT.chair(c, ch["x"] - 0.2 * sc * ch.get("f", 1), fy - 0.15 * sc, sc, ch.get("f", 1))
    for i, ch in enumerate(s.get("chars", [])):
        k = eo((u - ch.get("in", 0)) / 0.25)
        if k <= 0: continue
        x = ch["x"] + ch.get("slide", 0) * (1 - k); y = fy + math.sin(t * 2.4 + i) * 4 - (1 - k) * 30
        ss = sc * ch.get("s", 1.0)
        # floor shadow
        if cam != "close":
            c.save(); c.translate(x, y); c.scale(ss * 1.5, ss * 0.28); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.22 * k); c.fill()
        CT.person(c, ch["k"], x, y, ss, ch.get("pose", "down"), ch.get("expr", "smile"), ch.get("f", 1), ch.get("look", 0.0), ch.get("extra"), t, ch.get("tilt", 0))
    if st == "cafe": CT.cafe(c, 540, fy - 0.1 * sc, sc, t)
    b = np.ndarray((H, W, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]
    a = b[..., 3:4].astype(np.float32) / 255; rgb = np.where(a > 0, b[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255)
    return Image.fromarray(np.concatenate([rgb, a * 255], 2).astype(np.uint8), "RGBA")

def draw_el(img, t, t0, kind, p):
    u = t - t0
    if u < 0: return
    out = p.get("out"); fa = 1 - eo((u - out) / 0.2) if out and u > out else 1
    if fa <= 0: return
    if kind == "emoji":
        s = back(u / 0.28) * (1 + p.get("pulse", 0) * math.sin(t * 10)); bob = math.sin((t + p.get("ph", 0)) * 3.2) * 6
        paste(img, emoji(p["ch"], p.get("size", 110)), p["x"], p["y"] + bob + p.get("drift", 0) * u, fa, s)
    elif kind == "hearts":
        (x0, y0), (x1, y1) = p["a"], p["b"]
        for i in range(p.get("n", 4)):
            v = clamp((u - i * 0.18) / 0.7)
            if v <= 0: continue
            x = x0 + (x1 - x0) * eo(v); y = y0 + (y1 - y0) * eo(v) - math.sin(v * math.pi) * 120
            paste(img, emoji(p.get("ch", "❤️"), 62), x, y, fa, back(v / 0.4))
    elif kind == "float":   # hearts / emojis floating up
        r = random.Random(p.get("seed", 2))
        for i in range(p.get("n", 10)):
            x = r.uniform(80, 1000); dl = r.uniform(0, 1.0); sp = r.uniform(160, 320); sz = r.randint(44, 84)
            v = u - dl
            if v > 0: paste(img, emoji(p.get("ch", "❤️"), sz), x + math.sin(t * 2 + i) * 20, p.get("y", 1700) - sp * v, fa * clamp(1.6 - v * 0.6), 1)
    elif kind == "rain":
        r = random.Random(p.get("seed", 3))
        for i in range(p.get("n", 14)):
            x = r.uniform(60, 1020); sp = r.uniform(800, 1300); dl = r.uniform(0, 0.5); sz = r.randint(60, 100)
            y = -80 + sp * (u - dl)
            if u > dl: paste(img, emoji(p["ch"], sz), x, y, fa)
    elif kind == "stamp":
        k = clamp(u / 0.18); paste(img, stamp_img(p["txt"]), p["x"], p["y"], k * fa, 2.4 - 1.4 * eo(k))
    elif kind == "notif":
        k = back(u / 0.26); y = p.get("y", 820) - 400 * (1 - eo(u / 0.18))
        paste(img, notif(p["who"], p["msg"]), 540, y, fa * eo(u / 0.08), 1.16 - 0.16 * k)

def items_block(img, s, t, dark):
    its = [(t0, k, x) for t0, k, x in s["items"]]
    if not its: return
    ims = [item_img(k, x, dark) for _, k, x in its]
    gap = 14; tot = sum(i.height for i in ims) + gap * (len(ims) - 1)
    y = s.get("ty", 200 if s.get("chars") else 570)
    for (t0, k, x), im in zip(its, ims):
        u = t - t0
        if u >= 0:
            kk = eo(u / 0.4); paste(img, im, W / 2, y + im.height / 2 + 18 * (1 - kk), kk)
        y += im.height + gap

def scene_at(t):
    for i, s in enumerate(SC):
        if s["t"] <= t < s["e"]: return i, s
    return len(SC) - 1, SC[-1]

_nox = [False]
def render(t, force=None):
    i, s = (force, SC[force]) if force is not None else scene_at(t); u = t - s["t"]; kind = s.get("kind")
    if kind == "tvoff":   # collapse previous frame to a line, then dot, then black
        prev = render(s["t"] - 1 / FPS); v = u / s["d"]
        img = Image.new("RGB", (W, H), (0, 0, 0) if v >= 0.2 else (70, 70, 70))
        if v < 0.2:
            hh = max(4, int(H * (1 - eo(v / 0.2)))); im = prev.resize((W, hh), Image.BILINEAR)
            a = np.asarray(im).astype(np.float32) * (1 + 1.5 * v); img.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (0, (H - hh) // 2))
        elif v < 0.2:
            ww = max(6, int(W * (1 - eo((v - 0.45) / 0.3)))); ImageDraw.Draw(img).rectangle(((W - ww) // 2, H // 2 - 3, (W + ww) // 2, H // 2 + 3), fill=(255, 255, 255))
        return img
    dark = s.get("bg", "dark") != "cream"
    img = bg_img(s.get("bg", "dark"), t)
    if kind == "product":
        k = eo(u / 0.6); cy = 1330
        paste(img, rays_img().rotate(t * 12, resample=Image.BILINEAR), 540, cy, k * 0.5)
        gl = Image.new("RGBA", (900, 900)); ImageDraw.Draw(gl).ellipse((150, 150, 750, 750), fill=(200, 60, 60, int(120 * k))); paste(img, gl.filter(ImageFilter.GaussianBlur(90)), 540, cy)
        v = (u - 0.6) / 0.9; fb = math.sin(t * 2.2) * 8
        paste(img, shine(BOOK, v), 380 - 260 * (1 - k), cy + 20 + fb, k, 0.85 + 0.15 * k)
        paste(img, shine(APP, v - 0.1), 720 + 260 * (1 - k), cy - fb, k, 0.85 + 0.15 * k)
        rr_ = random.Random(7)
        for j in range(8):
            sx, sy = rr_.uniform(120, 960), rr_.uniform(cy - 400, cy + 380); tw = max(0, math.sin(t * 3 + rr_.uniform(0, 6))) * k
            if tw > 0.05: paste(img, emoji("✨", 64), sx, sy, tw, 0.6 + 0.5 * tw)
        if u > s.get("pill_at", 3.3):
            uu = u - s.get("pill_at", 3.3); paste(img, pill(s.get("pill", "الرابط أعلى صفحتي")), 490, 1800, eo(uu / 0.15), back(uu / 0.3) * (1 + 0.03 * math.sin(t * 7)))
            paste(img, emoji(s.get("pe", "👆"), 90), 905, 1790 - abs(math.sin(t * 6)) * 28, eo((uu - 0.2) / 0.2))
    if kind == "end":
        k = eo(u / 0.4)
        paste(img, BOOK, 390, 1480, 0.28, 0.8); paste(img, APP, 690, 1460, 0.28, 0.8)
        paste(img, LOGO, 540, 860, k, 0.8 + 0.2 * k)
        ImageDraw.Draw(img).text((540, 1080), "د. مها أحمد", font=font("Tajawal-ExtraBold.ttf", 64), fill=GOLD + (int(255 * k),), anchor="mm", direction="rtl")
    if s.get("chars"): img.alpha_composite(chars_layer(s, t))
    for t0, k_, p in s["els"]:
        if not p.get("top"): draw_el(img, t, t0, k_, p)
    items_block(img, s, t, dark)
    for t0, k_, p in s["els"]:
        if p.get("top"): draw_el(img, t, t0, k_, p)
    if kind != "end":
        ImageDraw.Draw(img).text((W // 2, 66), "د. مها أحمد", font=font("Tajawal-Bold.ttf", 30), fill=(WHITE if dark else BURG) + (210,), anchor="mm", direction="rtl")
    img = img.convert("RGB"); fx = s.get("fx", ()); cam = s.get("cam", "wide")
    z = 1.0 + (0.05 * eo(u / s["d"]) if cam == "push" else 0); dx = dy = 0
    if cam == "pan": dx = -30 + 60 * eo(u / s["d"]); z = max(z, 1.06)
    if "punch" in fx: z += 0.07 * (1 - eo(u / 0.22))
    if "shake" in fx:
        z += 0.12 * (1 - eo(u / 0.25))
        if u < 0.45: r = random.Random(int(t * 30)); amp = 28 * (1 - u / 0.45); dx += r.uniform(-amp, amp); dy += r.uniform(-amp, amp); z = max(z, 1.06)
    if z > 1.001:
        cw, ch = W / z, H / z; x0 = clamp((W - cw) / 2 + dx, 0, W - cw); y0 = clamp((H - ch) / 2 + dy, 0, H - ch)
        img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    XF = 0.4   # calm crossfade from the previous scene (as in the 400K original)
    if i and SC[i - 1].get("kind") != "tvoff" and u < XF and not _nox[0]:
        _nox[0] = True; prv = render(t, i - 1); _nox[0] = False
        img = Image.blend(prv, img, eo(u / XF))
    if "flash" in fx and u < 0.22:
        kk = (1 - u / 0.22) ** 2; colr = (235, 25, 40) if "flash" in fx else (255, 255, 255)
        a = np.asarray(img).astype(np.float32); a = a * (1 - 0.75 * kk) + np.array(colr) * 0.75 * kk; img = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    if i and SC[i - 1].get("kind") == "tvoff" and u < 0.3:
        img = Image.blend(Image.new("RGB", (W, H)), img, eo(u / 0.3))
    return img

# ---------------------------------------------------------------- SFX
def sfx_times():
    ev = []
    for i, s in enumerate(SC):
        if s.get("kind") == "tvoff": ev.append((s["t"], "tvoff")); continue
        if s.get("snd"): ev.append((s["t"], s["snd"]))
        elif i: ev.append((s["t"], "swish"))
        if s.get("kind") == "product": ev += [(s["t"] - 0.9, "riser"), (s["t"], "boom"), (s["t"] + 0.6, "shimmer"), (s["t"] + 1.3, "ting")]
        if s.get("kind") == "end": ev.append((s["t"], "shimmer"))
        for t0, k, x in s["items"]: ev.append((t0, "pop" if k in ("num", "h", "b") else "tick"))
        for t0, k, p in s["els"]:
            if k in ("emoji", "hearts", "float"): ev.append((t0, "pop"))
            if k == "stamp": ev.append((t0, "thud"))
            if k == "rain": ev.append((t0, "coins"))
            if k == "notif": ev.append((t0, "ding"))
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
            m = M(.03); add(t0, 0.07 * rng.normal(0, 1, len(m)) * np.exp(-m * 200))
        elif kd == "thud":
            m = M(.4); add(t0, 0.5 * np.sin(2 * np.pi * (95 - 50 * m) * m) * np.exp(-m * 11) + 0.12 * rng.normal(0, 1, len(m)) * np.exp(-m * 60))
        elif kd == "hit":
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
                m = M(.12); f = rng.uniform(3000, 5200); add(t0 + k * 0.08, 0.06 * np.sin(2 * np.pi * f * m) * np.exp(-m * 40))
        elif kd == "riser":
            m = M(0.9); e = (m / 0.9) ** 2; x = rng.normal(0, 1, len(m)); add(t0, 0.18 * (x - lp(x, 20)) * e + 0.08 * np.sin(2 * np.pi * np.cumsum(200 + 900 * m) / SR) * e)
        elif kd == "tvoff":
            m = M(.45); add(t0, 0.18 * np.sin(2 * np.pi * np.cumsum(4000 * np.exp(-m * 9) + 80) / SR) * np.exp(-m * 5)); m2 = M(.05); add(t0 + 0.3, 0.2 * rng.normal(0, 1, len(m2)) * np.exp(-m2 * 80))
        elif kd in ("whoosh", "swish"):
            d = .7 if kd == "whoosh" else .32; m = M(d); e = np.sin(np.pi * m / d) ** 2; w_ = lp(rng.normal(0, 1, len(m)), 30 if kd == "whoosh" else 12)
            add(max(0, t0 - (0.12 if kd == "swish" else 0)), (0.6 if kd == "whoosh" else 0.45) * w_ * e)
    out *= 0.9 / max(1e-6, np.abs(out).max())
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    w = wave.open(f"{VID}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "stills":
        for ts in sys.argv[2:]: render(float(ts)).save(f"{VID}/m_{ts}.png")
    elif a == "dur": print(DUR)
    elif a == "scenes":
        for i, s in enumerate(SC): print(i, round(s["t"], 2), s["d"], " / ".join(x[2] for x in s["items"]))
    elif a == "audio": audio(); print("audio ok")
    else:
        f0, f1 = int(sys.argv[1]), int(sys.argv[2])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", f"{VID}/part_{f0:05d}.mp4"], stdin=subprocess.PIPE)
        for fi in range(f0, f1): p.stdin.write(np.asarray(render(fi / FPS)).tobytes())
        p.stdin.close(); p.wait()
