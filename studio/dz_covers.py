# Reel covers (1080x1920) + captions for the DZ reels. Text kept inside the 3:4 grid crop.
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = "../reels/dz"; F = "fonts/"
C = {  # id: (cover line 1 white, line 2 pink, caption hook, topic hashtag)
 "dz01-barid": ("برد عليك فجأة؟", "ما تسقسيهش «واش بيك»", "إذا برد عليك فجأة.. ما تسقسيهش «واش بيك؟».. ديري هادي.", "#الرجل_البارد"),
 "dz02-okay": ("ردّ عليك بـ«أوكي»؟", "ما تكتبيلوش ميساج طويل", "ردّ عليك غير بـ«أوكي»؟ ما تكتبيلوش ميساج طويل.", "#ميساجات_الراجل"),
 "dz03-collegue": ("يضحك مع الكوليغة", "كثر منك؟", "علاش يضحك مع الكوليغة تاعو كثر منك؟ ماشي باسكو هي شابة كثر منك.", "#الخيانة_الزوجية"),
 "dz04-yebadir": ("خليه هو يبعت الأول", "غصبا عليه", "خليه هو اللي يبعت الأول.. غصبا عليه، وبلا ما تلمّحي.", "#كيفاش_تخليه_يبادر"),
 "dz05-yemmah": ("يمّاه انتقداتك؟", "ما تشكيلوش", "إذا يمّاه انتقداتك قدامو.. ما تشكيلوش في الطوموبيل.", "#أهل_الراجل"),
 "dz06-zawaj": ("سكت من بعد الزواج؟", "ماشي باسكو ما يحبكش", "كان يغازلك قبل الزواج.. ومن بعد سكت؟ ماشي باسكو ما يحبكش.", "#الحياة_الزوجية"),
 "dz07-yqarnek": ("قارنك بغيرك؟", "ما تقوليلوش «روح ديها»", "إذا قارنك بغيرك.. ما تقوليلوش «روح ديها».", "#المقارنة"),
 "dz08-vu": ("شاف وما ردّش؟", "ما تبعتيش «؟»", "شاف الميساج تاعك وما ردّش؟ ما تبعتيش علامة استفهام.", "#التجاهل"),
 "dz09-anniv": ("نسى لانيفيرسار تاعك؟", "ما تزعفيش.. ديري هادي", "نسى لانيفيرسار تاعك؟ ما تزعفيش.. ديري هادي.", "#عيد_الميلاد"),
 "dz10-tayba": ("ما يخافش يخسر", "الطفلة الطيبة", "الراجل ما يخافش يخسر الطفلة الطيبة.. يخاف يخسر هاد النوع.", "#الطفلة_الطيبة"),
 # batch 2: 5th field = comment-provoking question
 "dz11-bousa": ("ما بقاش يبوسك؟", "المشكل ماشي في الحب", "ما بقاش يبوسك كيما بكري؟ ويرقد معطيك ظهرو؟ المشكل ماشي في الحب.", "#الحياة_الزوجية",
                "قوليلي بصراحة: صرات معاك؟ اكتبي «صرات» ولا «لا» 👇"),
 "dz12-khana": ("خانك ورجع؟", "ما تسامحيهش في نهارها", "خانك.. ورجع يبكي ويطلب السماح؟ أكبر غلطة: تسامحيه في نفس النهار.", "#الخيانة_الزوجية",
                "تسامحي الخيانة ولا لا؟ قوليلي رايك بصراحة 👇"),
 "dz13-sirr": ("يحكي لأمو", "على كل واش بيناتكم؟", "راجلك يحكي لأمو على كل واش يصرا بيناتكم؟ حتى اللي يصرا في بيت النعاس؟", "#أهل_الراجل",
               "راجلك هكا؟ اكتبي «نعم» ولا «لا» 👇"),
 "dz14-dmou3": ("يجرحك ويرجع حنين؟", "هادي ماشي حب", "يجرحك ومن بعد يرجع حنين كأنو ما صرا والو؟ هادا ماشي حب.. هادي لعبة.", "#العلاقة_السامة",
                "عشتي هاد الدوامة؟ اكتبي «عشتها» 👇"),
 "dz15-lil": ("حنين غير في الليل؟", "وفي النهار ما يعرفكش", "حنين معاك غير في الليل؟ وفي النهار كأنك ما كاينش؟ هنا لازم تحبسي.", "#العلاقات_العاطفية",
              "قوليلي بصراحة: هادا راجلك؟ 👇"),
}
def fnt(n, s): return ImageFont.truetype(F + n, s, layout_engine=ImageFont.Layout.RAQM)
def fit(t, n, s, mw):
    while fnt(n, s).getlength(t, direction="rtl") > mw: s -= 4
    return fnt(n, s)
def cover(rid):
    d = f"{R}/{rid}"; tm = json.load(open(f"{d}/timing.json")); c0 = tm["segs"][0]["chunks"][0]; t = max(0.8, (c0["t0"] + c0["t1"]) / 2)
    fr = f"{d}/_f.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"{d}/final.mp4", "-frames:v", "1", fr], check=True)
    im = Image.open(fr).convert("RGB"); os.remove(fr)
    ov = Image.new("RGBA", im.size); g = ImageDraw.Draw(ov)
    for y in range(1020): g.line([(0, y), (1080, y)], fill=(14, 3, 7, int(255 * min(1, (1020 - y) / 150))))
    im = Image.alpha_composite(im.convert("RGBA"), ov); dr = ImageDraw.Draw(im)
    l1, l2 = C[rid][:2]
    f1 = fit(l1, "Lalezar-Regular.ttf", 150, 980); f2 = fit(l2, "Lalezar-Regular.ttf", 112, 960)
    for (txt, f, y, col) in ((l1, f1, 470, (255, 248, 240)), (l2, f2, 650, (255, 120, 150))):
        dr.text((540, y + 8), txt, font=f, fill=(0, 0, 0, 170), anchor="mm", direction="rtl")
        dr.text((540, y), txt, font=f, fill=col, anchor="mm", direction="rtl", stroke_width=3, stroke_fill=(40, 0, 10))
    pf = fnt("Tajawal-ExtraBold.ttf", 42); nm = "أ. سهام مقراني"; w = pf.getlength(nm, direction="rtl") + 70
    dr.rounded_rectangle((540 - w / 2, 300, 540 + w / 2, 372), 36, fill=(200, 20, 60))
    dr.text((540, 336), nm, font=pf, fill="white", anchor="mm", direction="rtl")
    im.convert("RGB").save(f"{d}/cover.jpg", quality=93)
def caption(rid):
    h, tag = C[rid][2], C[rid][3]; q = f"\n\n❓ {C[rid][4]}" if len(C[rid]) > 4 else ""
    return f"{h}{q}\n\nالطريقة كاملة في باقة «الهالة المسيطرة».. الرابط في البايو 👆\n\n💬 ولا اكتبي «سيطرة» في الكومونتار ويوصلك الرابط في الخاص 👇\n\n#سهام_مقراني #سيكولوجية_الرجل #العلاقات_العاطفية #الهالة_المسيطرة #الجزائر {tag}\n"
if __name__ == "__main__":
    for rid in sys.argv[1:]:
        cover(rid); open(f"{R}/{rid}/caption.txt", "w").write(caption(rid)); print(rid, "ok")
