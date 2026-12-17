# نوع ١٢ — ما عندي فلوس (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.0
TP, VDUR = round(MP(3.63), 3), MP(28.62)
DUR = VDUR + GAP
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
  S(0.0, (0.0, "لا تقولين له «ما عندي فلوس»..", "c"), (2.48, "قولي هالجملة.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "smug", "shh"),
         *SHOCK(0.02, 540, 1150, ["💸", "🤫", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (2.48, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(4.0, (4.0, "«ما عندي» تخليه يحس إنه مطالَب..", "c"), (7.21, "والرجال يهرب من الطلب.", "h"), leak=True,
    els=[WA(330, 4.0, (4.0, "cool", "hips")),
         MA(760, 4.0, (4.0, "cool", "cross"), (7.21, "bored", "idle", dict(flip=False, x=900, d=1.2)), flip=True),
         E("🚶‍♂️", 930, 820, 4.15, 80)]),
  S(9.35, (9.35, "بس يركض للمكان اللي يحس فيه إنه بطل.", "c"),
    els=[WA(330, 9.35, (9.35, "happy", "idle"), (10.65, "worry", "phone")),
         MA(760, 9.35, (9.35, "happy", "phone"), (10.65, "bored", "ear"), flip=True)]),
  S(12.53, (12.53, "وهذي قاعدة من كتابي «سيكولوجية السيطرة».", "c"),
    els=[WA(330, 12.53, (12.53, "neutral", "idle"), (13.83, "think", "chinup")),
         MA(760, 12.53, (12.53, "neutral", "idle"), flip=True)]),
  S(16.09, (16.09, "قولي له:", "c"), (16.85, "«أبي رايك بشي.. إنت تعرف أحسن مني».", "h"),
    els=[WA(330, 16.09, (16.09, "neutral", "idle"), (16.85, "think", "chinup")),
         MA(760, 16.09, (16.09, "neutral", "idle"), flip=True)]),
  S(19.86, (19.86, "وخليه يقترح هو.", "c"),
    els=[WA(330, 19.86, (19.86, "neutral", "idle"), (21.16, "think", "chinup")),
         MA(760, 19.86, (19.86, "neutral", "idle"), flip=True)]),
  S(21.88, (21.88, "فيه جملة ثانية أقوى تخليه", "c"), (23.86, "يعرض قبل لا تفتحين الموضوع..", "h"),
    els=[WA(330, 21.88, (21.88, "neutral", "idle"), (23.86, "think", "chinup")),
         MA(760, 21.88, (21.88, "neutral", "idle"), flip=True)]),
  S(26.38, (26.38, "بالكتاب.", "c"),
    els=[WA(330, 26.38, (26.38, "neutral", "idle"), (27.68, "think", "chinup")),
         MA(760, 26.38, (26.38, "neutral", "idle"), flip=True)]),
  PROD(27.36, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 27.36, 27.36, "الرابط بالبايو.. مثبت فوق"),
]
