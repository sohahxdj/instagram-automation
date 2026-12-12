"""Editorial typography carousel template (black / bone / red) — rebuilt 10-12-2026.
Run scripts from studio/ (paths: fonts/, assets/book.png, assets/app.png, assets/logo.png)."""
import functools, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
BLACK = (14, 12, 13); BONE = (238, 232, 222); RED = (206, 22, 40); INK = (20, 16, 18); CREAM = (246, 240, 230); GOLD = (214, 170, 92)
FD = "fonts/"

@functools.lru_cache(maxsize=None)
def font(name, size):
    f = ImageFont.truetype(FD + name, size, layout_engine=ImageFont.Layout.RAQM)
    wt = {"ReadexPro.ttf": 600, "Alexandria.ttf": 900}.get(name)
    if wt:
        f.set_variation_by_axes([wt] if name == "Alexandria.ttf" else [wt, 0])
    return f
def text(img, xy, s, name, size, col=INK, anchor="ra"):
    ImageDraw.Draw(img).text(xy, s, font=font(name, size), fill=col + (255,), anchor=anchor, direction="rtl")
def outline_text(img, xy, s, name, size, col, w=3, anchor="ra"):
    lay = Image.new("RGBA", img.size); f = font(name, size)
    ImageDraw.Draw(lay).text(xy, s, font=f, fill=col + (255,), anchor=anchor, direction="rtl", stroke_width=w, stroke_fill=col + (255,))
    inner = Image.new("RGBA", img.size); ImageDraw.Draw(inner).text(xy, s, font=f, fill=(255, 255, 255, 255), anchor=anchor, direction="rtl")
    a = np.asarray(lay.getchannel("A")).astype(np.int16) - np.asarray(inner.getchannel("A")).astype(np.int16)
    lay.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))); img.alpha_composite(lay)
def wrap(s, name, size, maxw):
    f = font(name, size); out, cur = [], ""
    for w in s.split():
        tr = (cur + " " + w).strip()
        if f.getlength(tr, direction="rtl") > maxw and cur: out.append(cur); cur = w
        else: cur = tr
    if cur: out.append(cur)
    return out
def para(img, x, y, s, name, size, col=INK, maxw=880, lh=1.55, anchor="ra"):
    ls = [l for part in s.split("\n") for l in wrap(part, name, size, maxw)]
    for i, ln in enumerate(ls): text(img, (x, y + i * size * lh), ln, name, size, col, anchor)
    return y + len(ls) * size * lh
rng = np.random.default_rng(11)
def surface(col):
    a = np.ones((H, W, 3), np.float32) * np.array(col, np.float32) + rng.normal(0, 3.2, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
def grid(img, col, a=26):
    lay = Image.new("RGBA", img.size); d = ImageDraw.Draw(lay)
    for x in (80, W - 80): d.line((x, 0, x, H), fill=col + (a,), width=1)
    for y in (150, H - 120): d.line((0, y, W, y), fill=col + (a,), width=1)
    for (x, y) in ((80, 150), (W - 80, 150), (80, H - 120), (W - 80, H - 120)):
        d.line((x - 14, y, x + 14, y), fill=col + (a * 4,), width=2); d.line((x, y - 14, x, y + 14), fill=col + (a * 4,), width=2)
    img.alpha_composite(lay)

# ---------------------------------------------------------------- brand assets (placeholders until the real files exist)
def _ph_logo(size):
    im = Image.new("RGBA", (size * 4, size * 4)); d = ImageDraw.Draw(im); s = size * 4
    d.ellipse((0, 0, s - 1, s - 1), fill=(128, 26, 48, 255))
    d.polygon([(s * .5, s * .78), (s * .22, s * .48), (s * .5, s * .36), (s * .78, s * .48)], fill=GOLD + (255,))
    d.ellipse((s * .2, s * .28, s * .52, s * .56), fill=GOLD + (255,)); d.ellipse((s * .48, s * .28, s * .8, s * .56), fill=GOLD + (255,))
    return im.resize((size, size), Image.LANCZOS)
def logo(size):
    if not os.path.exists("assets/logo.png"): return _ph_logo(size)
    lg = Image.open("assets/logo.png").convert("RGBA"); lg = lg.crop(lg.getbbox()).resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size * 4, size * 4), 0); ImageDraw.Draw(m).ellipse((6, 6, size * 4 - 6, size * 4 - 6), fill=255)
    lg.putalpha(Image.fromarray(np.minimum(np.array(lg.getchannel("A")), np.array(m.resize((size, size), Image.LANCZOS))))); return lg
def _ph_book(h):
    w = int(h * 0.68); im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 10, fill=(240, 232, 220, 255), outline=(128, 26, 48, 255), width=6)
    d.rectangle((0, 0, 18, h), fill=(128, 26, 48, 255))
    for i, ln in enumerate(("سيكولوجية", "السيطرة", "والجذب")):
        d.text((w / 2 + 8, h * .2 + i * h * .11), ln, font=font("Alexandria.ttf", int(h * .085)), fill=(128, 26, 48, 255), anchor="mm", direction="rtl")
    d.text((w / 2 + 8, h * .88), "د. مها أحمد", font=font("ReadexPro.ttf", int(h * .045)), fill=(128, 26, 48, 255), anchor="mm", direction="rtl")
    d.text((w / 2 + 8, h * .6), "[صورة الكتاب]", font=font("ReadexPro.ttf", int(h * .04)), fill=(160, 120, 120, 255), anchor="mm", direction="rtl")
    return im
def _ph_app(h):
    w = int(h * 0.5); im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(w * .14), fill=(20, 18, 18, 255))
    d.rounded_rectangle((10, 10, w - 11, h - 11), int(w * .12), fill=(246, 238, 228, 255))
    d.text((w / 2, h * .12), "طوارئ العلاقة", font=font("Alexandria.ttf", int(h * .055)), fill=(128, 26, 48, 255), anchor="mm", direction="rtl")
    for i in range(5): d.rounded_rectangle((24, h * .2 + i * h * .13, w - 24, h * .2 + i * h * .13 + h * .1), 10, outline=(210, 190, 180, 255), width=3, fill=(255, 250, 245, 255))
    d.text((w / 2, h * .9), "[صورة التطبيق]", font=font("ReadexPro.ttf", int(h * .035)), fill=(160, 120, 120, 255), anchor="mm", direction="rtl")
    return im
def fit(im, h): return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
def book(h): return fit(Image.open("assets/book.png").convert("RGBA"), h) if os.path.exists("assets/book.png") else _ph_book(h)
def app(h): return fit(Image.open("assets/app.png").convert("RGBA"), h) if os.path.exists("assets/app.png") else _ph_app(h)

LOGO = logo(54)
def header(img, n, dark, total=6):
    c = CREAM if dark else INK
    img.alpha_composite(LOGO, (W - 80 - 54, 74)); text(img, (W - 150, 101), "د. مها أحمد", "ReadexPro.ttf", 26, c, "rm")
    text(img, (80, 101), f"0{n} / 0{total}", "ReadexPro.ttf", 26, RED if not dark else CREAM, "lm")
def footer(img, dark, label="اسحبي"):
    c = CREAM if dark else INK; d = ImageDraw.Draw(img)
    text(img, (W - 80, H - 72), label, "ReadexPro.ttf", 28, c, "rm")
    x0 = W - 80 - font("ReadexPro.ttf", 28).getlength(label, direction="rtl") - 30; d.line((x0, H - 72, 80, H - 72), fill=c + (120,), width=2)
    d.line((80, H - 72, 102, H - 86), fill=c + (255,), width=3); d.line((80, H - 72, 102, H - 58), fill=c + (255,), width=3)

# ---------------------------------------------------------------- slide types
def cover(tag, l1, bar, l2, l3, teaser, ghost):
    img = surface(BLACK)
    outline_text(img, (W + 60, 170), ghost, "Alexandria.ttf", 420, (70, 14, 22), 4)
    outline_text(img, (W + 260, 560), ghost, "Alexandria.ttf", 420, (52, 10, 18), 4)
    grid(img, CREAM, 22); header(img, 1, True); d = ImageDraw.Draw(img)
    d.ellipse((W - 104, 232, W - 86, 250), fill=RED + (255,)); text(img, (W - 120, 241), tag, "ReadexPro.ttf", 30, RED, "rm")
    text(img, (W - 80, 300), l1, "Alexandria.ttf", 120 if font("Alexandria.ttf", 120).getlength(l1, direction="rtl") < 900 else 96, CREAM, "ra")
    d.rectangle((0, 520, W - 80, 760), fill=RED + (255,))
    sz = 86
    while font("Alexandria.ttf", sz).getlength(bar, direction="rtl") > 880: sz -= 4
    text(img, (W - 120, 640), bar, "Alexandria.ttf", sz, CREAM, "rm")
    text(img, (W - 80, 830), l2, "ReadexPro.ttf", 48, CREAM, "ra")
    text(img, (W - 80, 905), l3, "ReadexPro.ttf", 48, (190, 180, 172), "ra")
    d = ImageDraw.Draw(img); d.rectangle((W - 80 - 120, 1080, W - 80, 1088), fill=RED + (255,))
    text(img, (W - 80, 1150), teaser, "Amiri-Bold.ttf", 54, CREAM, "ra")
    footer(img, True); return img

def content(n, idx, title, body, quote, how, dark=False, label="", blabel="يعني:"):
    bgc = BLACK if dark else BONE; fg = CREAM if dark else INK; sub = (200, 190, 182) if dark else (70, 60, 60)
    img = surface(bgc); grid(img, fg, 22 if dark else 30); header(img, n, dark)
    outline_text(img, (80, 160), idx, "Alexandria.ttf", 190, RED, 3, "la")
    d = ImageDraw.Draw(img); d.rectangle((W - 80 - 90, 214, W - 80, 220), fill=RED + (255,))
    text(img, (W - 80, 236), label, "ReadexPro.ttf", 32, RED, "ra")
    y = 380
    for ln in wrap(title, "Alexandria.ttf", 80, 900):
        text(img, (W - 80, y), ln, "Alexandria.ttf", 80, fg, "ra"); y += 108
    y += 24
    y = para(img, W - 80, y, body, "ReadexPro.ttf", 40, sub, 900, 1.6) + 16
    y = para(img, W - 80, y, quote, "Amiri-Bold.ttf", 54, RED, 900, 1.45) + 30
    top = max(y, 860); blk = Image.new("RGBA", img.size); bd = ImageDraw.Draw(blk)
    bc = BONE if dark else BLACK; tc = INK if dark else CREAM
    bd.rectangle((80, top, W - 80, H - 150), fill=bc + (255,)); bd.rectangle((W - 92, top, W - 80, H - 150), fill=RED + (255,)); img.alpha_composite(blk)
    text(img, (W - 120, top + 40), blabel, "ReadexPro.ttf", 34, RED, "ra")
    para(img, W - 120, top + 100, how, "Amiri-Bold.ttf", 50, tc, 820, 1.45)
    footer(img, dark); return img

def summary(a, b, bar, c, d_, quote, ghost):
    img = surface(BONE); grid(img, INK, 30); header(img, 5, False)
    outline_text(img, (W + 40, 820), ghost, "Alexandria.ttf", 380, (220, 200, 195), 4)
    text(img, (W - 80, 240), a, "ReadexPro.ttf", 44, RED, "ra")
    text(img, (W - 80, 320), b, "Alexandria.ttf", 84 if font("Alexandria.ttf", 84).getlength(b, direction="rtl") < 920 else 70, INK, "ra")
    d = ImageDraw.Draw(img); d.rectangle((0, 500, W - 80, 640), fill=BLACK + (255,))
    sz = 76
    while font("Alexandria.ttf", sz).getlength(bar, direction="rtl") > 880: sz -= 4
    text(img, (W - 120, 570), bar, "Alexandria.ttf", sz, CREAM, "rm")
    text(img, (W - 80, 690), c, "Alexandria.ttf", 66, RED, "ra")
    text(img, (W - 80, 805), d_, "ReadexPro.ttf", 46, INK, "ra")
    d.rectangle((W - 80 - 120, 905, W - 80, 913), fill=RED + (255,))
    para(img, W - 80, 945, quote, "Amiri-Bold.ttf", 56, RED, 900, 1.5)
    footer(img, False); return img

def check(img, x, y, r=24):
    d = ImageDraw.Draw(img); d.ellipse((x - r, y - r, x + r, y + r), fill=RED + (255,))
    d.line((x - r * .45, y, x - r * .1, y + r * .38, x + r * .5, y - r * .35), fill=CREAM + (255,), width=6, joint="curve")

def offer(n, tag, h1, h2, foot, benefits=None, link="الرابط في البايو"):
    """striking product slide: big book + app, glow, light sweep, bundle ribbon, benefit checks, link bar."""
    img = surface(BLACK); grid(img, CREAM, 18); header(img, n, True)
    outline_text(img, (W + 60, 560), "الهالة", "Alexandria.ttf", 330, (48, 10, 16), 4)
    d = ImageDraw.Draw(img)
    d.ellipse((W - 104, 196, W - 86, 214), fill=RED + (255,)); text(img, (W - 120, 205), tag, "ReadexPro.ttf", 30, RED, "rm")
    text(img, (W - 80, 245), h1, "Alexandria.ttf", 60, CREAM, "ra"); text(img, (W - 80, 330), h2, "Alexandria.ttf", 60, RED, "ra")
    # glow + light rays
    gl = Image.new("RGBA", (W, H)); g = ImageDraw.Draw(gl)
    g.ellipse((150, 400, 930, 920), fill=(220, 50, 60, 120)); g.ellipse((300, 500, 780, 840), fill=(240, 190, 120, 70))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(80)))
    rays = Image.new("RGBA", (W, H)); rd = ImageDraw.Draw(rays)
    for k in range(12):
        a = -math.pi / 2 + (k - 5.5) * 0.17; rd.polygon([(540, 900), (540 + 900 * math.cos(a - .03), 900 + 900 * math.sin(a - .03)), (540 + 900 * math.cos(a + .03), 900 + 900 * math.sin(a + .03))], fill=(255, 220, 170, 22))
    img.alpha_composite(rays.filter(ImageFilter.GaussianBlur(6)))
    bk, ap = book(400), app(440)
    for im, x, base in ((bk, 430, 880), (ap, 690, 895)):
        sh = Image.new("RGBA", (im.width + 160, 90)); ImageDraw.Draw(sh).ellipse((50, 20, im.width + 110, 70), fill=(0, 0, 0, 220))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (int(x - sh.width / 2), int(base - 40)))
        ref = im.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, im.width, int(im.height * .22)))
        ref.putalpha(Image.fromarray((np.asarray(ref.getchannel("A")) * np.linspace(.28, 0, ref.height)[:, None]).astype(np.uint8)))
        img.alpha_composite(ref, (int(x - im.width / 2), int(base + 4)))
        img.alpha_composite(im, (int(x - im.width / 2), int(base - im.height)))
    # sparkles
    for (sx, sy, r) in ((230, 520, 16), (880, 560, 12), (840, 440, 9), (250, 760, 10)):
        d.polygon([(sx, sy - r * 2.4), (sx + r * .5, sy - r * .5), (sx + r * 2.4, sy), (sx + r * .5, sy + r * .5), (sx, sy + r * 2.4), (sx - r * .5, sy + r * .5), (sx - r * 2.4, sy), (sx - r * .5, sy - r * .5)], fill=(255, 226, 170, 230))
    # ribbon
    d.rectangle((0, 945, W - 80, 1025), fill=RED + (255,))
    text(img, (W - 120, 985), "باقة «الهالة المسيطرة»", "Alexandria.ttf", 50, CREAM, "rm")
    benefits = benefits or ["الكتاب: تفهمين كيف يفكر عقله", "التطبيق: الرد الصح بكل موقف"]
    for i, b in enumerate(benefits):
        y = 1062 + i * 50; check(img, W - 104, y, 17); text(img, (W - 136, y), b, "ReadexPro.ttf", 32, CREAM, "rm")
    d.rectangle((80, 1140, W - 80, 1218), fill=CREAM + (255,))
    text(img, (W / 2, 1179), link, "Alexandria.ttf", 46 if font("Alexandria.ttf", 46).getlength(link, direction="rtl") < 860 else 38, INK, "mm")
    footer(img, True, foot); return img
import math

def save(slides, out, caption):
    os.makedirs(out, exist_ok=True)
    for i, s in enumerate(slides, 1): s.convert("RGB").save(f"{out}/slide_{i}.png")
    open(f"{out}/caption.txt", "w", encoding="utf-8").write(caption.strip() + "\n")
    sheet = Image.new("RGB", (1080, 900), (40, 40, 40))
    for i, s in enumerate(slides): sheet.paste(s.convert("RGB").resize((360, 450)), ((i % 3) * 360, (i // 3) * 450))
    sheet.save(f"{out}/sheet.jpg")
