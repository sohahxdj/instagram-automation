# نوع ١٢ سينمائي — لا تقولين له (ألوان الكتاب، مسرّع، وقفة انطفاء بعد الخطاف)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.6
TP, VDUR = round(MP(5.34), 3), MP(44.2)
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
  S(0.0, (0.0, "لا تقولين له", "c"), (1.6, "هالـ٣ جمل..", "h"), shake=True,
    els=[CU("w", 0, 1.3, "shock", "mouth"), *SHOCK(0.02, 540, 1150, ["🤐", "💔", "❌"]),
         WA(540, 1.3, (1.3, "angry", "count", dict(fx="shake")))]),
  S(3.54, (3.54, "لو تبينه يبقى", "h"), flash=True,
    els=[WA(330, 3.54, (3.54, "worry", "reach")), MA(760, 3.54, (3.54, "bored", "idle", dict(flip=False, x=880, d=1.2)), flip=True)]),
  S(5.77, (6.85, "«إنت ما تحبني»", "c"), (8.49, "تخليه يدافع.. مو يحب", "h"), chap=("١", ""),
    els=[WA(330, 6.85, (6.85, "cry", "pointin")), MA(760, 6.85, (6.85, "shock", "stop", dict(fx="recoil")), (8.49, "angry", "shrug", dict(fx="shake")), flip=True)]),
  S(11.15, (12.28, "«كلمني أول ما توصل»", "c"), (14.39, "تخليك مسؤولية.. مو شوق", "h"), chap=("٢", ""),
    els=[WA(330, 12.28, (12.28, "worry", "text")), MA(760, 12.28, (12.28, "bored", "ear"), (14.39, "angry", "head", dict(fx="shake")), flip=True)]),
  S(17.35, (18.41, "والأخطر:", "c"), (19.76, "«عادي، اللي تبيه»", "h"), chap=("٣", ""),
    els=[WA(330, 18.41, (18.41, "think", "idle"), (19.76, "down", "shrug")), MA(760, 18.41, (18.41, "neutral", "idle"), (19.76, "bored", "cross"), flip=True)]),
  S(22.11, (22.11, "ليش الثالثة؟", "c"), flash=True, els=[MA(540, 22.11, (22.11, "confused", "head"))]),
  S(23.57, (23.57, "الرجال يحب البنت اللي لها رأي..", "c"), (26.14, "ويمل من اللي ترضى بأي شي", "h"), leak=True,
    els=[WA(330, 23.57, (23.57, "cool", "point", dict(fx="nod"))), MA(760, 23.57, (23.57, "love", "heart", dict(fx="jump")), (26.14, "bored", "cross", dict(flip=False)), flip=True)]),
  S(28.23, (28.23, "وإنتي تحسبينها طيبة..", "c"), (30.07, "وهو يحسها ضعف", "h"),
    els=[WA(330, 28.23, (28.23, "happy", "heart"), (30.07, "hurt", "chest")), MA(760, 28.23, (28.23, "neutral", "idle"), (30.07, "bored", "shrug"), flip=True)]),
  S(32.0, (32.0, "بدالها وش تقولين؟", "c"), (33.67, "كتبتها لك جملة جملة", "s"),
    els=[H(32.0), WA(540, 32.0, (32.0, "think", "think"), (33.67, "wink", "pointup", dict(fx="jump")))]),
  PROD(35.84, "في كتابي", "«سيكولوجية السيطرة»", 36.3, 37.91, "علّقي «سيطرة» قبل ما تخسرينه"),
]
