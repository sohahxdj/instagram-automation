# نوع ١٢ — أمه انتقدتك (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.45), 3), MP(51.03)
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
  S(0.0, (0.0, "إذا أمه انتقدتك قدامه..", "c"), (1.61, "لا تشتكين له في السيارة.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "angry", "fists"),
         *SHOCK(0.02, 540, 1150, ["👵", "💥", "🚗"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.67, (3.67, "طلعتوا من بيت أهله..", "c"), (4.92, "وأول ما تسكّر الباب:", "h"),
    els=[WA(330, 3.67, (3.67, "happy", "idle"), (4.92, "worry", "phone")),
         MA(760, 3.67, (3.67, "happy", "phone"), (4.92, "bored", "ear"), flip=True),
         E("👵", 930, 820, 3.82, 80)]),
  S(6.68, (6.68, "«شفت أمك وش قالت؟ وإنت ساكت!».", "c"),
    els=[WA(330, 6.68, (6.68, "angry", "pointin", dict(fx='shake')), (7.98, "angry", "fists")),
         MA(760, 6.68, (6.68, "shock", "stop", dict(fx='recoil')), (7.98, "bored", "cross"), flip=True)]),
  S(9.4, (9.4, "والنتيجة؟ يدافع عنها أكثر..", "c"), (11.94, "ويقول لك «كبّري عقلك».", "h"),
    els=[WA(330, 9.4, (9.4, "hurt", "chest")),
         MA(760, 9.4, (9.4, "angry", "shrug", dict(fx='shake')), (11.94, "bored", "cross"), flip=True)]),
  S(13.74, (13.74, "تدرين ليش؟", "c"), (15.22, "لأنك حطيتيه بين اختيارين..", "h"),
    els=[WA(540, 13.74, (13.74, "think", "think"), (15.22, "confused", "shrug"))]),
  S(16.66, (16.66, "وهو ما يبي يخسر ولا واحد..", "c"), (18.54, "فيختار الأسهل: يسكت.", "h"),
    els=[WA(330, 16.66, (16.66, "hurt", "chest")),
         MA(760, 16.66, (16.66, "angry", "shrug", dict(fx='shake')), (18.54, "bored", "cross"), flip=True)]),
  S(20.96, (20.96, "الرجال ما ينحاز للي تشتكي..", "c"), (23.11, "ينحاز للي يحس إنه بيخسرها.", "h"), leak=True,
    els=[WA(330, 20.96, (20.96, "worry", "idle")),
         MA(760, 20.96, (20.96, "think", "think"), (23.11, "love", "reach", dict(fx='jump')), flip=True)]),
  S(25.76, (25.76, "لا شكوى ولا مقارنة ولا كلمة على أهله.", "c"), chap=("١", ""),
    els=[WA(330, 25.76, (25.76, "cool", "stop", dict(fx='shake')), (27.06, "smug", "nails")),
         MA(760, 25.76, (25.76, "confused", "idle"), (27.06, "think", "think"), flip=True)]),
  S(29.66, (29.66, "ردّي على أمه بهدوء وابتسامة.. قدامه.", "c"), chap=("٢", ""),
    els=[WA(330, 29.66, (29.66, "wink", "wave"), (30.96, "happy", "heart")),
         MA(760, 29.66, (29.66, "confused", "idle"), (30.96, "think", "think"), flip=True)]),
  S(33.04, (33.04, "والخطوة الثالثة؟", "c"), (34.22, "جملة وحدة تقولينها له بعدها..", "h"), flash=True,
    els=[WA(540, 33.04, (33.04, "smug", "shh"), (34.22, "wink", "pointup", dict(fx='nod')))]),
  S(37.53, (37.53, "تخليه هو اللي يوقف لهم", "c"), (39.37, "بدون ما تطلبين.", "h"), flash=True,
    els=[WA(330, 37.53, (37.53, "smug", "shh"), (39.37, "wink", "pointup", dict(fx='nod'))),
         MA(760, 37.53, (37.53, "love", "heart", dict(fx='jump')), flip=True)]),
  PROD(41.14, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 43.34, 49.06, "الرابط بالبايو.. مثبت فوق"),
]
