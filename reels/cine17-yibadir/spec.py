# نوع ١٢ — يبادر غصب عنه (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(4.74), 3), MP(53.52)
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
  S(0.0, (0.0, "خليه هو اللي يرسل أول..", "c"), (2.01, "غصب عنه", "h"), shake=True,
    els=[CU("m", 0.0, 1.4, "shock", "text"),
         *SHOCK(0.02, 540, 1150, ["📲", "🔥", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (2.01, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.34, (3.34, "وبدون ما تلمّحين.", "c"),
    els=[WA(330, 3.34, (3.34, "neutral", "idle"), (4.64, "think", "chinup")),
         MA(760, 3.34, (3.34, "neutral", "idle"), flip=True),
         E("📲", 930, 820, 3.4899999999999998, 80)]),
  S(4.96, (4.96, "قالوا لك:", "c"), (5.16, "«الرجال يحب البنت الواضحة».. فبادرتي.", "h"), leak=True,
    els=[WA(330, 4.96, (4.96, "cool", "hips")),
         MA(760, 4.96, (4.96, "think", "think"), flip=True)]),
  S(7.63, (7.63, "مرة، وثنتين، وعشر..", "c"), (8.88, "وإنتي اللي تبدين", "h"),
    els=[WA(330, 7.63, (7.63, "happy", "idle"), (8.88, "worry", "phone")),
         MA(760, 7.63, (7.63, "happy", "phone"), (8.88, "bored", "ear"), flip=True)]),
  S(10.92, (10.92, "وهو بس يرد.", "c"),
    els=[WA(330, 10.92, (10.92, "happy", "idle"), (12.22, "worry", "phone")),
         MA(760, 10.92, (10.92, "happy", "phone"), (12.22, "bored", "ear"), flip=True)]),
  S(12.41, (12.41, "المشكلة مو إنك مو كفاية..", "c"), (13.86, "المشكلة إن هالأسلوب حطك مع", "h"),
    els=[WA(540, 12.41, (12.41, "sad", "hug"), (13.86, "happy", "chest", dict(fx='nod')))]),
  S(17.17, (17.17, "البنات اللي ما يخاف يخسرهم.", "c"),
    els=[WA(540, 17.17, (17.17, "sad", "hug"), (18.47, "happy", "chest", dict(fx='nod')))]),
  S(19.83, (19.83, "الرجال ما يتحرك لشي متأكد إنه عنده..", "c"), (21.95, "يتحرك لما يحس إن فيه شي ممكن يفوته.", "h"), leak=True,
    els=[WA(330, 19.83, (19.83, "cool", "hips")),
         MA(760, 19.83, (19.83, "think", "think"), (21.95, "love", "reach", dict(fx='jump')), flip=True),
         E("📲", 930, 820, 19.979999999999997, 80)]),
  S(24.31, (24.31, "وهذا ما يصير بالانتظار..", "c"), (27.0, "ولا بالزعل..", "h"),
    els=[WA(330, 24.31, (24.31, "neutral", "idle"), (27.0, "think", "chinup")),
         MA(760, 24.31, (24.31, "neutral", "idle"), flip=True)]),
  S(28.5, (28.5, "ولا بالتلميح.", "c"),
    els=[WA(330, 28.5, (28.5, "neutral", "idle"), (29.8, "think", "chinup")),
         MA(760, 28.5, (28.5, "neutral", "idle"), flip=True)]),
  S(29.54, (29.54, "يصير بحركة نفسية صامتة..", "c"), (30.81, "أول خطوتها:", "h"),
    els=[WA(330, 29.54, (29.54, "neutral", "idle"), (30.81, "think", "chinup")),
         MA(760, 29.54, (29.54, "neutral", "idle"), flip=True)]),
  S(33.28, (33.28, "توقفين المبادرة يومين كاملة..", "c"), (34.72, "بدون ما تتغير نبرتك.", "h"),
    els=[WA(330, 33.28, (33.28, "neutral", "idle"), (34.72, "think", "chinup")),
         MA(760, 33.28, (33.28, "neutral", "idle"), flip=True)]),
  S(36.94, (36.94, "بس الخطوة الثانية لها توقيت..", "c"), (38.9, "لو جت قبله بيوم ما تشتغل.", "h"), flash=True,
    els=[WA(540, 36.94, (36.94, "smug", "shh"), (38.9, "wink", "pointup", dict(fx='nod')), (40.2, "worry", "stop", dict(fx='shake')))]),
  PROD(42.39, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 43.77, 51.43, "الرابط بالبايو.. مثبت فوق"),
]
