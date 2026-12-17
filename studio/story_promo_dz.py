"""Product promo STORY videos (9s, 1080x1920) — bundle / book / app, two templates:
  bokeh : blood-red bokeh, script title, floating product + shine sweep, badge, white CTA pill   (clone of the reference story)
  noir  : black + gold spotlight, red glow, product rise, 3 benefit ticks, red CTA pill
DZ edition (أ. سهام مقراني): darja copy, no price, book and app side by side (the phone never covers the book).
usage (from studio/): python3 story_promo_dz.py bokeh bundle <out_dir>      music: ../stories/promo_dz/music.m4a"""
import sys, math, random, subprocess, functools, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TPL, PROD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS, DUR = 1080, 1920, 30, 9.0
RED, DRED, WHITE, GOLD, INK = (176, 16, 26), (60, 4, 10), (255, 250, 246), (226, 182, 98), (40, 6, 10)
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype("fonts/" + n, s, layout_engine=ImageFont.Layout.RAQM)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t): t = clamp(t); c = 2.0; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

COPY = {
  "bundle": dict(title="باقة «الهالة المسيطرة»", sub=["كتاب «سيكولوجية السيطرة» + تطبيق «طوارئ العلاقة»", "كلش واش تحتاجيه.. باش يولّي هو اللي يجري موراك"],
                 ticks=["أسرار عقل الراجل", "ردود واجدة لكل موقف", "خطوات تطبقيها من اليوم"], badge="الباقة\nكاملة"),
}[PROD]
CTA = os.environ.get("CTA", "ردّي على الستوري بكلمة «سيطرة»")
LINK = os.environ.get("LINK", "saytara-dz.vercel.app")
@functools.lru_cache(None)
def link_chip():
    f = font("Tajawal-ExtraBold.ttf", 42); tw = int(f.getlength(LINK)); e = emoji("🔗", 44)
    w, h = tw + e.width + 90, 84; im = Image.new("RGBA", (w + 40, h + 40)); sh = Image.new("RGBA", im.size)
    ImageDraw.Draw(sh).rounded_rectangle((20, 28, w + 20, h + 28), h // 2, fill=(0, 0, 0, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, w + 20, h + 20), h // 2, fill=(255, 255, 255, 40), outline=GOLD + (255,), width=3)
    im.alpha_composite(e, (20 + 34, 20 + h // 2 - e.height // 2))
    d.text((20 + 34 + e.width + 16, 20 + h / 2 + 2), LINK, font=f, fill=WHITE + (255,), anchor="lm"); return im
BOOK = Image.open("assets_dz/book.png").convert("RGBA"); APP = Image.open("assets_dz/app.png").convert("RGBA")

def paste(img, im, cx, cy, a=1.0, s=1.0, rot=0):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.005: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if a < 0.999: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: img.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

# ---------------------------------------------------------------- product sprite (with soft shadow)
def shadowed(im):
    pad = 80; out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2)); sh = Image.new("RGBA", out.size)
    a = Image.new("L", out.size, 0); a.paste(im.getchannel("A"), (pad + 18, pad + 30)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.6)))
    out.alpha_composite(sh); out.alpha_composite(im, (pad, pad)); return out
@functools.lru_cache(None)
def product():
    if PROD == "book": return shadowed(fit(BOOK, 780))
    if PROD == "app": return shadowed(fit(APP, 840))
    b = fit(BOOK, 690); a = fit(APP, 700); gap = 46; cv = Image.new("RGBA", (b.width + a.width + gap, 720))
    cv.alpha_composite(b, (0, 15)); cv.alpha_composite(a, (b.width + gap, 10)); return shadowed(cv)   # side by side: nothing covers the book
def shine(im, v):
    if v <= 0 or v >= 1: return im
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    band = np.clip(1 - np.abs(xx + yy * 0.5 - (-0.3 * (w + h) + v * 1.6 * (w + h))) / 90, 0, 1) ** 2
    a = np.asarray(im).astype(np.float32); a[..., :3] += band[..., None] * 120 * (a[..., 3:4] / 255)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")

# ---------------------------------------------------------------- text sprites
@functools.lru_cache(None)
def text(txt, fn, size, col, maxw=980, glow=None):
    f = font(fn, size)
    while f.getlength(txt, direction="rtl") > maxw and size > 30: size -= 3; f = font(fn, size)
    bb = f.getbbox(txt, direction="rtl"); w, h = bb[2] - bb[0] + 80, bb[3] - bb[1] + 80
    t = Image.new("RGBA", (w, h)); ImageDraw.Draw(t).text((40 - bb[0], 40 - bb[1]), txt, font=f, fill=col + (255,), direction="rtl")
    out = Image.new("RGBA", (w, h)); g = Image.new("RGBA", (w, h), (glow or (0, 0, 0)) + (0,))
    g.putalpha(t.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * (0.9 if glow else 0.55))))
    out.alpha_composite(g); out.alpha_composite(t); return out
@functools.lru_cache(None)
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / max(im.size); return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
@functools.lru_cache(None)
def pill(bg, fg):
    f = font("Tajawal-ExtraBold.ttf", 46); t1 = CTA; tw = f.getlength(t1, direction="rtl")
    w, h = int(tw) + 210, 120; im = Image.new("RGBA", (w + 60, h + 60)); sh = Image.new("RGBA", im.size)
    ImageDraw.Draw(sh).rounded_rectangle((30, 40, w + 30, h + 40), h // 2, fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((30, 30, w + 30, h + 30), h // 2, fill=bg + (255,))
    d.text((30 + w / 2 + 30, 30 + h / 2 + 3), t1, font=f, fill=fg + (255,), anchor="mm", direction="rtl")
    e = emoji("💌", 66); im.alpha_composite(e, (30 + 40, 30 + h // 2 - e.height // 2)); return im
@functools.lru_cache(None)
def badge(txt):
    S = 230; im = Image.new("RGBA", (S + 40, S + 40)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).ellipse((24, 28, S + 24, S + 28), fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.ellipse((20, 20, S + 20, S + 20), fill=WHITE + (255,)); d.ellipse((32, 32, S + 8, S + 8), outline=RED + (255,), width=5)
    l1, l2 = txt.split("\n"); f = font("Tajawal-ExtraBold.ttf", 50)
    d.text((20 + S / 2, 20 + S / 2 - 30), l1, font=f, fill=RED + (255,), anchor="mm", direction="rtl")
    d.text((20 + S / 2, 20 + S / 2 + 32), l2, font=f, fill=INK + (255,), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def tick_row(txt):
    f = font("Tajawal-ExtraBold.ttf", 54); tw = int(f.getlength(txt, direction="rtl")); w, h = tw + 150, 96
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=(255, 255, 255, 22), outline=GOLD + (150,), width=2)
    d.ellipse((w - 82, 20, w - 26, 76), fill=RED + (255,)); d.line([(w - 68, 49), (w - 58, 60), (w - 40, 37)], fill=WHITE + (255,), width=7, joint="curve")
    d.text((w - 110, h / 2 + 3), txt, font=f, fill=WHITE + (255,), anchor="rm", direction="rtl"); return im

# ---------------------------------------------------------------- backgrounds
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def grad(c0, c1, cy):
    d = np.clip(np.sqrt(((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H * cy) / (H * 0.65)) ** 2), 0, 1)[..., None]
    return (np.array(c0, np.float32) * (1 - d) + np.array(c1, np.float32) * d)
BG = Image.fromarray(grad((196, 30, 44), (70, 4, 12), 0.45).clip(0, 255).astype(np.uint8)).convert("RGBA") if TPL == "bokeh" else \
     Image.fromarray(grad((40, 8, 10), (4, 2, 2), 0.5).clip(0, 255).astype(np.uint8)).convert("RGBA")
rr = random.Random(9)
BOKEH = [(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(20, 90), rr.uniform(10, 40), rr.uniform(0, 6)) for _ in range(34)]
SPARK = [(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(2, 5), rr.uniform(30, 90), rr.uniform(0, 6)) for _ in range(70)]
@functools.lru_cache(None)
def blob(r, col):
    s = int(r * 2.6); im = Image.new("RGBA", (s, s)); ImageDraw.Draw(im).ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), fill=col)
    return im.filter(ImageFilter.GaussianBlur(r * 0.35))
@functools.lru_cache(None)
def spot():
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); d.polygon([(W / 2 - 90, -40), (W / 2 + 90, -40), (W / 2 + 520, 1500), (W / 2 - 520, 1500)], fill=(255, 220, 160, 38))
    return im.filter(ImageFilter.GaussianBlur(60))
@functools.lru_cache(None)
def glow(col, r):
    im = Image.new("RGBA", (r * 3, r * 3)); ImageDraw.Draw(im).ellipse((r, r, r * 2, r * 2), fill=col); return im.filter(ImageFilter.GaussianBlur(r * 0.45))

def frame(t):
    img = BG.copy()
    if TPL == "bokeh":
        for x, y, r, sp, ph in BOKEH:
            yy_ = (y + sp * t) % (H + 200) - 100; a = 0.25 + 0.2 * math.sin(t * 1.5 + ph)
            paste(img, blob(round(r / 5) * 5, (255, 120, 130, 70)), x + math.sin(t * 0.6 + ph) * 25, yy_, a)
        for x, y, r, sp, ph in SPARK:
            yy_ = (y + sp * t) % H; k = 0.4 + 0.6 * max(0, math.sin(t * 3 + ph)); paste(img, blob(round(r), (255, 230, 230, 230)), x, yy_, k)
        intro = eo(t / 0.6)
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(160 * (1 - intro)))))
        # title (script) + sub
        k = eo((t - 0.35) / 0.5); paste(img, text(COPY["title"], "ArefRuqaa-Bold.ttf", 118, WHITE, glow=(120, 0, 10)), W / 2 - 60 * (1 - k), 300, k)
        for j, s in enumerate(COPY["sub"]):
            k = eo((t - 0.8 - j * 0.25) / 0.4); paste(img, text(s, "Tajawal-Bold.ttf", 46, (255, 225, 225), maxw=960), W / 2, 445 + j * 68 + 15 * (1 - k), k)
        # product
        k = eo((t - 0.2) / 0.8); bob = math.sin(t * 1.6) * 14
        pi = shine(product(), ((t - 1.4) % 3.2) / 1.1)
        paste(img, glow((255, 90, 100, 110), 380), W / 2, 1060, k)
        paste(img, pi, W / 2, 1060 + bob + 120 * (1 - k), k, 0.82 + 0.18 * k, rot=math.sin(t * 1.1) * 1.2)
        paste(img, text("مع أ. سهام مقراني", "Tajawal-ExtraBold.ttf", 44, WHITE, glow=(90, 0, 8)), W / 2, 1442, eo((t - 1.1) / 0.4))
        if LINK: paste(img, link_chip(), W / 2, 1518, eo((t - 1.2) / 0.4), back((t - 1.2) / 0.45) * (1 + 0.02 * math.sin(t * 4)))
        paste(img, badge(COPY["badge"]), 968, 662 + bob, eo((t - 1.3) / 0.2), 0.74 * back((t - 1.3) / 0.35) * (1 + 0.03 * math.sin(t * 5)))
        paste(img, pill(WHITE, INK), W / 2, 1718, eo((t - 0.5) / 0.3), back((t - 0.5) / 0.4) * (1 + 0.025 * math.sin(t * 6)))
        paste(img, emoji("👇", 62), W / 2, 1588 + abs(math.sin(t * 5)) * 16, eo((t - 1.6) / 0.2))
    else:
        img.alpha_composite(spot())
        for x, y, r, sp, ph in SPARK:
            yy_ = (y - sp * 0.6 * t) % H; k = 0.3 + 0.7 * max(0, math.sin(t * 2.5 + ph)); paste(img, blob(round(r), GOLD + (220,)), x, yy_, k * 0.8)
        intro = eo(t / 0.5); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(220 * (1 - intro)))))
        k = eo((t - 0.3) / 0.5); paste(img, text(COPY["title"], "Amiri-Bold.ttf", 112, GOLD, glow=(120, 60, 0)), W / 2, 270, k, 1.15 - 0.15 * k)
        ln = Image.new("RGBA", (int(520 * eo((t - 0.6) / 0.6)) + 1, 4), GOLD + (220,)); paste(img, ln, W / 2, 375, 1)
        k = eo((t - 0.8) / 0.4); paste(img, text(COPY["sub"][0], "Tajawal-Bold.ttf", 50, WHITE, maxw=960), W / 2, 440 + 15 * (1 - k), k)
        k = eo((t - 0.3) / 1.0); bob = math.sin(t * 1.4) * 10
        paste(img, glow((200, 20, 30, 150), 420), W / 2, 880, k)
        pi = shine(product(), ((t - 1.8) % 3.6) / 1.1)
        paste(img, pi, W / 2, 880 + bob + 200 * (1 - k), k, 0.74 + 0.08 * k)
        for j, s in enumerate(COPY["ticks"]):
            tk = 2.2 + j * 0.45; k = eo((t - tk) / 0.35); paste(img, tick_row(s), W / 2 + 80 * (1 - k), 1370 + j * 112, k)
        paste(img, pill(RED, WHITE), W / 2, 1720, eo((t - 3.6) / 0.3), back((t - 3.6) / 0.4) * (1 + 0.025 * math.sin(t * 6)))
    # fade out to loop
    out = img.convert("RGB")
    if t > DUR - 0.35: out = Image.blend(out, Image.new("RGB", (W, H)), (t - (DUR - 0.35)) / 0.35 * 0.6)
    return out

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if len(sys.argv) > 4:
        for ts in sys.argv[4:]: frame(float(ts)).save(f"{OUT}/m_{ts}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "../stories/promo_dz/music.m4a", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-t", str(DUR), "-movflags", "+faststart", f"{OUT}/final.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(DUR * FPS)): p.stdin.write(np.asarray(frame(fi / FPS)).tobytes())
    p.stdin.close(); p.wait(); print("BUILT", OUT)
