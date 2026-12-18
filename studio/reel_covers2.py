"""Reel covers built from the reel's own type-12 characters + text style (book theme).
usage (from studio/): VID=../reels/<dir> python3 reel_covers2.py   -> <dir>/cover.jpg   (config picked by folder name)"""
import os
from PIL import ImageDraw
import flat_cine as FC
FE = FC.FE
W_, M_ = "w", "m"
P = lambda k, x, flip=False: ("person", dict(k=k, x=x, y=1590, s=1.22, flip=flip))
A = lambda k, x, mood, pose, flip=False: ("actor", dict(k=k, x=x, y=1590, s=1.3, flip=flip, fade=False, acts=[(0.0, mood, pose, {})]))
E = lambda ch, x, y, size=130: ("emoji", dict(ch=ch, x=x, y=y, size=size))
CFG = {
    "cine12-atab": ([("لا تعاتبينه..", "c"), ("قولي له هالجملة", "h"), ("وهو بنفسه يتغيّر", "s")],
                    [P(W_, 300), P(M_, 780, True), E("🤐", 120, 960), E("✨", 960, 960)]),
    "cine12-mutazawij": ([("متزوج ويقول:", "c"), ("«أبيك صديقة بس»", "h")],
                         [P(M_, 300), P(W_, 780, True), E("💍", 120, 960), E("💔", 960, 960)]),
    "cine12-yidminha": ([("البنت اللي", "c"), ("يدمنها الرجل", "h"), ("فاهمة خمس أشياء عنه", "s")],
                        [P(W_, 540), E("🔥", 830, 1000, 150), E("⭐", 250, 1000, 130)]),
    "cine12-ahlah": ([("مرّت سنة..", "c"), ("وما عرّفك على أهله؟", "h")],
                     [P(W_, 300), P(M_, 780, True), E("💔", 120, 960), E("🙈", 960, 960)]),
    "cine12-thalath-jumal": ([("٣ جمل", "c"), ("تخليه يعدّ الساعات", "h"), ("لين يرجع البيت", "s")],
                             [P(W_, 300), P(M_, 780, True), E("⏰", 120, 960), E("🏠", 960, 960)]),
    "cine12-dumoo": ([("لا تصدقين دموعه", "c"), ("بعد الخيانة", "h"), ("٣ علامات تكشفه", "s")],
                     [P(W_, 300), P(M_, 780, True), E("🔍", 120, 960), E("😭", 960, 960)]),
    "cine12-yinhbil": ([("٣ حركات", "c"), ("تخليه ينهبل فيك", "h"), ("والثالثة خطيرة", "s")],
                       [A(W_, 300, "wink", "count"), A(M_, 780, "love", "head", True), E("🤯", 960, 900), E("💅", 120, 900)]),
    "cine12-takil-aqla": ([("حركة وحدة", "c"), ("تاكل عقله", "h")],
                          [A(W_, 300, "smug", "shh"), A(M_, 780, "love", "head", True), E("🧠", 960, 900), E("🤫", 120, 900)]),
    "cine12-la-tqoolinha": ([("لا تقولين له", "c"), ("هالـ٣ جمل", "h"), ("لو تبينه يبقى", "s")],
                            [A(W_, 300, "shock", "mouth"), A(M_, 780, "bored", "cross", True), E("🤐", 120, 900), E("💔", 960, 900)]),
    "cine12-mashghoola": ([("لا تختفين ٣ أيام", "c"), ("سوّي هالشي بداله", "h")],
                          [A(W_, 300, "cool", "text"), A(M_, 780, "worry", "head", True), E("👻", 120, 900), E("📱", 960, 900)]),
    "cine12-yisrif": ([("كلمة وحدة", "c"), ("تخليه يصرف عليك", "h"), ("وهو مبسوط", "s")],
                      [A(W_, 300, "love", "heart"), A(M_, 780, "laugh", "money", True), E("💸", 960, 900), E("☕", 120, 900)]),
    "cine17-bard": ([("إذا برد فجأة..", "c"), ("لا تسألينه «وش فيك؟»", "h")], [A(W_, 300, "worry", "text"), A(M_, 780, "bored", "cross", True), E("🧊", 960, 900), E("❄️", 120, 900)]),
    "cine17-tamam": ([("ردّ عليك بـ«تمام»؟", "c"), ("لا تكتبين له رسالة طويلة", "h")], [A(W_, 300, "cry", "text"), A(M_, 780, "bored", "phone", True), E("💬", 120, 900), E("😐", 960, 900)]),
    "cine17-zameela": ([("ليه يضحك مع زميلته", "c"), ("أكثر منك؟", "h")], [A(W_, 300, "hurt", "chest"), A(M_, 780, "laugh", "phone", True), E("👩‍💼", 960, 900), E("💔", 120, 900)]),
    "cine17-yibadir": ([("خليه هو اللي يرسل أول", "c"), ("غصب عنه", "h")], [A(W_, 300, "smug", "nails"), A(M_, 780, "excited", "text", True), E("📲", 960, 900), E("🔥", 120, 900)]),
    "cine17-ahlah": ([("إذا أمه انتقدتك قدامه..", "c"), ("لا تشتكين له في السيارة", "h")], [A(W_, 300, "angry", "fists"), A(M_, 780, "shock", "stop", True), E("👵", 960, 900), E("🚗", 120, 900)]),
    "cine17-qabl-alzawaj": ([("كان يغازلك قبل الزواج..", "c"), ("وبعده سكت؟", "h")], [A(W_, 300, "sad", "hug"), A(M_, 780, "bored", "phone", True), E("💍", 960, 900), E("💔", 120, 900)]),
    "cine17-yuqarin": ([("إذا قارنك بغيرك..", "c"), ("لا تقولين «روح خذها»", "h")], [A(W_, 300, "angry", "pointin"), A(M_, 780, "smug", "shrug", True), E("⚖️", 960, 900), E("😤", 120, 900)]),
    "cine17-shaf-risalatik": ([("شاف رسالتك وما رد؟", "c"), ("لا ترسلين «؟»", "h")], [A(W_, 300, "worry", "text"), A(M_, 780, "bored", "phone", True), E("✔️", 960, 900), E("❓", 120, 900)]),
    "cine17-eid-milad": ([("نسى عيد ميلادك؟", "c"), ("لا تزعلين.. سوّي هالشي", "h")], [A(W_, 300, "cry", "cover"), A(M_, 780, "confused", "idle", True), E("🎂", 120, 900), E("🎈", 960, 900)]),
    "cine17-yikhaf-yikhsarik": ([("الرجال ما يخاف يخسر", "c"), ("البنت الطيبة..", "h")], [A(W_, 300, "hurt", "chest"), A(M_, 780, "bored", "idle", True), E("😇", 120, 900), E("💔", 960, 900)]),
    "cine18-ma-indi-flous": ([("لا تقولين له", "c"), ("«ما عندي فلوس»", "h"), ("قولي هالجملة", "s")], [A(W_, 300, "smug", "shh"), A(M_, 780, "excited", "money", True), E("💸", 960, 900), E("🤫", 120, 900)]),
    "cine18-hadiya": ([("جملة وحدة", "c"), ("تخليه يجيب لك هدية", "h"), ("بدون ما تطلبين", "s")], [A(W_, 300, "love", "heart"), A(M_, 780, "happy", "gift", True), E("🎁", 960, 900), E("✨", 120, 900)]),
    "cine18-yitla3ik": ([("لا تقولين «ودّي نطلع»", "c"), ("خليه هو اللي يقترح", "h")], [A(W_, 300, "wink", "phone"), A(M_, 780, "excited", "pointup", True), E("🌙", 960, 900), E("🍽️", 120, 900)]),
    "cine18-ghali": ([("إذا قال لك «غالي»..", "c"), ("لا تزعلين ولا تسكتين", "h")], [A(W_, 300, "smug", "bag"), A(M_, 780, "worry", "money", True), E("🛍️", 120, 900), E("😌", 960, 900)]),
    "cine18-shukr": ([("لا تقولين له", "c"), ("«ليش تعبت نفسك»", "h"), ("توقفه عن الدلع", "s")], [A(W_, 300, "shy", "flower"), A(M_, 780, "confused", "gift", True), E("🚫", 120, 900), E("👀", 960, 900)]),
    "cine19-yisrif2": ([("الجزء الثاني", "c"), ("تخليه يصرف عليك", "h"), ("وهو مبسوط", "s")], [A(W_, 300, "love", "heart"), A(M_, 780, "happy", "money", True), E("💸", 960, 900), E("☕", 120, 900)]),
    "cine19-ikhtafa": ([("إذا اختفى ٣ أيام..", "c"), ("لا ترسلين «وينك؟»", "h")], [A(W_, 300, "smug", "phone"), A(M_, 780, "worry", "phone", True), E("📱", 960, 900), E("👻", 120, 900)]),
    "cine19-qarank": ([("إذا قارنك بغيرك..", "c"), ("لا تدافعين عن نفسك", "h")], [A(W_, 300, "smug", "shh"), A(M_, 780, "confused", "pointup", True), E("⚖️", 960, 900), E("😤", 120, 900)]),
    "cine19-ahlah": ([("إذا أهله ضايقوك..", "c"), ("لا تشتكين له بالليل", "h")], [A(W_, 300, "worry", "phone"), A(M_, 780, "confused", "pointup", True), E("🌙", 960, 900), E("👵", 120, 900)]),
    "cine20-yirsil": ([("لا تكونين أول من يرسل", "c"), ("خليه هو يبدأ", "h")], [A(W_, 300, "smug", "phone"), A(M_, 780, "worry", "phone", True), E("☀️", 960, 900), E("📱", 120, 900)]),
    "cine20-tayba": ([("إذا قال لك", "c"), ("«إنتي طيبة زيادة»", "h"), ("لا تفرحين", "s")], [A(W_, 300, "smug", "shh"), A(M_, 780, "happy", "heart", True), E("😇", 120, 900), E("🚫", 960, 900)]),
    "cine20-ghira": ([("تبينه يغار عليك؟", "c"), ("لا تسوين هالغلطة", "h")], [A(W_, 300, "wink", "phone"), A(M_, 780, "worry", "phone", True), E("🔥", 960, 900), E("👀", 120, 900)]),
    "cine20-munasaba": ([("إذا نسى مناسبتكم..", "c"), ("لا تذكّرينه", "h")], [A(W_, 300, "smug", "flower"), A(M_, 780, "confused", "gift", True), E("🎂", 120, 900), E("💭", 960, 900)]),
    "cine21-zi3il": ([("إذا زعل وسكت..", "c"), ("لا تلحقينه بالأسئلة", "h")], [A(W_, 300, "smug", "heart"), A(M_, 780, "worry", "phone", True), E("🤐", 120, 900), E("💭", 960, 900)]),
}
name = os.path.basename(os.path.normpath(FE.VID)); lines, els = CFG[name]
img = FE.BG.copy(); st = {}
for kind, p in els: FE.draw_el(img, 50.0, 0.0, kind, p, st)
y = 330
for txt, k in lines:
    im = FC.text_img(txt, k); FE.paste(img, im, FE.W / 2, y + im.height / 2); y += im.height - 22
ImageDraw.Draw(img).text((FE.W // 2, 1660), "د. مها أحمد", font=FE.font("Tajawal-Bold.ttf", 40), fill=(160, 14, 22, 255), anchor="mm", direction="rtl")
img.convert("RGB").save(f"{FE.VID}/cover.jpg", quality=94); print("ok", name)
