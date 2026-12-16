# نوع ١٢ سينمائي — تاكل عقله (ألوان الكتاب، مسرّع، وقفة انطفاء بعد الخطاف)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(4.93), 3), MP(37.39)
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
  S(0.0, (0.0, "حركة وحدة", "c"), (1.24, "تاكل عقله..", "h"), shake=True,
    els=[CU("m", 0, 1.2, "love", "head"), *SHOCK(0.02, 540, 1100, ["🧠", "💥", "🫠"]),
         WA(330, 1.2, (1.2, "wink", "hips", dict(fx="nod"))),
         MA(760, 1.2, (1.2, "love", "head", dict(fx="jump")), flip=True)]),
  S(2.59, (2.59, "لا تسوينها", "c"), (3.7, "إلا إذا تبينه لك", "h"), flash=True,
    els=[WA(540, 2.59, (2.59, "angry", "stop", dict(fx="shake")), (3.7, "love", "heart", dict(fx="nod")))]),
  S(5.13, (5.13, "لما يكلمك عن شغله أو حلمه..", "c"), (7.64, "وش تسوين؟", "h"),
    els=[MA(330, 5.13, (5.13, "excited", "up"), (6.4, "happy", "point")),
         WA(760, 5.13, (5.13, "neutral", "idle", dict(gaze=(-2, 0))), (7.64, "think", "think")), E("💼", 140, 820, 5.4, 75)]),
  S(8.77, (9.62, "لا تعطينه نصايح", "c"), chap=("١", ""),
    els=[MA(330, 9.62, (9.62, "happy", "point"), (10.3, "bored", "cross", dict(fx="recoil"))),
         WA(760, 9.62, (9.62, "angry", "pointin"), (10.3, "angry", "fists")), E("🚫", 960, 820, 9.8, 75)]),
  S(11.37, (11.93, "اسأليه سؤال واحد:", "c"), (14.21, "«وإنت وش تحس؟»", "h"), chap=("٢", ""),
    els=[WA(330, 11.93, (11.93, "neutral", "count"), (14.21, "love", "chinup", dict(lean=4))),
         MA(760, 11.93, (11.93, "neutral", "idle", dict(flip=True)), (14.21, "shock", "chest", dict(fx="recoil")), (15.1, "shy", "chest"), flip=True)]),
  S(15.72, (16.46, "وسكتي..", "c"), (18.22, "وخليه يتكلم", "h"), chap=("٣", ""),
    els=[WA(330, 16.46, (16.46, "neutral", "shh"), (18.22, "love", "think")),
         MA(760, 16.46, (16.46, "think", "idle"), (18.22, "excited", "shrug", dict(fx="nod")), flip=True)]),
  S(19.26, (19.26, "بس.", "c"), flash=True, els=[WA(540, 19.26, (19.26, "cool", "nails", dict(fx="nod")))]),
  S(19.95, (19.95, "ليش؟", "c"), els=[MA(540, 19.95, (19.95, "confused", "shrug"))]),
  S(20.91, (20.91, "الرجال ما أحد يسأله عن إحساسه..", "c"), (22.62, "لا أمه ولا ربعه", "h"), leak=True,
    els=[MA(540, 20.91, (20.91, "sad", "hug"), (22.62, "down", "idle", dict(fx="shake")))]),
  S(24.48, (24.48, "واللي تسأله؟", "c"), (25.54, "قلبه يتعلق فيها..", "h"), (27.15, "ويخاف يخسرها", "s"),
    els=[WA(330, 24.48, (24.48, "smug", "chinup"), (25.54, "love", "idle")),
         MA(760, 24.48, (24.48, "shock", "idle"), (25.54, "love", "heart", dict(fx="jump", x=640)), (27.15, "worry", "reach"))]),
  PROD(28.57, "كيف تخلينه ما يقدر يستغني عنك؟", "في «سيكولوجية السيطرة»", 31.39, 33.49, "علّقي «سيطرة» بالتعليقات"),
]
