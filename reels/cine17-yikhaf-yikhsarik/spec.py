# نوع ١٢ — البنت الطيبة (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.54), 3), MP(46.33)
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
  S(0.0, (0.0, "الرجال ما يخاف يخسر البنت الطيبة..", "c"), (1.78, "يخاف يخسر هالنوع.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "hurt", "chest"),
         *SHOCK(0.02, 540, 1150, ["😇", "💔", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.78, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.88, (3.88, "كنتي طيبة.. وتعطين..", "c"), (5.6, "وتسامحين أول ما يعتذر.", "h"),
    els=[WA(330, 3.88, (3.88, "happy", "idle"), (5.6, "worry", "phone")),
         MA(760, 3.88, (3.88, "happy", "phone"), (5.6, "bored", "ear"), flip=True),
         E("😇", 930, 820, 4.03, 80)]),
  S(7.56, (7.56, "وفي الآخر قال:", "c"), (8.7, "«إنتي أطيب وحدة عرفتها».. وراح.", "h"),
    els=[WA(330, 7.56, (7.56, "sad", "hug"), (8.7, "cry", "cover")),
         MA(760, 7.56, (7.56, "neutral", "phone"), (8.7, "bored", "idle", dict(flip=False, x=980, d=1.4)), flip=True),
         E("🚶‍♂️", 930, 820, 7.71, 80)]),
  S(11.36, (11.36, "الطيبة مو المشكلة..", "c"), (12.64, "المشكلة إنها صارت مضمونة.", "h"),
    els=[WA(540, 11.36, (11.36, "sad", "hug"), (12.64, "happy", "chest", dict(fx='nod'))),
         E("😇", 840, 820, 11.51, 80)]),
  S(14.76, (14.76, "الرجال يمر عليه بنات طيبات كثير..", "c"), leak=True,
    els=[WA(330, 14.76, (14.76, "cool", "hips")),
         MA(760, 14.76, (14.76, "think", "think"), flip=True),
         E("😇", 930, 820, 14.91, 80)]),
  S(17.46, (17.46, "بس يتعلق بوحدة بس..", "c"), (19.25, "ما يقدر يطلعها من راسه.", "h"), leak=True,
    els=[WA(330, 17.46, (17.46, "cool", "hips")),
         MA(760, 17.46, (17.46, "think", "think"), (19.25, "love", "reach", dict(fx='jump')), flip=True),
         E("💘", 930, 820, 17.61, 80)]),
  S(20.91, (20.91, "مو لأنها أحلى..", "c"), (22.11, "ولا لأنها أعطت أكثر.", "h"),
    els=[WA(540, 20.91, (20.91, "sad", "hug"), (22.11, "happy", "chest", dict(fx='nod')))]),
  S(23.79, (23.79, "لأنها كسرت التوقع اللي في عقله.", "c"),
    els=[WA(330, 23.79, (23.79, "neutral", "idle"), (25.09, "think", "chinup")),
         MA(760, 23.79, (23.79, "neutral", "idle"), flip=True)]),
  S(26.09, (26.09, "لما تتصرفين مثل الكل..", "c"), (27.71, "يحطك مع الكل.", "h"),
    els=[WA(330, 26.09, (26.09, "cool", "hips")),
         MA(760, 26.09, (26.09, "cool", "cross"), (27.71, "bored", "idle", dict(flip=False, x=900, d=1.2)), flip=True)]),
  S(29.01, (29.01, "ولما تسوين الشي اللي ما يتوقعه..", "c"), (30.97, "يعلق عندك.", "h"),
    els=[WA(330, 29.01, (29.01, "cool", "hips")),
         MA(760, 29.01, (29.01, "think", "think"), (30.97, "love", "reach", dict(fx='jump')), flip=True)]),
  S(32.15, (32.15, "بس وش هو الشي هذا بالضبط؟", "c"), (33.85, "فيه ثلاث حركات..", "h"), flash=True,
    els=[WA(540, 32.15, (32.15, "smug", "shh"), (33.85, "wink", "pointup", dict(fx='nod')))]),
  S(35.25, (35.25, "وأولها أصعب وحدة على البنت الطيبة.", "c"), flash=True,
    els=[WA(540, 35.25, (35.25, "smug", "shh"), (36.55, "wink", "pointup", dict(fx='nod'))),
         E("😇", 840, 820, 35.4, 80)]),
  PROD(38.37, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 39.57, 44.57, "الرابط بالبايو.. مثبت فوق"),
]
