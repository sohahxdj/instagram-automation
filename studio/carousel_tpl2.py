"""Text-carousel template (dark maroon, white bold Arabic, red highlight box, faint watermark handle,
page counter, name header) — cloned layout of the user's high-reach carousel.
usage (from studio/): python3 carousel_tpl2.py ../reels/carousel-rajul-barid"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BG, WHITE, RED, GREY = (39, 1, 1), (255, 255, 255), (232, 64, 64), (150, 136, 134)
NAME, HANDLE = "د. مـهـا أحـمـد", "@dr.maha_psychology"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def F(size, w="Bold"):
    f = ImageFont.truetype("fonts/NotoSansArabic.ttf", size); f.set_variation_by_name(w); return f
LAT = lambda s: ImageFont.truetype("fonts/Amiri-Bold.ttf", s)

def wrap(txt, f, maxw):
    lines = [""]
    for w_ in txt.split(" "):
        t = (lines[-1] + " " + w_).strip()
        if f.getlength(t, direction="rtl") <= maxw or not lines[-1]: lines[-1] = t
        else: lines.append(w_)
    return lines

def emoji(ch, size):
    im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / max(im.size); return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)

def base(n, total):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W / 2, 105), NAME, font=F(31, "Medium"), fill=WHITE, anchor="mm", direction="rtl")
    d.line((504, 147, 576, 147), fill=WHITE, width=2)
    if n > 1: d.text((993, 105), f"{n}/{total}", font=F(30, "Regular"), fill=GREY, anchor="mm")
    d.text((W / 2, 1240), HANDLE, font=LAT(32), fill=WHITE, anchor="mm")
    return im

def watermark(im, spots=((370, 480), (782, 958))):
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    for x, y in spots: d.text((x, y), HANDLE, font=F(26, "Regular"), fill=(120, 90, 90, 120), anchor="mm")
    im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))

def body(im, paras, size=56, maxw=780, cy=640, gap=44):
    d = ImageDraw.Draw(im); f = F(size); lh = int(size * 1.28)
    blocks = [wrap(p, f, maxw) for p in paras]; tot = sum(len(b) * lh for b in blocks) + gap * (len(blocks) - 1)
    y = cy - tot / 2
    for b in blocks:
        for l in b: d.text((W / 2, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl"); y += lh
        y += gap
    return y

def cover(white, red):
    im = base(1, 6); d = ImageDraw.Draw(im); f = F(80); lh = 102
    wl = white.split("\n"); rl = red.split("\n"); tot = (len(wl) + len(rl)) * lh; y = 690 - tot / 2
    for l in wl: d.text((W / 2, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl"); y += lh
    boxes = []
    for l in rl:
        w_ = f.getlength(l, direction="rtl") + 48; boxes.append((W / 2 - w_ / 2, y + 4, W / 2 + w_ / 2, y + lh + 2)); y += lh
    for b in boxes: d.rounded_rectangle(b, 16, fill=RED)
    for b, l in zip(boxes, rl): d.text((W / 2, (b[1] + b[3]) / 2 - 4), l, font=f, fill=WHITE, anchor="mm", direction="rtl")
    return im

def product(n, total, paras, btn, ch="💬"):
    im = base(n, total); d = ImageDraw.Draw(im); f = F(52); lh = 68; y = 215
    for p in paras:
        for l in wrap(p, f, 820): d.text((W / 2, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl"); y += lh
    book = Image.open("assets/book.png").convert("RGBA"); app = Image.open("assets/app.png").convert("RGBA")
    ph = int(1035 - y - 40); book = book.resize((int(book.width * ph * 0.95 / book.height), int(ph * 0.95)), Image.LANCZOS); app = app.resize((int(app.width * ph / app.height), ph), Image.LANCZOS)
    top = int(y + 30); im.paste(book, (W // 2 - book.width + 10, top + 10), book); im.paste(app, (W // 2 + 20, top), app)
    fb = F(50); tw = fb.getlength(btn, direction="rtl"); e = emoji(ch, 52); bw = tw + e.width + 110
    d.rounded_rectangle((W / 2 - bw / 2, 1065, W / 2 + bw / 2, 1165), 26, fill=RED)
    d.text((W / 2 - (e.width + 16) / 2, 1112), btn, font=fb, fill=WHITE, anchor="mm", direction="rtl")
    im.paste(e, (int(W / 2 + tw / 2 - (e.width + 16) / 2 + 16), 1115 - e.height // 2), e)
    return im

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); T = 6; S = []
    S.append(cover("لا تلاحقين الرجل\nالبارد..", "بس ازرعي فكرة\nواحدة في راسه :"))
    im = base(2, T); watermark(im); body(im, [
        "كمدربة علاقات، شفت بنات كثير يفقدون قوتهم أول ما يبدأون يلاحقون الرجل!",
        "الحقيقة إن الرجال ما ينفع معهم الضغط ولا العتاب.. يتجاوبون أكثر مع الفضول والتوتر الداخلي الي تخلقينه فيهم",
        "كيف يا مها؟"]); S.append(im)
    im = base(3, T); watermark(im); body(im, [
        "وحدة من عميلاتي \"ريم\" حست إنه جالس يبعد عنها وما عاد يرد.. تغير وصار بارد وبعيد وكانت تبي ترسله وتصلح الوضع..",
        "قلت لها لازم تتوقفين !!",
        "و تسوي شيء واحد بس: تزرع أثر نفسي.. رسالة ما تطلب فيها شيء، بس تعلق في باله"], cy=690); S.append(im)
    im = base(4, T); watermark(im); body(im, [
        "رسالة تحرك فضوله ومشاعره وتلمس كبرياءه، وتخليه يخاف يخسرها بنفس الوقت...",
        "وهالشيء قلب الطاولة!",
        "رجع راسلها اليوم الثاني.. وبعدها مرة ثانية.. وبعدين صار متعلق فيها"]); S.append(im)
    im = base(5, T); watermark(im); body(im, [
        "بس هالشي مايصير بحركات عشوائيه او دراما مراهقه...",
        "علمته لآلاف البنات وكلهم لقوا نفس النتيجة",
        "رجالهم تغيّروا صاروا يسألون، يبادرون ويتعلقون فيهم من غير ما يلاحقونهم ولا مرة..."]); S.append(im)
    S.append(product(6, T, ["تبين تعرفين كيف تتعاملين مع الرجل البارد والمهمل خطوة بخطوة؟ كل الاساليب والتكتيكات النفسية وكيف تتعاملين بذكاء مع الرجل في كتاب «سيكولوجية السيطرة» وتطبيق «طوارئ العلاقة» !"],
                     "اكتبي «سيطرة» بالتعليقات!"))
    for i, im in enumerate(S, 1): im.convert("RGB").save(f"{out}/slide_{i}.jpg", quality=95)
    print("ok", out)
