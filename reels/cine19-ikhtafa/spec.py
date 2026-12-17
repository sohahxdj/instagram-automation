# نوع ١٢ — إذا اختفى (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.0
TP, VDUR = round(MP(3.42), 3), MP(22.09)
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
  S(0.0, (0.0, "إذا اختفى ثلاث أيام..", "c"), (1.7, "لا ترسلين «وينك؟».", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "smug", "phone"),
         *SHOCK(0.02, 540, 1150, ["📱", "👻", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.6, (3.6, "«وينك» تقول له إنك كنتي تنتظرين..", "c"), (5.84, "وهذا يريحه.", "h"),
    els=[WA(330, 3.6, (3.6, "happy", "idle"), (5.84, "worry", "phone")),
         MA(760, 3.6, (3.6, "happy", "phone"), (5.84, "bored", "ear"), flip=True)]),
  S(7.1, (7.1, "الرجال يرجع أسرع للي ما حس بغيابه.", "c"), leak=True,
    els=[WA(330, 7.1, (7.1, "cool", "hips")),
         MA(760, 7.1, (7.1, "think", "think"), flip=True)]),
  S(10.17, (10.17, "وهذي قاعدة من كتابي «سيكولوجية السيطرة».", "c"), zoom=0.02,
    els=[(T(10.22), "product", dict())]),
  S(13.25, (13.25, "لما يرجع", "c"), (14.23, "ردي بهدوء:", "h"),
    els=[WA(540, 13.25, (13.25, "think", "think"), (14.23, "confused", "shrug"))]),
  S(15.23, (15.23, "«هلا.. كيفك؟» وكمّلي يومك.", "c"),
    els=[WA(540, 15.23, (15.23, "think", "think"), (16.53, "confused", "shrug"))]),
  S(17.85, (17.85, "والخطوة الثانية اللي تخليه ما يعيدها.. بالكتاب.", "c"), flash=True,
    els=[WA(540, 17.85, (17.85, "smug", "shh"), (19.15, "wink", "pointup", dict(fx='nod')))]),
  PROD(21.11, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 21.11, 21.11, "الرابط بالبايو.. مثبت فوق"),
]
