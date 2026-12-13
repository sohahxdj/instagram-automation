from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
FD = "fonts/"
def F(n, s, wt=None):
    f = ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
    if wt: f.set_variation_by_axes(wt)
    return f
W, H = 1600, 2400
RED, INK, GREY = (176, 16, 26), (16, 14, 15), (70, 64, 66)
src = Image.open("../covers/brain_src.jpg").convert("RGB")
bgc = tuple(int(v) for v in np.asarray(src)[1700:1900, 20:200].reshape(-1, 3).mean(0))
img = Image.new("RGB", (W, H), bgc)
im = src.resize((int(src.width * 1.32), int(src.height * 1.32)), Image.LANCZOS)
OY = -190; img.paste(im, ((W - im.width) // 2 + 30, OY))
# soften the hard bottom edge of the pasted photo into background
a = np.asarray(img).astype(np.float32); y0 = im.height + OY - 380; y1 = im.height + OY
for y in range(max(0, y0), min(H, y1)):
    k = (y - y0) / (y1 - y0); a[y] = a[y] * (1 - k) + np.array(bgc) * k
a[min(H, y1):] = bgc; img = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(img)
def T(xy, t, f, c, anchor="mm"): d.text(xy, t, font=f, fill=c, anchor=anchor, direction="rtl")
# badge top-right
bf = F("ReadexPro.ttf", 40, [700, 0]); bw = bf.getlength("للنساء فقط", direction="rtl") + 70
d.rectangle((W - 90 - bw, 90, W - 90, 165), fill=RED); T((W - 90 - bw / 2, 128), "للنساء فقط", bf, (255, 255, 255))
# title
T((W / 2, 1800), "سيكولوجية", F("Alexandria.ttf", 150, [900]), INK)
T((W / 2, 1985), "السيطرة", F("ArefRuqaa-Bold.ttf", 270), RED)
T((W / 2, 2235), "كيف تصيرين المرأة اللي ما يقدر يستغني عنها", F("Tajawal-Bold.ttf", 52), GREY)
T((W / 2, 2325), "د. مها أحمد", F("Tajawal-ExtraBold.ttf", 54), RED)
img.convert("RGB").save("../covers/cover_brain.png", quality=95)
img.convert("RGB").resize((400, 600)).save("/tmp/claude-0/s/342125134843/cov.jpg")
