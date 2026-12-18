# نوع ١٢ — tayba-zyada (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(4.07), 3), MP(32.01)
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
  S(0.0, (0.0, "الطيبة الزايدة ما تخليه يحبك أكثر..", "c"), (2.7, "تخليه يتعود عليك.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "happy", "cup"), (0.35, "hurt", "chest", dict(fx='recoil')), fade=False),
         MA(760, 0.0, (0.0, "neutral", "idle"), (0.35, "angry", "pointin", dict(fx='shake')), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["☕", "💔", "💥"], 18)]),
  S(4.32, (4.32, "تسامحين بسرعة", "c"), (5.56, "دايم «فداك»..", "h"),
    els=[WA(330, 4.32, (4.32, "neutral", "idle"), (5.56, "think", "chinup")),
         MA(760, 4.32, (4.32, "neutral", "idle"), flip=True)]),
  S(6.94, (6.94, "وتنصدمين إنه ما يحسب لك حساب.", "c"),
    els=[WA(330, 6.94, (6.94, "neutral", "idle"), (8.24, "think", "chinup")),
         MA(760, 6.94, (6.94, "neutral", "idle"), flip=True)]),
  S(9.2, (9.2, "قاعدة نفسية:", "c"), (10.44, "اللي نضمنه ننساه..", "h"),
    els=[WA(330, 9.2, (9.2, "neutral", "idle"), (10.44, "think", "chinup")),
         MA(760, 9.2, (9.2, "neutral", "idle"), flip=True)]),
  S(12.16, (12.16, "والمخ ينتبه للي ممكن يتغيّر.", "c"),
    els=[WA(330, 12.16, (12.16, "neutral", "idle"), (13.46, "think", "chinup")),
         MA(760, 12.16, (12.16, "neutral", "idle"), flip=True)]),
  S(14.55, (14.55, "احفظي: خلي لزعلك وزن..", "c"), (16.99, "لا تبررين كل شي..", "h"),
    els=[WA(330, 14.55, (14.55, "neutral", "idle"), (16.99, "think", "chinup")),
         MA(760, 14.55, (14.55, "neutral", "idle"), flip=True)]),
  S(18.47, (18.47, "وقولي «لا» بهدوء بدون اعتذار.", "c"),
    els=[WA(330, 18.47, (18.47, "neutral", "idle"), (19.77, "think", "chinup")),
         MA(760, 18.47, (18.47, "neutral", "idle"), flip=True)]),
  S(20.89, (20.89, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (23.37, "والقاعدة الرابعة تخلي طيبتك هيبة.", "h"), zoom=0.02,
    els=[(T(20.94), "product", dict())]),
  S(25.89, (25.89, "الطيبة زينة ولا تخسّر؟", "c"), (27.87, "قوليها بالتعليقات..", "h"),
    els=[WA(540, 25.89, (25.89, "think", "think"), (27.87, "confused", "shrug")),
         E("😇", 840, 820, 26.04, 80)]),
  S(29.27, (29.27, "وأرسليه للطيبة زيادة.", "c"),
    els=[WA(540, 29.27, (29.27, "think", "think"), (30.57, "confused", "shrug")),
         E("😇", 840, 820, 29.419999999999998, 80)]),
  PROD(31.03, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 31.03, 31.03, "الرابط بالبايو.. مثبت فوق"),
]
