# نوع ١٢ — يغار (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.0
TP, VDUR = round(MP(3.13), 3), MP(26.29)
DUR = VDUR + 1.6   # hold the product card
OFF = None                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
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
  S(0.0, (0.0, "تبينه يغار عليك؟", "c"), (1.64, "لا تسوين هالغلطة.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "wink", "phone"),
         *SHOCK(0.02, 540, 1150, ["🔥", "👀", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.4, (3.4, "لا تحكين له عن واحد مدحك..", "c"), (5.54, "هذا يخليه يشك", "h"),
    els=[WA(330, 3.4, (3.4, "neutral", "idle"), (5.54, "think", "chinup")),
         MA(760, 3.4, (3.4, "neutral", "idle"), flip=True)]),
  S(6.96, (6.96, "مو يغار.", "c"),
    els=[WA(330, 6.96, (6.96, "neutral", "idle"), (8.26, "think", "chinup")),
         MA(760, 6.96, (6.96, "neutral", "idle"), flip=True)]),
  S(7.96, (7.96, "الرجال يغار لما يحس إنك غالية..", "c"), (10.95, "مو إنك متاحة.", "h"), leak=True,
    els=[WA(540, 7.96, (7.96, "sad", "hug"), (10.95, "happy", "chest", dict(fx='nod')))]),
  S(12.45, (12.45, "وهذي قاعدة من كتابي «سيكولوجية السيطرة».", "c"), zoom=0.02,
    els=[(T(12.5), "product", dict())]),
  S(15.77, (15.77, "اهتمي بنفسك وبحياتك..", "c"), (17.93, "وخليه يشوف إن غيره يلاحظ", "h"),
    els=[WA(330, 15.77, (15.77, "neutral", "idle"), (17.93, "think", "chinup")),
         MA(760, 15.77, (15.77, "neutral", "idle"), flip=True)]),
  S(20.13, (20.13, "بدون ما تقولين.", "c"),
    els=[WA(330, 20.13, (20.13, "neutral", "idle"), (21.43, "think", "chinup")),
         MA(760, 20.13, (20.13, "neutral", "idle"), flip=True)]),
  S(21.45, (21.45, "والخطوة الثانية اللي تخليه يمسك فيك أكثر..", "c"), (24.37, "بالكتاب.", "h"), flash=True,
    els=[WA(540, 21.45, (21.45, "smug", "shh"), (24.37, "wink", "pointup", dict(fx='nod')))]),
  PROD(25.25, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 25.25, 25.25, "الرابط بالبايو.. مثبت فوق"),
]
