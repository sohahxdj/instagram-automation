# نوع ١٢ — زميلته (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(4.0), 3), MP(61.05)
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
  S(0.0, (0.0, "ليه يضحك مع زميلته أكثر منك؟", "c"), (2.46, "مو لأنها أحلى منك.", "h"), shake=True,
    els=[CU("m", 0.0, 1.4, "laugh", "phone"),
         *SHOCK(0.02, 540, 1150, ["👩‍💼", "💔", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (2.46, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(4.24, (4.24, "لا تقولين «لاعبة عليه»..", "c"), (5.78, "ولا «فاضية».", "h"),
    els=[WA(330, 4.24, (4.24, "neutral", "idle"), (5.78, "think", "chinup")),
         MA(760, 4.24, (4.24, "neutral", "idle"), flip=True)]),
  S(7.06, (7.06, "هي بس تسوي أشياء..", "c"), (8.64, "إنتي نسيتيها من زمان.", "h"),
    els=[WA(330, 7.06, (7.06, "neutral", "idle"), (8.64, "think", "chinup")),
         MA(760, 7.06, (7.06, "neutral", "idle"), flip=True)]),
  S(10.86, (10.86, "أولاً: هي تسمعه وهو متحمس..", "c"), (13.94, "وإنتي تقولين «إيه وبعدين؟ لا تنسى الفواتير».", "h"),
    els=[WA(330, 10.86, (10.86, "love", "chinup"), (13.94, "happy", "heart")),
         MA(760, 10.86, (10.86, "neutral", "idle"), (13.94, "love", "heart"), flip=True)]),
  S(18.28, (18.28, "ثانياً: هي تشوفه رجال ناجح..", "c"), (21.12, "وإنتي صرتي تعاملينه كولدك:", "h"),
    els=[WA(330, 18.28, (18.28, "love", "chinup"), (21.12, "happy", "heart")),
         MA(760, 18.28, (18.28, "neutral", "idle"), (21.12, "love", "heart"), flip=True)]),
  S(23.48, (23.48, "«لا تسهر، لا تنسى، ليش تأخرت؟».", "c"),
    els=[WA(540, 23.48, (23.48, "think", "think"), (24.78, "confused", "shrug"))]),
  S(27.12, (27.12, "ثالثاً: هي مو متاحة له كل وقت.", "c"), flash=True,
    els=[WA(540, 27.12, (27.12, "smug", "shh"), (28.42, "wink", "pointup", dict(fx='nod')))]),
  S(30.63, (30.63, "الحل مو إنك تصيرين مثلها..", "c"), (32.89, "الحل إنك تاخذين ذكاءها وتحطينه في بيتك.", "h"),
    els=[WA(540, 30.63, (30.63, "sad", "hug"), (32.89, "happy", "chest", dict(fx='nod')))]),
  S(37.49, (37.49, "الرجال يهرب من المكان اللي", "c"), (39.11, "يحس فيه إنه تحت التقييم..", "h"), leak=True,
    els=[WA(330, 37.49, (37.49, "cool", "hips")),
         MA(760, 37.49, (37.49, "cool", "cross"), (39.11, "bored", "idle", dict(flip=False, x=900, d=1.2)), flip=True),
         E("🚶‍♂️", 930, 820, 37.64, 80)]),
  S(41.27, (41.27, "ويركض للمكان اللي يحس فيه إنه مرغوب.", "c"), leak=True,
    els=[WA(330, 41.27, (41.27, "happy", "idle"), (42.57, "worry", "phone")),
         MA(760, 41.27, (41.27, "happy", "phone"), (42.57, "bored", "ear"), flip=True)]),
  S(44.45, (44.45, "وفيه شي رابع..", "c"), (45.73, "أغلب الزوجات ما ينتبهون له..", "h"), flash=True,
    els=[WA(540, 44.45, (44.45, "smug", "shh"), (45.73, "wink", "pointup", dict(fx='nod')))]),
  S(47.91, (47.91, "وهو أخطرهم كلهم.", "c"), flash=True,
    els=[WA(540, 47.91, (47.91, "smug", "shh"), (49.21, "wink", "pointup", dict(fx='nod')))]),
  PROD(50.01, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 51.63, 58.81, "الرابط بالبايو.. مثبت فوق"),
]
