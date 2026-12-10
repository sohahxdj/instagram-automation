# صامت ٣ — تزرعين فكرة في راسه
WOM = dict(k="w", x=300, y=1470); MAN = dict(k="m", x=780, y=1480, flip=True)
QP = [(830, 1010), (540, 1010), (250, 1010)]
F1 = (0.3, "📖", "حكاية مو طلب"); F2 = (0.3, "🌱", "مرة وحدة"); F3 = (0.3, "🤩", "انبهري")
OLD = lambda f: (-9,) + f[1:]
FLARE_AT = 4
SCENES = [
  dict(d=0.85, fx=("flash", "shake"), snd="hit", ty=380, lines=[("قلتها له مرة وحدة بس..", "c", 116)],
       els=[(0.0, "halo", dict(x=540, y=1000)), (0.0, "emoji", dict(ch="🧠", x=540, y=1000, size=300, pulse=0.04)),
            (0.25, "emoji", dict(ch="💡", x=760, y=800, size=140))]),
  dict(d=0.85, fx=("shake",), snd="hit", ty=420, lines=[("وبعد أسبوع قال:", "c", 130)],
       els=[(0.0, "person", dict(MAN, x=540, flip=False)), (0.1, "bubble", dict(txt="وش رايك نسافر؟", x=540, y=820, size=52, tail="l"))]),
  dict(d=0.75, fx=("flash", "shake"), snd="hit", ty=420, lines=[("كأنها فكرته!", "s", 160)],
       els=[(0.0, "emoji", dict(ch="🤯", x=540, y=1000, size=300, pulse=0.04))]),
  dict(d=0.8, fx=("punch",), snd="whoosh", ty=430, lines=[("هذا السر..", "c", 150)],
       els=[(0.1, "emoji", dict(ch="🤫", x=540, y=1000, size=240))]),
  dict(lines=[("عقل الرجل يرفض الأوامر..", "c"), ("ويحتضن القصص", "s")], fx=("punch",),
       els=[(0, "person", dict(MAN, x=540, flip=False)), (0.9, "emoji", dict(ch="🧠", x=540, y=800, size=120))]),
  dict(lines=[("٣ خطوات..", "c"), ("وتصير فكرته هو", "s")], fx=("punch",),
       els=[(0.3, "qcards", dict(pos=QP))]),
  dict(lines=[("١- قوليها حكاية", "c"), ("«سمعت إن فلان سافر بأهله..»", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[F1, None, None]))]),
  dict(lines=[("٢- قوليها مرة.. واسكتي", "c"), ("التكرار يصحّي عناده", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[OLD(F1), F2, None]))]),
  dict(d=2.6, lines=[("خلّي البذرة تكبر..", "c")], fx=("punch",),
       els=[(0.1, "emoji", dict(ch="🌱", x=540, y=1050, size=200, out=1.1)), (1.2, "emoji", dict(ch="🌳", x=540, y=1000, size=320))]),
  dict(lines=[("٣- لما يقترحها.. انبهري", "c"), ("«فكرة حلوة! كيف جات في بالك؟»", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[OLD(F1), OLD(F2), F3]))]),
  dict(lines=[("هو ياخذ الفكرة..", "c"), ("وإنتِ تاخذين النتيجة", "s")], fx=("punch",),
       els=[(0, "person", WOM), (0, "person", MAN), (0.6, "emoji", dict(ch="👑", x=300, y=820, size=130)),
            (0.9, "hearts", dict(a=(740, 950), b=(430, 980)))]),
  dict(lines=[("كل جمل البرمجة النفسية", "c"), ("جاهزة لك..", "s")], fx=("punch",),
       els=[(0, "person", dict(WOM, x=540)), (0.3, "emoji", dict(ch="🗝️", x=790, y=900, size=120))]),
  dict(d=4.6, ty=300, lines=[("في باقة", "c"), ("«الهالة المسيطرة»", "s", 120)], fx=("punch",), snd="none",
       els=[(0, "product", dict(y=1010)), (1.2, "link", dict(y=1470))]),
]
