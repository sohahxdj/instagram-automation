# نوع ١٢ — المناسبة (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.0
TP, VDUR = round(MP(2.71), 3), MP(25.09)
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
  S(0.0, (0.0, "إذا نسى مناسبتكم..", "c"), (1.76, "لا تذكّرينه.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "smug", "flower"),
         *SHOCK(0.02, 540, 1150, ["🎂", "💭", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.76, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(2.88, (2.88, "التذكير يخليه يحس إنه مقصّر..", "c"), (5.44, "ويدافع بدال ما يعوّض.", "h"),
    els=[WA(330, 2.88, (2.88, "hurt", "chest")),
         MA(760, 2.88, (2.88, "angry", "shrug", dict(fx='shake')), (5.44, "bored", "cross"), flip=True)]),
  S(7.5, (7.5, "الرجال يعوّض لما يكتشف الغلط بنفسه.", "c"), leak=True,
    els=[WA(330, 7.5, (7.5, "cool", "hips")),
         MA(760, 7.5, (7.5, "think", "think"), flip=True)]),
  S(10.65, (10.65, "وهذي قاعدة من كتابي «سيكولوجية السيطرة».", "c"), zoom=0.02,
    els=[(T(10.700000000000001), "product", dict())]),
  S(14.05, (14.05, "عدّي اليوم عادي..", "c"), (15.27, "وبالليل قولي:", "h"),
    els=[WA(330, 14.05, (14.05, "happy", "idle"), (15.27, "worry", "phone")),
         MA(760, 14.05, (14.05, "happy", "phone"), (15.27, "bored", "ear"), flip=True)]),
  S(16.53, (16.53, "«اليوم كان يوم حلو بالنسبة لي». بس.", "c"),
    els=[WA(330, 16.53, (16.53, "happy", "idle"), (17.83, "worry", "phone")),
         MA(760, 16.53, (16.53, "happy", "phone"), (17.83, "bored", "ear"), flip=True)]),
  S(20.17, (20.17, "والجملة الثانية اللي تخليه ما ينساها أبداً..", "c"), (23.19, "بالكتاب.", "h"),
    els=[WA(330, 20.17, (20.17, "neutral", "idle"), (23.19, "think", "chinup")),
         MA(760, 20.17, (20.17, "neutral", "idle"), flip=True)]),
  PROD(24.09, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 24.09, 24.09, "الرابط بالبايو.. مثبت فوق"),
]
