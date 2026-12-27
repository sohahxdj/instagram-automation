# نوع ١٢ — نسى ميلادك (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.31), 3), MP(45.63)
DUR = VDUR + GAP
OFF = (TP, GAP)                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"                  # ألوان غلاف الكتاب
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
  S(0.0, (0.0, "نسى عيد ميلادك؟", "c"), (1.58, "لا تزعلين..", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "cry", "cover"),
         *SHOCK(0.02, 540, 1150, ["🎂", "💔", "🎈"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(2.48, (2.48, "سوّي هالشي.", "c"),
    els=[WA(540, 2.48, (2.48, "think", "think"), (3.78, "confused", "shrug")),
         E("🎂", 840, 820, 2.63, 80)]),
  S(3.78, (3.78, "يوم ميلادك..", "c"), (4.7, "وهو ولا كلمة.", "h"),
    els=[WA(330, 3.78, (3.78, "sad", "hug"), (4.7, "cry", "cover")),
         MA(760, 3.78, (3.78, "neutral", "phone"), (4.7, "bored", "idle", dict(flip=False, x=980, d=1.4)), flip=True),
         E("🎂", 930, 820, 3.9299999999999997, 80)]),
  S(6.18, (6.18, "وإنتي ساكتة طول اليوم.. وبالليل:", "c"), (9.06, "«عادي.. أنا اللي متعودة».", "h"),
    els=[WA(330, 6.18, (6.18, "sad", "hug"), (9.06, "cry", "cover")),
         MA(760, 6.18, (6.18, "neutral", "phone"), (9.06, "bored", "idle", dict(flip=False, x=980, d=1.4)), flip=True)]),
  S(11.3, (11.3, "وهو يحس بالذنب..", "c"), (12.78, "والذنب ما يولد حب..", "h"),
    els=[WA(330, 11.3, (11.3, "cool", "hips")),
         MA(760, 11.3, (11.3, "think", "think"), flip=True),
         E("😔", 930, 820, 11.450000000000001, 80)]),
  S(14.54, (14.54, "يولد هروب.", "c"),
    els=[WA(330, 14.54, (14.54, "cool", "hips")),
         MA(760, 14.54, (14.54, "cool", "cross"), (15.84, "bored", "idle", dict(flip=False, x=900, d=1.2)), flip=True),
         E("😔", 930, 820, 14.69, 80)]),
  S(16.18, (16.18, "الرجال ما يتذكر بالعتاب..", "c"), (18.29, "يتذكر بالإحساس اللي ربطتيه بالمناسبة.", "h"), leak=True,
    els=[WA(330, 16.18, (16.18, "cool", "hips")),
         MA(760, 16.18, (16.18, "think", "think"), flip=True),
         E("🎂", 930, 820, 16.33, 80)]),
  S(21.41, (21.41, "لا تلمحين ولا تزعلين بصمت.", "c"), chap=("١", ""),
    els=[WA(330, 21.41, (21.41, "cool", "stop", dict(fx='shake')), (22.71, "smug", "nails")),
         MA(760, 21.41, (21.41, "confused", "idle"), (22.71, "think", "think"), flip=True)]),
  S(25.03, (25.03, "احتفلي بنفسك..", "c"), (26.89, "وخليه يشوفك مبسوطة.", "h"), chap=("٢", ""),
    els=[WA(330, 25.03, (25.03, "happy", "cup"), (26.89, "laugh", "bag")),
         MA(760, 25.03, (25.03, "confused", "idle"), (26.89, "think", "think"), flip=True)]),
  S(28.81, (28.81, "والخطوة الثالثة؟", "c"), (30.13, "جملة تقولينها له بعدها..", "h"), flash=True,
    els=[WA(540, 28.81, (28.81, "smug", "shh"), (30.13, "wink", "pointup", dict(fx='nod')))]),
  S(32.03, (32.03, "تخليه ما ينسى مناسبة وحدة بعدها..", "c"), (34.65, "طول عمره.", "h"), flash=True,
    els=[WA(330, 32.03, (32.03, "smug", "shh"), (34.65, "wink", "pointup", dict(fx='nod'))),
         MA(760, 32.03, (32.03, "love", "heart", dict(fx='jump')), flip=True),
         E("🎂", 930, 820, 32.18, 80)]),
  PROD(35.91, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 37.39, 43.59, "الرابط بالبايو.. مثبت فوق"),
]
