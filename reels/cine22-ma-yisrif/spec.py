# نوع ١٢ — ma-yisrif (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(4.13), 3), MP(36.55)
DUR = VDUR + GAP + 1.6   # hold the product card
OFF = (TP, GAP)
OFF_SFXD = 0.28   # quick switch-off sound                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
XF = 0.1
TXT = (255, 255, 255)
BGTINT = (20, 112, 122)
BADGE = "سيكولوجية السيطرة.. الرابط بالبايو"                  # ألوان غلاف الكتاب
Y = 1480
def T(t): r = MP(t); return round(r + GAP, 2) if r >= TP else round(r, 2)
def W(x=540, t=0, **k): return (T(t), "person", dict(dict(k="w", x=x, y=Y), **k))
def M(x=540, t=0, **k): return (T(t), "person", dict(dict(k="m", x=x, y=Y), **k))
def E(ch, x, y, t, size=95, **k): return (T(t), "emoji", dict(dict(ch=ch, x=x, y=y, size=size), **k))
def B(txt, x, y, t): return (T(t), "bubble", dict(txt=txt, x=x, y=y))
def H(t): return (T(t), "halo", dict(x=540, y=1200))
def S(t, *lines, els=(), **k): return dict(dict(t=T(t), lines=[(T(a), b, c) for a, b, c in lines], els=list(els)), **k)
def AC(k, x, t, acts, **kw): return (T(t), "actor", dict(dict(k=k, x=x, y=Y, s=1.22, acts=[(T(a[0]), a[1], a[2], a[3] if len(a) > 3 else {}) for a in acts]), **kw))
def WA(x, t, *acts, **kw): return AC("w", x, t, acts, **kw)
def MA(x, t, *acts, **kw): return AC("m", x, t, acts, **kw)
def CU(k, t0, t1, mood, pose, x=540, **o): return AC(k, x, t0, [(t0, mood, pose, o)], s=3.4, y=2700, out=T(t1), fade=False)
def SHOCK(t, x, y, chs, n=16): return [(T(t), "crack", dict(x=x, y=y, d=1.25)), (T(t + 0.05), "burst", dict(x=x, y=y, chs=chs, n=n))]
def PROD(t, c, s, ts, tp, pill="الرابط بالبايو.. مثبت فوق"): return S(t, (t, c, "c"), (ts, s, "s"), ty=260, zoom=0.02,
    els=[(T(t + 0.1), "product", dict()), (T(tp), "pill", dict(txt=pill, x=540, y=1730, size=52))])
SCENES = [
  S(0.0, (0.0, "الرجل اللي ما يصرف عليك..", "c"), (1.76, "مو بخيل.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "happy", "money"), (0.35, "shock", "head", dict(fx='jump')), fade=False),
         MA(760, 0.0, (0.0, "smug", "cross"), (0.35, "laugh", "phone"), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["💸", "😳", "💥"], 18)]),
  S(2.7, (2.7, "إنتي اللي علمتيه.", "c"),
    els=[WA(330, 2.7, (2.7, "neutral", "idle"), (4.0, "think", "chinup")),
         MA(760, 2.7, (2.7, "neutral", "idle"), flip=True)]),
  S(4.14, (4.14, "كل مرة تدفعين عنه وتقولين «عادي أنا أجيب»..", "c"), (7.82, "وتنتظرينه يبادر.", "h"),
    els=[WA(330, 4.14, (4.14, "neutral", "idle"), (7.82, "think", "chinup")),
         MA(760, 4.14, (4.14, "neutral", "idle"), flip=True),
         E("📲", 930, 820, 4.29, 80)]),
  S(9.72, (9.72, "بعلم النفس:", "c"), (10.88, "الإنسان يكرر اللي يمشي له..", "h"),
    els=[WA(330, 9.72, (9.72, "neutral", "idle"), (10.88, "think", "chinup")),
         MA(760, 9.72, (9.72, "neutral", "idle"), flip=True)]),
  S(13.16, (13.16, "واللي ما يحتاج يسويه، يوقفه.", "c"),
    els=[WA(330, 13.16, (13.16, "neutral", "idle"), (14.46, "think", "chinup")),
         MA(760, 13.16, (13.16, "neutral", "idle"), flip=True)]),
  S(16.21, (16.21, "احفظي: لا تدفعين قدامه..", "c"), (18.85, "اطلبي بدلع مو بتبرير..", "h"),
    els=[WA(330, 16.21, (16.21, "neutral", "idle"), (18.85, "think", "chinup")),
         MA(760, 16.21, (16.21, "neutral", "idle"), flip=True)]),
  S(21.07, (21.07, "واشكريه على الصغيرة قبل الكبيرة.", "c"),
    els=[WA(330, 21.07, (21.07, "neutral", "idle"), (22.37, "think", "chinup")),
         MA(760, 21.07, (21.07, "neutral", "idle"), flip=True)]),
  S(23.73, (23.73, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (26.29, "والجملة الرابعة تخليه يعطيك بنفسه.", "h"), zoom=0.02,
    els=[(T(23.78), "product", dict())]),
  S(29.51, (29.51, "المرأة تشارك بالمصاريف ولا لا؟", "c"), (31.93, "قوليها بصراحة..", "h"),
    els=[WA(540, 29.51, (29.51, "think", "think"), (31.93, "confused", "shrug")),
         E("🚶‍♂️", 840, 820, 29.66, 80)]),
  S(33.19, (33.19, "وأرسليه للي دايم تدفع.", "c"),
    els=[WA(540, 33.19, (33.19, "think", "think"), (34.49, "confused", "shrug")),
         E("🚶‍♂️", 840, 820, 33.339999999999996, 80)]),
  PROD(35.51, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 35.51, 35.51, "الرابط بالبايو.. مثبت فوق"),
]
