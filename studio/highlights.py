"""Highlight covers: white background, blood-red line icons (1080x1920, icon centred for IG's circle crop)."""
from PIL import Image, ImageDraw, ImageFont
import math
K = 3                      # supersample
W, H = 1080 * K, 1920 * K
RED = (176, 16, 26); WHITE = (255, 255, 255)
LW = 30 * K
CX, CY = W // 2, H // 2
OUT = "../brand/highlights"

def heart(d, cx, cy, s, fill=RED):
    r = s * 0.29
    d.ellipse((cx - 2 * r + r * 0.15, cy - r * 1.2 - r, cx + r * 0.15, cy - r * 1.2 + r), fill=fill)
    d.ellipse((cx - r * 0.15, cy - r * 1.2 - r, cx + 2 * r - r * 0.15, cy - r * 1.2 + r), fill=fill)
    d.polygon([(cx - 2 * r + r * 0.2, cy - r * 0.85), (cx + 2 * r - r * 0.2, cy - r * 0.85), (cx, cy + s * 0.55)], fill=fill)

def bubble(d, x0, y0, x1, y1, tail_right=True):
    d.rounded_rectangle((x0, y0, x1, y1), radius=90 * K, outline=RED, width=LW)
    tx = x1 - 120 * K if tail_right else x0 + 120 * K
    sgn = 1 if tail_right else -1
    d.polygon([(tx - 50 * K * sgn, y1 - LW // 2), (tx + 20 * K * sgn, y1 - LW // 2), (tx + 60 * K * sgn, y1 + 80 * K)], fill=RED)
    d.polygon([(tx - 50 * K * sgn + LW * sgn, y1 - LW), (tx + 10 * K * sgn, y1 - LW), (tx + 32 * K * sgn, y1 + 20 * K)], fill=WHITE)

def reviews(d):
    bubble(d, CX - 300 * K, CY - 240 * K, CX + 300 * K, CY + 200 * K)
    heart(d, CX, CY - 10 * K, 230 * K)

def package(d):
    x0, x1 = CX - 270 * K, CX + 270 * K
    d.rectangle((x0 + 30 * K, CY - 60 * K, x1 - 30 * K, CY + 280 * K), outline=RED, width=LW)
    d.rectangle((x0, CY - 170 * K, x1, CY - 60 * K), outline=RED, width=LW)
    d.rectangle((CX - LW // 2, CY - 170 * K, CX + LW // 2, CY + 280 * K), fill=RED)
    for sgn in (-1, 1):
        d.ellipse((CX + sgn * 150 * K - 90 * K, CY - 330 * K, CX + sgn * 150 * K + 90 * K, CY - 170 * K), outline=RED, width=LW)
    d.rectangle((CX - 70 * K, CY - 330 * K, CX + 70 * K, CY - 160 * K), fill=WHITE)
    d.ellipse((CX - 45 * K, CY - 225 * K, CX + 45 * K, CY - 140 * K), fill=RED)

def diagnosis(d):
    r = 210 * K; cx, cy = CX - 50 * K, CY - 60 * K
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=RED, width=LW)
    a = math.radians(45); sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
    d.line((sx, sy, sx + 190 * K, sy + 190 * K), fill=RED, width=LW * 2)
    heart(d, cx, cy + 20 * K, 190 * K)

def ask(d):
    bubble(d, CX - 300 * K, CY - 240 * K, CX + 300 * K, CY + 200 * K, tail_right=False)
    f = ImageFont.truetype("fonts/Alexandria.ttf", 380 * K, layout_engine=ImageFont.Layout.RAQM)
    f.set_variation_by_axes([900])
    d.text((CX, CY - 30 * K), "؟", font=f, fill=RED, anchor="mm")

def book(d):
    for sgn in (-1, 1):
        pts = [(CX, CY - 150 * K), (CX + sgn * 300 * K, CY - 220 * K), (CX + sgn * 300 * K, CY + 200 * K), (CX, CY + 260 * K)]
        d.line(pts + [pts[0]], fill=RED, width=LW, joint="curve")
        for i in range(3):
            y = CY - 100 * K + i * 90 * K
            d.line((CX + sgn * 70 * K, y - 10 * K, CX + sgn * 230 * K, y - 40 * K), fill=RED, width=LW // 2)

def app(d):
    d.rounded_rectangle((CX - 190 * K, CY - 330 * K, CX + 190 * K, CY + 330 * K), radius=70 * K, outline=RED, width=LW)
    d.rounded_rectangle((CX - 60 * K, CY - 290 * K, CX + 60 * K, CY - 255 * K), radius=18 * K, fill=RED)
    heart(d, CX, CY + 10 * K, 200 * K)

ITEMS = [("reviews", reviews), ("package", package), ("diagnosis", diagnosis), ("ask", ask), ("book", book), ("app", app)]

if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    thumbs = []
    for name, fn in ITEMS:
        im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
        fn(d)
        im = im.resize((1080, 1920), Image.LANCZOS); im.save(f"{OUT}/{name}.png")
        thumbs.append(im)
    # preview as IG shows them: circle crop of the centre, with the grey ring
    sh = Image.new("RGB", (6 * 180 + 40, 260), (250, 250, 250)); sd = ImageDraw.Draw(sh)
    labels = ["آراء عميلاتي", "الباقة", "تشخيص", "اسأليني", "الكتاب", "التطبيق"]
    f = ImageFont.truetype("fonts/Tajawal-Medium.ttf", 22, layout_engine=ImageFont.Layout.RAQM)
    for i, im in enumerate(thumbs):
        c = im.crop((0, 420, 1080, 1500)).resize((136, 136), Image.LANCZOS)
        m = Image.new("L", c.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 135, 135), fill=255)
        x = 1040 - i * 180 - 136 + 20
        sd.ellipse((x - 8, 22, x + 144, 174), outline=(219, 219, 219), width=3)
        sh.paste(c, (x, 30), m)
        sd.text((x + 68, 205), labels[i], font=f, fill=(20, 20, 20), anchor="mm", direction="rtl")
    sh.save(f"{OUT}/preview.png")
