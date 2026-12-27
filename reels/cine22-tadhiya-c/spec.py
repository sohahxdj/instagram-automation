# نوع ١٢ — التضحية (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(5.69), 3), MP(43.27)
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
  S(0.0, (0.0, "كل ما ضحّيتي له أكثر..", "c"), (1.8, "حبّك قلّ بعينه.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "love", "gift"), (0.35, "angry", "pointin", dict(fx='shake')), (1.0, "angry", "fists"), fade=False),
         MA(760, 0.0, (0.0, "bored", "phone"), (0.35, "shock", "stop", dict(fx='recoil')), (1.0, "bored", "cross"), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["💔", "⚖️", "💥"], 18)]),
  S(3.42, (3.42, "وهذا مو رأيي..", "c"), (4.64, "هذا عقله.", "h"),
    els=[WA(330, 3.42, (3.42, "neutral", "idle"), (4.64, "think", "chinup")),
         MA(760, 3.42, (3.42, "neutral", "idle"), flip=True)]),
  S(5.92, (5.92, "تتنازلين، تسامحين بسرعة", "c"), (8.54, "تسوين كل شي قبل ما يطلب..", "h"),
    els=[WA(540, 5.92, (5.92, "think", "think"), (8.54, "confused", "shrug")),
         E("🧊", 840, 820, 6.07, 80)]),
  S(10.86, (10.86, "وتستغربين ليش برد؟", "c"),
    els=[WA(540, 10.86, (10.86, "think", "think"), (12.16, "confused", "shrug")),
         E("🧊", 840, 820, 11.01, 80)]),
  S(12.76, (12.76, "فيه تجربة مشهورة بعلم النفس:", "c"), (14.94, "الإنسان يقدّر الشي اللي تعب", "h"),
    els=[WA(330, 12.76, (12.76, "neutral", "idle"), (14.94, "think", "chinup")),
         MA(760, 12.76, (12.76, "neutral", "idle"), flip=True)]),
  S(17.11, (17.11, "عشانه أكثر من اللي جاه بسهولة..", "c"), (19.89, "والرجل نفس الشي.", "h"),
    els=[WA(330, 17.11, (17.11, "neutral", "idle"), (19.89, "think", "chinup")),
         MA(760, 17.11, (17.11, "neutral", "idle"), flip=True)]),
  S(21.73, (21.73, "احفظي هالثلاث:", "c"), (23.13, "لا تردين على طول..", "h"),
    els=[WA(330, 21.73, (21.73, "neutral", "idle"), (23.13, "think", "chinup")),
         MA(760, 21.73, (21.73, "neutral", "idle"), flip=True)]),
  S(24.59, (24.59, "خليه يطلب مرتين..", "c"), (26.21, "وأي تنازل خليه بمقابل.", "h"),
    els=[WA(330, 24.59, (24.59, "neutral", "idle"), (26.21, "think", "chinup")),
         MA(760, 24.59, (24.59, "neutral", "idle"), flip=True)]),
  S(28.61, (28.61, "وهذا اللي شرحته بكتابي «سيكولوجية السيطرة»..", "c"), (31.85, "والخطوة الرابعة هي اللي تقلب الموازين.", "h"), zoom=0.02,
    els=[(T(28.66), "product", dict())]),
  S(35.05, (35.05, "وإنتي؟ التضحية حب ولا ضعف؟", "c"), (38.31, "قوليها بالتعليقات..", "h"),
    els=[WA(540, 35.05, (35.05, "think", "think"), (38.31, "confused", "shrug"))]),
  S(39.77, (39.77, "وأرسليه للي دايم تتنازل.", "c"),
    els=[WA(540, 39.77, (39.77, "think", "think"), (41.07, "confused", "shrug"))]),
  PROD(41.95, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 41.95, 41.95, "الرابط بالبايو.. مثبت فوق"),
]
