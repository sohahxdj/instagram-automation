# نوع ١٢ — yitrok (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(4.37), 3), MP(33.73)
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
  S(0.0, (0.0, "ليش الرجل يترك اللي تهتم فيه..", "c"), (2.42, "ويركض ورا اللي ما تعطيه وجه؟", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "excited", "wave"), (0.35, "shock", "head", dict(fx='jump')), fade=False),
         MA(760, 0.0, (0.0, "bored", "phone"), (0.35, "love", "phone"), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["📱", "💔", "👀"], 18)]),
  S(4.64, (4.64, "ترسلين وتسألين وتنتظرين..", "c"), (7.76, "والثانية ما ترد إلا بعد ساعات.", "h"),
    els=[WA(330, 4.64, (4.64, "neutral", "idle"), (7.76, "think", "chinup")),
         MA(760, 4.64, (4.64, "neutral", "idle"), flip=True),
         E("💬", 930, 820, 4.79, 80)]),
  S(10.5, (10.5, "المخ يحب التحدي:", "c"), (12.24, "اللي يبي له جهد..", "h"),
    els=[WA(330, 10.5, (10.5, "neutral", "idle"), (12.24, "think", "chinup")),
         MA(760, 10.5, (10.5, "neutral", "idle"), flip=True)]),
  S(13.59, (13.59, "يفرز معه دوبامين أكثر.", "c"),
    els=[WA(330, 13.59, (13.59, "neutral", "idle"), (14.89, "think", "chinup")),
         MA(760, 13.59, (13.59, "neutral", "idle"), flip=True)]),
  S(15.73, (15.73, "احفظي: اهتمي بنفسك قدامه..", "c"), (18.69, "خلي ردك أبطأ منه..", "h"),
    els=[WA(330, 15.73, (15.73, "neutral", "idle"), (18.69, "think", "chinup")),
         MA(760, 15.73, (15.73, "neutral", "idle"), flip=True)]),
  S(20.67, (20.67, "ولا تسألين سؤالين ورا بعض.", "c"),
    els=[WA(330, 20.67, (20.67, "neutral", "idle"), (21.97, "think", "chinup")),
         MA(760, 20.67, (20.67, "neutral", "idle"), flip=True)]),
  S(23.05, (23.05, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (25.61, "والخطوة الرابعة تخليك إنتي التحدي.", "h"), zoom=0.02,
    els=[(T(23.1), "product", dict())]),
  S(28.29, (28.29, "صار معك كذا؟", "c"), (29.53, "اكتبي «صار»..", "h"),
    els=[WA(540, 28.29, (28.29, "think", "think"), (29.53, "confused", "shrug"))]),
  S(30.47, (30.47, "وأرسليه للي تهتم زيادة.", "c"),
    els=[WA(540, 30.47, (30.47, "think", "think"), (31.77, "confused", "shrug"))]),
  PROD(32.61, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 32.61, 32.61, "الرابط بالبايو.. مثبت فوق"),
]
