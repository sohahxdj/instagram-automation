"""Reel covers built from the reel's own type-12 characters + text style (book theme).
usage (from studio/): VID=../reels/<dir> python3 reel_covers2.py   -> <dir>/cover.jpg   (config picked by folder name)"""
import os
from PIL import ImageDraw
import flat_cine as FC
FE = FC.FE
W_, M_ = "w", "m"
P = lambda k, x, flip=False: ("person", dict(k=k, x=x, y=1590, s=1.22, flip=flip))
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
}
name = os.path.basename(os.path.normpath(FE.VID)); lines, els = CFG[name]
img = FE.BG.copy(); st = {}
for kind, p in els: FE.draw_el(img, 50.0, 0.0, kind, p, st)
y = 330
for txt, k in lines:
    im = FC.text_img(txt, k); FE.paste(img, im, FE.W / 2, y + im.height / 2); y += im.height - 22
ImageDraw.Draw(img).text((FE.W // 2, 1660), "د. مها أحمد", font=FE.font("Tajawal-Bold.ttf", 40), fill=(160, 14, 22, 255), anchor="mm", direction="rtl")
img.convert("RGB").save(f"{FE.VID}/cover.jpg", quality=94); print("ok", name)
