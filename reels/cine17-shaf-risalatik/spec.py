# نوع ١٢ — شاف وما رد (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(5.71), 3), MP(50.28)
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
  S(0.0, (0.0, "شاف رسالتك وما رد؟", "c"), (2.14, "لا ترسلين علامة استفهام.", "h"), shake=True,
    els=[CU("w", 0.0, 1.4, "shock", "text"),
         *SHOCK(0.02, 540, 1150, ["✔️", "❓", "💥"], 16),
         WA(330, 1.4, (1.4, "smug", "pointup"), (2.14, "wink", "hips", dict(fx='nod'))),
         MA(760, 1.4, (1.4, "shock", "head", dict(fx='jump')), flip=True)]),
  S(5.24, (5.24, "«؟».. «وصلتك رسالتي؟».. «طيب».", "c"),
    els=[WA(330, 5.24, (5.24, "worry", "text"), (6.54, "cry", "text")),
         MA(760, 5.24, (5.24, "bored", "phone"), (6.54, "bored", "cross"), flip=True),
         E("💬", 930, 820, 5.390000000000001, 80)]),
  S(8.62, (8.62, "كل وحدة من هذي..", "c"), (9.98, "تقول له شي واحد:", "h"),
    els=[WA(330, 8.62, (8.62, "neutral", "idle"), (9.98, "think", "chinup")),
         MA(760, 8.62, (8.62, "neutral", "idle"), flip=True)]),
  S(11.45, (11.45, "إنتي قاعدة تنتظرين.", "c"),
    els=[WA(330, 11.45, (11.45, "neutral", "idle"), (12.75, "think", "chinup")),
         MA(760, 11.45, (11.45, "neutral", "idle"), flip=True)]),
  S(13.39, (13.39, "والرجال ما يشتاق للي تنتظر..", "c"), (15.65, "يشتاق للي ممكن ما تنتظر.", "h"), leak=True,
    els=[WA(330, 13.39, (13.39, "cool", "hips")),
         MA(760, 13.39, (13.39, "cool", "cross"), (15.65, "bored", "idle", dict(flip=False, x=900, d=1.2)), (16.95, "love", "reach", dict(fx='jump')), flip=True),
         E("💘", 930, 820, 13.540000000000001, 80)]),
  S(18.05, (18.05, "المشكلة مو فيك..", "c"), (19.39, "إنتي بس تبين تطمنين.", "h"),
    els=[WA(540, 18.05, (18.05, "sad", "hug"), (19.39, "happy", "chest", dict(fx='nod')))]),
  S(21.05, (21.05, "بس الطريقة غلط.", "c"),
    els=[WA(540, 21.05, (21.05, "sad", "hug"), (22.35, "happy", "chest", dict(fx='nod')))]),
  S(22.93, (22.93, "لا ترسلين ولا شي بعد «شاف».", "c"), chap=("١", ""),
    els=[WA(330, 22.93, (22.93, "cool", "stop", dict(fx='shake')), (24.23, "smug", "nails")),
         MA(760, 22.93, (22.93, "confused", "idle"), (24.23, "think", "think"), flip=True)]),
  S(26.57, (26.57, "خلي الحالة والصور تحكي حياة حلوة.. بدونه.", "c"), chap=("٢", ""),
    els=[WA(330, 26.57, (26.57, "happy", "cup"), (27.87, "laugh", "bag")),
         MA(760, 26.57, (26.57, "confused", "idle"), (27.87, "think", "think"), flip=True)]),
  S(31.21, (31.21, "وبعدها فيه رسالة وحدة..", "c"), (33.33, "ترسلينها في وقت معين..", "h"), flash=True,
    els=[WA(540, 31.21, (31.21, "smug", "shh"), (33.33, "wink", "pointup", dict(fx='nod'))),
         E("💬", 840, 820, 31.36, 80)]),
  S(35.09, (35.09, "تخليه هو اللي يعتذر.", "c"), (37.14, "بس لو أرسلتيها وإنتي متضايقة.. تبان.", "h"),
    els=[WA(330, 35.09, (35.09, "worry", "text"), (37.14, "cry", "text")),
         MA(760, 35.09, (35.09, "bored", "phone"), (37.14, "bored", "cross"), flip=True)]),
  PROD(40.2, "كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»", 41.78, 48.34, "الرابط بالبايو.. مثبت فوق"),
]
