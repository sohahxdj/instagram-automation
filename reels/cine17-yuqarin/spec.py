# نوع ١٢ — يقارنك (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(1.57), 3), MP(50.53)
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
  S(0.0, (0.0, "إذا قارنك بغيرك..", "c"), (1.24, "لا تقولين «روح خذها».", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "angry", "fists"),
         *SHOCK(0.02, 540, 1150, ["⚖️", "😤", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (1.7, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(2.47, (2.47, "قال: «شوفي فلانة كيف تطبخ»..", "c"), (4.24, "وإنتي انفجرتي:", "h"),
    els=[WA(330, 2.47, (2.47, "angry", "pointin", dict(fx='shake')), (4.24, "angry", "fists")),
         MA(760, 2.47, (2.47, "shock", "stop", dict(fx='recoil')), (4.24, "bored", "cross"), flip=True),
         E("⚖️", 930, 820, 2.62, 80)]),
  S(5.91, (5.91, "«روح تزوجها إذا عاجبتك!».", "c"),
    els=[WA(330, 5.91, (5.91, "angry", "pointin", dict(fx='shake')), (7.21, "angry", "fists")),
         MA(760, 5.91, (5.91, "shock", "stop", dict(fx='recoil')), (7.21, "bored", "cross"), flip=True)]),
  S(8.49, (8.49, "فاز هو..", "c"), (9.52, "لأنك صرتي إنتي الزعلانة", "h"),
    els=[WA(330, 8.49, (8.49, "angry", "pointin", dict(fx='shake')), (9.52, "angry", "fists")),
         MA(760, 8.49, (8.49, "shock", "stop", dict(fx='recoil')), (9.52, "bored", "cross"), flip=True)]),
  S(11.58, (11.58, "وهو اللي «يمزح».", "c"),
    els=[WA(330, 11.58, (11.58, "angry", "pointin", dict(fx='shake')), (12.88, "angry", "fists")),
         MA(760, 11.58, (11.58, "shock", "stop", dict(fx='recoil')), (12.88, "bored", "cross"), flip=True)]),
  S(12.77, (12.77, "أغلب البنات يا يزعلون..", "c"), (14.49, "يا يحاولون يصيرون مثلها..", "h"),
    els=[WA(330, 12.77, (12.77, "neutral", "idle"), (14.49, "think", "chinup")),
         MA(760, 12.77, (12.77, "neutral", "idle"), flip=True)]),
  S(16.16, (16.16, "والثنتين تنزلك.", "c"),
    els=[WA(330, 16.16, (16.16, "neutral", "idle"), (17.46, "think", "chinup")),
         MA(760, 16.16, (16.16, "neutral", "idle"), flip=True)]),
  S(17.96, (17.96, "القاعدة: الرجال يقارن لما يحس إنك تتأثرين..", "c"), (21.59, "وإذا ما حصل ردة الفعل، توقف.", "h"), leak=True,
    els=[WA(330, 17.96, (17.96, "worry", "idle")),
         MA(760, 17.96, (17.96, "think", "think"), (21.59, "love", "reach", dict(fx='jump')), flip=True),
         E("⚖️", 930, 820, 18.11, 80)]),
  S(23.92, (23.92, "لا تدافعين عن نفسك..", "c"), (27.34, "ولا تقارنين عليه.", "h"), chap=("١", ""),
    els=[WA(330, 23.92, (23.92, "cool", "stop", dict(fx='shake')), (27.34, "smug", "nails")),
         MA(760, 23.92, (23.92, "confused", "idle"), (27.34, "think", "think"), flip=True)]),
  S(29.44, (29.44, "ابتسمي وردّي بجملة واثقة قصيرة.", "c"), chap=("٢", ""),
    els=[WA(330, 29.44, (29.44, "wink", "wave"), (30.74, "happy", "heart")),
         MA(760, 29.44, (29.44, "neutral", "idle"), (30.74, "love", "heart"), flip=True)]),
  S(32.12, (32.12, "والجملة نفسها؟", "c"), (33.05, "كلمتين بس..", "h"), flash=True,
    els=[WA(540, 32.12, (32.12, "smug", "shh"), (33.05, "wink", "pointup", dict(fx='nod')))]),
  S(35.35, (35.35, "تخليه يستحي من المقارنة", "c"), (37.74, "وما يعيدها.", "h"), flash=True,
    els=[WA(330, 35.35, (35.35, "smug", "shh"), (37.74, "wink", "pointup", dict(fx='nod'))),
         MA(760, 35.35, (35.35, "love", "heart", dict(fx='jump')), flip=True),
         E("⚖️", 930, 820, 35.5, 80)]),
  PROD(39.78, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 41.33, 48.53, "الرابط بالبايو.. مثبت فوق"),
]
