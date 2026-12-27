"""Auto-build a type-12 expressive spec from script.txt + voice_raw.wav (no ASR: proportional alignment snapped to pauses).
usage (from studio/): python3 auto_spec.py ../reels/<dir> '<cfg json>'
cfg: {"title":..., "cu":["m","shock","head"], "shock":["💥","🧊","❄️"], "topic":"❄️"}
Writes <dir>/spec.py (times on the RAW voice; header maps them through tighten bps)."""
import sys, re, json, subprocess
import numpy as np

D = sys.argv[1]; CFG = json.loads(sys.argv[2])
NUMS = "١٢٣٤٥٦٧٨٩"

# ---------------------------------------------------------------- voice activity
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{D}/voice_raw.wav", "-f", "s16le", "-ac", "1", "-ar", "24000", "-"],
                                 capture_output=True).stdout, np.int16) / 32768
w = 240; r = 20 * np.log10(np.sqrt(np.convolve(a ** 2, np.ones(w) / w, "same")[::w]) + 1e-9); v = r >= -42
DURR = len(a) / 24000
gaps = []; i = 0
while i < len(v):
    if not v[i]:
        j = i
        while j < len(v) and not v[j]: j += 1
        if j - i >= 8: gaps.append((i / 100, j / 100))
        i = j
    else: i += 1
vt = np.cumsum(v); V = vt[-1]

# ---------------------------------------------------------------- chunks
lines = [l.strip() for l in open(f"{D}/script.txt") if l.strip()]
PROT = {"؟": "\x01", ".": "\x02", "،": "\x03", "!": "\x04", ":": "\x05"}
def chunks_of(line):
    line = re.sub(r"«[^»]*»", lambda m: "".join(PROT.get(ch, ch) for ch in m.group(0)), line)
    parts = [p for p in re.findall(r"[^.؟:،!]+(?:\.\.|[.؟:،!])*", line)]
    out = []
    for p in parts:
        p = p.strip()
        if not p: continue
        if out and (len(p.split()) < 2 or len(out[-1].split()) < 2) and len((out[-1] + " " + p).split()) <= 7: out[-1] += " " + p
        else: out.append(p)
    res = []
    for p in out:
        ws = p.split()
        while len(ws) > 8: k = len(ws) // 2; res.append(" ".join(ws[:k])); ws = ws[k:]
        res.append(" ".join(ws))
    back = {v: k for k, v in PROT.items()}
    return ["".join(back.get(ch, ch) for ch in c).rstrip("،").strip() for c in res]
def weight(s): return len(re.sub(r"[^ء-ي٠-٩]", "", s)) + 3 * len(re.findall(r"[٠-٩]", s))
items = []   # (line_idx, chunk_text, num)
for li, l in enumerate(lines):
    num = None
    m = re.match(r"^([١-٩])\.\s*(.*)$", l)
    if m: num, l = m.group(1), m.group(2)
    for k, c in enumerate(chunks_of(l)): items.append([li, c, num if k == 0 else None, weight(c) + (3 if (num and k == 0) else 0)])
# exact word timings via forced alignment (falign.py)
from falign import align
toks = " ".join(lines).split(); WT = align(f"{D}/voice_raw.wav", toks); p = 0; LEAD = 0.04
cur_line = -1
for x in items:
    if x[0] != cur_line:
        cur_line = x[0]
        if x[2]: x.append(round(max(0, WT[p][0] - LEAD), 2)); p += 1; p += len(x[1].split()); continue
    x.append(round(max(0, WT[p][0] - LEAD), 2)); p += len(x[1].split())
assert p == len(toks), (p, len(toks))
items[0][4] = 0.0
# hook pause: gap right before first chunk of line 1
t1 = items[[x[0] for x in items].index(1)][4]
cand = sorted([g for g in gaps if abs((g[0] + g[1]) / 2 - t1) < 1.0 and g[1] - g[0] >= 0.1], key=lambda g: abs((g[0] + g[1]) / 2 - t1) - 0.5 * (g[1] - g[0]))
TP_RAW = round((cand[0][0] + cand[0][1]) / 2, 2) if cand else round(t1 - 0.02, 2)
print("hook gaps", [g for g in gaps if abs(g[1] - t1) < 1.5])

# ---------------------------------------------------------------- casting by meaning
def has(s, *ws): return any(w_ in s for w_ in ws)
EMO = [("رسال|ترسل|تكتب|«؟»|شاف", "💬"), ("أمه|أهله", "👵"), ("زميلت", "👩‍💼"), ("ميلاد|مناسب", "🎂"), ("قارن|فلانة", "⚖️"),
       ("الزواج|يغازل", "💍"), ("بارد|برد", "🧊"), ("يبعد|راح|يهرب", "🚶‍♂️"), ("ذنب", "😔"), ("يتعلق|يشتاق|المطاردة|يلاحق", "💘"),
       ("طيبة|طيبات", "😇"), ("تمام|أوكي", "😐"), ("يبادر|يرسل أول|يفوته", "📲")]
def emoji_for(s):
    for k, e in EMO:
        if re.search(k, s): return e
    return None
def acts_for(line, chs, ts):
    """-> (woman acts, man acts or None, flash, emoji)"""
    L = line; W = []; Mn = []; flash = False
    if has(L, "ثالث", "رابع", "أخطر", "توقيت", "بالضبط", "وش هو", "الجملة نفسها", "والثالث", "فيه رسالة", "الخطوة الثانية", "ثلاث حركات"):
        W = [("smug", "shh", {}), ("wink", "pointup", {"fx": "nod"})]; flash = True
        if has(L, "تخرب", "ينقلب", "تبان", "ما تشتغل"): W.append(("worry", "stop", {"fx": "shake"}))
        if has(L, "يلاحق", "يعتذر", "يوقف", "يستحي", "يفتح", "ما ينسى"): Mn = [("love", "heart", {"fx": "jump"})]
    elif has(L, "المشكلة مو", "مو لأن", "الطيبة مو", "مو المشكلة", "مو إنك"):
        W = [("sad", "hug", {}), ("happy", "chest", {"fx": "nod"})]
    elif has(L, "الرجال", "القاعدة", "اللي يكتب", "الذنب", "والذنب", "لما تتصرفين", "ولما تسوين"):
        if has(L, "يهرب", "يبعد", "ما يشتاق", "ضغط", "فشل", "يحطك مع الكل", "هروب", "قلّ كلامه"):
            Mn = [("cool", "cross", {}), ("bored", "idle", {"flip": False, "x": 900, "d": 1.2})]
        else: Mn = [("think", "think", {})]
        if has(L, "يتعلق", "يشتاق", "يخاف", "يركض", "مرغوب", "يتحرك", "يعلق", "ينحاز للي يحس", "توقف"):
            Mn.append(("love", "reach", {"fx": "jump"}))
        W = [("cool", "hips", {})] if not has(L, "تشتكي", "تتأثرين") else [("worry", "idle", {})]
    elif re.match(r"^[١-٩]\.", L) or has(L, "أولاً", "ثانياً", "ثالثاً"):
        if has(L, "وقفي", "لا ترسلين", "لا تطلبين", "لا تلمحين", "لا شكوى", "لا تدافعين", "توقفين", "لا تقولين"): W = [("cool", "stop", {"fx": "shake"}), ("smug", "nails", {})]
        elif has(L, "احتفلي", "مبسوطة", "حياتك", "حياة حلوة", "خفيفة"): W = [("happy", "cup", {}), ("laugh", "bag", {})]
        elif has(L, "ابتسمي", "امدحي", "ردّي", "بهدوء"): W = [("wink", "wave", {}), ("happy", "heart", {})]
        elif has(L, "سكري", "بكلمة"): W = [("smug", "text", {}), ("cool", "nails", {})]
        elif has(L, "تسمعه", "تشوفه"): W = [("love", "chinup", {}), ("happy", "heart", {})]
        elif has(L, "متاحة"): W = [("cool", "phone", {}), ("smug", "wave", {})]
        else: W = [("smug", "pointup", {}), ("wink", "hips", {})]
        Mn = [("neutral", "idle", {}), ("love", "heart", {})] if has(L, "امدحي", "ابتسمي", "تسمعه", "تشوفه") else [("confused", "idle", {}), ("think", "think", {})]
    elif has(L, "تكتبين", "رسالة طويلة", "«؟»", "ليش ردك", "أرسلتي"):
        W = [("worry", "text", {}), ("cry", "text", {})]; Mn = [("bored", "phone", {}), ("bored", "cross", {})]
    elif has(L, "انفجرتي", "وإنت ساكت", "شفت أمك", "روح ", "زعلان", "تغيرت", "وش فيك"):
        W = [("angry", "pointin", {"fx": "shake"}), ("angry", "fists", {})]; Mn = [("shock", "stop", {"fx": "recoil"}), ("bored", "cross", {})]
    elif has(L, "ساكتة", "متعودة", "ولا كلمة", "وراح", "تبعده"):
        W = [("sad", "hug", {}), ("cry", "cover", {})]; Mn = [("neutral", "phone", {}), ("bored", "idle", {"flip": False, "x": 980, "d": 1.4})]
    elif has(L, "قال", "قبل:", "كان يرسل", "كان ", "كنتي", "قالوا لك", "طلعتوا", "يوم ميلادك", "وإنتي تقولين", "مرة، وثنتين"):
        W = [("happy", "idle", {}), ("worry", "phone", {})]; Mn = [("happy", "phone", {}), ("bored", "ear", {})]
    elif has(L, "يدافع", "كبّري", "يحس بالذنب", "يسكت", "فاز هو", "يتحرك", "صار مرتاح"):
        W = [("hurt", "chest", {})]; Mn = [("angry", "shrug", {"fx": "shake"}), ("bored", "cross", {})]
    elif "؟" in L:
        W = [("think", "think", {}), ("confused", "shrug", {})]
    else:
        W = [("neutral", "idle", {}), ("think", "chinup", {})]; Mn = [("neutral", "idle", {})]
    def spread(lst):
        return [(round(ts[k] if k < len(ts) else ts[-1] + 1.3 * (k - len(ts) + 1), 2), *x) for k, x in enumerate(lst)]
    return spread(W), (spread(Mn) if Mn else None), flash, emoji_for(L)

def q(s): return json.dumps(s, ensure_ascii=False)
def act_s(a): return f"({a[0]}, {q(a[1])}, {q(a[2])}" + (f", dict({', '.join(f'{k}={v!r}' for k, v in a[3].items())})" if a[3] else "") + ")"

# ---------------------------------------------------------------- scenes
out = []; KS = "chs"
by_line = {}
for x in items: by_line.setdefault(x[0], []).append(x)
last = len(lines) - 1
for li in range(len(lines)):
    its = by_line[li]
    if li == last:   # CTA -> product
        t = its[0][4]; ts = its[min(1, len(its) - 1)][4]; tp = next((x[4] for x in its if "الرابط" in x[1]), its[-1][4])
        pc, ps = CFG.get("prod", ["كل الأساليب النفسية خطوة بخطوة", "في باقة «الهالة المسيطرة»"])
        out.append(f'  PROD({t}, {q(pc)}, {q(ps)}, {ts}, {tp}, "الرابط بالبايو.. مثبت فوق"),')
        continue
    groups = [its[k:k + 2] for k in range(0, len(its), 2)]
    if len(groups) > 1 and len(groups[-1]) == 1 and len(its) == 3: groups = [its[:1], its[1:]] if len(its[0][1]) > 30 else [its[:2], its[2:]]
    for gi, g in enumerate(groups):
        t = g[0][4]; ts = [x[4] for x in g]
        txt = [(x[4], x[1], "c" if k == 0 else "h") for k, x in enumerate(g)]
        num = g[0][2]
        if num: txt[0] = (txt[0][0], txt[0][1], "c")
        gtxt = " ".join(x[1] for x in g)
        Wacts, Macts, flash, emo = acts_for(gtxt if not num else f"{num}. {gtxt}", None, ts)
        if Wacts and Wacts[0][1:3] == ("neutral", "idle") and not num:
            Wacts, Macts, flash, emo = acts_for(lines[li], None, ts)
        els = []
        if CFG.get("fast") and gi == 0 and "سيكولوجية السيطرة" in lines[li]:   # mid-video book mention -> show the book + app right away
            out.append(f"  S({t}, " + ", ".join(f"({a_}, {q(b_)}, {q(c_)})" for a_, b_, c_ in txt) + f", zoom=0.02,\n    els=[(T({t + 0.05}), \"product\", dict())]),")
            continue
        DIR = CFG.get("dir"); gidx = sum(1 for o_ in out if not o_.lstrip().startswith("PROD"))
        if DIR and gidx < len(DIR) and DIR[gidx] and not (li == 0 and gi == 0 and CFG.get("clash")):   # hand-directed scene (editor's shot list)
            dr = DIR[gidx]; cast = dr.get("cast", "both"); els = []
            def spread_(lst): return [(round(ts[k] if k < len(ts) else ts[-1] + 0.9 * (k - len(ts) + 1), 2), a_[0], a_[1], a_[2] if len(a_) > 2 else {}) for k, a_ in enumerate(lst)]
            sc_ = dr.get("s", 1.22); y_ = dr.get("y", 1480)
            if cast in ("cuw", "cum"):
                k_ = cast[-1]; m_, p_ = (dr.get(k_) or [["shock", "head"]])[0][:2]
                els.append(f'CU({q(k_)}, {t}, {round(g[-1][4] + 2.5, 2)}, {q(m_)}, {q(p_)}, x={dr.get(k_ + "x", 540)})')
            else:
                if cast in ("both", "w"):
                    wa = spread_(dr.get("w", [["neutral", "idle"]])); wx_ = dr.get("wx", 330 if cast == "both" else 540)
                    els.append(f"AC('w', {wx_}, {wa[0][0]}, [" + ", ".join(act_s(a_) for a_ in wa) + f"], s={sc_}, y={y_}" + (", flip=True" if dr.get("wflip") else "") + ")")
                if cast in ("both", "m"):
                    ma = spread_(dr.get("m", [["neutral", "idle"]])); mx_ = dr.get("mx", 760 if cast == "both" else 540)
                    els.append(f"AC('m', {mx_}, {ma[0][0]}, [" + ", ".join(act_s(a_) for a_ in ma) + f"], s={sc_}, y={y_}" + ("" if dr.get("mflip") is False else ", flip=True") + ")")
            for gk, gp, *gdt in dr.get("g", []):
                els.append(f"(T({round(t + (gdt[0] if gdt else 0.1), 2)}), {q(gk)}, {gp!r})")
            for ch, ex, ey, *edt in dr.get("e", []):
                els.append(f'E({q(ch)}, {ex}, {ey}, {round(t + (edt[0] if edt else 0.2), 2)}, 90)')
            kw = "".join(f", {k_}=True" for k_ in ("flash", "shake", "leak") if dr.get(k_))
            if dr.get("zoom") is not None: kw += f", zoom={dr['zoom']}"
            out.append(f"  S({t}, " + ", ".join(f"({a_}, {q(b_)}, {q(c_)})" for a_, b_, c_ in txt) + f"{kw},\n    els=[" + ",\n         ".join(els) + "]),")
            continue
        if li == 0 and gi == 0 and CFG.get("clash"):   # opening = a shocking clash between her and him from frame 0
            c = CFG["clash"]; t_end = round(min(ts[-1] + 0.9 if len(ts) > 1 else t + 1.3, t + 1.6), 2)
            els.append(f"WA({c.get('wx', 330)}, {t}, " + ", ".join(act_s((round(t + a[0], 2), a[1], a[2], a[3] if len(a) > 3 else {})) for a in c["w"]) + ", fade=False)")
            els.append(f"MA({c.get('mx', 760)}, {t}, " + ", ".join(act_s((round(t + a[0], 2), a[1], a[2], a[3] if len(a) > 3 else {})) for a in c["m"]) + ", flip=True, fade=False)")
            els.append(f'*SHOCK({round(t + c.get("hit", 0.35), 2)}, 540, 1150, {q(CFG["shock"])}, 18)')
            out.append(f"  S({t}, " + ", ".join(f"({a_}, {q(b_)}, {q(c_)})" for a_, b_, c_ in txt) + ", shake=True,\n    els=[" + ",\n         ".join(els) + "]),")
            continue
        if li == 0 and gi == 0:
            k, mood, pose = CFG["cu"]; t_end = round(ts[-1] + 0.9 if len(ts) > 1 else t + 1.3, 2)
            t_end = min(t_end, t + 1.4)
            els.append(f'CU({q(k)}, {t}, {t_end}, {q(mood)}, {q(pose)})')
            els.append(f'*SHOCK({t + 0.02}, 540, 1150, {q(CFG["shock"])}, 16)')
            Wacts = [(t_end, "smug", "pointup", {}), (max(t_end + 0.3, ts[-1]), "wink", "hips", {"fx": "nod"})]
            Macts = [(t_end, "shock", "head", {"fx": "jump"})]
            emo = None
        two = Macts is not None
        wx, mx = (330, 760) if two else (540, 0)
        w_start = Wacts[0][0]
        els.append(f"WA({wx}, {w_start}, " + ", ".join(act_s(a) for a in Wacts) + ")")
        if two: els.append(f"MA({mx}, {Macts[0][0]}, " + ", ".join(act_s(a) for a in Macts) + ", flip=True)")
        if emo and not num: els.append(f'E({q(emo)}, {930 if two else 840}, 820, {t + 0.15}, 80)')
        kw = ""
        if li == 0 and gi == 0: kw = ", shake=True"
        elif num and gi == 0: kw = f', chap=({q(num)}, "")'
        elif flash: kw = ", flash=True"
        elif "الرجال" in lines[li]: kw = ", leak=True"
        out.append(f"  S({t}, " + ", ".join(f"({a_}, {q(b_)}, {q(c_)})" for a_, b_, c_ in txt) + f"{kw},\n    els=[" + ",\n         ".join(els) + "]),")

hdr = open("../reels/cine12-yisrif/spec.py").read().split("SCENES = [")[0]
hdr = re.sub(r"^# .*\n", f"# نوع ١٢ — {CFG.get('title', '')} (توليد تلقائي من auto_spec.py)\n", hdr, 1)
hdr = re.sub(r"TP, VDUR = round\(MP\([\d.]+\), 3\), MP\([\d.]+\)", f"TP, VDUR = round(MP({TP_RAW}), 3), MP({round(DURR, 2)})", hdr)
if CFG.get("fast"):   # new rules: no switch-off pause after the hook, persistent book badge
    hdr = hdr.replace("GAP = 0.6", "GAP = 0.28").replace("OFF = (TP, GAP)", "OFF = (TP, GAP)\nOFF_SFXD = 0.28   # quick switch-off sound").replace("DUR = VDUR + GAP", "DUR = VDUR + GAP + 1.6   # hold the product card").replace('THEME = "book"', 'THEME = "book"\nBADGE = "سيكولوجية السيطرة.. الرابط بالبايو"')
if CFG.get("tint"): hdr = hdr.replace('THEME = "book"', f'THEME = "book"\nBGTINT = {tuple(CFG["tint"])}')
if CFG.get("txt"): hdr = hdr.replace('THEME = "book"', f'THEME = "book"\nTXT = {tuple(CFG["txt"])}')
if CFG.get("xf") is not None: hdr = hdr.replace('THEME = "book"', f'THEME = "book"\nXF = {CFG["xf"]}')
open(f"{D}/spec.py", "w").write(hdr + "SCENES = [\n" + "\n".join(out) + "\n]\n")
print("TP_RAW", TP_RAW, "DUR", round(DURR, 2), "scenes", len(out))
for x in items: print(f"{x[4]:6.2f}  {x[1]}")
