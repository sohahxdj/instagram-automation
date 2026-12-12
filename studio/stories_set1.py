"""Stories day 1 — CTA: ردّي «سيطرة» — run from studio/ ; 1080x1920"""
import os, math
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import carousel_lib as L
from carousel_lib import font, wrap, BLACK, BONE, RED, INK, CREAM, GOLD
W, H = 1080, 1920
BURG = (110, 18, 38)
OUT = "../stories/day1/"; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(5)

def bg(col, col2=None):
    col2 = col2 or col
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(col, np.float32) * (1 - y) + np.array(col2, np.float32) * y
    a = np.broadcast_to(a, (H, W, 3)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
def T(img, xy, s, f, sz, col, anchor="ma"):
    ImageDraw.Draw(img).text(xy, s, font=font(f, sz), fill=col + (255,), anchor=anchor, direction="rtl")
def P(img, y, s, f, sz, col, maxw=900, lh=1.4):
    for part in s.split("\n"):
        for l in wrap(part, f, sz, maxw): T(img, (W / 2, y), l, f, sz, col); y += int(sz * lh)
    return y
def brand(img, dark=True):
    c = CREAM if dark else INK; lg = L.LOGO.resize((54, 54))
    tw = font("ReadexPro.ttf", 30).getlength("د. مها أحمد", direction="rtl")
    x0 = int(W / 2 - (tw + 70) / 2); img.alpha_composite(lg, (int(x0 + tw + 16), 246))
    T(img, (x0 + tw / 2, 273), "د. مها أحمد", "ReadexPro.ttf", 30, c, "mm")
def bar(img, y, s, sz=78, fg=CREAM, bgc=RED):
    while font("Alexandria.ttf", sz).getlength(s, direction="rtl") > 900: sz -= 4
    w = font("Alexandria.ttf", sz).getlength(s, direction="rtl") + 70
    ImageDraw.Draw(img).rectangle((W / 2 - w / 2, y, W / 2 + w / 2, y + sz * 1.55), fill=bgc + (255,))
    T(img, (W / 2, y + sz * 0.78), s, "Alexandria.ttf", sz, fg, "mm")
def cta(img, y, txt="ردّي على الستوري بكلمة «سيطرة»", sub="ويوصلك سرّي بالخاص"):
    d = ImageDraw.Draw(img); d.rounded_rectangle((90, y, W - 90, y + 150), 75, fill=GOLD + (255,))
    sz = 50
    while font("Alexandria.ttf", sz).getlength(txt, direction="rtl") > 820: sz -= 2
    T(img, (W / 2, y + 75), txt, "Alexandria.ttf", sz, INK, "mm")
    T(img, (W / 2, y + 205), sub, "ReadexPro.ttf", 40, CREAM if img.getpixel((10, y)) [0] < 128 else INK, "mm")
def glow(img, cx, cy, r, col, a=110):
    g = Image.new("RGBA", (W, H)); ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.5)))
def products(img, cy, hb=520):
    glow(img, W // 2, cy, 360, (200, 40, 60)); glow(img, W // 2, cy, 200, (240, 190, 120), 60)
    bk, ap = L.book(hb), L.app(int(hb * 1.08))
    img.alpha_composite(bk, (int(400 - bk.width / 2), int(cy - bk.height / 2)))
    img.alpha_composite(ap, (int(700 - ap.width / 2), int(cy - ap.height / 2 + 10)))
    d = ImageDraw.Draw(img)
    for (sx, sy, r) in ((170, cy - 250, 14), (930, cy - 200, 11), (900, cy + 230, 9), (180, cy + 200, 10)):
        d.polygon([(sx, sy - r * 2.4), (sx + r * .5, sy - r * .5), (sx + r * 2.4, sy), (sx + r * .5, sy + r * .5), (sx, sy + r * 2.4), (sx - r * .5, sy + r * .5), (sx - r * 2.4, sy), (sx - r * .5, sy - r * .5)], fill=(255, 226, 170, 230))
def emoji(img, ch, x, y, size=120):
    f = L.ImageFont.truetype(L.FD + "NotoColorEmoji.ttf", 109) if os.path.exists(L.FD + "NotoColorEmoji.ttf") else None
    if not f: return
    im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
    im = im.resize((size, size), Image.LANCZOS); img.alpha_composite(im, (int(x - size / 2), int(y - size / 2)))

S = []
# 1 — سؤال صريح + مكان استفتاء
im = bg(BLACK, (40, 8, 16)); brand(im)
T(im, (W / 2, 470), "سؤال صريح 🤫".replace(" 🤫", ""), "ReadexPro.ttf", 52, GOLD); emoji(im, "🤫", W / 2, 400, 110)
P(im, 580, "زوجك يقول لك\n«أحبك»", "Alexandria.ttf", 110, CREAM, lh=1.25)
bar(im, 880, "كل يوم؟", 90)
T(im, (W / 2, 1560), "جاوبي بصراحة.. ما أحد بيعرف 🙈".replace(" 🙈", ""), "ReadexPro.ttf", 40, (200, 190, 182))
S.append(im)
# 2 — ريل جديد
im = bg(BURG, BLACK); brand(im)
T(im, (W / 2, 420), "نزل الحين 🔥".replace(" 🔥", ""), "ReadexPro.ttf", 52, GOLD); emoji(im, "🔥", W / 2, 350, 100)
P(im, 520, "ليش يتزوج عليك..", "Alexandria.ttf", 96, CREAM, lh=1.25)
bar(im, 660, "وهو يحبك؟!", 96)
T(im, (W / 2, 1560), "السبب مو الجمال.. شوفيه للآخر 👆".replace(" 👆", ""), "ReadexPro.ttf", 42, CREAM)
S.append(im)
# 3 — اقتباس قوي
im = bg(BONE); brand(im, False)
T(im, (W / 2, 520), "“", "Amiri-Bold.ttf", 260, RED)
P(im, 760, "الرجل ما يطارد\nاللي بين يديه..", "Alexandria.ttf", 92, INK, lh=1.3)
bar(im, 1040, "يطارد اللي ممكن يخسرها", 70, CREAM, BLACK)
T(im, (W / 2, 1300), "احفظيها.. وأرسليها لصاحبتك", "Amiri-Bold.ttf", 56, RED)
cta(im, 1430, "تبين تعرفين كيف؟ ردّي «سيطرة»", "")
S.append(im)
# 4 — اختبار: أي وحدة إنتِ
im = bg(BLACK, (40, 8, 16)); brand(im)
T(im, (W / 2, 420), "اختبار سريع", "ReadexPro.ttf", 52, GOLD)
P(im, 520, "أي وحدة إنتِ؟", "Alexandria.ttf", 110, CREAM)
T(im, (W / 2, 760), "جاوبي.. والنتيجة بالستوري الجاي 👀".replace(" 👀", ""), "ReadexPro.ttf", 42, (200, 190, 182))
S.append(im)
# 5 — النتيجة
im = bg(BURG, BLACK); brand(im)
T(im, (W / 2, 420), "النتيجة", "ReadexPro.ttf", 52, GOLD)
P(im, 520, "اللي تعطي كل شي..", "Alexandria.ttf", 84, CREAM, lh=1.25)
bar(im, 650, "تصير مضمونة", 84)
P(im, 860, "واللي تعطي بحساب..", "Alexandria.ttf", 84, CREAM, lh=1.25)
bar(im, 990, "يركض وراها", 84, INK, GOLD)
T(im, (W / 2, 1230), "مو تبخلين.. بس لا تكونين مضمونة", "Amiri-Bold.ttf", 56, CREAM)
cta(im, 1380, "تبين الطريقة؟ ردّي «سيطرة»", "")
S.append(im)
# 6 — الباقة
im = bg(BLACK, (40, 8, 16)); brand(im)
T(im, (W / 2, 400), "باقة", "ReadexPro.ttf", 50, GOLD)
P(im, 470, "«الهالة المسيطرة»", "Alexandria.ttf", 80, CREAM, maxw=1000)
products(im, 940, 460)
T(im, (W / 2, 1300), "تفهمين عقله + تعرفين تتصرفين", "Alexandria.ttf", 50, CREAM)
cta(im, 1400)
S.append(im)
# 7 — آخر ستوري
im = bg(BONE); brand(im, False)
emoji(im, "💌", W / 2, 560, 170)
P(im, 720, "آخر ستوري اليوم", "ReadexPro.ttf", 52, RED)
P(im, 820, "اللي تبي تفهم\nعقل زوجها..", "Alexandria.ttf", 100, INK, lh=1.3)
bar(im, 1120, "ردّي «سيطرة» الحين", 84, CREAM, RED)
T(im, (W / 2, 1330), "وأرسل لك كل شي بالخاص 🤍".replace(" 🤍", ""), "ReadexPro.ttf", 44, INK)
S.append(im)

for i, s in enumerate(S, 1): s.convert("RGB").save(f"{OUT}story_{i}.png")
sh = Image.new("RGB", (270 * len(S), 480))
for i, s in enumerate(S): sh.paste(s.convert("RGB").resize((270, 480)), (i * 270, 0))
sh.save(OUT + "sheet.jpg"); print("ok")
