# نوع ١٢ — تمام بس (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.79), 3), MP(46.88)
DUR = VDUR + GAP
OFF = (TP, GAP)                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"                  # ألوان غلاف الكتاب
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
  S(0.0, (0.0, "ردّ عليك بـ«تمام» بس؟", "c"), (1.98, "لا تكتبين له رسالة طويلة.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "shock", "text"),
         *SHOCK(0.02, 540, 1150, ["💬", "😐", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.98, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(4.06, (4.06, "أرسلتي له سالفة من قلبك.. ورد: «تمام».", "c"),
    els=[WA(330, 4.06, (4.06, "worry", "text"), (5.36, "cry", "text")),
         MA(760, 4.06, (4.06, "bored", "phone"), (5.36, "bored", "cross"), flip=True),
         E("😐", 930, 820, 4.21, 80)]),
  S(7.88, (7.88, "وإنتي تكتبين، وتمسحين، وتكتبين:", "c"), (11.23, "«ليش ردك كذا؟».", "h"),
    els=[WA(330, 7.88, (7.88, "worry", "text"), (11.23, "cry", "text")),
         MA(760, 7.88, (7.88, "bored", "phone"), (11.23, "bored", "cross"), flip=True),
         E("💬", 930, 820, 8.03, 80)]),
  S(12.89, (12.89, "الرجال ما يقرا الرسالة الطويلة كحب..", "c"), (15.29, "يقراها كضغط.", "h"), leak=True,
    els=[WA(330, 12.89, (12.89, "cool", "hips")),
         MA(760, 12.89, (12.89, "cool", "cross"), (15.29, "bored", "idle", dict(flip=False, x=900, d=1.2)), flip=True),
         E("💬", 930, 820, 13.040000000000001, 80)]),
  S(16.79, (16.79, "وكل ما زاد كلامك..", "c"), (18.51, "قلّ كلامه.", "h"),
    els=[WA(330, 16.79, (16.79, "neutral", "idle"), (18.51, "think", "chinup")),
         MA(760, 16.79, (16.79, "neutral", "idle"), flip=True)]),
  S(19.67, (19.67, "القاعدة: اللي يكتب أقل..", "c"), (21.83, "هو اللي يتحكم بالسالفة.", "h"),
    els=[WA(330, 19.67, (19.67, "cool", "hips")),
         MA(760, 19.67, (19.67, "think", "think"), flip=True)]),
  S(23.47, (23.47, "ردّي بكلمة وحدة.. ودافية.", "c"), chap=("١", ""),
    els=[WA(330, 23.47, (23.47, "wink", "wave"), (24.77, "happy", "heart")),
         MA(760, 23.47, (23.47, "confused", "idle"), (24.77, "think", "think"), flip=True)]),
  S(26.29, (26.29, "وسكري المحادثة إنتي أول.", "c"), chap=("٢", ""),
    els=[WA(330, 26.29, (26.29, "smug", "text"), (27.59, "cool", "nails")),
         MA(760, 26.29, (26.29, "confused", "idle"), (27.59, "think", "think"), flip=True)]),
  S(29.41, (29.41, "والثالثة؟", "c"), (30.39, "رسالة من سطر واحد ترسلينها بعدها بيوم..", "h"), flash=True,
    els=[WA(540, 29.41, (29.41, "smug", "shh"), (30.39, "wink", "pointup", dict(fx='nod'))),
         E("💬", 840, 820, 29.56, 80)]),
  S(33.44, (33.44, "تخليه هو اللي يفتح السالفة.", "c"), (35.3, "بس كلماتها لازم تكون بالضبط.", "h"), flash=True,
    els=[WA(330, 33.44, (33.44, "smug", "shh"), (35.3, "wink", "pointup", dict(fx='nod'))),
         MA(760, 33.44, (33.44, "love", "heart", dict(fx='jump')), flip=True)]),
  PROD(38.18, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 39.66, 44.9, "الرابط بالبايو.. مثبت فوق"),
]
