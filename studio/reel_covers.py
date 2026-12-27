"""Reel cover images (1080x1920) in the book-cover identity: white studio bg, the red puppet-string brain,
big black headline, red Ruqaa keyword (like «السيطرة»), red badge. Text kept inside the 3:4 grid crop.
usage (from studio/): python3 reel_covers.py   -> ../reels/<dir>/cover.jpg"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np

FD = "fonts/"
def F(n, s, wt=None):
    f = ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
    if wt: f.set_variation_by_axes(wt)
    return f
W, H = 1080, 1920
RED, INK, GREY = (168, 14, 22), (16, 14, 15), (90, 84, 86)
SRC = Image.open("../covers/brain_src.jpg").convert("RGB")
BGC = tuple(int(v) for v in np.asarray(SRC)[1880:1915, 20:300].reshape(-1, 3).mean(0))

def fit(text, name, size, maxw, wt=None):
    while size > 40:
        f = F(name, size, wt)
        if f.getlength(text, direction="rtl") <= maxw: return f
        size -= 6
    return f

def cover(out, black, red, badge, sub):
    img = Image.new("RGB", (W, H), BGC)
    k = W / SRC.width; im = SRC.resize((int(SRC.width * k), int(SRC.height * k)), Image.LANCZOS)
    oy = -110; img.paste(im, ((W - im.width) // 2, oy))
    a = np.asarray(img).astype(np.float32); y0, y1 = oy + int(1500 * k), oy + int(1700 * k)   # fade below the brain
    for y in range(y0, min(H, y1)):
        t = (y - y0) / (y1 - y0); a[y] = a[y] * (1 - t) + np.array(BGC) * t
    a[min(H, y1):] = BGC; img = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
    T = lambda xy, t, f, c: d.text(xy, t, font=f, fill=c, anchor="mm", direction="rtl")
    # badge (like «للنساء فقط» on the book)
    bf = F("ReadexPro.ttf", 40, [700, 0]); bw = bf.getlength(badge, direction="rtl") + 64
    d.rectangle((W - 70 - bw, 290, W - 70, 362), fill=RED); T((W - 70 - bw / 2, 326), badge, bf, (255, 255, 255))
    # headline
    T((W / 2, 1215), black, fit(black, "Alexandria.ttf", 128, 960, [900]), INK)
    T((W / 2, 1385), red, fit(red, "ArefRuqaa-Bold.ttf", 190, 980), RED)
    # sub line in a red pill
    sf = fit(sub, "Tajawal-ExtraBold.ttf", 58, 860); sw = sf.getlength(sub, direction="rtl") + 70
    d.rounded_rectangle((W / 2 - sw / 2, 1540, W / 2 + sw / 2, 1628), 16, fill=RED); T((W / 2, 1582), sub, sf, (255, 255, 255))
    T((W / 2, 1690), "د. مها أحمد", F("Tajawal-ExtraBold.ttf", 44), RED)
    img.save(out, quality=94)

COVERS = [
    ("cine12-atab", "لا تعاتبينه..", "قولي له هالجملة", "علاقات", "وهو بنفسه يتغيّر"),
    ("cine12-mutazawij", "متزوج ويقول", "«أبيك صديقة بس»", "للنساء فقط", "اسمعيني حبيبتي"),
    ("cine12-yidminha", "البنت اللي", "يدمنها الرجل", "سيكولوجية الرجل", "فاهمة خمس أشياء عنه"),
    ("cine12-ahlah", "مرّت سنة وما عرّفك", "على أهله؟", "للنساء فقط", "إنتي تبنين رجال لغيرك"),
    ("cine12-thalath-jumal", "٣ جمل", "تخليه يعدّ الساعات", "علاقات زوجية", "لين يرجع البيت"),
    ("cine12-dumoo", "لا تصدقين دموعه", "بعد الخيانة", "للنساء فقط", "٣ علامات تكشفه"),
]
if __name__ == "__main__":
    for d, *c in COVERS: cover(f"../reels/{d}/cover.jpg", *c); print("ok", d)
