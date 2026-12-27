# نوع ١٢ — ahibbak-awwal (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(4.51), 3), MP(31.46)
DUR = VDUR + GAP + 1.6   # hold the product card
OFF = (TP, GAP)
OFF_SFXD = 0.28   # quick switch-off sound                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
XF = 0.1
TXT = (255, 255, 255)
BGTINT = (66, 62, 70)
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
  S(0.0, (0.0, "اللي تقول «أحبك» أول..", "c"), (1.48, "غالباً هي اللي تخسر. قاسية؟", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "love", "heart"), (0.35, "shock", "facepalm", dict(fx='shake')), fade=False),
         MA(760, 0.0, (0.0, "bored", "phone"), (0.35, "bored", "shrug", dict(fx='recoil')), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["❤️", "😶", "💥"], 18)]),
  S(3.62, (3.62, "بس صحيحة.", "c"),
    els=[WA(540, 3.62, (3.62, "think", "think"), (4.92, "confused", "shrug"))]),
  S(4.72, (4.72, "تعترفين وترسلين رسايل طويلة..", "c"), (7.03, "وهو يرد بإيموجي.", "h"),
    els=[WA(330, 4.72, (4.72, "neutral", "idle"), (7.03, "think", "chinup")),
         MA(760, 4.72, (4.72, "neutral", "idle"), flip=True),
         E("💬", 930, 820, 4.87, 80)]),
  S(8.73, (8.73, "«مبدأ الندرة» بعلم النفس:", "c"), (10.65, "اللي يجي بسهولة..", "h"),
    els=[WA(330, 8.73, (8.73, "neutral", "idle"), (10.65, "think", "chinup")),
         MA(760, 8.73, (8.73, "neutral", "idle"), flip=True)]),
  S(11.91, (11.91, "قيمته تنزل.", "c"),
    els=[WA(330, 11.91, (11.91, "neutral", "idle"), (13.21, "think", "chinup")),
         MA(760, 11.91, (11.91, "neutral", "idle"), flip=True)]),
  S(13.29, (13.29, "احفظي: خلي كلامك أقل من مشاعرك..", "c"), (16.21, "خليه هو يسأل..", "h"),
    els=[WA(330, 13.29, (13.29, "happy", "idle"), (16.21, "worry", "phone")),
         MA(760, 13.29, (13.29, "happy", "phone"), (16.21, "bored", "ear"), flip=True)]),
  S(17.49, (17.49, "وإذا قالها", "c"), (18.55, "ردي بابتسامة مو بقصيدة.", "h"),
    els=[WA(330, 17.49, (17.49, "happy", "idle"), (18.55, "worry", "phone")),
         MA(760, 17.49, (17.49, "happy", "phone"), (18.55, "bored", "ear"), flip=True)]),
  S(20.89, (20.89, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (23.36, "والخطوة الرابعة تخليه هو اللي يعترف.", "h"), zoom=0.02,
    els=[(T(20.94), "product", dict())]),
  S(26.1, (26.1, "قلتيها أول ولا هو؟", "c"), (27.84, "اكتبي «أنا» أو «هو»..", "h"),
    els=[WA(540, 26.1, (26.1, "think", "think"), (27.84, "confused", "shrug"))]),
  S(29.14, (29.14, "وأرسليه لصديقتك.", "c"),
    els=[WA(540, 29.14, (29.14, "think", "think"), (30.44, "confused", "shrug"))]),
  PROD(30.4, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 30.4, 30.4, "الرابط بالبايو.. مثبت فوق"),
]
