# مشاهد درامية — أول ٩٠ ثانية (صوت ٣)
VDUR = 53.9
FREEZE = (3.01, 0.8)
PH = [(0.00, "دراسات علم النفس والسلوك تقول", "علم النفس"), (3.20, "إن أول تسعين ثانية في أي خلاف أو توتر", "تسعين ثانية"),
      (5.62, "تحدد بنسبة كبيرة إذا العلاقة بتكمل باحترام", "باحترام"), (9.49, "ولا بتتحول لحرب أعصاب", "حرب"), (11.30, "تخيلي، في دقيقة ونص بس", "دقيقة ونص"),
      (13.38, "إما يهدي الجو ويسمعك", "يهدي"), (15.12, "أو يقلبها هجوم ودفاع ويجرحك", "هجوم ويجرحك"), (17.63, "ليش يصير كذا؟", "ليش"),
      (18.73, "لأن وقت التوتر يشتغل جزء في الدماغ اسمه اللوزة الدماغية", "اللوزة الدماغية"), (23.90, "اللي يرفع حالة الطوارئ", "الطوارئ"),
      (25.81, "فإذا دخلتِ بعصبية أو هو دخل بعناد", "بعصبية بعناد"), (28.53, "العقل المنطقي يطفي", "يطفي"), (30.68, "والحل مو إنك تكتمين وتنفجرين بعدين", "تكتمين وتنفجرين"),
      (33.58, "ولا إنك ترفعين صوتك", "صوتك"), (35.19, "الحل إنك تضبطين أول تسعين ثانية", "تضبطين"), (37.80, "بكلمة هادية ومباشرة توقف التصعيد", "هادية"),
      (40.62, "وتخليه يواجه النقطة بوضوح", "بوضوح"), (42.83, "كيف تتحكمين في أول تسعين ثانية وتقلبين النقاش لصالحك", "لصالحك"),
      (47.50, "شرحتها في باقة سيكولوجية السيطرة", "سيكولوجية"), (50.31, "علقي بكلمة سيطرة توصلك التفاصيل بالخاص", "سيطرة")]
def F(k, pose, x, **kw): return dict(k=k, pose=pose, x=x, **kw)
SCENES = [
  dict(t=0.0, set="pink", props=[("faces", {})], zoom=0.06),
  dict(t=3.20, set="violet", figs=[F("w", "cross", 330), F("m", "cross", 750, flip=1)], props=[("label", dict(txt="٩٠ ثانية", x=540, y=430, col=(236, 90, 90), t=3.6))], hit=1),
  dict(t=5.62, set="amber", figs=[F("m", "hold", 430), F("w", "stand", 680)], props=[("heart", dict(x=555, y=560, s=0.45, t=7.0))]),
  dict(t=9.49, set="wine", figs=[F("w", "point", 330), F("m", "point", 750, flip=1)], props=[("firework", dict(x=540, y=520, t=9.7))], hit=1),
  dict(t=11.30, set="moon", figs=[F("w", "stand", 450)], props=[("moon", dict(x=820, y=420))]),
  dict(t=13.38, set="amber", figs=[F("m", "stand", 400), F("w", "reach", 700, flip=1)], props=[("window", dict(x=540, y=440, n=2, figs=False))]),
  dict(t=15.12, set="rain", figs=[F("m", "point", 360), F("w", "sad", 740, flip=1)], props=[("rain", {}), ("speech", dict(txt="إنتِ دايم كذا!", x=380, y=640, t=15.4))], hit=1),
  dict(t=17.63, set="fog", figs=[F("w", "face", 540)]),
  dict(t=18.73, set="wine", props=[("brain", dict(y=560))], hit=1),
  dict(t=21.5, set="wine", props=[("brain", dict(y=560))], figs=[F("w", "stand", 540, s=0.8)]),
  dict(t=23.90, set="wine", figs=[F("w", "face", 540)], props=[("firework", dict(x=540, y=500))]),
  dict(t=25.81, set="split", figs=[F("w", "point", 300), F("m", "cross", 780, flip=1)]),
  dict(t=28.53, set="night", figs=[F("w", "cross", 330, out=29.8), F("m", "cross", 750, flip=1, out=29.8)], hit=1),
  dict(t=30.68, set="fog", figs=[F("w", "face", 540)], props=[("firework", dict(x=540, y=480, t=32.0))]),
  dict(t=33.58, set="violet", figs=[F("w", "point", 360), F("m", "sad", 740, flip=1)], props=[("speech", dict(txt="خلاص!!", x=380, y=640, t=33.8))]),
  dict(t=35.19, set="moon", figs=[F("w", "stand", 450)], props=[("moon", dict(x=820, y=420))]),
  dict(t=37.80, set="amber", figs=[F("w", "reach", 360), F("m", "stand", 740, flip=1)], props=[("speech", dict(txt="أبي أفهمك.. وش اللي ضايقك؟", x=420, y=640, t=38.3))]),
  dict(t=40.62, set="amber", figs=[F("m", "hold", 430), F("w", "stand", 680)], props=[("heart", dict(x=555, y=560, s=0.45, t=41.0))]),
  dict(t=42.83, set="wine", props=[("notes", dict(n=10))]),
  dict(t=47.50, set="wine", cy=560, props=[("product", dict(y=1180)), ("card", dict(title="طوارئ العلاقة", txt="بروتوكول ٩٠ ثانية", x=780, y=760, t=48.6))]),
  dict(t=50.31, set="wine", cy=560, props=[("product", dict(y=1150, t=50.1)), ("pill", dict(txt="علّقي «سيطرة»", y=1530, t=50.7))]),
]
DUR = VDUR + FREEZE[1]
