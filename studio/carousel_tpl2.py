"""Text-carousel template (black + blood-red glow, Noto Sans Arabic body (as reference) / Lalezar cover, blood-red highlight box, faint watermark handle,
page counter, name header) — cloned layout of the user's high-reach carousel.
usage (from studio/): python3 carousel_tpl2.py ../reels/carousel-rajul-barid"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
WHITE, RED, PUNCH, GREY = (255, 255, 255), (168, 6, 18), (232, 36, 46), (150, 130, 130)   # brand: black / blood-red / white
import numpy as np
from PIL import ImageFilter
def _bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.5) / (H * 0.62)) ** 2)
    glow = np.clip(1 - d, 0, 1) ** 1.8; a = np.zeros((H, W, 3), np.float32) + np.array([7, 4, 5])
    a += glow[..., None] * np.array([92, 2, 10]); a *= (1 - 0.55 * np.clip(d - 0.55, 0, 1))[..., None]
    a += np.random.default_rng(3).normal(0, 3.2, (H, W, 1)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
BGIM = _bg()
NAME, HANDLE = "د. مـهـا أحـمـد", "@dr.maha_psychology"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def F(size, w="Bold"):
    f = ImageFont.truetype("fonts/NotoSansArabic.ttf", size); f.set_variation_by_name(w); return f   # same font as the reference carousel
D = lambda size: ImageFont.truetype("fonts/Lalezar-Regular.ttf", size)   # display font for cover / punch lines / button
def glow_text(im, xy, txt, f, fill, glow=(200, 10, 25), r=14, k=1.0):
    lay = Image.new("RGBA", (W, H)); ImageDraw.Draw(lay).text(xy, txt, font=f, fill=glow + (int(230 * k),), anchor="mm", direction="rtl")
    lay = lay.filter(ImageFilter.GaussianBlur(r)); im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))
    ImageDraw.Draw(im).text(xy, txt, font=f, fill=fill, anchor="mm", direction="rtl")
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
    im = BGIM.copy(); d = ImageDraw.Draw(im)
    d.text((W / 2, 102), NAME, font=F(34, "SemiBold"), fill=WHITE, anchor="mm", direction="rtl")
    d.line((500, 147, 580, 147), fill=PUNCH, width=3)
    if n > 1: d.text((993, 105), f"{n}/{total}", font=F(30, "Regular"), fill=GREY, anchor="mm")
    d.text((W / 2, 1240), HANDLE, font=LAT(32), fill=WHITE, anchor="mm")
    return im

def watermark(im, spots=((370, 480), (782, 958))):
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    for x, y in spots: d.text((x, y), HANDLE, font=F(26, "Regular"), fill=(140, 100, 100, 95), anchor="mm")
    im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))

def body(im, paras, size=56, maxw=780, cy=640, gap=44):
    d = ImageDraw.Draw(im); f = F(size); fp = F(int(size * 1.08), "ExtraBold"); lh = int(size * 1.32); lhp = int(size * 1.42)
    blocks = [(True, wrap(p[1:], fp, maxw)) if p.startswith("!") else (False, wrap(p, f, maxw)) for p in paras]
    tot = sum(len(b) * (lhp if pu else lh) for pu, b in blocks) + gap * (len(blocks) - 1); y = cy - tot / 2
    for pu, b in blocks:
        for l in b:
            em = l[0] if l[:1] in ("❌", "✅") else None
            if em:   # leading status emoji: draw text, then the emoji at the RTL start (right side)
                l = l[1:].strip(); fo = fp if pu else f; tw = fo.getlength(l, direction="rtl"); e = emoji(em, int(size * 0.9))
                x0 = W / 2 - (e.width + 18) / 2
                if pu: glow_text(im, (x0, y + lhp / 2), l, fp, PUNCH, r=16, k=0.8)
                else: ImageDraw.Draw(im).text((x0, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl")
                hh = lhp if pu else lh; im.paste(e, (int(x0 + tw / 2 + 18), int(y + hh / 2 - e.height / 2)), e); y += hh; continue
            if pu: glow_text(im, (W / 2, y + lhp / 2), l, fp, PUNCH, r=16, k=0.8); y += lhp
            else: ImageDraw.Draw(im).text((W / 2, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl"); y += lh
        y += gap
    return y

TOTAL = 6
def cover(white, red):
    im = base(1, TOTAL); d = ImageDraw.Draw(im); f = D(108); lh = 132
    wl = white.split("\n"); rl = red.split("\n"); tot = (len(wl) + len(rl)) * lh; y = 690 - tot / 2
    for l in wl: d.text((W / 2, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl"); y += lh
    boxes = []
    for l in rl:
        w_ = f.getlength(l, direction="rtl") + 48; boxes.append((W / 2 - w_ / 2, y + 4, W / 2 + w_ / 2, y + lh + 2)); y += lh
    lay = Image.new("RGBA", (W, H)); dl = ImageDraw.Draw(lay)
    for b in boxes: dl.rounded_rectangle(b, 18, fill=(200, 0, 20, 200))
    im.paste(Image.alpha_composite(im.convert("RGBA"), lay.filter(ImageFilter.GaussianBlur(26))).convert("RGB")); d = ImageDraw.Draw(im)
    for b in boxes: d.rounded_rectangle(b, 18, fill=RED)
    for b, l in zip(boxes, rl): d.text((W / 2, (b[1] + b[3]) / 2 - 4), l, font=f, fill=WHITE, anchor="mm", direction="rtl")
    return im

def product(n, total, paras, btn, ch="💬"):
    im = base(n, total); d = ImageDraw.Draw(im); f = F(50); lh = 72; y = 205
    for p in paras:
        for l in wrap(p, f, 820): d.text((W / 2, y + lh / 2), l, font=f, fill=WHITE, anchor="mm", direction="rtl"); y += lh
    book = Image.open("assets/book.png").convert("RGBA"); app = Image.open("assets/app.png").convert("RGBA")
    ph = int(1035 - y - 40); book = book.resize((int(book.width * ph * 0.95 / book.height), int(ph * 0.95)), Image.LANCZOS); app = app.resize((int(app.width * ph / app.height), ph), Image.LANCZOS)
    top = int(y + 30); im.paste(book, (W // 2 - book.width + 10, top + 10), book); im.paste(app, (W // 2 + 20, top), app)
    fb = F(50, "ExtraBold"); tw = fb.getlength(btn, direction="rtl"); e = emoji(ch, 52); bw = tw + e.width + 110
    lay = Image.new("RGBA", (W, H)); ImageDraw.Draw(lay).rounded_rectangle((W / 2 - bw / 2, 1065, W / 2 + bw / 2, 1165), 26, fill=(210, 0, 22, 210))
    im.paste(Image.alpha_composite(im.convert("RGBA"), lay.filter(ImageFilter.GaussianBlur(28))).convert("RGB")); d = ImageDraw.Draw(im)
    d.rounded_rectangle((W / 2 - bw / 2, 1065, W / 2 + bw / 2, 1165), 26, fill=RED)
    d.text((W / 2 - (e.width + 16) / 2, 1112), btn, font=fb, fill=WHITE, anchor="mm", direction="rtl")
    im.paste(e, (int(W / 2 + tw / 2 - (e.width + 16) / 2 + 16), 1115 - e.height // 2), e)
    return im

SETS = {
 "rajul-barid": dict(cover=("لا تلاحقين الرجل\nالبارد..", "بس ازرعي فكرة\nواحدة في راسه :"), cy3=690, slides=[
   ["كمدربة علاقات، شفت بنات كثير يفقدون قوتهم أول ما يبدأون يلاحقون الرجل!",
    "الحقيقة إن الرجال ما ينفع معهم الضغط ولا العتاب.. يتجاوبون أكثر مع الفضول والتوتر الداخلي الي تخلقينه فيهم",
    "!كيف يا مها؟"],
   ["وحدة من عميلاتي \"ريم\" حست إنه جالس يبعد عنها وما عاد يرد.. تغير وصار بارد وبعيد وكانت تبي ترسله وتصلح الوضع..",
    "!قلت لها لازم تتوقفين !!",
    "و تسوي شيء واحد بس: تزرع أثر نفسي.. رسالة ما تطلب فيها شيء، بس تعلق في باله"],
   ["رسالة تحرك فضوله ومشاعره وتلمس كبرياءه، وتخليه يخاف يخسرها بنفس الوقت...",
    "!وهالشيء قلب الطاولة!",
    "رجع راسلها اليوم الثاني.. وبعدها مرة ثانية.. وبعدين صار متعلق فيها"],
   ["بس هالشي مايصير بحركات عشوائيه او دراما مراهقه...",
    "!علمته لآلاف البنات وكلهم لقوا نفس النتيجة",
    "رجالهم تغيّروا صاروا يسألون، يبادرون ويتعلقون فيهم من غير ما يلاحقونهم ولا مرة..."]],
   prod="تبين تعرفين كيف تتعاملين مع الرجل البارد والمهمل خطوة بخطوة؟ كل الاساليب والتكتيكات النفسية وكيف تتعاملين بذكاء مع الرجل في كتاب «سيكولوجية السيطرة» وتطبيق «طوارئ العلاقة» !"),
 "tihibni": dict(cover=("لا تسألينه\n«تحبني؟»..", "هالسؤال بالذات\nيطيّح قيمتك عنده :"), cy3=680, slides=[
   ["كمختصة نفسية، شفت بنات كثير يسألون هالسؤال عشان يطمنون.. ويطلعون منه أكثر قلق!",
    "الحقيقة إن الرجل ما يحس بقيمتك من أسئلتك.. يحس فيها من هدوءك وثقتك والغموض اللي فيك",
    "!طيب وش أسوي يا مها؟"],
   ["تخيلي بنت كل ما حست إنه بعيد ترسله: \"تحبني؟\" \"ليش تغيرت؟\".. وهو كل مرة يرد أقصر وأبرد من اللي قبلها..",
    "!السؤال نفسه هو المشكلة!",
    "لأنه يوصله رسالة وحدة بس: إنك خايفة تخسرينه.. وإن قلبك مضمون عنده"],
   ["والرجل إذا حس إنه مضمون.. يرتاح، ويبطّل يحاول، ويبرد أكثر...",
    "!بدال السؤال.. سوي العكس!",
    "اهدي، اشغلي نفسك بحياتك، وخلي حضورك أقل وأثمن.. وشوفي كيف يبدأ هو اللي يسأل"],
   ["بس هالشي ما يصير بتجاهل عشوائي ولا بألعاب نكد...",
    "!له خطوات نفسية محسوبة",
    "توازن بين الدفا والغموض.. يخليه يتعلق فيك ويسأل عنك من غير ما تطلبين ولا مرة..."]],
   prod="تبين تعرفين وش تقولين ووش تسوين بدال «تحبني؟» خطوة بخطوة؟ كل الأساليب والتكتيكات النفسية اللي تخلي الرجل هو اللي يلاحقك في كتاب «سيكولوجية السيطرة» وتطبيق «طوارئ العلاقة» !"),
 "rad-saree": dict(cover=("لا تردين عليه\nبسرعة..", "ردك الفوري يكشف\nكل شي عنده :"), cy3=680, slides=[
   ["كمختصة نفسية، شفت بنات كثير يردون خلال ثواني.. وبعدين يستغربون ليش صار هو يتأخر!",
    "الحقيقة إن الرجل يقرأ سرعة ردك قبل ما يقرأ كلامك.. ويعرف منها قد إيش هو مضمون عندك",
    "!يعني أتأخر عليه يا مها؟"],
   ["تخيلي بنت ماسكة جوالها طول اليوم.. أول ما توصل رسالته ترد، حتى لو كانت مشغولة.. وهو كل يوم يتأخر عليها أكثر..",
    "!مو لأنه انشغل.. لأنه ارتاح!",
    "لأن كل رد سريع يقول له: أنا دايم موجودة، مهما سويت"],
   ["والشي اللي دايم موجود.. ما ينحس بقيمته...",
    "!والحل مو إنك تتجاهلينه",
    "الحل إن ردك يكون على وقتك أنتِ.. بهدوء وثقة.. مو على وقته هو"],
   ["بس هالشي ما يصير بلعبة عدّ الدقايق ولا بالعناد...",
    "!له توازن نفسي دقيق",
    "بين الاهتمام والغموض.. يخليه هو اللي ينتظر ردك ويفكر فيك أكثر..."]],
   prod="تبين تعرفين متى تردين، ووش تقولين، وكيف تخلين رسايلك تشغل باله خطوة بخطوة؟ كل الأساليب والتكتيكات النفسية في كتاب «سيكولوجية السيطرة» وتطبيق «طوارئ العلاقة» !"),
 "aghlat-zaal": dict(cover=("٣ أغلاط\nبعد الزعل..", "تخليه ما يرجع\nلك أبد :"), cy3=640, slides=[
   ["الزعل مو اللي يبعده..", "!ردة فعلك بعده هي اللي تقرر إذا بيرجع ولا لا."],
   ["!١. تلاحقينه بالرسايل والعتاب", "كل رسالة زيادة تقول له: أنا مضمونة.. خذ راحتك."],
   ["!٢. ستوريات التلميح", "أغنية حزينة، اقتباس عن الخذلان.. يشوفها ويعرف إنك تنتظرينه."],
   ["!٣. ترجعين من أول «هلا»", "يتعلّم إن زعلك ما له ثمن.. فيكررها."],
   ["❌ لا تلاحقين", "❌ لا تلمّحين", "❌ لا ترجعين بسرعة", "!✅ الهدوء والغياب المحسوب هو اللي يرجّعه"]],
   prod="وش تسوين بالضبط بعد الزعل؟ خطوة بخطوة في كتاب «سيكولوجية السيطرة» وتطبيق «طوارئ العلاقة» !"),
}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); key = os.path.basename(out.rstrip("/")).replace("carousel-", "")
    import json
    C = json.load(open(f"{out}/set.json", encoding="utf-8")) if os.path.exists(f"{out}/set.json") else SETS[key]   # new sets: set.json {cover:[white,red], cy3, slides:[[...]], prod}
    T = TOTAL = len(C["slides"]) + 2
    S = [cover(*C["cover"])]
    for i, paras in enumerate(C["slides"]):
        im = base(i + 2, T); watermark(im); body(im, paras, cy=C["cy3"] if i == 1 else 640); S.append(im)
    S.append(product(T, T, [C["prod"]], "اكتبي «سيطرة» بالتعليقات!"))
    for i, im in enumerate(S, 1): im.convert("RGB").save(f"{out}/slide_{i}.jpg", quality=95)
    print("ok", out)
