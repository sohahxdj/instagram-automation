# نوع ١٢ سينمائي — كلمة تخليه يصرف (ألوان الكتاب، مسرّع، وقفة انطفاء بعد الخطاف)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(3.98), 3), MP(31.01)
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
  S(0.0, (0.0, "لا تقولين له «جيب لي»..", "c"), (1.89, "كلمة وحدة تخليه يصرف عليك", "h"), (3.25, "وهو مبسوط.", "s"), shake=True,
    els=[CU("m", 0, 1.4, "shock", "money"), *SHOCK(0.02, 540, 1150, ["💸", "💰", "💳"], 18),
         WA(330, 1.4, (1.4, "smug", "shh"), (1.89, "wink", "count")),
         MA(760, 1.4, (1.4, "neutral", "idle"), (1.89, "happy", "money"), (3.25, "laugh", "gift", dict(fx="jump")), flip=True)]),
  S(4.22, (4.22, "«جيب لي»..", "c"), (5.11, "تخليه يحس إنه مقصّر", "h"), chap=("١", ""),
    els=[WA(330, 4.22, (4.22, "angry", "pointin"), (5.11, "angry", "fists")),
         MA(760, 4.22, (4.22, "hurt", "chest", dict(fx="recoil")), (5.11, "down", "hug"), flip=True)]),
  S(7.29, (7.29, "«شوف فلانة وش جاب لها زوجها»..", "c"), (9.73, "تخليه يعاند ويبعد", "h"), chap=("٢", ""),
    els=[WA(330, 7.29, (7.29, "smug", "point")),
         MA(760, 7.29, (7.29, "angry", "cross", dict(fx="shake")), (9.73, "angry", "idle", dict(flip=False, x=1250, d=1.4)), flip=True)]),
  S(11.15, (11.15, "والكلمة الصح:", "c"), (12.37, "«إنت دايم تعرف وش يفرحني»", "h"), chap=("٣", ""),
    els=[WA(330, 11.15, (11.15, "think", "pointup"), (12.37, "love", "heart")),
         MA(760, 11.15, (11.15, "neutral", "idle"), (12.37, "shock", "chest", dict(fx="recoil")), (13.2, "excited", "up", dict(fx="jump")), flip=True)]),
  S(14.38, (14.38, "قوليها على أبسط شي..", "c"), (15.76, "حتى لو كوب قهوة.", "h"),
    els=[MA(760, 14.38, (14.38, "happy", "cup", dict(fx="nod")), flip=True), WA(330, 14.38, (14.38, "happy", "idle"), (15.76, "love", "chest"))]),
  S(17.08, (17.08, "ليش؟", "c"), els=[MA(540, 17.08, (17.08, "think", "think"))]),
  S(17.84, (17.84, "الرجال يصرف على المكان", "c"), (18.9, "اللي يحس فيه إنه بطل..", "h"), leak=True,
    els=[MA(760, 17.84, (17.84, "cool", "hips"), (18.9, "excited", "up", dict(fx="jump")), flip=True),
         WA(330, 17.84, (17.84, "love", "idle"), (18.9, "happy", "heart"))]),
  S(20.61, (20.61, "مو المكان اللي", "c"), (21.3, "يخاف فيه من اللوم", "h"), flash=True,
    els=[MA(760, 20.61, (20.61, "worry", "cover", dict(fx="recoil")), flip=True),
         WA(330, 20.61, (20.61, "angry", "pointin", dict(fx="shake")))]),
  PROD(22.43, "وكيف تخلينه يحس إنه بطلك كل يوم؟", "في «سيكولوجية السيطرة»", 24.9, 26.77, "علّقي «سيطرة» بالتعليقات"),
]
