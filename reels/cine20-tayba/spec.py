# نوع ١٢ — طيبة زيادة (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.0
TP, VDUR = round(MP(3.17), 3), MP(24.09)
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
  S(0.0, (0.0, "إذا قال لك «إنتي طيبة زيادة»..", "c"), (2.24, "لا تفرحين.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "smug", "shh"),
         *SHOCK(0.02, 540, 1150, ["😇", "🚫", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (2.24, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.4, (3.4, "هالجملة معناها إنه يعرف إنك بتسامحين..", "c"), (6.64, "مهما سوّى.", "h"),
    els=[WA(330, 3.4, (3.4, "neutral", "idle"), (6.64, "think", "chinup")),
         MA(760, 3.4, (3.4, "neutral", "idle"), flip=True)]),
  S(8.02, (8.02, "الرجال يحترم الطيبة اللي لها حدود.", "c"), leak=True,
    els=[WA(330, 8.02, (8.02, "cool", "hips")),
         MA(760, 8.02, (8.02, "think", "think"), flip=True),
         E("😇", 930, 820, 8.17, 80)]),
  S(10.67, (10.67, "وهذي قاعدة من كتابي «سيكولوجية السيطرة».", "c"), zoom=0.02,
    els=[(T(10.72), "product", dict())]),
  S(14.17, (14.17, "ردي بهدوء:", "c"), (15.47, "«طيبة.. بس مو مع أي أحد». وابتسمي.", "h"),
    els=[WA(330, 14.17, (14.17, "neutral", "idle"), (15.47, "think", "chinup")),
         MA(760, 14.17, (14.17, "neutral", "idle"), flip=True),
         E("😇", 930, 820, 14.32, 80)]),
  S(19.47, (19.47, "والجملة الثانية اللي تخليه يحسب حسابك.. بالكتاب.", "c"),
    els=[WA(330, 19.47, (19.47, "neutral", "idle"), (20.77, "think", "chinup")),
         MA(760, 19.47, (19.47, "neutral", "idle"), flip=True)]),
  PROD(23.15, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 23.15, 23.15, "الرابط بالبايو.. مثبت فوق"),
]
