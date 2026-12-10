# صامت ٢ — ليش يصرف على وحدة بسخاء
WOM = dict(k="w", x=300, y=1470); MAN = dict(k="m", x=780, y=1480, flip=True)
QP = [(830, 1010), (540, 1010), (250, 1010)]
F1 = (0.3, "🤫", "تلمّح.. ما تطلب"); F2 = (0.3, "🌹", "تفرح بالصغير"); F3 = (0.3, "🚫", "ما تدفع عنه")
OLD = lambda f: (-9,) + f[1:]
FLARE_AT = 4
SCENES = [
  dict(d=0.9, fx=("flash", "shake"), snd="hit", ty=380, lines=[("حوّل لها راتبه كامل..", "c", 116)],
       els=[(0.0, "rain", dict(ch="💸", n=14)), (0.0, "person", dict(MAN, x=540, flip=False, jitter=1)),
            (0.0, "notif", dict(who="تم تحويل ٥٠٠٠ ريال", msg="إلى: حبيبتي", heart="💕", app="البنك", icon="🏦", icol=(30, 90, 200), y=740))]),
  dict(d=0.75, fx=("flash", "shake"), snd="hit", ty=420, lines=[("وإنتِ يحاسبك على الريال؟", "s", 120)],
       els=[(0.0, "emoji", dict(ch="🧾", x=540, y=1000, size=300, pulse=0.04))]),
  dict(d=0.7, fx=("shake",), snd="hit", ty=420, lines=[("السبب مو الحب!", "c", 150)],
       els=[(0.0, "emoji", dict(ch="❌", x=540, y=1000, size=280))]),
  dict(d=0.8, fx=("punch",), snd="whoosh", ty=430, lines=[("السبب: هي", "s", 160)],
       els=[(0.0, "halo", dict(x=540, y=1120)), (0.0, "person", dict(WOM, x=540)), (0.15, "emoji", dict(ch="👑", x=540, y=820, size=150))]),
  dict(lines=[("الرجل يصرف على اللي..", "c"), ("تخليه يحس إنه رجّال", "s")], fx=("punch",),
       els=[(0, "person", WOM), (0, "person", MAN), (0.9, "emoji", dict(ch="💰", x=780, y=800, size=120))]),
  dict(lines=[("مو أحلى ولا أغلى..", "c"), ("بس تعرف ٣ أسرار", "s")], fx=("punch",),
       els=[(0.3, "qcards", dict(pos=QP))]),
  dict(lines=[("١- لا تطلبين.. لمّحي", "c"), ("«شفت شي ذكّرني فيك»", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[F1, None, None]))]),
  dict(lines=[("٢- افرحي بالصغير", "c"), ("والكبير يجي لحاله", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[OLD(F1), F2, None]))]),
  dict(lines=[("٣- لا تدفعين عنه", "c"), ("خلّيه يحس بدوره", "s")],
       els=[(-9, "qcards", dict(pos=QP, flip=[OLD(F1), OLD(F2), F3]))]),
  dict(d=2.8, lines=[("والنتيجة..", "c")], fx=("punch",),
       els=[(0, "person", WOM), (0, "person", MAN), (0.3, "bubble", dict(txt="وش ودك فيه؟ آمري", x=740, y=760, size=44)),
            (1.0, "hearts", dict(a=(740, 950), b=(320, 900))), (1.3, "rain", dict(ch="💸", n=10, seed=9))]),
  dict(lines=[("تبين تكونين المرأة..", "c"), ("اللي الصرف عليها شرف؟", "s")], fx=("punch",),
       els=[(0, "halo", dict(x=540, y=1150)), (0, "person", dict(WOM, x=540, zoom=0.1)), (0.5, "emoji", dict(ch="👑", x=540, y=820, size=140))]),
  dict(d=4.6, ty=300, lines=[("السر في باقة", "c"), ("«الهالة المسيطرة»", "s", 120)], fx=("punch",), snd="none",
       els=[(0, "product", dict(y=1010)), (1.2, "link", dict(y=1470))]),
]
