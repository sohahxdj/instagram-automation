# نوع ١٢ — la-ta3tadhrin (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(5.48), 3), MP(35.44)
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
  S(0.0, (0.0, "لا تعتذرين وإنتي مو غلطانة..", "c"), (2.66, "كل اعتذار زايد ينقص من هيبتك.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "worry", "idle"), (0.35, "cry", "cover", dict(fx='shake')), fade=False),
         MA(760, 0.0, (0.0, "angry", "pointin", dict(fx='shake')), (0.6, "bored", "cross"), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["🙏", "😢", "💥"], 18)]),
  S(5.84, (5.84, "يزعل هو", "c"), (6.76, "تعتذرين إنتي..", "h"),
    els=[WA(330, 5.84, (5.84, "neutral", "idle"), (6.76, "think", "chinup")),
         MA(760, 5.84, (5.84, "neutral", "idle"), flip=True)]),
  S(8.15, (8.15, "يغلط هو", "c"), (9.03, "تراضينه إنتي.", "h"),
    els=[WA(330, 8.15, (8.15, "neutral", "idle"), (9.03, "think", "chinup")),
         MA(760, 8.15, (8.15, "neutral", "idle"), flip=True)]),
  S(10.47, (10.47, "بعلم النفس:", "c"), (11.55, "اللي يعتذر دايم..", "h"),
    els=[WA(330, 10.47, (10.47, "neutral", "idle"), (11.55, "think", "chinup")),
         MA(760, 10.47, (10.47, "neutral", "idle"), flip=True)]),
  S(13.01, (13.01, "يعلّم الثاني إنه هو دايم الغلطان.", "c"),
    els=[WA(330, 13.01, (13.01, "neutral", "idle"), (14.31, "think", "chinup")),
         MA(760, 13.01, (13.01, "neutral", "idle"), flip=True)]),
  S(15.73, (15.73, "احفظي: اعتذري عن غلطتك بس..", "c"), (18.81, "جملة وحدة بدون شرح..", "h"),
    els=[WA(330, 15.73, (15.73, "neutral", "idle"), (18.81, "think", "chinup")),
         MA(760, 15.73, (15.73, "neutral", "idle"), flip=True)]),
  S(20.95, (20.95, "واتركي له مساحة يعتذر.", "c"),
    els=[WA(330, 20.95, (20.95, "neutral", "idle"), (22.25, "think", "chinup")),
         MA(760, 20.95, (20.95, "neutral", "idle"), flip=True)]),
  S(23.21, (23.21, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (26.02, "والجملة الرابعة تخليه هو اللي يراضيك.", "h"), zoom=0.02,
    els=[(T(23.26), "product", dict())]),
  S(29.26, (29.26, "مين يعتذر أول عندكم؟", "c"), (31.12, "اكتبي «أنا» أو «هو»..", "h"),
    els=[WA(540, 29.26, (29.26, "think", "think"), (31.12, "confused", "shrug"))]),
  S(33.02, (33.02, "وأرسليه لصديقتك.", "c"),
    els=[WA(540, 33.02, (33.02, "think", "think"), (34.32, "confused", "shrug"))]),
  PROD(34.48, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 34.48, 34.48, "الرابط بالبايو.. مثبت فوق"),
]
