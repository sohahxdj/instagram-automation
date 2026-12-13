"""Redesigned app phone in book palette (white / blood-red / black) -> assets/app_red.png"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
FD = "fonts/"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
RED, INK, GREY, BG = (176, 16, 26), (16, 14, 15), (110, 104, 106), (250, 249, 247)
def F(n, s, wt=None):
    f = ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
    if wt: f.set_variation_by_axes(wt)
    return f
def white_icon(ch, size):
    im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / max(im.size); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    w = Image.new("RGBA", im.size, (255, 255, 255, 255)); w.putalpha(im.getchannel("A")); return w
SW, SH = 1170, 2532
s = Image.new("RGBA", (SW, SH), BG + (255,)); d = ImageDraw.Draw(s)
def T(xy, t, f, c, a="ra"): d.text(xy, t, font=f, fill=c, anchor=a, direction="rtl")
# status bar
d.text((120, 92), "9:41", font=F("ReadexPro.ttf", 46, [600, 0]), fill=INK, anchor="lm")
for i, hgt in enumerate((14, 22, 30, 38)): d.rectangle((900 + i * 16, 110 - hgt, 910 + i * 16, 110), fill=INK)
d.rounded_rectangle((990, 78, 1066, 112), 9, outline=INK, width=4); d.rectangle((996, 84, 1046, 106), fill=INK)
# thin red threads (echo cover)
hi = white_icon("🧠", 80); d.ellipse((90, 215, 230, 355), fill=RED); s.alpha_composite(hi, (160 - hi.width // 2, 285 - hi.height // 2)); d = ImageDraw.Draw(s)
T((SW - 90, 205), "طوارئ العلاقة", F("Alexandria.ttf", 100, [900]), INK)
T((SW - 92, 365), "دعم فوري للعلاقة • خطوات سريعة وآمنة", F("Tajawal-Bold.ttf", 44), GREY)
bf = F("ReadexPro.ttf", 34, [700, 0]); bw = bf.getlength("للنساء فقط", direction="rtl") + 50
d.rectangle((SW - 90 - bw, 450, SW - 90, 506), fill=RED); T((SW - 90 - bw / 2, 478), "للنساء فقط", bf, (255, 255, 255), "mm")
items = [("💬", "تحليل رسائله", "افهمي نيته ونبرة رسائله خلال دقائق"), ("🗨️", "ردود جاهزة", "اقتراحات ذكية للرد بثقة وهدوء"),
         ("🧩", "60 لعبة لكشف نية الشريك", "اختبارات تفاعلية تكشف المشاعر والنوايا"), ("✨", "تفعيل هالة الجذب", "تمارين يومية لتعزيز جاذبيتك وطاقتك"),
         ("⏱️", "بروتوكول 60 ثانية", "خطة إنقاذ فوري لحظة الخلاف أو التوتر")]
y = 580
for i, (ic, t1, t2) in enumerate(items):
    sh = Image.new("RGBA", (SW, SH)); ImageDraw.Draw(sh).rounded_rectangle((90, y + 14, SW - 90, y + 290), 34, fill=(0, 0, 0, 40))
    s.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(s)
    d.rounded_rectangle((90, y, SW - 90, y + 276), 34, fill=(255, 255, 255), outline=(232, 226, 224), width=3)
    d.rectangle((SW - 102, y + 50, SW - 90, y + 226), fill=RED)
    cx, cy = 230, y + 138; d.ellipse((cx - 92, cy - 92, cx + 92, cy + 92), fill=RED)
    wi = white_icon(ic, 96); s.alpha_composite(wi, (cx - wi.width // 2, cy - wi.height // 2)); d = ImageDraw.Draw(s)
    fs = 58
    while F("Alexandria.ttf", fs, [800]).getlength(t1, direction="rtl") > 700: fs -= 2
    T((SW - 150, y + 62), t1, F("Alexandria.ttf", fs, [800]), INK)
    T((SW - 150, y + 168), t2, F("Tajawal-Medium.ttf", 42), GREY)
    y += 316
T((SW / 2, y + 40), "خاص للنساء • آمن وسرّي 100%", F("Tajawal-Medium.ttf", 36), GREY, "mm")
d.rounded_rectangle((90, y + 110, SW - 90, y + 260), 75, fill=RED)
T((SW / 2, y + 185), "ابدئي الآن — دعم طارئ", F("Alexandria.ttf", 58, [800]), (255, 255, 255), "mm")
d.rounded_rectangle((SW / 2 - 200, SH - 40, SW / 2 + 200, SH - 26), 7, fill=INK)
# phone frame
B = 46; PW, PH = SW + 2 * B, SH + 2 * B
ph = Image.new("RGBA", (PW, PH)); pd = ImageDraw.Draw(ph)
pd.rounded_rectangle((0, 0, PW - 1, PH - 1), 190, fill=(28, 26, 28)); pd.rounded_rectangle((6, 6, PW - 7, PH - 7), 186, outline=(88, 84, 86), width=5)
m = Image.new("L", (SW, SH)); ImageDraw.Draw(m).rounded_rectangle((0, 0, SW - 1, SH - 1), 150, fill=255)
ph.paste(s, (B, B), m); pd = ImageDraw.Draw(ph)
pd.rounded_rectangle((PW / 2 - 170, B + 30, PW / 2 + 170, B + 130), 50, fill=(8, 8, 9))
for yy, hh in ((420, 120), (600, 200), (860, 200)): pd.rounded_rectangle((-2, yy, 8, yy + hh), 4, fill=(60, 58, 60))
pd.rounded_rectangle((PW - 8, 640, PW + 2, 940), 4, fill=(60, 58, 60))
ph.save("assets/app_red.png"); ph.resize((PW // 3, PH // 3)).save("/tmp/claude-0/s/342125134843/app_red.png")
