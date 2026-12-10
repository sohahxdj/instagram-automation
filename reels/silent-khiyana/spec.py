# صامت ١ — الخيانة: لا تواجهينه وقت الغضب
WOM = dict(k="w", x=300, y=1470); MAN = dict(k="m", x=780, y=1480, flip=True)
QP = [(830, 1010), (540, 1010), (250, 1010)]
F1 = (0.3, "📸", "تصوّر وتسكت"); F2 = (0.3, "👀", "تراقب التغيّر"); F3 = (0.3, "🎯", "سؤال بلا اتهام")
OLD = lambda f: (-9,) + f[1:]
FLARE_AT = 4
SCENES = [
  # ---- hook (≈3s): rapid cuts
  dict(d=0.85, fx=("flash", "shake"), snd="hit", ty=380, lines=[("رسالة في جواله..", "c", 120)],
       els=[(0.0, "person", dict(WOM, x=540, jitter=1)),
            (0.0, "notif", dict(who="رقم غير محفوظ", msg="حبيبتي.. وحشتيني", heart="❤️", y=740))]),
  dict(d=0.7, fx=("flash", "shake"), snd="hit", ty=420, lines=[("من وحدة ثانية!", "s", 140)],
       els=[(0.0, "halo", dict(x=540, y=1000)), (0.0, "emoji", dict(ch="💔", x=540, y=1000, size=330, pulse=0.04))]),
  dict(d=0.75, fx=("shake",), snd="hit", ty=420, lines=[("لا تواجهينه!", "c", 150)],
       els=[(0.0, "person", dict(MAN, x=540, flip=False)), (0.12, "stamp", dict(txt="ممنوع", x=540, y=1060))]),
  dict(d=0.8, fx=("punch",), snd="whoosh", ty=430, lines=[("قبل تشوفين هذا..", "s", 130)],
       els=[(0.1, "emoji", dict(ch="👇", x=540, y=950, size=200))]),
  # ---- body
  dict(lines=[("إذا واجهتيه وقت الغضب..", "c"), ("عطيتيه وقت يرتّب كذبته", "s")], fx=("punch",),
       els=[(0, "person", WOM), (0, "person", MAN), (0.9, "emoji", dict(ch="🤥", x=780, y=780, size=110))]),
  dict(d=2.5, lines=[("ويقلب الطاولة عليك..", "c")], fx=("punch",),
       els=[(0, "person", WOM), (0, "person", MAN), (0.25, "bubble", dict(txt="إنتِ شكاكة!", x=760, y=760, size=46)),
            (0.85, "stamp", dict(txt="المتهمة", x=300, y=1000))]),
  dict(lines=[("الذكية ما تصرخ..", "c"), ("تسوي ٣ أشياء", "s")], fx=("punch",),
       els=[(0.3, "qcards", dict(pos=QP))]),
  dict(lines=[("١- تصوّر.. وتسكت", "c"), ("الدليل أقوى من الصراخ", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[F1, None, None]))]),
  dict(lines=[("٢- تراقب التغيّر", "c"), ("وقته.. جواله.. أعذاره", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[OLD(F1), F2, None]))]),
  dict(lines=[("٣- تسأل بدون اتهام", "c"), ("وتراقب عيونه", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[OLD(F1), OLD(F2), F3]))]),
  dict(lines=[("وبعدها..", "c"), ("إنتِ اللي تقررين", "s", 128)], fx=("punch",),
       els=[(0, "halo", dict(x=540, y=1150)), (0, "person", dict(WOM, x=540, zoom=0.12)), (0.6, "emoji", dict(ch="👑", x=540, y=820, size=150))]),
  dict(lines=[("وش تقولين؟ ومتى؟", "c"), ("وكيف تحفظين هيبتك؟", "s")], fx=("punch",),
       els=[(0, "person", dict(WOM, x=540)), (0.3, "emoji", dict(ch="🤔", x=800, y=880, size=120))]),
  dict(d=4.6, ty=300, lines=[("كلها في باقة", "c"), ("«الهالة المسيطرة»", "s", 120)], fx=("punch",), snd="none",
       els=[(0, "product", dict(y=1010)), (1.2, "link", dict(y=1470))]),
]
