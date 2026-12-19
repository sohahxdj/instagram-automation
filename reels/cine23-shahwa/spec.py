# نوع ١٢ — shahwa (توليد تلقائي من auto_spec.py)
import json, os
from tighten import remap
_B = json.load(open(os.environ["VID"] + "/bps.json"))      # سكتات أقصر + سرعة ١.٠٦ ؛ التوقيتات تحت على الصوت الخام
def MP(t): return remap(_B, t)
GAP = 0.28
TP, VDUR = round(MP(6.49), 3), MP(62.61)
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
  S(0.0, (0.0, "الرجل اللي يبيك شهوة..", "c"), (1.82, "هو أكثر واحد يتعب ويصرف ويلاحقك بكل مكان.", "h"), shake=True,
    els=[WA(330, 0.0, (0.0, "shock", "head", dict(fx='jump')), fade=False),
         MA(760, 0.0, (0.0, "smug", "shrug", dict(fx='recoil')), flip=True, fade=False),
         *SHOCK(0.0, 540, 1150, ["🔥", "😳", "💔"], 18)]),
  S(6.72, (6.72, "تعالي أقول لك الفرق الصادم بينه", "c"), (9.0, "وبين الرجل اللي يحبك حب حقيقي.", "h"),
    els=[AC('w', 540, 6.72, [(6.72, "smug", "shh"), (9.0, "wink", "pointup", dict(fx='nod'))], s=1.05, y=1820),
         (T(8.92), "vs", {'bad': 'يبيك شهوة', 'good': 'يحبك صدق', 'x': 540, 'y': 1050})]),
  S(11.56, (11.56, "اللي يبيك شهوة يمدح شكلك أكثر من عقلك..", "c"), (14.54, "ودايم يطلب منك صور.", "h"),
    els=[AC('w', 330, 11.56, [(11.56, "shy", "chinup"), (14.54, "shock", "cover", dict(fx='recoil'))], s=1.22, y=1480),
         AC('m', 760, 11.56, [(11.56, "love", "heart", dict(fx='jump')), (14.54, "smug", "phone")], s=1.22, y=1480, flip=True),
         E("😍", 760, 780, 11.76, 90),
         E("📸", 330, 780, 14.56, 90)]),
  S(16.22, (16.22, "ما يحب السوالف العميقة..", "c"), (18.16, "يدخل العلاقة بسرعة وباندفاع.", "h"),
    els=[AC('w', 330, 16.22, [(16.22, "bored", "ear"), (18.16, "confused", "shrug")], s=1.22, y=1720),
         AC('m', 760, 16.22, [(16.22, "bored", "phone"), (18.16, "excited", "reach", dict(fx='jump'))], s=1.22, y=1720, flip=True),
         (T(18.12), "word", {'txt': 'بسرعة وباندفاع!', 'x': 540, 'y': 960, 'rot': -5})]),
  S(20.68, (20.68, "ويقول كلام كبير من بدري:", "c"), (22.58, "«أحبك، ما أقدر بدونك»..", "h"),
    els=[CU("m", 20.68, 25.08, "love", "heart", x=540),
         (T(22.58), "word", {'txt': '«أحبك»', 'style': 'ruqaa', 'size': 140, 'x': 540, 'y': 830, 'slam': False, 'rot': -6})]),
  S(24.75, (24.75, "ويبي القرب من البداية.", "c"),
    els=[AC('w', 330, 24.75, [(24.75, "worry", "stop", dict(fx='shake'))], s=1.22, y=1480),
         AC('m', 760, 24.75, [(24.75, "love", "hug", dict(x=560, d=0.6))], s=1.22, y=1480, flip=True),
         E("🚩", 880, 800, 25.15, 90),
         E("🚩", 200, 840, 25.45, 90)]),
  S(26.69, (26.69, "وإنتي معه دايم توتر وقلق..", "c"), (29.37, "وتحسين إنك لازم تتعبين عشان تحافظين عليه.", "h"),
    els=[AC('w', 250, 26.69, [(26.69, "worry", "head"), (29.37, "cry", "wipe")], s=1.05, y=1820),
         (T(26.99), "gauge", {'x': 730, 'y': 1150, 'a': 0.15, 'b': 0.95, 'txt': 'توتر وقلق'})]),
  S(32.49, (32.49, "أما اللي يحبك بصدق..", "c"), (33.97, "يهتم فيك إنتي كشخص.", "h"),
    els=[AC('w', 330, 32.49, [(32.49, "happy", "heart"), (33.97, "love", "chinup")], s=1.22, y=1720),
         AC('m', 760, 32.49, [(32.49, "love", "flower"), (33.97, "happy", "chest", dict(fx='nod'))], s=1.22, y=1720, flip=True),
         (T(33.99), "word", {'txt': 'بصدق', 'style': 'ruqaa', 'size': 190, 'x': 540, 'y': 980, 'slam': False, 'rot': -4})]),
  S(35.87, (35.87, "يسأل عن طفولتك وأفكارك..", "c"), (37.97, "ويتذكر أبسط تفاصيلك.", "h"),
    els=[AC('w', 330, 35.87, [(35.87, "happy", "count"), (37.97, "laugh", "bag")], s=1.22, y=1480),
         AC('m', 760, 35.87, [(35.87, "think", "ear"), (37.97, "love", "chinup")], s=1.22, y=1480, flip=True),
         E("🧸", 540, 800, 36.17, 90),
         E("💭", 880, 780, 37.97, 90)]),
  S(40.13, (40.13, "يحب سوالفك حتى لو عادية..", "c"), (42.37, "ودايم يشوفك جزء من مستقبله.", "h"),
    els=[AC('w', 330, 40.13, [(40.13, "laugh", "cup"), (42.37, "love", "heart", dict(fx='jump'))], s=1.22, y=1480),
         AC('m', 760, 40.13, [(40.13, "laugh", "idle"), (42.37, "love", "ring", dict(fx='nod'))], s=1.22, y=1480, flip=True),
         E("💍", 540, 820, 42.43, 90)]),
  S(44.73, (44.73, "الحب الحقيقي يبان في استمراره واحترامه..", "c"), (47.79, "والشهوة تبان في الاستعجال والضغط.", "h"),
    els=[AC('w', 540, 44.73, [(44.73, "think", "think"), (47.79, "cool", "hips", dict(fx='nod'))], s=1.0, y=1820),
         (T(45.03), "checks", {'items': [[True, 'استمرار واحترام'], [False, 'استعجال وضغط']], 'x': 480, 'y': 880})]),
  S(50.85, (50.85, "اسألي نفسك:", "c"), (51.91, "لو رفضتي له طلب..", "h"),
    els=[AC('w', 540, 50.85, [(50.85, "think", "think"), (51.91, "smug", "pointup")], s=1.22, y=1480),
         E("❓", 860, 780, 51.15, 90),
         E("❓", 220, 820, 51.95, 90)]),
  S(53.35, (53.35, "بيحترمك ولا بيعاقبك بالصمت؟", "c"),
    els=[AC('w', 330, 53.35, [(53.35, "hurt", "chest")], s=1.22, y=1720),
         AC('m', 760, 53.35, [(53.35, "angry", "cross", dict(fx='recoil'))], s=1.22, y=1720, flip=True),
         (T(53.75), "word", {'txt': 'عقاب بالصمت', 'style': 'dark', 'x': 540, 'y': 970, 'rot': 4}),
         E("🤐", 880, 1000, 53.95, 90)]),
  S(55.91, (55.91, "تبين تفهمين أعماق الرجال؟", "c"), (57.89, "كتابي «سيكولوجية السيطرة» يكشف لك كل الأسرار.", "h"), zoom=0.02,
    els=[(T(55.959999999999994), "product", dict())]),
  PROD(61.61, "كتاب «سيكولوجية السيطرة»", "ضمن باقة «الهالة المسيطرة»", 61.61, 61.61, "الرابط بالبايو.. مثبت فوق"),
]
