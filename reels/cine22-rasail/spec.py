# نوع ١٢ — rasail (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(4.01), 3), MP(30.74)
DUR = VDUR + GAP + 1.6   # hold the product card
OFF = (TP, GAP)
OFF_SFXD = 0.28   # quick switch-off sound                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
XF = 0.1
TXT = (255, 255, 255)
BGTINT = (66, 62, 70)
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
  S(0.0, (0.0, "الرسالة الطويلة ما تخليه يفهمك..", "c"), (2.74, "تخليه يطنشك.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "worry", "text"), (0.35, "shock", "head", dict(fx='jump')), fade=False),
         MA(760, 0.0, (0.0, "bored", "phone"), (0.35, "bored", "shrug", dict(fx='recoil')), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["📱", "😐", "💥"], 18)]),
  S(4.24, (4.24, "تكتبين فقرة كاملة عن مشاعرك..", "c"), (6.53, "ويرد «طيب».", "h"),
    els=[WA(330, 4.24, (4.24, "worry", "text"), (6.53, "cry", "text")),
         MA(760, 4.24, (4.24, "bored", "phone"), (6.53, "bored", "cross"), flip=True),
         E("💬", 930, 820, 4.390000000000001, 80)]),
  S(8.39, (8.39, "المخ يتعب من الكلام الكثير..", "c"), (10.57, "والجملة القصيرة اللي فيها", "h"),
    els=[WA(330, 8.39, (8.39, "neutral", "idle"), (10.57, "think", "chinup")),
         MA(760, 8.39, (8.39, "neutral", "idle"), flip=True)]),
  S(11.83, (11.83, "شعور واحد هي اللي تنحفظ.", "c"),
    els=[WA(330, 11.83, (11.83, "neutral", "idle"), (13.13, "think", "chinup")),
         MA(760, 11.83, (11.83, "neutral", "idle"), flip=True)]),
  S(14.03, (14.03, "احفظي: جملة بدل فقرة..", "c"), (16.59, "شعور واحد بدل عشرة..", "h"),
    els=[WA(330, 14.03, (14.03, "neutral", "idle"), (16.59, "think", "chinup")),
         MA(760, 14.03, (14.03, "neutral", "idle"), flip=True)]),
  S(18.45, (18.45, "والباقي للقاء.", "c"),
    els=[WA(330, 18.45, (18.45, "neutral", "idle"), (19.75, "think", "chinup")),
         MA(760, 18.45, (18.45, "neutral", "idle"), flip=True)]),
  S(20.13, (20.13, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (22.46, "والجملة الرابعة تخليه يرد بسرعة.", "h"), zoom=0.02,
    els=[(T(20.18), "product", dict())]),
  S(25.14, (25.14, "من أصحاب الرسايل الطويلة؟", "c"), (26.92, "اكتبي «أنا»..", "h"),
    els=[WA(540, 25.14, (25.14, "think", "think"), (26.92, "confused", "shrug"))]),
  S(27.9, (27.9, "وأرسليه للي تكتب روايات.", "c"),
    els=[WA(540, 27.9, (27.9, "think", "think"), (29.2, "confused", "shrug")),
         E("💬", 840, 820, 28.049999999999997, 80)]),
  PROD(29.84, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 29.84, 29.84, "الرابط بالبايو.. مثبت فوق"),
]
