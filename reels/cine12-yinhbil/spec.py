# نوع ١٢ سينمائي — ينهبل فيك (ألوان الكتاب، مسرّع، وقفة انطفاء بعد الخطاف)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(6.33), 3), MP(36.33)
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
  S(0.0, (0.0, "٣ حركات", "c"), (1.08, "تخليه ينهبل فيك..", "h"), shake=True,
    els=[CU("m", 0, 1.25, "shock", "head"), *SHOCK(0.02, 540, 1150, ["🤯", "💥", "❤️‍🔥"]),
         WA(360, 1.25, (1.25, "wink", "hips", dict(fx="nod"))),
         MA(760, 1.08, (1.08, "shock", "idle"), (1.5, "love", "head", dict(fx="jump")), flip=True), E("🤯", 930, 820, 1.6, 85)]),
  S(3.88, (3.88, "والثالثة..", "c"), (4.96, "لا تسوينها إلا إذا متأكدة", "h"), flash=True,
    els=[WA(540, 3.88, (3.88, "think", "pointup"), (4.96, "worry", "shh", dict(fx="shake"))), E("⚠️", 840, 900, 4.0)]),
  S(6.52, (6.87, "لا تردين من أول رنّة..", "c"), (9.07, "خليه يرن مرتين", "h"), chap=("١", ""),
    els=[MA(790, 6.87, (6.87, "worry", "ear"), (9.07, "confused", "ear", dict(fx="shake")), flip=True),
         WA(300, 7.3, (7.3, "cool", "phone", dict(gaze=(0, 2))), (9.07, "smug", "nails", dict(fx="nod"))), E("📱", 960, 820, 7.0, 75)]),
  S(10.54, (11.12, "إذا مدحك، لا تقولين «لا عاد»", "c"), (14.2, "قولي «أدري».. وابتسمي", "h"), chap=("٢", ""),
    els=[MA(780, 11.12, (11.12, "love", "heart"), (14.2, "shock", "mouth", dict(fx="recoil")), (15.1, "love", "heart", dict(fx="jump")), flip=True),
         WA(300, 11.5, (11.5, "shy", "cover"), (12.8, "shy", "stop", dict(fx="shake")), (14.2, "cool", "hips", dict(fx="nod")), (15.1, "wink", "nails"))]),
  S(16.21, (16.55, "وإنتو بقمة الضحك..", "c"), (17.93, "قومي وقولي «لازم أروح»", "h"), chap=("٣", ""),
    els=[WA(330, 16.55, (16.55, "laugh", "mouth"), (17.93, "cool", "wave", dict(flip=True)), (18.7, "smug", "bag", dict(x=-260, d=1.3))),
         MA(750, 16.55, (16.55, "laugh", "chest"), (17.93, "shock", "reach", dict(fx="recoil")), (19.0, "sad", "reach"), flip=True)]),
  S(20.0, (20.0, "بس كذا.", "c"), flash=True, els=[WA(540, 20.0, (20.0, "cool", "nails", dict(fx="nod")), s=1.1), E("💅", 820, 900, 20.1, 105)]),
  S(21.43, (21.43, "ليش؟", "c"), els=[MA(540, 21.43, (21.43, "think", "think"), s=1.1), E("🤔", 820, 900, 21.5, 100)]),
  S(22.66, (22.66, "الرجال يركض ورا الشي", "c"), (23.54, "اللي يخاف يخسره..", "h"), (26.49, "ويمل من اللي مضمون", "s"), leak=True,
    els=[WA(380, 22.66, (22.66, "cool", "idle", dict(x=230, d=1.2, flip=True)), (26.49, "down", "hug")),
         MA(900, 22.66, (22.66, "excited", "reach", dict(x=640, d=1.0)), (23.54, "worry", "reach", dict(fx="shake")), (26.49, "bored", "cross", dict(flip=False, x=760)))
         , E("😴", 960, 860, 26.6, 80)]),
  PROD(28.25, "وأخطر حركة؟ شرحتها في", "«سيكولوجية السيطرة»", 29.67, 32.12, "علّقي «سيطرة» بالتعليقات"),
]
