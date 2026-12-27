"""Flat-character voiceover reel engine (dark maroon style).
usage: VID=f01 python3 flat_engine.py stills t1 t2 ... | dur | audio | <f0> <f1>
reads $VID/spec.py :  DUR, FLARE=(t0,t1), SCENES=[dict(t=, lines=[(t,txt,'c'|'s')], els=[(t,kind,{...})])]"""
import os, sys, math, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import flat, flat_bg, flat_rig

VID = os.environ.get("VID", "f01"); W, H, FPS = 1080, 1920, 30
SPEC = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SPEC)
SC, DUR = SPEC["SCENES"], SPEC["DUR"]; FL = SPEC.get("FLARE")
for i, s in enumerate(SC): s["e"] = SC[i + 1]["t"] if i + 1 < len(SC) else DUR + 1
CREAM, SALMON = (225, 195, 158), (233, 134, 102)
FD = "fonts/"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):  # overshoot pop 0->1.15->1
    t = clamp(t); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)

THEME = SPEC.get("THEME")   # "book": the book-cover identity (white studio bg, blood red, black)
if THEME == "book":
    flat.C.update(hijab=(22, 20, 20), abaya=(30, 28, 28), inner=(150, 14, 22), cream=(232, 226, 222), top=(205, 200, 196),
                  collar=(150, 14, 22), pants=(34, 32, 34), screen=(170, 20, 28), phone_w=(60, 56, 56))
    BG = Image.fromarray(flat_bg.make_bg_book(base_rgb=tuple(SPEC.get("BGTINT", (250, 248, 247))))).convert("RGBA")   # BGTINT: per-reel studio colour
else:
    BG = Image.fromarray(flat_bg.make_bg()).convert("RGBA")
GLOW = (168, 16, 24) if THEME == "book" else (200, 40, 30)

# ---------------------------------------------------------------- sprites
def cairo_img(w, h, draw):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); draw(c)
    b = np.ndarray((h, w, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]
    a = b[..., 3:4].astype(np.float32) / 255; rgb = np.where(a > 0, b[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255)
    return Image.fromarray(np.concatenate([rgb, a * 255], 2).astype(np.uint8), "RGBA")
@functools.lru_cache(None)
def person(kind, sc):
    k = 1.875 * sc; w, h = int(130 * k), int(305 * k)
    return cairo_img(w, h, lambda c: flat.person(c, kind, w / 2, h - 2, k))   # anchor bottom-centre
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
def bubble(txt):
    f = font("Tajawal-Bold.ttf", 34); w = int(f.getlength(txt, direction="rtl")) + 56; h = 70
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=(236, 212, 182, 255))
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=(70, 32, 22, 255), anchor="mm", direction="rtl"); return im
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
def secret_card():
    w, h = 430, 250; im = Image.new("RGBA", (w + 120, h + 120)); g = Image.new("RGBA", im.size); ImageDraw.Draw(g).rounded_rectangle((60, 60, w + 60, h + 60), 30, fill=(220, 40, 30, 120))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(28))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 60, w + 60, h + 60), 30, fill=(196, 34, 28, 255))
    ln = Image.new("RGBA", im.size); dl = ImageDraw.Draw(ln)
    for y, xs in ((130, [(120, 220), (250, 330), (360, 430)]), (190, [(140, 260), (290, 410)]), (250, [(110, 190), (220, 300), (330, 440)])):
        for a, b in xs: dl.rounded_rectangle((a + 20, y, b + 20, y + 22), 10, fill=(255, 225, 215, 230))
    im.alpha_composite(ln.filter(ImageFilter.GaussianBlur(5))); return im
@functools.lru_cache(None)
def door_img(open_k):
    w, h = 270, 470; im = Image.new("RGBA", (w + 20, h + 20)); d = ImageDraw.Draw(im)
    d.rectangle((10, 10, w + 10, h + 10), fill=(150, 34, 30, 255))
    d.rectangle((24, 24, w - 4, h + 10), fill=(22, 6, 4, 255))
    pw = int((w - 28) * (1 - 0.82 * open_k))
    if pw > 4:
        d.rectangle((24, 24, 24 + pw, h + 10), fill=(178, 44, 38, 255), outline=(120, 26, 22, 255), width=3)
        kx = 24 + pw - 30 if open_k < 0.5 else 24 + pw - 14; d.ellipse((kx - 8, h // 2 - 8, kx + 8, h // 2 + 8), fill=(226, 182, 98, 255))
    return im
@functools.lru_cache(None)
def stamp_img(txt):
    f = font("Tajawal-ExtraBold.ttf", 64); w = int(f.getlength(txt, direction="rtl")) + 70; h = 120
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((4, 4, w - 5, h - 5), 18, fill=(40, 30, 26, 190), outline=(240, 222, 200, 255), width=6)
    d.text((w / 2, h / 2 + 2), txt, font=f, fill=(240, 222, 200, 255), anchor="mm", direction="rtl"); return im.rotate(-14, expand=True, resample=Image.BICUBIC)
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BOOK = fit(Image.open("assets/book.png").convert("RGBA"), 560); APP = fit(Image.open("assets/app.png").convert("RGBA"), 600)
@functools.lru_cache(None)
def text_img(txt, col):
    size = 108; f = font("Lateef-ExtraBold.ttf", size)
    while f.getlength(txt, direction="rtl") > 960 and size > 60: size -= 4; f = font("Lateef-ExtraBold.ttf", size)
    bb = f.getbbox(txt, direction="rtl"); w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 50
    t = Image.new("RGBA", (w, h)); ImageDraw.Draw(t).text((20 - bb[0], 25 - bb[1]), txt, font=f, fill=col + (255,), direction="rtl", stroke_width=2, stroke_fill=col + (255,))
    sh = Image.new("RGBA", (w, h + 10), (10, 2, 0, 0)); sh.putalpha(Image.new("L", (w, h + 10), 0)); a = Image.new("L", (w, h + 10), 0); a.paste(t.getchannel("A"), (0, 8))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.75))); sh.alpha_composite(t, (0, 0)); return sh

# ---------------------------------------------------------------- compositing helpers
def paste(img, im, cx, cy, a=1.0, s=1.0, anchor="c"):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 0.999: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x = int(cx - im.width / 2); y = int(cy - im.height / 2) if anchor == "c" else int(cy - im.height)
    img.alpha_composite(im, (x, y)) if 0 <= x and 0 <= y and x + im.width <= W and y + im.height <= H else _safe(img, im, x, y)
def _safe(img, im, x, y):
    l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: img.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

# ---------------------------------------------------------------- expressive actor (flat_rig)
CONT = {"laugh": "bounce", "excited": "bounce", "cry": "sob", "angry": "tremble", "worry": "shiver", "shock": "", "happy": "sway"}
SLUMP = {"sad": 0.975, "cry": 0.965, "down": 0.965, "hurt": 0.98}
def actor_img(p, t, u):
    acts = p["acts"]; i = max([j for j, a in enumerate(acts) if a[0] <= t] or [0]); t0, mood, pose, o = acts[i]
    v = clamp((t - t0) / 0.26)
    L1, R1, pr, eb = flat_rig.hand_targets(p["k"], pose)
    if i > 0 and v < 1:
        L0, R0, pr0, _ = flat_rig.hand_targets(p["k"], acts[i - 1][2]); k = eo(v)
        L1 = (L0[0] + (L1[0] - L0[0]) * k, L0[1] + (L1[1] - L0[1]) * k); R1 = (R0[0] + (R1[0] - R0[0]) * k, R0[1] + (R1[1] - R0[1]) * k)
        if v < 0.5: pr = (None, None)
    L1, R1 = list(L1), list(R1)
    if pose == "wave": R1[0] += 12 * math.sin(t * 13)
    if pose == "fists": L1[1] += 3 * math.sin(t * 31); R1[1] += 3 * math.sin(t * 29)
    if pose == "wipe": R1[0] += 4 * math.sin(t * 9)
    if pose == "count": R1[1] += 3 * math.sin(t * 6)
    if pose == "point": R1[0] += 4 * math.sin(t * 7)
    if pose == "head": L1[0] += 2 * math.sin(t * 8); R1[0] -= 2 * math.sin(t * 8)
    # x / walk
    x = p["x"]; walking = False
    for j in range(i + 1):
        tj, _, _, oj = acts[j]
        if "x" in oj:
            d = oj.get("d", 0.6); w_ = clamp((t - tj) / d); x = x + (oj["x"] - x) * eo(w_)
            if j == i and 0 < w_ < 1: walking = True
    flip = p.get("flip", False)
    for j in range(i + 1):
        if "flip" in acts[j][3]: flip = acts[j][3]["flip"]
    sx = sy = 1.0; dy = 0; rot = 0.0; dx = 0
    # idle life
    sy *= 1 + 0.008 * math.sin(t * 2.1 + p["x"]); rot += 0.006 * math.sin(t * 1.3 + p["x"])
    c_ = CONT.get(mood, "")
    if c_ == "bounce": dy -= abs(math.sin(t * 9)) * 9
    elif c_ == "sob": dy += 2 * math.sin(t * 22); sy *= 1 + 0.012 * math.sin(t * 11)
    elif c_ == "tremble": dx += 2.5 * math.sin(t * 37)
    elif c_ == "shiver": dx += 1.5 * math.sin(t * 29)
    elif c_ == "sway": rot += 0.025 * math.sin(t * 3)
    sl = SLUMP.get(mood, 1.0); sy *= 1 - (1 - sl) * eo(v)
    if walking:
        dy -= abs(math.sin(t * 12)) * 10; L1[0] += 10 * math.sin(t * 12); R1[0] -= 10 * math.sin(t * 12)
    fx = o.get("fx", ""); tau = t - t0
    if "jump" in fx and tau < 0.5: dy -= 70 * math.sin(math.pi * tau / 0.5); sy *= 1 + 0.06 * math.sin(math.pi * tau / 0.5)
    if "shake" in fx and tau < 0.6: dx += 14 * math.sin(tau * 42) * (1 - tau / 0.6)
    if "nod" in fx and tau < 0.6: dy += 6 * abs(math.sin(tau * 16)) * (1 - tau / 0.6)
    if "recoil" in fx: k_ = clamp(tau / 0.18); rot += -0.12 * (1 - k_) * (1 if not flip else -1) if tau < 0.5 else 0; dx += -24 * math.sin(math.pi * clamp(tau / 0.5))
    if "spin" in fx and tau < 0.4: sx *= math.cos(tau / 0.4 * 2 * math.pi)
    if "flip" in o and tau < 0.22: sx *= abs(math.cos(tau / 0.22 * math.pi)) * 0.9 + 0.1
    rot += math.radians(o.get("lean", 0)) * eo(tau / 0.4)
    if mood != acts[i - 1][1] if i > 0 else True: pop = 1 + 0.05 * math.sin(math.pi * clamp(tau / 0.25))
    else: pop = 1
    blink = ((t + p["x"] * 0.01) % 3.1) < 0.11
    k = 1.875 * p.get("s", 1.0) * pop; w, h = int(300 * k), int(360 * k)
    gz = o.get("gaze", (0, 0))
    def d(c):
        c.translate(w / 2, h - 4); c.rotate(rot); c.scale(k * sx * (-1 if flip else 1), k * sy)
        flat_rig.draw(c, p["k"], mood, tuple(L1), tuple(R1), pr, eb, t, blink, gz)
    return cairo_img(w, h, d), x + dx, dy

def draw_el(img, t, t0, kind, p, st):
    u = t - t0
    if u < 0: return
    if kind == "actor":
        im, x, dy = actor_img(p, t, u); a = eo(u / 0.2) if p.get("fade", True) else 1
        out = p.get("out"); a *= 1 - eo((t - out) / 0.25) if out and t > out else 1
        paste(img, im, x, p["y"] + dy + 18 * (1 - eo(u / 0.3)), a, anchor="b")
    elif kind == "burst":   # emojis exploding out of a point (opening shock)
        r = random.Random(p.get("seed", 7))
        for i in range(p.get("n", 14)):
            ang = r.uniform(0, 2 * math.pi); sp = r.uniform(700, 1500); v = u - i * 0.015
            if v <= 0 or v > 1.6: continue
            x = p["x"] + math.cos(ang) * sp * v; y = p["y"] + math.sin(ang) * sp * v + 900 * v * v
            im = emoji(p["chs"][i % len(p["chs"])], r.choice((70, 90, 110))).rotate(r.uniform(-200, 200) * v, expand=True)
            paste(img, im, x, y, 1 - clamp((v - 1.1) / 0.5), back(v / 0.2))
    elif kind == "crack":   # red screen-crack from an impact point
        if u > p.get("d", 99): return
        r = random.Random(p.get("seed", 3)); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
        k = eo(u / 0.08); a = int(255 * (1 - clamp((u - p.get("d", 99) + 0.3) / 0.3)))
        for i in range(p.get("n", 11)):
            ang = i / p.get("n", 11) * 2 * math.pi + r.uniform(-0.2, 0.2); x, y = p["x"], p["y"]; L = r.uniform(300, 900) * k
            pts = [(x, y)]
            for j in range(6):
                ang += r.uniform(-0.45, 0.45); x += math.cos(ang) * L / 6; y += math.sin(ang) * L / 6; pts.append((x, y))
            d.line(pts, fill=(160, 14, 22, a), width=max(2, 9 - i % 4 * 2), joint="curve")
        d.ellipse((p["x"] - 40, p["y"] - 40, p["x"] + 40, p["y"] + 40), outline=(160, 14, 22, a), width=6)
        img.alpha_composite(lay)
    elif kind == "person":
        sc = p.get("s", 1.0); sp = person(p["k"], sc); a = eo(u / 0.18) if p.get("fade", True) else 1
        x, y = p["x"], p["y"]
        if p.get("orbit"):
            th = (u * 1.25 + p.get("ph", 0)) ; x = p["x"] + p["rx"] * math.cos(th); y = p["y"] + p["ry"] * math.sin(th)
            if (math.sin(th) < 0) != p.get("front", False): return
        if p.get("lean"):
            k = eo((u - p.get("ld", 0)) / 0.6); x += p["lean"][0] * k; ang = p["lean"][1] * k
            sp = sp.rotate(ang, expand=True, resample=Image.BICUBIC, center=(sp.width / 2, sp.height))
        if p.get("zoom"): sc2 = 1 + p["zoom"] * eo(u / 0.5); sp = sp.resize((int(sp.width * sc2), int(sp.height * sc2)), Image.BILINEAR)
        if p.get("flip"): sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
        paste(img, sp, x, y, a, anchor="b")
    elif kind == "emoji":
        s = back(u / 0.32); bob = math.sin((t + p.get("ph", 0)) * 3.2) * 7
        out = p.get("out"); a = 1 - eo((t - out) / 0.3) if out and t > out else 1
        dy = p.get("drift", 0) * u
        paste(img, emoji(p["ch"], p.get("size", 80)), p["x"], p["y"] + bob + dy, a, s)
    elif kind == "qcards":
        for i, (x, y) in enumerate(p["pos"]):
            fl = p.get("flip", [None, None])[i]; s = back((u - i * 0.12) / 0.32)
            sx = 1.0; front = True
            if fl:
                v = clamp((t - fl[0]) / 0.32); sx = abs(math.cos(v * math.pi)); front = v < 0.5
            im = qcard(True) if front else qcard(False, fl[1])
            if sx < 0.999: im = im.resize((max(1, int(im.width * sx)), im.height))
            paste(img, im, x, y, 1, s * p.get("sc", 1))
            if fl and not front:
                paste(img, pill(fl[2], 34), x, y + 190 * p.get("sc", 1), eo((t - fl[0] - 0.2) / 0.25), back((t - fl[0] - 0.2) / 0.3))
            if p.get("locks") and t > p["locks"] + i * 0.15:
                paste(img, emoji("🔒", 62), x + 70, y + 100, 1, back((t - p["locks"] - i * 0.15) / 0.3))
    elif kind == "door":
        ok = eo((t - p["open"]) / 0.55) if t > p["open"] else 0
        paste(img, door_img(round(ok * 20) / 20), p["x"], p["y"], eo(u / 0.2))
    elif kind == "bubble":
        paste(img, bubble(p["txt"]), p["x"], p["y"], eo(u / 0.2), back(u / 0.3))
    elif kind == "pill":
        paste(img, pill(p["txt"], p.get("size", 34)), p["x"], p["y"], eo(u / 0.2), back(u / 0.3))
    elif kind == "stamp":
        k = clamp(u / 0.22); paste(img, stamp_img(p["txt"]), p["x"], p["y"], k, 2.2 - 1.2 * eo(k))
    elif kind == "secret":
        paste(img, secret_card(), p["x"], p["y"], eo(u / 0.2), 0.85 + 0.15 * eo(u / 0.3) + 0.012 * math.sin(t * 4))
    elif kind == "hearts":
        (x0, y0), (x1, y1) = p["a"], p["b"]
        for i in range(p.get("n", 3)):
            v = clamp((u - i * 0.28) / 0.7)
            if v <= 0: continue
            x = x0 + (x1 - x0) * eo(v); y = y0 + (y1 - y0) * eo(v) - math.sin(v * math.pi) * 110
            paste(img, emoji("❤️", 58), x, y + math.sin(t * 3 + i) * 6, 1, back(v / 0.4))
    elif kind == "halo":
        g = Image.new("RGBA", (520, 520)); ImageDraw.Draw(g).ellipse((60, 60, 460, 460), fill=GLOW + (int((70 if THEME == "book" else 120) * eo(u / 0.4)),))
        paste(img, g.filter(ImageFilter.GaussianBlur(40)), p["x"], p["y"])
    elif kind == "product":
        k = eo(u / 0.5); gl = Image.new("RGBA", (900, 900)); ImageDraw.Draw(gl).ellipse((120, 120, 780, 780), fill=((120, 110, 110) if THEME == "book" else (200, 60, 50)) + (int((60 if THEME == "book" else 110) * k),))
        paste(img, gl.filter(ImageFilter.GaussianBlur(90)), 540, 1150)
        paste(img, BOOK, 400, 1170 + 40 * (1 - k), k, 0.8 + 0.2 * k); paste(img, APP, 720, 1170 + 40 * (1 - k), k, 0.8 + 0.2 * k)
        if p.get("tag"): paste(img, pill(p["tag"], 38, bg=(120, 24, 26), fg=(240, 214, 180)), 540, 1560, eo((u - 0.6) / 0.3), back((u - 0.6) / 0.35))
    elif kind in ("word", "vs", "bars", "gauge", "icons", "checks", "arrow", "flashword"):
        import flat_gfx; flat_gfx.DARKBG = tuple(SPEC.get("TXT", (0, 0, 0)))[0] > 200; flat_gfx.draw(img, t, u, kind, p, paste, emoji)
    elif kind == "progress":
        k = clamp(u / p.get("d", 1.2)); bar = Image.new("RGBA", (260, 26)); d = ImageDraw.Draw(bar)
        d.rounded_rectangle((0, 0, 259, 25), 12, fill=(70, 30, 24, 255)); d.rounded_rectangle((0, 0, max(26, int(259 * k)), 25), 12, fill=SALMON + (255,))
        paste(img, bar, p["x"], p["y"], eo(u / 0.2))

def render(t):
    img = BG.copy(); i = max(j for j, s in enumerate(SC) if s["t"] <= t) if t >= SC[0]["t"] else 0; s = SC[i]; st = {}
    for t0, kind, p in s.get("els", []): draw_el(img, t, t0, kind, p, st)
    ys = s.get("ty", 470); lines = s.get("lines", [])
    for j, (t0, txt, c) in enumerate(lines):
        u = t - t0
        if u < 0: continue
        im = text_img(txt, SALMON if c == "s" else CREAM); k = eo(u / 0.22)
        paste(img, im, W / 2, ys + j * 112 + 12 * (1 - k), k)
    ImageDraw.Draw(img).text((W // 2, 1575), "د. مها أحمد", font=font("Tajawal-Bold.ttf", 30), fill=(150, 112, 92, 255), anchor="mm", direction="rtl")
    out = img.convert("RGB")
    if FL and FL[0] <= t < FL[1]: out = flare(out, (t - FL[0]) / (FL[1] - FL[0]), t)
    return out

def flare(im, u, t):
    a = np.asarray(im).astype(np.float32)
    if u < 0.45:   # pixel-block glitch
        r = random.Random(int(t * 30)); k = math.sin(u / 0.45 * math.pi)
        for _ in range(int(14 * k) + 2):
            bw, bh = r.randint(60, 260), r.randint(40, 140); x, y = r.randint(0, W - bw), r.randint(0, H - bh); dx = r.randint(-90, 90)
            src = a[y:y + bh, max(0, x + dx):max(0, x + dx) + bw]
            if src.shape[1] == bw: a[y:y + bh, x:x + bw] = src * r.uniform(0.6, 1.3)
        sh = int(12 * k); a[..., 0] = np.roll(a[..., 0], sh, 1); a[..., 2] = np.roll(a[..., 2], -sh, 1)
    else:          # warm light-leak burst
        v = (u - 0.45) / 0.55; k = math.sin(v * math.pi)
        yy, xx = np.ogrid[0:H, 0:W]; d = np.sqrt(((xx - W * 0.82) / 700.0) ** 2 + ((yy - H * 0.35) / 1100.0) ** 2)
        g = np.clip(1 - d, 0, 1)[..., None] ** 1.5 * k
        a = a + g * np.array([255, 190, 130]) * 1.1 + k * 40
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ---------------------------------------------------------------- audio (pad + sfx)
def sfx_times():
    ev = []
    for s in SC:
        for t0, kind, p in s.get("els", []):
            if kind in ("emoji", "bubble", "pill", "hearts", "qcards"): ev.append((t0, "pop"))
            if kind in ("stamp", "word"): ev.append((t0, "thud"))
            if kind in ("vs", "icons", "checks", "bars", "gauge"): ev.append((t0, "pop"))
            if kind == "flashword": ev.append((t0, "whoosh"))
            if kind == "product": ev.append((t0, "ting"))
            if kind == "door": ev.append((p["open"], "creak"))
            if kind == "qcards":
                for fl in p.get("flip", []):
                    if fl: ev.append((fl[0], "flip"))
    if FL: ev += [(FL[0], "glitch"), (FL[0] + 0.15, "whoosh")]
    return sorted(ev)
def audio():
    SR = 48000; n = int((DUR + 0.5) * SR); tt = np.arange(n) / SR; out = np.zeros(n)
    # dark ambient pad: D minor drone with slow swells
    for f, a in ((73.42, .5), (110.0, .32), (146.83, .22), (174.61, .16), (220.0, .08)):
        lfo = 0.6 + 0.4 * np.sin(2 * np.pi * (0.05 + f / 4000) * tt + f)
        out += a * lfo * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 1.003 * tt))
    rng = np.random.default_rng(1); nz = rng.normal(0, 1, n); k = np.exp(-np.arange(4000) / 900); nz = np.convolve(nz, k / k.sum(), "same")
    out += nz * 0.8; out *= 0.05 / np.abs(out).max()
    fade = np.minimum(1, tt / 1.5) * np.minimum(1, (DUR + 0.5 - tt) / 1.5); out *= fade
    def add(t0, x):
        i = int(t0 * SR); x = x[:max(0, n - i)]; out[i:i + len(x)] += x
    for t0, kd in sfx_times():
        if kd == "pop":
            m = np.arange(int(.09 * SR)) / SR; f = 700 + 500 * np.exp(-m * 40); add(t0, 0.16 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 45))
        elif kd == "flip":
            m = np.arange(int(.12 * SR)) / SR; add(t0, 0.10 * rng.normal(0, 1, len(m)) * np.exp(-m * 40))
        elif kd == "thud":
            m = np.arange(int(.35 * SR)) / SR; add(t0, 0.35 * np.sin(2 * np.pi * (90 - 40 * m) * m) * np.exp(-m * 12) + 0.08 * rng.normal(0, 1, len(m)) * np.exp(-m * 60))
        elif kd == "ting":
            m = np.arange(int(1.4 * SR)) / SR; add(t0, 0.12 * (np.sin(2 * np.pi * 1760 * m) + 0.5 * np.sin(2 * np.pi * 2640 * m)) * np.exp(-m * 3.5))
        elif kd == "creak":
            m = np.arange(int(.5 * SR)) / SR; add(t0, 0.05 * np.sign(np.sin(2 * np.pi * (180 + 60 * np.sin(m * 9)) * m)) * np.exp(-m * 5))
        elif kd == "glitch":
            m = np.arange(int(.45 * SR)) / SR; g = rng.normal(0, 1, len(m)); g = np.repeat(g[::40], 40)[:len(m)]; add(t0, 0.16 * g * (np.sin(m * 70) > 0))
        elif kd == "whoosh":
            m = np.arange(int(.7 * SR)) / SR; e = np.sin(np.pi * m / .7) ** 2; w_ = np.convolve(rng.normal(0, 1, len(m)), np.ones(30) / 30, "same"); add(t0, 0.5 * w_ * e)
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    w = wave.open(f"{VID}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()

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
