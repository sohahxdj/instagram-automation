# نوع ١٢ — برد فجأة (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.81), 3), MP(50.13)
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
  S(0.0, (0.0, "إذا برد فجأة..", "c"), (1.19, "لا تسألينه «وش فيك؟»..", "h"), shake=True,
    els=[CU("m", 0.0, 1.4, "bored", "cross"),
         *SHOCK(0.02, 540, 1150, ["🧊", "❄️", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(2.58, (2.58, "سوّي هذا.", "c"),
    els=[WA(330, 2.58, (2.58, "angry", "pointin", dict(fx='shake')), (3.88, "angry", "fists")),
         MA(760, 2.58, (2.58, "shock", "stop", dict(fx='recoil')), (3.88, "bored", "cross"), flip=True),
         E("🧊", 930, 820, 2.73, 80)]),
  S(4.02, (4.02, "كان يرسل لك كل شوي..", "c"), (5.49, "وفجأة صار يرد «تمام» و«أوكي».", "h"),
    els=[WA(330, 4.02, (4.02, "happy", "idle"), (5.49, "worry", "phone")),
         MA(760, 4.02, (4.02, "happy", "phone"), (5.49, "bored", "ear"), flip=True),
         E("😐", 930, 820, 4.17, 80)]),
  S(7.26, (7.26, "أغلب البنات هنا يسوون نفس الغلط:", "c"),
    els=[WA(330, 7.26, (7.26, "worry", "text"), (8.56, "cry", "text")),
         MA(760, 7.26, (7.26, "bored", "phone"), (8.56, "bored", "cross"), flip=True),
         E("💬", 930, 820, 7.41, 80)]),
  S(10.76, (10.76, "«وش فيك؟ زعلان مني؟ تغيرت علي»..", "c"), (12.55, "وبعدها رسالة طويلة تشرح مشاعرها.", "h"),
    els=[WA(330, 10.76, (10.76, "worry", "text"), (12.55, "cry", "text")),
         MA(760, 10.76, (10.76, "bored", "phone"), (12.55, "bored", "cross"), flip=True),
         E("💬", 930, 820, 10.91, 80)]),
  S(14.95, (14.95, "وكل رسالة..", "c"), (17.09, "تبعده خطوة زيادة.", "h"),
    els=[WA(330, 14.95, (14.95, "sad", "hug"), (17.09, "cry", "cover")),
         MA(760, 14.95, (14.95, "neutral", "phone"), (17.09, "bored", "idle", dict(flip=False, x=980, d=1.4)), flip=True),
         E("💬", 930, 820, 15.1, 80)]),
  S(18.23, (18.23, "المشكلة مو فيك.", "c"), (19.94, "الرجال إذا حس إن قلقك عليه مضمون..", "h"), leak=True,
    els=[WA(540, 18.23, (18.23, "sad", "hug"), (19.94, "happy", "chest", dict(fx='nod')))]),
  S(23.91, (23.91, "يرتاح ويبعد أكثر.", "c"), leak=True,
    els=[WA(540, 23.91, (23.91, "sad", "hug"), (25.21, "happy", "chest", dict(fx='nod'))),
         E("🚶‍♂️", 840, 820, 24.06, 80)]),
  S(25.94, (25.94, "وقفي الأسئلة كلها..", "c"), (26.52, "كأن ما صار شي.", "h"), chap=("١", ""),
    els=[WA(330, 25.94, (25.94, "cool", "stop", dict(fx='shake')), (26.52, "smug", "nails")),
         MA(760, 25.94, (25.94, "confused", "idle"), (26.52, "think", "think"), flip=True)]),
  S(28.23, (28.23, "خلي ردودك خفيفة وحلوة..", "c"), (30.47, "وحياتك ماشية.", "h"), chap=("٢", ""),
    els=[WA(330, 28.23, (28.23, "happy", "cup"), (30.47, "laugh", "bag")),
         MA(760, 28.23, (28.23, "confused", "idle"), (30.47, "think", "think"), flip=True)]),
  S(32.27, (32.27, "بس فيه خطوة ثالثة..", "c"), (33.8, "هي اللي تخليه يرجع يلاحقك..", "h"), flash=True,
    els=[WA(330, 32.27, (32.27, "smug", "shh"), (33.8, "wink", "pointup", dict(fx='nod'))),
         MA(760, 32.27, (32.27, "love", "heart", dict(fx='jump')), flip=True),
         E("💘", 930, 820, 32.42, 80)]),
  S(35.24, (35.24, "ولو سويتيها بدري تخرب كل شي.", "c"), flash=True,
    els=[WA(330, 35.24, (35.24, "smug", "shh"), (36.54, "wink", "pointup", dict(fx='nod')), (37.84, "worry", "stop", dict(fx='shake'))),
         MA(760, 35.24, (35.24, "love", "heart", dict(fx='jump')), flip=True),
         E("💘", 930, 820, 35.39, 80)]),
  PROD(38.5, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 40.12, 47.67, "الرابط بالبايو.. مثبت فوق"),
]
