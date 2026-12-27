# نوع ١٢ — yatazawwaj (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(5.73), 3), MP(36.28)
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
  S(0.0, (0.0, "الرجل ما يتزوج دايم اللي يحبها..", "c"), (2.96, "يتزوج اللي يرتاح معها. صدمة؟", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "angry", "fists", dict(fx='shake')), (0.6, "cry", "cover"), fade=False),
         MA(760, 0.0, (0.0, "shock", "stop", dict(fx='recoil')), (0.45, "bored", "idle", dict(x=1000, d=0.5)), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["💍", "💥", "🏃"], 18)]),
  S(6.04, (6.04, "تعطينه حب وغيرة ودراما..", "c"), (8.37, "وبالأخير يختار وحدة «هادية».", "h"),
    els=[WA(330, 6.04, (6.04, "neutral", "idle"), (8.37, "think", "chinup")),
         MA(760, 6.04, (6.04, "neutral", "idle"), flip=True)]),
  S(11.07, (11.07, "لما الإنسان يقرر قرار طويل..", "c"), (13.31, "مخه يدوّر على الأمان قبل الإثارة.", "h"),
    els=[WA(330, 11.07, (11.07, "neutral", "idle"), (13.31, "think", "chinup")),
         MA(760, 11.07, (11.07, "neutral", "idle"), flip=True)]),
  S(16.17, (16.17, "احفظي: خلي جلستك راحة مو تحقيق..", "c"),
    els=[WA(330, 16.17, (16.17, "neutral", "idle"), (17.47, "think", "chinup")),
         MA(760, 16.17, (16.17, "neutral", "idle"), flip=True),
         E("🚶‍♂️", 930, 820, 16.32, 80)]),
  S(19.81, (19.81, "خففي الدراما..", "c"), (20.91, "وخليه يحس إنه بيت مو امتحان.", "h"),
    els=[WA(330, 19.81, (19.81, "neutral", "idle"), (20.91, "think", "chinup")),
         MA(760, 19.81, (19.81, "neutral", "idle"), flip=True),
         E("🚶‍♂️", 930, 820, 19.959999999999997, 80)]),
  S(24.09, (24.09, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (26.82, "والخطوة الرابعة تخليه يشوفك زوجة.", "h"), zoom=0.02,
    els=[(T(24.14), "product", dict())]),
  S(29.92, (29.92, "يتزوج بقلبه ولا بعقله؟ قوليلي..", "c"), (32.9, "وأرسليه للي تنتظر خطوة منه.", "h"),
    els=[WA(540, 29.92, (29.92, "think", "think"), (32.9, "confused", "shrug"))]),
  PROD(35.28, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 35.28, 35.28, "الرابط بالبايو.. مثبت فوق"),
]
