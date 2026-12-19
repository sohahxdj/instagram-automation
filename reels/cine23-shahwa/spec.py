# نوع ١٢ — shahwa (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(6.49), 3), MP(62.61)
DUR = VDUR + GAP + 1.6   # hold the product card
OFF = (TP, GAP)
OFF_SFXD = 0.28   # quick switch-off sound                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
XF = 0.1
TXT = (18, 16, 16)
BGTINT = (255, 214, 40)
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
  S(0.0, (0.0, "الرجل اللي يبيك شهوة..", "c"), (1.82, "هو أكثر واحد يتعب ويصرف ويلاحقك بكل مكان.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "shock", "head", dict(fx='jump')), fade=False),
         MA(760, 0.0, (0.0, "smug", "shrug", dict(fx='recoil')), flip=True, fade=False),
         *SHOCK(0.0, 540, 1150, ["🔥", "😳", "💔"], 18)]),
  S(6.72, (6.72, "تعالي أقول لك الفرق الصادم بينه", "c"), (9.0, "وبين الرجل اللي يحبك حب حقيقي.", "h"),
    els=[WA(330, 6.72, (6.72, "neutral", "idle"), (9.0, "think", "chinup")),
         MA(760, 6.72, (6.72, "neutral", "idle"), flip=True)]),
  S(11.56, (11.56, "اللي يبيك شهوة يمدح شكلك أكثر من عقلك..", "c"), (14.54, "ودايم يطلب منك صور.", "h"),
    els=[WA(330, 11.56, (11.56, "neutral", "idle"), (14.54, "think", "chinup")),
         MA(760, 11.56, (11.56, "neutral", "idle"), flip=True)]),
  S(16.22, (16.22, "ما يحب السوالف العميقة..", "c"), (18.16, "يدخل العلاقة بسرعة وباندفاع.", "h"),
    els=[WA(330, 16.22, (16.22, "neutral", "idle"), (18.16, "think", "chinup")),
         MA(760, 16.22, (16.22, "neutral", "idle"), flip=True)]),
  S(20.68, (20.68, "ويقول كلام كبير من بدري:", "c"), (22.58, "«أحبك، ما أقدر بدونك»..", "h"),
    els=[WA(330, 20.68, (20.68, "neutral", "idle"), (22.58, "think", "chinup")),
         MA(760, 20.68, (20.68, "neutral", "idle"), flip=True)]),
  S(24.75, (24.75, "ويبي القرب من البداية.", "c"),
    els=[WA(330, 24.75, (24.75, "neutral", "idle"), (26.05, "think", "chinup")),
         MA(760, 24.75, (24.75, "neutral", "idle"), flip=True)]),
  S(26.69, (26.69, "وإنتي معه دايم توتر وقلق..", "c"), (29.37, "وتحسين إنك لازم تتعبين عشان تحافظين عليه.", "h"),
    els=[WA(330, 26.69, (26.69, "neutral", "idle"), (29.37, "think", "chinup")),
         MA(760, 26.69, (26.69, "neutral", "idle"), flip=True)]),
  S(32.49, (32.49, "أما اللي يحبك بصدق..", "c"), (33.97, "يهتم فيك إنتي كشخص.", "h"),
    els=[WA(330, 32.49, (32.49, "neutral", "idle"), (33.97, "think", "chinup")),
         MA(760, 32.49, (32.49, "neutral", "idle"), flip=True)]),
  S(35.87, (35.87, "يسأل عن طفولتك وأفكارك..", "c"), (37.97, "ويتذكر أبسط تفاصيلك.", "h"),
    els=[WA(330, 35.87, (35.87, "neutral", "idle"), (37.97, "think", "chinup")),
         MA(760, 35.87, (35.87, "neutral", "idle"), flip=True)]),
  S(40.13, (40.13, "يحب سوالفك حتى لو عادية..", "c"), (42.37, "ودايم يشوفك جزء من مستقبله.", "h"),
    els=[WA(330, 40.13, (40.13, "neutral", "idle"), (42.37, "think", "chinup")),
         MA(760, 40.13, (40.13, "neutral", "idle"), flip=True)]),
  S(44.73, (44.73, "الحب الحقيقي يبان في استمراره واحترامه..", "c"), (47.79, "والشهوة تبان في الاستعجال والضغط.", "h"),
    els=[WA(330, 44.73, (44.73, "neutral", "idle"), (47.79, "think", "chinup")),
         MA(760, 44.73, (44.73, "neutral", "idle"), flip=True)]),
  S(50.85, (50.85, "اسألي نفسك:", "c"), (51.91, "لو رفضتي له طلب..", "h"),
    els=[WA(540, 50.85, (50.85, "think", "think"), (51.91, "confused", "shrug"))]),
  S(53.35, (53.35, "بيحترمك ولا بيعاقبك بالصمت؟", "c"),
    els=[WA(540, 53.35, (53.35, "think", "think"), (54.65, "confused", "shrug"))]),
  S(55.91, (55.91, "تبين تفهمين أعماق الرجال؟", "c"), (57.89, "كتابي «سيكولوجية السيطرة» يكشف لك كل الأسرار.", "h"), zoom=0.02,
    els=[(T(55.959999999999994), "product", dict())]),
  PROD(61.61, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 61.61, 61.61, "الرابط بالبايو.. مثبت فوق"),
]
