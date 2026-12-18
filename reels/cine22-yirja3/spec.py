# نوع ١٢ — yirja3 (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(6.63), 3), MP(37.53)
DUR = VDUR + GAP + 1.6   # hold the product card
OFF = (TP, GAP)
OFF_SFXD = 0.28   # quick switch-off sound                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
XF = 0.1
TXT = (18, 16, 16)
BGTINT = (255, 214, 40)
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
  S(0.0, (0.0, "الرجل يرجع للي جرحته..", "c"), (2.38, "ويترك اللي ما زعلته يوم. ظلم؟ لا..", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "love", "heart"), (0.35, "cry", "cover", dict(fx='shake')), fade=False),
         MA(760, 0.0, (0.0, "bored", "cross"), (0.35, "bored", "idle", dict(x=1000, d=0.5)), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["💔", "🚪", "💥"], 18)]),
  S(5.88, (5.88, "هذا عقله.", "c"),
    els=[WA(540, 5.88, (5.88, "think", "think"), (7.18, "confused", "shrug"))]),
  S(7.06, (7.06, "دايم متوفرة", "c"), (8.34, "نفس الحنان كل يوم..", "h"),
    els=[WA(330, 7.06, (7.06, "neutral", "idle"), (8.34, "think", "chinup")),
         MA(760, 7.06, (7.06, "neutral", "idle"), flip=True)]),
  S(10.26, (10.26, "وهو يفكر بوحدة ما يضمنها.", "c"),
    els=[WA(330, 10.26, (10.26, "neutral", "idle"), (11.56, "think", "chinup")),
         MA(760, 10.26, (10.26, "neutral", "idle"), flip=True)]),
  S(12.8, (12.8, "بعلم النفس اسمها «المكافأة المتقطعة»:", "c"), (16.32, "اللي ما تضمنينه يشد المخ أكثر.", "h"),
    els=[WA(330, 12.8, (12.8, "neutral", "idle"), (16.32, "think", "chinup")),
         MA(760, 12.8, (12.8, "neutral", "idle"), flip=True)]),
  S(19.05, (19.05, "احفظي: غيّري وقت ردك..", "c"), (21.33, "خلي لك يوم ما تكونين فيه موجودة..", "h"),
    els=[WA(330, 19.05, (19.05, "neutral", "idle"), (21.33, "think", "chinup")),
         MA(760, 19.05, (19.05, "neutral", "idle"), flip=True),
         E("😐", 930, 820, 19.2, 80)]),
  S(23.51, (23.51, "ولا تعطين نفس الاهتمام كل مرة.", "c"),
    els=[WA(330, 23.51, (23.51, "neutral", "idle"), (24.81, "think", "chinup")),
         MA(760, 23.51, (23.51, "neutral", "idle"), flip=True),
         E("😐", 930, 820, 23.66, 80)]),
  S(25.91, (25.91, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (28.35, "والقاعدة الرابعة تخليه يركض وراك.", "h"), zoom=0.02,
    els=[(T(25.96), "product", dict())]),
  S(31.47, (31.47, "لعبة ولا ذكاء؟", "c"), (32.87, "قوليها بالتعليقات..", "h"),
    els=[WA(540, 31.47, (31.47, "think", "think"), (32.87, "confused", "shrug"))]),
  S(34.35, (34.35, "وأرسليه للي دايم موجودة.", "c"),
    els=[WA(540, 34.35, (34.35, "think", "think"), (35.65, "confused", "shrug"))]),
  PROD(36.47, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 36.47, 36.47, "الرابط بالبايو.. مثبت فوق"),
]
