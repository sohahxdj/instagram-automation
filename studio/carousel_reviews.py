"""Carousel from real customer reviews (1080x1350). Run from studio/: python3 carousel_reviews.py
Reuses the RTL+emoji text helpers of reviews_engine (it needs a spec dir only to import)."""
import os
os.environ.setdefault("VID", "../reels/aara-alkitab")
import reviews_engine as R
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

W, H = 1080, 1350
OUT = "../carousels/aara-albanat"
RED, INK, GREY, CREAM, BUB = R.RED, R.INK, R.GREY, R.CREAM, R.BUB
REV = [
    "قرأت كتاب سيكولوجية السيطرة والجذب وحبيته مرررره 😍 صرت أفهمه بدون ما أطارد ولا أتعب نفسي، شكرا كثير د. مها ❤️",
    "بنات تطبيق طوارئ العلاقة يجنننن 🥹 كنت بفزعة وبكتب له جريدة، عطاني رد هادي وأرسلته وسكت، وهو اللي رجع يدورني. شكرا د. مها",
    "كتاب سيكولوجية السيطرة والجذب مو عادي والله 😭 أول مرة أحس إني أنا الغالية مو هو، شكرا كثير د. مها أحمد ❤️",
    "بعد ما كنت أحس إنه بارد مررره، طبقت شغلتين من الكتاب، وصار هو اللي يسأل عني ويلحقني 🥹 شكرا د. مها",
    "أخذت الباقة كاملة، الكتاب يجنن والتطبيق أنقذني وقت الفزعة 💕 تطبيق طوارئ العلاقة صار صديقي، شكرا كثير د. مها",
    "كنت أنا اللي دايم أطارد وأسأل وينك، بعد كتاب سيكولوجية السيطرة وقفت هالشي تماما، وصار هو اللي يخاف يخسرني 😍 شكرا د. مها",
    "أكثر شي حبيته في الكتاب إنه يعطيك وش تقولين بالضبط مو بس تنظير، والتطبيق فيه ردود جاهزة تنقذك مررره 🥹 شكرا د. مها أحمد",
    "علاقتنا عن بعد وكانت دايم مشاكل، بعد الكتاب والتطبيق صرت أرد بهدوء بدون دراما، وصار هو أحن علي ❤️ شكرا كثير د. مها",
    "أنا متزوجة وكنت أحس زوجي تغير علي، كتاب سيكولوجية السيطرة والجذب رجعني غالية في عينه من جديد 😍 شكرا د. مها",
    "بنات لا تفوتكم والله، الكتاب + التطبيق غيروا كل شي عندي، صرت أثقل وأهدى وهو صار يلحقني مررره 🥹 شكرا د. مها",
]
SLIDES = [
    (("صار هو اللي", "يلحقها 😍"), [6, 4]),
    (("رجعت الغالية", "في عينه 👑"), [3, 9]),
    (("وقت الفزعة..", "التطبيق أنقذها 🚨"), [2, 5]),
    (("مو بس كلام..", "تعرفين وش تقولين 💬"), [7, 8]),
    (("صارت أثقل", "وأهدى 🤍"), [10, 1]),
]
N = len(SLIDES) + 2


def bg():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - 200) / H) ** 2); t = np.clip(r / 0.8, 0, 1)
    arr = np.zeros((H, W, 4), np.uint8); top = np.array((248, 226, 226)); base = np.array(CREAM)
    for i in range(3): arr[..., i] = top[i] * (1 - t) + base[i] * t
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")


def chrome(img, i):
    d = ImageDraw.Draw(img)
    d.text((W - 60, 62), "د. مها أحمد", font=R.TAJB(32), fill=GREY, anchor="rm", direction="rtl")
    d.text((60, 62), f"{i:02d} / {N:02d}", font=R.TAJB(30), fill=GREY, anchor="lm")
    if i < N:
        d.text((120, H - 60), "اسحبي", font=R.TAJB(32), fill=RED, anchor="lm", direction="rtl")
        d.line((62, H - 58, 108, H - 58), fill=RED, width=5); d.polygon([(56, H - 58), (74, H - 70), (74, H - 46)], fill=RED)
    d.text((W - 60, H - 60), "من تقييمات المشتريات الحقيقية", font=R.TAJ(28), fill=GREY, anchor="rm", direction="rtl")


def headline(img, l1, l2, y, s1=74, s2=84):
    a = R.text_block(l1, "Alexandria.ttf", s1, INK, 980, int(s1 * 1.4), "center", 900)
    b = R.text_block(l2, "Alexandria.ttf", s2, RED, 980, int(s2 * 1.36), "center", 900)
    R.paste(img, a, W / 2, y + a.height / 2); R.paste(img, b, W / 2, y + a.height + b.height / 2 - 6)
    return y + a.height + b.height


def bubble(txt):
    f = R.TAJ(44); esz = 44; maxw = 790
    lines = R.wrap(txt, f, maxw - 64, esz); lh = 68
    bw = int(max(R.line_w(l, f, esz) for l in lines)) + 64; bh = lh * len(lines) + 44
    im = Image.new("RGBA", (bw, bh)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), 38, fill=BUB + (255,))
    d.rounded_rectangle((bw - 50, bh - 46, bw - 1, bh - 1), 10, fill=BUB + (255,))
    for k, ln in enumerate(lines): R.draw_rtl(im, ln, f, bw - 32, 22 + lh * (k + 0.5), INK, esz)
    return im


def card(img, ids, y0, y1):
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((66, y0 + 20, W - 66, y1 + 20), 48, fill=60)
    img.paste(Image.new("RGBA", (W, H), (90, 20, 30, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(24)))
    ImageDraw.Draw(img).rounded_rectangle((60, y0, W - 60, y1), 48, fill=(255, 255, 255, 255))
    bubs = [bubble(REV[i - 1]) for i in ids]
    gap = 70; total = sum(b.height for b in bubs) + gap * (len(bubs) - 1)
    y = (y0 + y1) / 2 - total / 2; right = W - 160
    for b in bubs:
        img.alpha_composite(b, (int(right - b.width), int(y)))
        img.alpha_composite(R.avatar(), (int(right + 22), int(y + b.height - R.AV)))
        rc = R.react(); img.alpha_composite(rc, (int(right - b.width + 20), int(y + b.height - 22)))
        y += b.height + gap


def cover():
    img = bg()
    br = R.BRAIN.crop((150, 0, 1120, 1590)); br = R.fit(br, 700)
    img.alpha_composite(br, (int(W / 2 - br.width / 2 + 10), 40))
    fade = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fade)
    for k in range(120): fd.line((0, 640 + k, W, 640 + k), fill=int(255 * k / 120))
    fd.rectangle((0, 760, W, H), fill=255)
    img.paste(bg(), (0, 0), fade)
    y = headline(img, "رسائل البنات بعد", "«سيكولوجية السيطرة» 🥹", 770, 70, 70)
    t = R.text_block("١٠ رسائل حقيقية.. اقرئي وش صار لهن 👈", "Tajawal-ExtraBold.ttf", 44, INK, 960, 64)
    R.paste(img, t, W / 2, y + 70)
    chrome(img, 1); return img


def offer():
    img = bg(); d = ImageDraw.Draw(img)
    y = headline(img, "والدور عليك..", "باقة «الهالة المسيطرة» 👑", 130, 68, 64)
    sub = R.text_block("كتاب «سيكولوجية السيطرة» + تطبيق «طوارئ العلاقة»", "Tajawal-ExtraBold.ttf", 38, GREY, 1000, 56)
    R.paste(img, sub, W / 2, y + 40)
    gl = Image.new("L", (W, H), 0); ImageDraw.Draw(gl).ellipse((190, 470, 890, 1050), fill=120)
    img.paste(Image.new("RGBA", (W, H), (235, 120, 125, 255)), (0, 0), gl.filter(ImageFilter.GaussianBlur(80)))
    bk = R.fit(Image.open("assets/book.png").convert("RGBA"), 520); ap = R.fit(Image.open("assets/app.png").convert("RGBA"), 500)
    R.paste(img, bk, 430, 760); R.paste(img, ap, 720, 790)
    pill = Image.new("RGBA", (860, 130)); pd = ImageDraw.Draw(pill); pd.rounded_rectangle((0, 0, 859, 129), 65, fill=RED + (255,))
    pd.text((430, 68), "علّقي «سيطرة»", font=R.ALEX(68), fill=(255, 255, 255), anchor="mm", direction="rtl")
    R.paste(img, pill, W / 2, 1130)
    t = R.text_block("ويوصلك رابط الباقة بالخاص 💌", "Tajawal-ExtraBold.ttf", 42, INK, 960, 60)
    R.paste(img, t, W / 2, 1225)
    chrome(img, N); return img


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    slides = [cover()]
    for k, ((l1, l2), ids) in enumerate(SLIDES, 2):
        img = bg(); y = headline(img, l1, l2, 120); card(img, ids, y + 40, H - 130); chrome(img, k); slides.append(img)
    slides.append(offer())
    for k, s in enumerate(slides, 1): s.convert("RGB").save(f"{OUT}/slide_{k}.png")
    sh = Image.new("RGB", (4 * 270, 2 * 338), "white")
    for k, s in enumerate(slides): sh.paste(s.convert("RGB").resize((270, 338)), ((k % 4) * 270, (k // 4) * 338))
    sh.save(f"{OUT}/sheet.jpg", quality=88)
