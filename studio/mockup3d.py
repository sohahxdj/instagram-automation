"""3D mockup: book (cover_brain) + app phone. outputs covers/mockup_light.png, mockup_dark.png"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
def coeffs(dst, src):
    A = []; B = []
    for (x, y), (X, Y) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]; B += [X, Y]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
def warp(im, quad, size):
    w, h = im.size; return im.transform(size, Image.PERSPECTIVE, coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
def shade(im, k0, k1):  # horizontal light gradient
    a = np.asarray(im).astype(np.float32); g = np.linspace(k0, k1, im.width)[None, :, None]
    a[..., :3] *= g; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def make(dark, out):
    W, H = 2160, 2700
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    r = np.sqrt(x ** 2 + ((y - .45) * 1.4) ** 2)
    if dark: c0, c1 = np.array([92, 14, 30]), np.array([14, 6, 8])
    else: c0, c1 = np.array([252, 250, 247]), np.array([226, 218, 210])
    bg = c0 * (1 - np.clip(r, 0, 1)[..., None]) + c1 * np.clip(r, 0, 1)[..., None]
    img = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).convert("RGBA")
    # floor glow
    gl = Image.new("RGBA", (W, H)); ImageDraw.Draw(gl).ellipse((300, 1500, 1860, 2400), fill=(190, 20, 32, 70 if dark else 38))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(160)))
    # red threads from top (echo of the cover)
    th = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(th)
    img.alpha_composite(th)
    cover = Image.open("../covers/cover_brain.png").convert("RGBA")
    # --- book geometry
    bx0, by0, bw, bh = 420, 520, 960, 1440; d_ = 60; sw = 70
    front = [(bx0, by0), (bx0 + bw, by0 + d_), (bx0 + bw, by0 + bh - d_ + 40), (bx0, by0 + bh)]
    spine = [(bx0 - sw, by0 + 40), (bx0, by0), (bx0, by0 + bh), (bx0 - sw, by0 + bh - 30)]
    # shadow
    sh = Image.new("RGBA", (W, H)); ImageDraw.Draw(sh).polygon([(bx0 - sw, by0 + bh - 30), (bx0 + bw, by0 + bh - d_ + 40), (bx0 + bw + 260, by0 + bh + 60), (bx0 + 60, by0 + bh + 110)], fill=(0, 0, 0, 150 if dark else 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(40)))
    sp = Image.new("RGBA", (200, 1600), (150, 14, 24, 255)); sd = ImageDraw.Draw(sp)
    t = Image.new("RGBA", (1400, 200)); ImageDraw.Draw(t).text((700, 100), "سيكولوجية السيطرة   •   د. مها أحمد", font=ImageFont.truetype("fonts/Tajawal-ExtraBold.ttf", 70, layout_engine=ImageFont.Layout.RAQM), fill=(255, 244, 236, 255), anchor="mm", direction="rtl")
    sp.alpha_composite(t.rotate(-90, expand=True).resize((200, 1400)), (0, 100)); sp = shade(sp, 0.55, 0.95)
    img.alpha_composite(warp(sp, spine, (W, H)))
    fc = shade(cover, 0.97, 1.06); img.alpha_composite(warp(fc, front, (W, H)))
    # gloss sweep on cover
    gs = Image.new("RGBA", (W, H)); ImageDraw.Draw(gs).polygon([(bx0 + 200, by0), (bx0 + 420, by0 + 10), (bx0 + 120, by0 + bh), (bx0 - 100, by0 + bh)], fill=(255, 255, 255, 34))
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon(front, fill=255); gs.putalpha(Image.fromarray(np.minimum(np.asarray(gs.getchannel("A")), np.asarray(m))))
    img.alpha_composite(gs.filter(ImageFilter.GaussianBlur(6)))
    # --- phone
    ph = Image.open("assets/app_red.png").convert("RGBA"); pw, phh = 640, int(640 * ph.height / ph.width)
    px0, py0 = 1330, 1040
    pq = [(px0, py0 + 40), (px0 + pw, py0), (px0 + pw, py0 + phh), (px0, py0 + phh - 30)]
    sh = Image.new("RGBA", (W, H)); ImageDraw.Draw(sh).ellipse((px0 - 120, py0 + phh - 60, px0 + pw + 160, py0 + phh + 90), fill=(0, 0, 0, 170 if dark else 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(36)))
    img.alpha_composite(warp(shade(ph, 0.96, 1.04), pq, (W, H)))
    # sparkles
    d = ImageDraw.Draw(img)
    for sx, sy, r in ((300, 760, 18), (1980, 980, 14), (1250, 450, 12), (2000, 1900, 10), (240, 1700, 11)):
        d.polygon([(sx, sy - r * 2.4), (sx + r * .45, sy - r * .45), (sx + r * 2.4, sy), (sx + r * .45, sy + r * .45), (sx, sy + r * 2.4), (sx - r * .45, sy + r * .45), (sx - r * 2.4, sy), (sx - r * .45, sy - r * .45)], fill=(214, 170, 92, 230))
    img.convert("RGB").save(out, quality=95)
make(False, "../covers/mockup_light.png"); make(True, "../covers/mockup_dark.png")
im = [Image.open(f"../covers/mockup_{k}.png").resize((540, 675)) for k in ("light", "dark")]
s = Image.new("RGB", (1080, 675)); s.paste(im[0], (0, 0)); s.paste(im[1], (540, 0)); s.save("/tmp/claude-0/s/342125134843/mk.jpg")
