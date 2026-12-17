# نوع ١٢ — غالي (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.0
TP, VDUR = round(MP(3.54), 3), MP(25.28)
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
  S(0.0, (0.0, "إذا قال لك «غالي»..", "c"), (1.72, "لا تزعلين ولا تسكتين.", "h"), shake=True,
    els=[CU("m", 0.0, 1.4, "worry", "money"),
         *SHOCK(0.02, 540, 1150, ["🛍️", "💸", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.72, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(3.8, (3.8, "الزعل يخليه يدافع..", "c"), (5.6, "والسكوت يثبّت الكلمة في راسه.", "h"),
    els=[WA(330, 3.8, (3.8, "hurt", "chest")),
         MA(760, 3.8, (3.8, "angry", "shrug", dict(fx='shake')), (5.6, "bored", "cross"), flip=True)]),
  S(8.43, (8.43, "الرجال يصرف على اللي يحس إنها تستاهل..", "c"), (11.33, "مو على اللي تبرر.", "h"), leak=True,
    els=[WA(330, 8.43, (8.43, "cool", "hips")),
         MA(760, 8.43, (8.43, "think", "think"), flip=True)]),
  S(12.81, (12.81, "وهذي قاعدة من كتابي «سيكولوجية السيطرة».", "c"),
    els=[WA(330, 12.81, (12.81, "neutral", "idle"), (14.11, "think", "chinup")),
         MA(760, 12.81, (12.81, "neutral", "idle"), flip=True)]),
  S(16.13, (16.13, "ابتسمي وقولي:", "c"), (17.44, "«ولا يهمك.. أعرف إنك تحب تفاجئني».", "h"),
    els=[WA(330, 16.13, (16.13, "neutral", "idle"), (17.44, "think", "chinup")),
         MA(760, 16.13, (16.13, "neutral", "idle"), flip=True)]),
  S(20.26, (20.26, "والرد الثاني اللي يخليه يرجع للموضوع بنفسه..", "c"), (23.3, "بالكتاب.", "h"),
    els=[WA(330, 20.26, (20.26, "neutral", "idle"), (23.3, "think", "chinup")),
         MA(760, 20.26, (20.26, "neutral", "idle"), flip=True)]),
  PROD(24.24, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 24.24, 24.24, "الرابط بالبايو.. مثبت فوق"),
]
