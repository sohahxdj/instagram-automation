"""Facebook page cover (1640x624) for أ. سهام مقراني — DZ brand, red bokeh look of the reels/story.
Content kept inside the mobile-safe centre (x 265..1375) and away from the desktop profile photo (bottom-left).
usage (from studio/): python3 fb_cover_dz.py <out.png>"""
import sys, math, random, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2                                    # render at 2x, downscale at the end
W, H = 1640 * S, 624 * S
WHITE, GOLD, INK, RED, PINK = (255, 250, 246), (232, 190, 110), (40, 6, 10), (176, 16, 26), (255, 222, 222)
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype("fonts/" + n, int(s * S), layout_engine=ImageFont.Layout.RAQM)
def fit(im, h): return im.resize((int(im.width * h / im.height), int(h)), Image.LANCZOS)
def paste(img, im, cx, cy): img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def text(txt, fn, size, col, maxw, glow=None):
    f = font(fn, size)
    while f.getlength(txt, direction="rtl") > maxw * S and size > 16: size -= 1; f = font(fn, size)
    bb = f.getbbox(txt, direction="rtl"); p = 30 * S
    w, h = bb[2] - bb[0] + 2 * p, bb[3] - bb[1] + 2 * p
    t = Image.new("RGBA", (w, h)); ImageDraw.Draw(t).text((p - bb[0], p - bb[1]), txt, font=f, fill=col + (255,), direction="rtl")
    out = Image.new("RGBA", (w, h)); g = Image.new("RGBA", (w, h), (glow or (0, 0, 0)) + (0,))
    g.putalpha(t.getchannel("A").filter(ImageFilter.GaussianBlur(10 * S)).point(lambda v: int(v * (0.85 if glow else 0.5))))
    out.alpha_composite(g); out.alpha_composite(t); return out

def emoji(ch, size):
    im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size * S / max(im.size); return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)

def chip(txt, ico, bg, fg, outline=None):
    f = font("Tajawal-ExtraBold.ttf", 22); tw = int(f.getlength(txt, direction="rtl")); e = emoji(ico, 24)
    h = 48 * S; w = tw + e.width + 50 * S; im = Image.new("RGBA", (w + 30 * S, h + 30 * S))
    sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).rounded_rectangle((15 * S, 21 * S, w + 15 * S, h + 21 * S), h // 2, fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8 * S)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((15 * S, 15 * S, w + 15 * S, h + 15 * S), h // 2, fill=bg, outline=outline, width=2 * S if outline else 0)
    x0 = 15 * S + w - 22 * S
    d.text((x0, 15 * S + h / 2 + 2 * S), txt, font=f, fill=fg, anchor="rm", direction="rtl")
    im.alpha_composite(e, (15 * S + 20 * S, 15 * S + h // 2 - e.height // 2)); return im

def shadowed(im, dx=14, dy=22, blur=20, k=0.6):
    pad = 60 * S; out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2)); sh = Image.new("RGBA", out.size)
    a = Image.new("L", out.size, 0); a.paste(im.getchannel("A"), (pad + dx * S, pad + dy * S))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur * S)).point(lambda v: int(v * k))); out.alpha_composite(sh); out.alpha_composite(im, (pad, pad)); return out

def main(out):
    # background: radial red gradient + bokeh + sparkles + soft spotlight behind the products
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.clip(np.sqrt(((xx - W * 0.42) / (W * 0.62)) ** 2 + ((yy - H * 0.45) / (H * 1.1)) ** 2), 0, 1)[..., None]
    bg = np.array((196, 30, 44), np.float32) * (1 - d) + np.array((62, 3, 10), np.float32) * d
    img = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).convert("RGBA")
    rr = random.Random(7); lay = Image.new("RGBA", (W, H)); dr = ImageDraw.Draw(lay)
    for _ in range(46):
        x, y, r = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(14, 70) * S
        dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 120, 130, int(rr.uniform(14, 40))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(9 * S)))
    lay = Image.new("RGBA", (W, H)); dr = ImageDraw.Draw(lay)
    for _ in range(110):
        x, y, r = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(1.5, 4) * S
        dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 232, 232, int(rr.uniform(90, 230))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2 * S)))
    gl = Image.new("RGBA", (W, H)); ImageDraw.Draw(gl).ellipse((310 * S, 70 * S, 870 * S, 600 * S), fill=(255, 110, 120, 95))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(90 * S)))
    # thin gold frame lines (top/bottom) for a premium finish
    dr = ImageDraw.Draw(img)
    for yv in (26 * S, H - 26 * S): dr.line([(300 * S, yv), (W - 300 * S, yv)], fill=GOLD + (90,), width=2 * S)

    # products: book + app side by side (nothing covers the book), slight tilt
    book = fit(Image.open("assets_dz/book.png").convert("RGBA"), 420 * S)
    app = fit(Image.open("assets_dz/app.png").convert("RGBA"), 432 * S)
    gap = 30 * S; cv = Image.new("RGBA", (book.width + app.width + gap, 440 * S))
    cv.alpha_composite(book, (0, 12 * S)); cv.alpha_composite(app, (book.width + gap, 4 * S))
    prod = shadowed(cv)
    paste(img, prod, 590 * S, 322 * S)

    # text column (right side, centred on x=1150)
    cx = 1120 * S
    paste(img, text("أ. سهام مقراني", "ArefRuqaa-Bold.ttf", 92, WHITE, 470, glow=(120, 0, 12)), cx, 128 * S)
    paste(img, text("مختصة في سيكولوجية العلاقات ونفسية الراجل", "Tajawal-Bold.ttf", 27, PINK, 440), cx, 210 * S)
    ImageDraw.Draw(img).line([(cx - 120 * S, 252 * S), (cx + 120 * S, 252 * S)], fill=GOLD + (230,), width=3 * S)
    ImageDraw.Draw(img).ellipse((cx - 6 * S, 246 * S, cx + 6 * S, 258 * S), fill=GOLD + (255,))
    paste(img, text("حبسي تجري موراه..", "Lalezar-Regular.ttf", 54, WHITE, 440, glow=(90, 0, 8)), cx, 310 * S)
    paste(img, text("وخليه هو اللي يخاف يخسرك", "Lalezar-Regular.ttf", 54, GOLD, 440, glow=(90, 30, 0)), cx, 380 * S)
    c1 = chip("8 سنوات خبرة", "✨", WHITE + (255,), INK + (255,))
    c2 = chip("كتاب + تطبيق", "📖", (255, 255, 255, 30), WHITE + (255,), outline=GOLD + (255,))
    gapc = 14 * S; tot = c1.width + c2.width + gapc
    paste(img, c2, cx - tot / 2 + c2.width / 2, 478 * S); paste(img, c1, cx + tot / 2 - c1.width / 2, 478 * S)
    tb = text("باقة «الهالة المسيطرة»", "Tajawal-ExtraBold.ttf", 25, PINK, 440); paste(img, tb, cx, 546 * S)
    hw = tb.width / 2 - 22 * S; dr = ImageDraw.Draw(img)
    for sg in (-1, 1):
        x = cx + sg * (hw + 18 * S); dr.line([(x, 546 * S), (x + sg * 50 * S, 546 * S)], fill=GOLD + (220,), width=2 * S)
        dr.polygon([(x, 540 * S), (x + 6 * S, 546 * S), (x, 552 * S), (x - 6 * S, 546 * S)], fill=GOLD + (255,))

    img.convert("RGB").resize((1640, 624), Image.LANCZOS).save(out, quality=95)
    print("saved", out)

if __name__ == "__main__":
    main(sys.argv[1])
