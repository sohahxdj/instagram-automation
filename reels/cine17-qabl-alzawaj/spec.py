# نوع ١٢ — قبل الزواج وبعده (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.94), 3), MP(50.58)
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
  S(0.0, (0.0, "كان يغازلك قبل الزواج..", "c"), (1.44, "وبعده سكت؟", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "hurt", "cover"),
         *SHOCK(0.02, 540, 1150, ["💍", "💔", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(2.62, (2.62, "مو لأنه ما يحبك.", "c"),
    els=[WA(540, 2.62, (2.62, "sad", "hug"), (3.92, "happy", "chest", dict(fx='nod')))]),
  S(4.01, (4.01, "قبل: «وش لابسة؟ وحشتيني».. وبعد:", "c"), (5.76, "«وش الغدا؟».", "h"),
    els=[WA(330, 4.01, (4.01, "happy", "idle"), (5.76, "worry", "phone")),
         MA(760, 4.01, (4.01, "happy", "phone"), (5.76, "bored", "ear"), flip=True)]),
  S(6.94, (6.94, "وإنتي تقولين:", "c"), (8.89, "«تغيرت.. ما عدت تقول لي كلام حلو».", "h"),
    els=[WA(330, 6.94, (6.94, "angry", "pointin", dict(fx='shake')), (8.89, "angry", "fists")),
         MA(760, 6.94, (6.94, "shock", "stop", dict(fx='recoil')), (8.89, "bored", "cross"), flip=True)]),
  S(10.6, (10.6, "وكل مرة تقولينها..", "c"), (12.25, "يسكت أكثر.", "h"),
    els=[WA(330, 10.6, (10.6, "hurt", "chest")),
         MA(760, 10.6, (10.6, "angry", "shrug", dict(fx='shake')), (12.25, "bored", "cross"), flip=True)]),
  S(13.68, (13.68, "لأن الرجال لما يسمع «إنت مقصر»..", "c"), (14.7, "ما يسمع طلب..", "h"), leak=True,
    els=[WA(330, 13.68, (13.68, "cool", "hips")),
         MA(760, 13.68, (13.68, "think", "think"), flip=True)]),
  S(16.27, (16.27, "يسمع فشل.", "c"), (18.55, "والرجال يهرب من المكان اللي يفشل فيه.", "h"), leak=True,
    els=[WA(330, 16.27, (16.27, "cool", "hips")),
         MA(760, 16.27, (16.27, "cool", "cross"), (18.55, "bored", "idle", dict(flip=False, x=900, d=1.2)), flip=True),
         E("🚶‍♂️", 930, 820, 16.419999999999998, 80)]),
  S(19.6, (19.6, "المشكلة مو إنه ما يحبك..", "c"), (22.36, "المشكلة إنه صار مرتاح..", "h"),
    els=[WA(540, 19.6, (19.6, "sad", "hug"), (22.36, "happy", "chest", dict(fx='nod')))]),
  S(24.25, (24.25, "والراحة تقتل المطاردة.", "c"),
    els=[WA(540, 24.25, (24.25, "sad", "hug"), (25.55, "happy", "chest", dict(fx='nod'))),
         E("🚶‍♂️", 840, 820, 24.4, 80)]),
  S(26.25, (26.25, "لا تطلبين الكلام الحلو..", "c"), (29.09, "امدحي أصغر كلمة حلوة يقولها.", "h"), chap=("١", ""),
    els=[WA(330, 26.25, (26.25, "cool", "stop", dict(fx='shake')), (29.09, "smug", "nails")),
         MA(760, 26.25, (26.25, "neutral", "idle"), (29.09, "love", "heart"), flip=True)]),
  S(30.57, (30.57, "وخليه يشوف فيك شي جديد..", "c"), (33.45, "ما كان يعرفه.", "h"), chap=("٢", ""),
    els=[WA(330, 30.57, (30.57, "smug", "pointup"), (33.45, "wink", "hips")),
         MA(760, 30.57, (30.57, "confused", "idle"), (33.45, "think", "think"), flip=True)]),
  S(35.18, (35.18, "والثالث هو اللي يرجّع المطاردة..", "c"), (36.53, "بس لو سويتيه وإنتي زعلانة ينقلب عليك.", "h"), flash=True,
    els=[WA(540, 35.18, (35.18, "smug", "shh"), (36.53, "wink", "pointup", dict(fx='nod')), (37.83, "worry", "stop", dict(fx='shake'))),
         E("💘", 840, 820, 35.33, 80)]),
  PROD(40.47, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 41.81, 48.71, "الرابط بالبايو.. مثبت فوق"),
]
