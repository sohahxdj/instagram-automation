"""Testimonial reels: hook → real customer reviews popping in as chat bubbles → product → «سيطرة» CTA.
Usage (from studio/): VID=../reels/<dir> python3 reviews_engine.py dur|audio|stills t..|f0 f1
Spec (<dir>/spec.py): HOOK=(line1, line2), MSGS=[review text, ...], optional TOP (short label above the chat)."""
import os, sys, math, functools, subprocess, wave, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VID = os.environ.get("VID", ".")
_spec = importlib.util.spec_from_file_location("spec", f"{VID}/spec.py"); SPEC = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(SPEC)

W, H, FPS = 1080, 1920, 30
RED = (176, 16, 26); INK = (20, 18, 22); CREAM = (251, 248, 244); GREY = (120, 112, 116); BUB = (239, 237, 240)
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 1.9; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

@functools.lru_cache(None)
def font(name, size, wt=None):
    f = ImageFont.truetype(f"fonts/{name}", size, layout_engine=ImageFont.Layout.RAQM)
    if wt: f.set_variation_by_axes([wt])
    return f
ALEX = lambda s: font("Alexandria.ttf", s, 900)
TAJ = lambda s: font("Tajawal-Medium.ttf", s)
TAJB = lambda s: font("Tajawal-ExtraBold.ttf", s)
RUQ = lambda s: font("ArefRuqaa-Bold.ttf", s)

def is_emoji(tok): return any(ord(ch) > 0x2500 and not (0x0600 <= ord(ch) <= 0x06FF) and not (0xFB50 <= ord(ch) <= 0xFEFF) for ch in tok)

@functools.lru_cache(None)
def emoji(tok, size):
    im = Image.new("RGBA", (160 * max(1, len(tok)), 160)); ImageDraw.Draw(im).text((im.width // 2, 80), tok, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / im.height
    return im.resize((max(1, int(im.width * r)), size), Image.LANCZOS)

def tok_w(tok, f, esz): return emoji(tok, esz).width if is_emoji(tok) else f.getlength(tok, direction="rtl")

def wrap(text, f, maxw, esz):
    lines, cur, cw = [], [], 0; sp = f.getlength(" ")
    for tok in text.split():
        w = tok_w(tok, f, esz)
        if cur and cw + sp + w > maxw: lines.append(cur); cur, cw = [], 0
        cw += (sp if cur else 0) + w; cur.append(tok)
    if cur: lines.append(cur)
    return lines

def draw_rtl(img, toks, f, x_right, y_mid, fill, esz):
    """Lay tokens right-to-left starting at x_right, vertically centred on y_mid."""
    d = ImageDraw.Draw(img); x = x_right; sp = f.getlength(" ")
    for tok in toks:
        if is_emoji(tok):
            e = emoji(tok, esz); img.alpha_composite(e, (int(x - e.width), int(y_mid - e.height / 2 + 2))); x -= e.width + sp
        else:
            w = f.getlength(tok, direction="rtl"); d.text((x - w, y_mid), tok, font=f, fill=fill, anchor="lm", direction="rtl"); x -= w + sp
    return x

def line_w(toks, f, esz): return sum(tok_w(t, f, esz) for t in toks) + f.getlength(" ") * (len(toks) - 1)

@functools.lru_cache(None)
def text_block(text, fname, size, color, maxw, lh, align="center", wt=None):
    f = font(fname, size, wt); esz = int(size * 0.95)
    lines = wrap(text, f, maxw, esz); h = int(lh * len(lines)) + 10
    im = Image.new("RGBA", (maxw + 20, h))
    for i, ln in enumerate(lines):
        lw = line_w(ln, f, esz)
        xr = (im.width + lw) / 2 if align == "center" else im.width - 10
        draw_rtl(im, ln, f, xr, lh * (i + 0.5) + 5, color, esz)
    return im

# ---------------- assets ----------------
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BRAIN = Image.open("assets/brain_cut.png").convert("RGBA")
BOOK = fit(Image.open("assets/book.png").convert("RGBA"), 640)
APP = fit(Image.open("assets/app.png").convert("RGBA"), 600)
LOGO = Image.open("../brand/logos/maha_2.png").convert("RGBA").resize((92, 92), Image.LANCZOS)
_m = Image.new("L", LOGO.size, 0); ImageDraw.Draw(_m).ellipse((0, 0, 91, 91), fill=255); LOGO.putalpha(_m)

def make_bg():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - 380) / H) ** 2)
    t = np.clip(r / 0.75, 0, 1)
    arr = np.zeros((H, W, 4), np.uint8)
    top = np.array((248, 226, 226)); base = np.array(CREAM)
    for i in range(3): arr[..., i] = top[i] * (1 - t) + base[i] * t
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")
BG = make_bg()

def paste(img, im, cx, cy, a=1.0, s=1.0):
    if a <= 0 or s <= 0.01: return
    if s != 1: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------------- timeline ----------------
T_HOOK = 3.2
def read_time(txt): return clamp(1.4 + 0.27 * len(txt.split()), 3.6, 6.2)
T_MSG = []; _t = T_HOOK + 0.5
for m in SPEC.MSGS: T_MSG.append(_t); _t += read_time(m)
T_PROD = _t + 0.3
T_CTA = T_PROD + 2.4
DUR = round(T_CTA + 4.0, 2)
TYPING = 0.75

# chat card geometry
CX0, CY0, CX1, CY1 = 50, 360, 1030, 1590
HEAD_H = 150
AREA_TOP, AREA_BOT = CY0 + HEAD_H + 10, CY1 - 30
BUB_MAXW = 680; BUB_RIGHT = CX1 - 120; AV = 64

@functools.lru_cache(None)
def card_base():
    c = Image.new("RGBA", (W, H))
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((CX0 + 6, CY0 + 22, CX1 - 6, CY1 + 22), 52, fill=70)
    c.paste(Image.new("RGBA", (W, H), (90, 20, 30, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(c); d.rounded_rectangle((CX0, CY0, CX1, CY1), 52, fill=(255, 255, 255, 255))
    c.alpha_composite(LOGO, (CX1 - 40 - 92, CY0 + 30))
    d.text((CX1 - 152, CY0 + 58), "آراء البنات بعد الباقة", font=TAJB(40), fill=INK, anchor="rm", direction="rtl")
    d.text((CX1 - 152, CY0 + 104), "من تقييمات المشتريات الحقيقية", font=TAJ(28), fill=GREY, anchor="rm", direction="rtl")
    d.ellipse((CX0 + 60, CY0 + 66, CX0 + 80, CY0 + 86), fill=(46, 190, 90))
    d.text((CX0 + 92, CY0 + 76), "متصلة", font=TAJ(26), fill=GREY, anchor="lm", direction="rtl")
    d.line((CX0 + 40, CY0 + HEAD_H, CX1 - 40, CY0 + HEAD_H), fill=(236, 230, 230), width=3)
    return c

@functools.lru_cache(None)
def avatar():
    a = Image.new("RGBA", (AV, AV)); d = ImageDraw.Draw(a)
    d.ellipse((0, 0, AV - 1, AV - 1), fill=(222, 120, 128))
    d.ellipse((AV * .32, AV * .18, AV * .68, AV * .54), fill=(255, 255, 255))
    d.pieslice((AV * .14, AV * .58, AV * .86, AV * 1.3), 180, 360, fill=(255, 255, 255))
    m = Image.new("L", (AV, AV), 0); ImageDraw.Draw(m).ellipse((0, 0, AV - 1, AV - 1), fill=255); a.putalpha(m)
    return a

@functools.lru_cache(None)
def bubble(i):
    txt = SPEC.MSGS[i]; f = TAJ(40); esz = 40
    lines = wrap(txt, f, BUB_MAXW - 64, esz); lh = 64
    bw = int(max(line_w(l, f, esz) for l in lines)) + 64; bh = int(lh * len(lines)) + 44
    im = Image.new("RGBA", (bw, bh)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), 38, fill=BUB + (255,))
    d.rounded_rectangle((bw - 50, bh - 46, bw - 1, bh - 1), 10, fill=BUB + (255,))   # small corner = tail side
    for k, ln in enumerate(lines): draw_rtl(im, ln, f, bw - 32, 22 + lh * (k + 0.5), INK, esz)
    return im

def msg_height(i): return bubble(i).height + 60   # gap + reaction room

@functools.lru_cache(None)
def typing_bub():
    im = Image.new("RGBA", (150, 84)); ImageDraw.Draw(im).rounded_rectangle((0, 0, 149, 83), 38, fill=BUB + (255,)); return im

@functools.lru_cache(None)
def react():
    e = emoji("❤️", 34); im = Image.new("RGBA", (e.width + 20, 50)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, 49), 25, fill=(255, 255, 255, 255), outline=(232, 226, 226), width=2)
    im.alpha_composite(e, (10, 8)); return im

def chat_layer(t):
    layer = Image.new("RGBA", (W, H))
    shown = [i for i, t0 in enumerate(T_MSG) if t >= t0]
    if not shown: return layer
    # stack from the bottom; the newest message grows in, pushing the rest up
    y = AREA_BOT
    for i in reversed(shown):
        t0 = T_MSG[i]; tb = t0 + TYPING
        if t < tb:   # typing indicator
            p = eo((t - t0) / 0.25); h = 84 + 40
            ty = y - h * p
            tb_im = typing_bub(); x1 = BUB_RIGHT
            paste(layer, tb_im, x1 - tb_im.width / 2, ty + 42, p)
            d = ImageDraw.Draw(layer)
            for k in range(3):
                a = 0.5 + 0.5 * math.sin((t - t0) * 9 - k * 0.9)
                cx = x1 - 40 - k * 35; cy = ty + 42 - 6 * max(0, math.sin((t - t0) * 9 - k * 0.9))
                d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(150 - int(40 * a), 140 - int(40 * a), 145 - int(40 * a), int(255 * p)))
            paste(layer, avatar(), BUB_RIGHT + 30 + AV / 2, ty + 84 - AV / 2 + 10, p)
            y = ty - 10
            continue
        b = bubble(i); g = eo((t - tb) / 0.35); h = msg_height(i) * g + 124 * (1 - g)
        top = y - h
        s = 0.86 + 0.14 * back((t - tb) / 0.4)
        bx = BUB_RIGHT - b.width / 2; by = top + 20 + b.height / 2
        paste(layer, b, bx + (1 - s) * b.width / 2, by, clamp((t - tb) / 0.18), s)
        paste(layer, avatar(), BUB_RIGHT + 30 + AV / 2, top + 20 + b.height - AV / 2, 1)
        rt = tb + 0.9
        if t >= rt:
            r = react(); paste(layer, r, BUB_RIGHT - b.width + 40, top + 20 + b.height + 4, 1, back((t - rt) / 0.35))
        y = top
    # clip to the message area
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((CX0, AREA_TOP, CX1, AREA_BOT + 10), fill=255)
    fade = Image.new("L", (W, 60), 0)
    for k in range(60): ImageDraw.Draw(fade).line((0, k, W, k), fill=int(255 * k / 60))
    m.paste(fade, (0, AREA_TOP))
    out = Image.new("RGBA", (W, H)); out.paste(layer, (0, 0), m); return out

# ---------------- scenes ----------------
def hook(t, img):
    sw = math.sin(t * 1.6) * 2.5
    br = BRAIN.crop((150, 0, 1120, 1590)); br = fit(br, 900).rotate(sw, resample=Image.BICUBIC, center=(br.width * 900 / br.height / 2, 0))
    paste(img, br, W / 2 + 10, 80 + 450 - 60 * (1 - eo(t / 0.8)), eo(t / 0.6))
    l1 = text_block(SPEC.HOOK[0], "Alexandria.ttf", 86, INK, 960, 120, "center", 900)
    l2 = text_block(SPEC.HOOK[1], "Alexandria.ttf", 96, RED, 960, 130, "center", 900)
    paste(img, l1, W / 2, 1180 + l1.height / 2, eo((t - 0.25) / 0.4), 0.9 + 0.1 * back((t - 0.25) / 0.5))
    paste(img, l2, W / 2, 1200 + l1.height + l2.height / 2, eo((t - 0.85) / 0.4), 0.9 + 0.1 * back((t - 0.85) / 0.5))
    tag = text_block("رسائل حقيقية من عميلات الباقة", "Tajawal-ExtraBold.ttf", 38, GREY, 900, 56)
    paste(img, tag, W / 2, 1240 + l1.height + l2.height + 40, eo((t - 1.5) / 0.4))

def chat(t, img):
    a = eo((t - T_HOOK) / 0.4)
    top = text_block(getattr(SPEC, "TOP", SPEC.HOOK[0] + " " + SPEC.HOOK[1]), "Alexandria.ttf", 56, INK, 960, 84, "center", 900)
    paste(img, top, W / 2, 230, a)
    cb = card_base(); paste(img, cb, W / 2, H / 2 + 40 * (1 - a), a)
    img.alpha_composite(chat_layer(t))
    # dots progress under the card
    d = ImageDraw.Draw(img); n = len(T_MSG); cur = sum(1 for x in T_MSG if t >= x)
    for k in range(n):
        x = W / 2 + (k - (n - 1) / 2) * 36; on = k < cur
        d.ellipse((x - 9, 1660 - 9, x + 9, 1660 + 9), fill=RED + (int(255 * a),) if on else (225, 210, 210, int(255 * a)))
    hint = text_block("علّقي «سيطرة» ويوصلك سرّي بالخاص 💌", "Tajawal-ExtraBold.ttf", 40, RED, 960, 60)
    paste(img, hint, W / 2, 1760, a * (0.75 + 0.25 * math.sin(t * 3)))

def product(t, img):
    p = eo((t - T_PROD) / 0.6)
    title = text_block("باقة «الهالة المسيطرة»", "Alexandria.ttf", 76, INK, 1040, 110, "center", 900)
    sub = text_block("كتاب «سيكولوجية السيطرة» + تطبيق «طوارئ العلاقة»", "Tajawal-ExtraBold.ttf", 40, RED, 1000, 60)
    paste(img, title, W / 2, 240, p, 0.9 + 0.1 * back((t - T_PROD) / 0.5)); paste(img, sub, W / 2, 240 + title.height / 2 + 50, eo((t - T_PROD - 0.3) / 0.4))
    gl = Image.new("L", (W, H), 0); ImageDraw.Draw(gl).ellipse((140, 520, 940, 1320), fill=120)
    img.paste(Image.new("RGBA", (W, H), (235, 120, 125, 255)), (0, 0), gl.filter(ImageFilter.GaussianBlur(90)).point(lambda v: int(v * p)))
    f = math.sin(t * 2) * 10
    paste(img, BOOK, 420 - 300 * (1 - p), 900 + f, p); paste(img, APP, 740 + 300 * (1 - p), 940 - f, p)
    c = eo((t - T_CTA) / 0.4)
    if c > 0:
        pill = Image.new("RGBA", (860, 150)); d = ImageDraw.Draw(pill); d.rounded_rectangle((0, 0, 859, 149), 75, fill=RED + (255,))
        d.text((430, 78), "علّقي «سيطرة»", font=ALEX(76), fill=(255, 255, 255), anchor="mm", direction="rtl")
        paste(img, pill, W / 2, 1400, c, 0.8 + 0.2 * back((t - T_CTA) / 0.45) + 0.02 * math.sin(t * 6))
        s2 = text_block("ويوصلك رابط الباقة بالخاص 💌", "Tajawal-ExtraBold.ttf", 50, INK, 960, 70)
        paste(img, s2, W / 2, 1530, eo((t - T_CTA - 0.4) / 0.4))
        paste(img, emoji("👇", 110), W / 2, 1680 + 18 * abs(math.sin(t * 5)), eo((t - T_CTA - 0.7) / 0.3))

def render(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    d.text((W / 2, 110), "د. مها أحمد", font=TAJB(34), fill=GREY, anchor="mm", direction="rtl")
    if t < T_HOOK + 0.4:
        hk = BG.copy(); hook(t + 2.0, hk)   # hook fully visible from frame 0 (it is the cover)
        if t < T_HOOK: img = hk
        else:
            ch = img.copy(); chat(t, ch); img = Image.blend(hk, ch, eo((t - T_HOOK) / 0.4))
    elif t < T_PROD:
        chat(t, img)
        if t > T_PROD - 0.4:
            pr = BG.copy(); ImageDraw.Draw(pr).text((W / 2, 110), "د. مها أحمد", font=TAJB(34), fill=GREY, anchor="mm", direction="rtl")
            img = Image.blend(img, pr, eo((t - (T_PROD - 0.4)) / 0.4))
    else:
        product(t, img)
    return img.convert("RGB")

# ---------------- audio ----------------
def sfx_times():
    ev = [(0.05, "whoosh"), (0.3, "pop"), (0.9, "pop"), (T_HOOK, "swoosh")]
    for t0 in T_MSG:
        ev += [(t0 + 0.05, "tick"), (t0 + 0.3, "tick"), (t0 + 0.55, "tick"), (t0 + TYPING, "pop"), (t0 + TYPING + 0.9, "heart")]
    ev += [(T_PROD, "whoosh"), (T_PROD + 0.4, "shimmer"), (T_CTA, "pop"), (T_CTA + 0.7, "ding")]
    return ev

def audio():
    SR = 48000; n = int((DUR + 0.5) * SR); out = np.zeros(n); rng = np.random.default_rng(3)
    def add(t0, x):
        i = int(t0 * SR); x = x[:max(0, n - i)]; out[i:i + len(x)] += x
    M = lambda d: np.arange(int(d * SR)) / SR
    for t0, kd in sfx_times():
        if kd == "pop":
            m = M(.1); f = 650 + 550 * np.exp(-m * 40); add(t0, 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 40))
        elif kd == "tick":
            m = M(.04); add(t0, 0.05 * rng.normal(0, 1, len(m)) * np.exp(-m * 120))
        elif kd == "heart":
            for k, f in enumerate((1320, 1760)): m = M(.25); add(t0 + k * 0.07, 0.09 * np.sin(2 * np.pi * f * m) * np.exp(-m * 14))
        elif kd == "ding":
            for k, f in enumerate((1568, 2093)): m = M(.8); add(t0 + k * 0.09, 0.12 * np.sin(2 * np.pi * f * m) * np.exp(-m * 5))
        elif kd == "shimmer":
            for k, f in enumerate((2093, 2637, 3136, 4186)): m = M(.5); add(t0 + k * 0.06, 0.05 * np.sin(2 * np.pi * f * m) * np.exp(-m * 8))
        elif kd in ("swoosh", "whoosh"):
            d = .32 if kd == "swoosh" else .6; m = M(d); e = np.sin(np.pi * m / d) ** 2
            w_ = np.convolve(rng.normal(0, 1, len(m)), np.ones(24) / 24, "same"); add(max(0, t0 - 0.05), 0.5 * w_ * e)
    out *= 0.9 / max(1e-6, np.abs(out).max())
    w = wave.open(f"{VID}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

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
