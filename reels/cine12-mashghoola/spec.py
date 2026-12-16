# نوع ١٢ سينمائي — مشغولة (ألوان الكتاب، مسرّع، وقفة انطفاء بعد الخطاف)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(5.8), 3), MP(31.13)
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
  S(0.0, (0.0, "لا تختفين ٣ أيام", "c"), (1.2, "عشان يشتاق..", "h"), shake=True,
    els=[CU("w", 0, 1.25, "shock", "stop"), *SHOCK(0.02, 540, 1150, ["🚫", "👻", "⏳"]),
         WA(330, 1.25, (1.25, "sad", "hug", dict(flip=True, x=-250, d=1.4))), MA(760, 1.25, (1.25, "down", "idle"), flip=True)]),
  S(2.17, (2.17, "سوّي هالشي بداله.", "c"), flash=True,
    els=[WA(540, 2.17, (2.17, "wink", "pointup", dict(fx="jump")))]),
  S(3.85, (3.85, "الغياب حركة قديمة", "c"), (5.07, "وتنكشف.", "h"),
    els=[WA(330, 3.85, (3.85, "smug", "shrug")), MA(760, 3.85, (3.85, "bored", "cross"), (5.07, "smug", "pointin", dict(fx="nod")), flip=True)]),
  S(5.96, (5.96, "خليك موجودة..", "c"), (7.43, "بس مشغولة", "h"), chap=("١", ""),
    els=[WA(330, 5.96, (5.96, "happy", "wave"), (7.43, "cool", "text", dict(gaze=(0, 2)))),
         MA(760, 5.96, (5.96, "happy", "idle"), (7.43, "worry", "reach"), flip=True)]),
  S(8.68, (8.68, "ردّي عليه،", "c"), (9.67, "بس قصير.", "h"), chap=("٢", ""),
    els=[MA(760, 8.68, (8.68, "excited", "ear"), (9.67, "confused", "ear", dict(fx="shake")), flip=True),
         WA(330, 8.68, (8.68, "cool", "ear"), (9.67, "smug", "stop", dict(fx="nod")))]),
  S(10.18, (10.18, "وبعدها:", "c"), (11.07, "«أكلمك بعدين، عندي شي»", "h"), chap=("٣", ""),
    els=[WA(330, 10.18, (10.18, "neutral", "ear"), (11.07, "wink", "wave"), (12.3, "happy", "bag", dict(x=-260, d=1.2))),
         MA(760, 10.18, (10.18, "happy", "ear"), (11.07, "shock", "reach", dict(fx="recoil")), (12.5, "hurt", "reach"), flip=True)]),
  S(13.46, (13.46, "ليش؟", "c"), els=[MA(540, 13.46, (13.46, "confused", "head"))]),
  S(14.61, (14.61, "الرجال ما يشتاق للي غابت..", "c"), (16.0, "يشتاق للي حياتها حلوة بدونه", "h"), leak=True,
    els=[MA(760, 14.61, (14.61, "bored", "cross"), (16.0, "love", "heart", dict(fx="jump")), flip=True),
         WA(330, 16.0, (16.0, "happy", "cup", dict(fx="nod")))]),
  S(18.3, (18.3, "هنا يسأل نفسه:", "c"), (19.46, "«وش عندها أهم مني؟»", "h"), (20.5, "ويخاف يخسرك", "s"),
    els=[WA(300, 18.3, (18.3, "laugh", "phone")), MA(770, 18.3, (18.3, "think", "think"), (19.46, "confused", "shrug"), (20.5, "worry", "head", dict(fx="shake")), flip=True)]),
  PROD(21.64, "وكيف تخلين حياتك تشدّه أكثر؟", "في «سيكولوجية السيطرة»", 23.6, 25.29, "علّقي «سيطرة» بالتعليقات"),
]
