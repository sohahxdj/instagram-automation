# نوع ١٢ — ghira (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(5.24), 3), MP(34.66)
DUR = VDUR + GAP + 1.6   # hold the product card
OFF = (TP, GAP)
OFF_SFXD = 0.28   # quick switch-off sound                 # انطفاء الكاميرا + صوت الانطفاء بعد الخطاف
OFF_MUTE = False                # الموسيقى تكمل تحت الانطفاء
THEME = "book"
XF = 0.1
TXT = (255, 255, 255)
BGTINT = (20, 112, 122)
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
  S(0.0, (0.0, "الرجل اللي ما يغار عليك..", "c"), (1.8, "مو واثق.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "smug", "phone"), (0.35, "angry", "fists", dict(fx='shake')), fade=False),
         MA(760, 0.0, (0.0, "bored", "cross"), (0.35, "bored", "shrug"), flip=True, fade=False),
         *SHOCK(0.35, 540, 1150, ["😏", "🧊", "💥"], 18)]),
  S(3.06, (3.06, "هو بس مو خايف يخسرك.", "c"),
    els=[WA(330, 3.06, (3.06, "neutral", "idle"), (4.36, "think", "chinup")),
         MA(760, 3.06, (3.06, "neutral", "idle"), flip=True)]),
  S(5.74, (5.74, "تحاولين تغيّرينه بالتلميح والصور..", "c"), (8.37, "وهو بارد.", "h"),
    els=[WA(330, 5.74, (5.74, "neutral", "idle"), (8.37, "think", "chinup")),
         MA(760, 5.74, (5.74, "neutral", "idle"), flip=True),
         E("🧊", 930, 820, 5.890000000000001, 80)]),
  S(9.85, (9.85, "بعلم النفس:", "c"), (11.03, "الخوف من الخسارة أقوى من فرحة المكسب..", "h"),
    els=[WA(330, 9.85, (9.85, "neutral", "idle"), (11.03, "think", "chinup")),
         MA(760, 9.85, (9.85, "neutral", "idle"), flip=True)]),
  S(14.09, (14.09, "والغيرة تبدأ لما يحس إنك ممكن تروحين.", "c"),
    els=[WA(330, 14.09, (14.09, "neutral", "idle"), (15.39, "think", "chinup")),
         MA(760, 14.09, (14.09, "neutral", "idle"), flip=True)]),
  S(17.21, (17.21, "احفظي: لا تصنعين منافسة..", "c"), (20.25, "عيشي حياتك..", "h"),
    els=[WA(330, 17.21, (17.21, "neutral", "idle"), (20.25, "think", "chinup")),
         MA(760, 17.21, (17.21, "neutral", "idle"), flip=True)]),
  S(21.39, (21.39, "وخليه يلاحظ إن وقتك غالي.", "c"),
    els=[WA(330, 21.39, (21.39, "neutral", "idle"), (22.69, "think", "chinup")),
         MA(760, 21.39, (21.39, "neutral", "idle"), flip=True)]),
  S(23.98, (23.98, "وهذا بكتابي «سيكولوجية السيطرة»..", "c"), (26.46, "والخطوة الرابعة تخليه يغار بدون لعب.", "h"), zoom=0.02,
    els=[(T(24.03), "product", dict())]),
  S(29.14, (29.14, "الغيرة حب ولا تملّك؟", "c"), (31.06, "قوليها بالتعليقات..", "h"),
    els=[WA(540, 29.14, (29.14, "think", "think"), (31.06, "confused", "shrug"))]),
  S(32.34, (32.34, "وأرسليه لصديقتك.", "c"),
    els=[WA(540, 32.34, (32.34, "think", "think"), (33.64, "confused", "shrug"))]),
  PROD(33.66, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 33.66, 33.66, "الرابط بالبايو.. مثبت فوق"),
]
