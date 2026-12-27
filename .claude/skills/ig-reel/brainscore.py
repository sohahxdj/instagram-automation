#!/usr/bin/env python3
"""
brainscore.py - "how will the brain react" pre-flight for a Reel script or a
carousel, in the style of the viral "green spreads / red gets swiped" cards.

What this is: a transparent TEXT heuristic. Six channels named after the brain
systems a viewer uses (vision, hearing, language, attention, memory, emotion),
each scored 0-100 from measurable properties of the copy, plus a per-beat
retention curve and a predicted viral score.

What this is NOT: a brain scan or fMRI model. Nothing here measures a brain.
Real brain-response models need the rendered video and a GPU. Treat the number
as a checklist with a dial, and recalibrate it against the account's real
retention graphs (ig-audit) whenever insights are available.

Usage
  python3 brainscore.py script.txt                 # reel: one spoken line per line
  python3 brainscore.py slides.txt --carousel      # carousel: slides separated by a blank line
  python3 brainscore.py script.txt --png card.png  # also render the brand card
  python3 brainscore.py script.txt --json
"""
import argparse, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hookscore as hs  # noqa: E402

FONTS = os.path.abspath(os.path.join(HERE, "..", "..", "..", "studio", "fonts"))
WPS = 2.2                     # Arabic speech rate used by beats.py
AR_DIGITS = "٠١٢٣٤٥٦٧٨٩"

LOOP = ("؟", "?", "ليش", "ليه", "وش", "شنو", "كيف", "السبب", "السر", "الحل", "لأن", "لان", "بس",
        "انتظري", "آخر", "خطوة", "الحقيقة", "تخيلي", "اللي", "إذا")
EMO = {"تحبني", "حب", "يحبك", "غيرة", "يغار", "خيانة", "خذلان", "وجع", "ألم", "زعل", "الزعل", "زعلك", "يبعد",
       "يختفي", "يرجع", "يرجّعه", "يتركك", "ينساك", "قيمتك", "كرامتك", "مضمونة", "تنتظرينه", "وحشتيني", "تفرحين",
       "حزينة", "يخاف", "تندمين", "قلبك", "روحي", "أبد", "غياب", "الغياب", "يكسر", "تخسرينه", "بارد", "يتجاهلك", "دموع", "دموعه", "يبكي", "مكسور", "ثقتك", "يكذب", "تمثيل", "ندم"}
GULF = {"وش", "مو", "شي", "هالسؤال", "عنده", "تبين", "يبي", "زين", "واجد", "حيل", "ترى", "يعني", "عشان", "ليش",
        "بيرجع", "خلّيه", "خليه", "هلا", "ياخذ", "تسوين", "تردين", "تلاحقينه", "تلمّحين", "ترجعين", "دايم"}
SENSORY = {"رسالة", "رسايل", "ستوري", "ستوريات", "أغنية", "اقتباس", "صورة", "جوال", "الجوال", "ثواني", "دقيقة",
           "باب", "الباب", "عيونه", "صوته", "صح", "❌", "✅", "يشوف", "يشوفها", "تشوفين", "«هلا»", "هلا"}


def words(t):
    return hs.WORD_RE.findall(t)


def norm(w):
    w = hs.ar_norm(w).strip("«».,،؟?!:")
    return w[2:] if w.startswith("ال") and len(w) > 4 else w   # match lexicon without the article


def has_num(t):
    return bool(re.search(r"[0-9" + AR_DIGITS + "]", t)) or any(norm(w) in hs.AR_NUMBERS for w in words(t))


def clamp(x):
    return max(0, min(100, round(x)))


def load(path, carousel):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    raw = raw.replace("\r", "")
    if carousel:
        beats = [b.strip() for b in re.split(r"\n\s*\n", raw) if b.strip()]
    else:
        beats = [l.strip() for l in raw.split("\n") if l.strip()]
    return beats


def beat_features(b):
    w = words(b)
    n = len(w) or 1
    nw = [norm(x) for x in w]
    return dict(
        n=n,
        loop=any(k in b for k in LOOP),
        num=has_num(b),
        you=hs.ar_addresses_her(w),
        emo=sum(x in EMO for x in nw),
        stakes=sum(x in hs.AR_STAKES for x in nw),
        gulf=sum(x in GULF for x in nw),
        sens=sum(x in SENSORY or x in b for x in SENSORY if x in b) and 1 or 0,
        cta="سيطرة" in b,
    )


def retention(beats, F, carousel, hook=60):
    """Start at 100. Every beat bleeds viewers; hooks, loops, numbers, address and
    stakes slow the bleed, long or flat beats speed it up."""
    pts, cur, t = [], 100.0, 0.0
    for i, (b, f) in enumerate(zip(beats, F)):
        pts.append((t, cur))
        dur = f["n"] / WPS
        t += 2.6 if carousel else dur
        if carousel:
            loss = (62 - 0.38 * hook) if i == 0 else 9     # cover -> slide 2: most people never swipe
            loss += max(0, f["n"] - 22) * 0.35             # wall of text
        else:
            loss = (50 - 0.36 * hook) if i == 0 else 1.6 * dur   # the 3-second cliff, then ~1.6%/s
            loss += max(0, f["n"] - 12) * 0.5               # sentence too long to land
        loss -= 2.5 * f["loop"] + 2.0 * f["num"] + 1.5 * f["you"] + 1.2 * min(f["emo"] + f["stakes"], 3)
        loss = max(1.0, loss) if i else max(8.0, loss)
        if f["cta"]:
            loss += 4                                       # people leave at the ask
        cur = max(5.0, cur - loss)
    pts.append((t, cur))
    return pts


def score(beats, carousel=False):
    F = [beat_features(b) for b in beats]
    allw = [w for b in beats for w in words(b)]
    N = len(allw) or 1
    hook_text = beats[0].replace("\n", " ")
    if not carousel and len(words(hook_text)) < 7 and len(beats) > 1:   # spoken hook = first ~3 seconds
        hook_text += " " + beats[1]
    _, hook, verdict, flags = hs.run(hook_text)

    lens = [f["n"] for f in F]
    short_ratio = sum(l <= (22 if carousel else 12) for l in lens) / len(lens)
    sens_ratio = sum(f["sens"] or f["num"] for f in F) / len(F)
    vision = 30 + 30 * short_ratio + 30 * sens_ratio - (8 if max(lens) > (40 if carousel else 18) else 0)

    if carousel:
        rhythm = 35 + 30 * short_ratio + 25 * (sum(f["loop"] for f in F) / len(F))
    else:
        var = statistics.pstdev(lens) if len(lens) > 1 else 0
        secs = N / WPS
        pace_ok = 1 if 15 <= secs <= 60 else 0.6
        rhythm = (35 + min(var, 6) * 4 + 15 * (sum("؟" in b for b in beats) > 0)) * pace_ok + 10
    hearing = rhythm

    avg_len = statistics.mean(len(norm(w)) for w in allw) if allw else 5
    you_ratio = sum(f["you"] for f in F) / len(F)
    gulf_ratio = min(1, sum(f["gulf"] for f in F) / max(3, len(F)))
    language = 35 + 25 * you_ratio + 20 * gulf_ratio + (10 if avg_len <= 5.2 else 0)

    loop_ratio = sum(f["loop"] for f in F) / len(F)
    attention = 0.65 * hook + 30 * loop_ratio - 10 * len(flags)

    first, last = set(map(norm, words(beats[0]))), set(map(norm, words(beats[-1])))
    echo = len({w for w in first & last if len(w) > 2}) > 0
    listy = sum(bool(re.match(r"^[!❌✅]?\s*[0-9" + AR_DIGITS + "]+[.)]", b)) or "❌" in b for b in beats)
    memory = 30 + 25 * min(listy, 3) / 3 + 15 * echo + 15 * any(f["num"] for f in F) + 10 * ("❌" in "".join(beats))

    emo_density = (sum(f["emo"] + f["stakes"] for f in F)) / N
    emotion = 25 + min(emo_density, 0.30) / 0.30 * 60 + 10 * (F[0]["emo"] + F[0]["stakes"] > 0)

    ch = dict(vision=clamp(vision), hearing=clamp(hearing), language=clamp(language),
              attention=clamp(attention), memory=clamp(memory), emotion=clamp(emotion))
    curve = retention(beats, F, carousel, hook)
    end = curve[-1][1]
    viral = (0.28 * ch["attention"] + 0.18 * ch["emotion"] + 0.14 * ch["memory"] + 0.12 * ch["language"]
             + 0.08 * ch["vision"] + 0.05 * ch["hearing"] + 0.15 * min(100, end * 2.2))
    viral = clamp(viral)
    band = "ينتشر" if viral >= 85 else ("منيح، يحتاج شدّ" if viral >= 70 else "بيقلبوه")
    weak = sorted(ch, key=ch.get)[:2]
    return dict(hook=dict(text=hook_text, score=round(hook), verdict=verdict, flags=flags),
                channels=ch, curve=[(round(t, 1), round(r)) for t, r in curve],
                viral=viral, band=band, weakest=weak, carousel=carousel, beats=beats)


AR_NAME = dict(vision="البصر", hearing="السمع", language="اللغة", attention="الانتباه",
               memory="الذاكرة", emotion="العاطفة")
FIX = dict(
    vision="قصّري الأسطر وحطي شي ينشاف: رقم، رسالة، ستوري، ❌/✅.",
    hearing="نوّعي طول الجمل وحطي سؤال واحد على الأقل بالنص.",
    language="كلميها هي (إنتِ / ـك) وباللهجة، وكلمات أقصر.",
    attention="الخطاف أضعف شي: حطي المكسب أو الخسارة بأول ٣ كلمات، وافتحي سؤال ما ينجاوب إلا بالآخر.",
    memory="رقّمي النقاط، كرري كلمة الخطاف بالخاتمة، وحطي قاعدة وحدة تنحفظ.",
    emotion="قرّبيها من وجعها: غياب، زعل، قيمتك، خوف تخسره.",
)


def report(r):
    out = []
    kind = "كاروسيل" if r["carousel"] else "ريل"
    out.append(f"🧠 تحليل الدماغ ({kind})  ·  VIRAL SCORE: {r['viral']}/100  →  {r['band']}")
    out.append(f"الخطاف: «{r['hook']['text']}»  {r['hook']['score']}/100 {r['hook']['verdict']}")
    for k, v in r["channels"].items():
        out.append(f"  {AR_NAME[k]:<8} {'█' * (v // 5):<20} {v}%")
    unit = "شريحة" if r["carousel"] else "ث"
    if r["carousel"]:
        out.append("  نسبة اللي يكمّلون: " + "  ".join(f"{i+1}:{p}%" for i, (_, p) in enumerate(r["curve"][:-1])))
    else:
        out.append("  منحنى البقاء: " + "  ".join(f"{t}{unit}:{p}%" for t, p in r["curve"]))
    for k in r["weakest"]:
        out.append(f"  ⚠️ {AR_NAME[k]}: {FIX[k]}")
    return "\n".join(out)


def card(r, path):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    W, H = 1080, 1350
    BLACK, RED, PUNCH, WHITE, GREEN, AMBER = (8, 4, 5), (168, 6, 18), (232, 36, 46), (255, 255, 255), (60, 200, 120), (235, 170, 60)

    def F(s, w="Bold"):
        f = ImageFont.truetype(os.path.join(FONTS, "NotoSansArabic.ttf"), s)
        try:
            f.set_variation_by_name(w)
        except Exception:
            pass
        return f

    im = Image.new("RGB", (W, H), BLACK)
    glow = Image.new("RGB", (W, H), BLACK)
    ImageDraw.Draw(glow).ellipse((90, 160, 990, 1060), fill=(95, 6, 14))
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(220)), 1.0)
    d = ImageDraw.Draw(im)
    col = lambda v: GREEN if v >= 85 else (AMBER if v >= 70 else PUNCH)

    d.text((W / 2, 95), "تحليل تفاعل الدماغ", font=F(64, "ExtraBold"), fill=WHITE, anchor="mm")
    hook = r["hook"]["text"]
    hook = hook if len(hook) <= 42 else hook[:40] + "…"
    d.text((W / 2, 175), f"«{hook}»", font=F(34, "Medium"), fill=(220, 200, 200), anchor="mm")

    # channel tiles: 3 x 2
    tw, th, gx, gy, x0, y0 = 300, 175, 30, 30, 75, 240
    keys = ["attention", "emotion", "memory", "language", "vision", "hearing"]
    for i, k in enumerate(keys):
        cx = x0 + (2 - i % 3) * (tw + gx)
        cy = y0 + (i // 3) * (th + gy)
        v = r["channels"][k]
        d.rounded_rectangle((cx, cy, cx + tw, cy + th), 22, outline=col(v), width=3, fill=(25, 10, 12))
        d.text((cx + tw / 2, cy + 55), AR_NAME[k], font=F(40, "Bold"), fill=WHITE, anchor="mm")
        d.text((cx + tw / 2, cy + 120), f"{v}%", font=F(58, "ExtraBold"), fill=col(v), anchor="mm")

    # retention curve
    pts = r["curve"][:-1] if r["carousel"] else r["curve"]   # carousel: one point per slide
    gx0, gx1, gy0, gy1 = 110, 970, 720, 930
    d.text((W / 2, 665), "وين بيكمّلون ووين بيقلبون", font=F(38, "Bold"), fill=WHITE, anchor="mm")
    T = pts[-1][0] or 1
    xy = [(gx1 - (t / T) * (gx1 - gx0), gy1 - (p / 100) * (gy1 - gy0)) for t, p in pts]   # RTL: time runs right->left
    d.polygon(xy + [(xy[-1][0], gy1), (xy[0][0], gy1)], fill=(60, 12, 16))
    for a, b in zip(xy, xy[1:]):
        d.line((a, b), fill=PUNCH, width=6)
    step = max(1, len(pts) // 6)
    idx = list(range(0, len(pts) - 1, step))[:6] + [len(pts) - 1]
    for i in idx:
        (x, y), (t, p) = xy[i], pts[i]
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=WHITE)
        lab = f"{i+1}" if r["carousel"] else f"0:{int(t):02d}"
        d.text((x, gy1 + 28), lab, font=F(26, "Medium"), fill=(200, 180, 180), anchor="mm")
        d.text((x, y - 30), f"{p}%", font=F(28, "Bold"), fill=col(p + 15), anchor="mm")

    # viral score box
    v = r["viral"]
    d.rounded_rectangle((290, 990, 790, 1215), 26, outline=col(v), width=4, fill=(25, 10, 12))
    d.text((540, 1025), "VIRAL SCORE", font=F(28, "Bold"), fill=(200, 180, 180), anchor="mm")
    d.text((540, 1095), f"{v}/100", font=F(72, "ExtraBold"), fill=col(v), anchor="mm")
    d.text((540, 1170), r["band"], font=F(40, "Bold"), fill=col(v), anchor="mm")
    d.text((W / 2, 1258), "فوق 85 ينتشر  ·  70-84 منيح  ·  تحت 70 بيقلبوه", font=F(28, "Medium"), fill=(200, 180, 180), anchor="mm")
    d.text((W / 2, 1305), "تقدير من النص، مو قياس دماغ حقيقي", font=F(22, "Regular"), fill=(130, 110, 110), anchor="mm")
    im.save(path, quality=92)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--carousel", action="store_true")
    ap.add_argument("--png")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = score(load(a.file, a.carousel), a.carousel)
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else report(r))
    if a.png:
        card(r, a.png)


if __name__ == "__main__":
    main()
