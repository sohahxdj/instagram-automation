"""TYPE 13 — «قصة بالمحادثة» (chat-story) voiced reels, built on the 9 viral-content skills:
story with a heroine (storytelling), pain-question hook in the first 2 s, no dead air (tts_segs squeezes pauses),
something changes every 1-3 s (new message / typing / zoom punch / big title / reaction face = pattern interrupts),
open loop in the first 5 s closed at the end, numbered 3-rule list with a progress bar (retention), red/green
annotations on the exact message (emotion + clarity), product + single CTA.
Layout: dark burgundy stage, big phone chat in the middle, the heroine's reaction face (PiP) on the phone corner,
word-synced captions (2-3 words, red key words) at the bottom, title cards that dim the phone.
usage (from studio/): VID=../reels/x python3 chat_engine.py stills t.. | dur | audio | <f0> <f1>
needs $VID/spec.py (SEGS…) + timing.json + voice.wav (from tts_segs.py)"""
import os, sys, json, math, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
VID = os.environ.get("VID", "c01"); W, H, FPS = 1080, 1920, 30
SP = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SP)
SEGS = SP["SEGS"]; TIM = json.load(open(f"{VID}/timing.json"))
DUR = TIM[-1]["t1"] + 2.2
RED = (214, 44, 48); GREEN = (60, 196, 120); WHITE = (255, 255, 255); CREAM = (250, 240, 230)
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t): t = clamp(t); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype("fonts/" + n, s, layout_engine=ImageFont.Layout.RAQM)
def paste(img, im, cx, cy, a=1.0, s=1.0):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 0.99: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    l, t_ = max(0, -x), max(0, -y); r, b = min(im.width, img.width - x), min(im.height, img.height - y)
    if r > l and b > t_: img.alpha_composite(im.crop((l, t_, r, b)), (x + l, y + t_))

# ---------------------------------------------------------------- text with emoji (Tajawal + Noto colour emoji)
def is_emo(ch): return ord(ch) > 0x2500 and ch not in "«»…" and not ("؀" <= ch <= "ۿ")
@functools.lru_cache(None)
def emo(ch, size):
    im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    bb = im.getbbox(); im = im.crop(bb) if bb else im; r = size / max(im.size); return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
def split_emo(txt):
    t = "".join(c for c in txt if not is_emo(c) and c != "️").strip(); e = [c for c in txt if is_emo(c)]; return t, e
@functools.lru_cache(None)
def text_line(txt, fname, size, col):
    t, es = split_emo(txt); f = font(fname, size); w = int(f.getlength(t, direction="rtl")) if t else 0
    ew = sum(int(size * 1.05) for _ in es); im = Image.new("RGBA", (w + ew + 20, int(size * 1.6))); d = ImageDraw.Draw(im)
    if t: d.text((ew + 10 + w, im.height / 2), t, font=f, fill=col + (255,), anchor="rm", direction="rtl")
    x = 6
    for e in es: ei = emo(e, int(size * 0.9)); im.alpha_composite(ei, (x, int(im.height / 2 - ei.height / 2))); x += int(size * 1.05)
    return im

# ---------------------------------------------------------------- timeline from spec + word timings
EV = []   # (t, kind, args)
for sg, tm in zip(SEGS, TIM):
    ws = tm["words"]
    def at(v):
        if isinstance(v, int): return ws[min(v, len(ws) - 1)][1] if ws else tm["t0"]
        return tm["t0"] + v
    for a in sg.get("do", []):
        k = a[0]
        if k == "msg": EV.append((at(a[3]), "msg", (a[1], a[2])))
        elif k == "typing": t0 = at(a[2]); EV.append((t0, "typing", (a[1], t0 + a[3])))
        elif k == "seen": EV.append((at(a[1]), "seen", ()))
        elif k == "mark": EV.append((at(a[3]), "mark", (a[1], a[2])))
        elif k == "title": EV.append((at(a[2]), "title", (a[1], a[3], tm["t1"] + 0.1)))
        elif k == "react": EV.append((at(a[2]), "react", (a[1],)))
        elif k == "step": EV.append((at(a[2]), "step", (a[1],)))
        elif k == "zoom": EV.append((at(a[1]), "zoom", (tm["t1"],)))
        elif k == "clear": EV.append((at(a[1]), "clear", ()))
        elif k == "product": EV.append((at(a[1]), "product", ()))
        elif k == "pill": EV.append((at(a[2]), "pill", (a[1],)))
EV.sort(key=lambda e: e[0])
T_PROD = min([e[0] for e in EV if e[1] == "product"] or [DUR])
def state(t):
    st = dict(msgs=[], typing=None, mark=None, title=None, react=("normal", 0), step=None, zoom=None, clear_t=None, prev=[], pill=None)
    for t0, k, a in EV:
        if t0 > t: break
        if k == "msg": st["msgs"].append([t0, a[0], a[1], False]); st["typing"] = None; st["mark"] = None
        elif k == "typing": st["typing"] = (a[0], t0, a[1])
        elif k == "seen":
            for m in st["msgs"]:
                if m[1] == "me": m[3] = t0
        elif k == "mark": st["mark"] = (t0, a[0], a[1], len(st["msgs"]) - 1)
        elif k == "title": st["title"] = (t0, a[0], a[1], a[2])
        elif k == "react": st["react"] = (a[0], t0)
        elif k == "step": st["step"] = (a[0], t0)
        elif k == "zoom": st["zoom"] = (t0, a[0])
        elif k == "clear": st["prev"] = st["msgs"]; st["msgs"] = []; st["clear_t"] = t0; st["mark"] = None; st["typing"] = None
        elif k == "pill": st["pill"] = (a[0], t0)
    if st["typing"] and t > st["typing"][2]: st["typing"] = None
    return st

# ---------------------------------------------------------------- characters (reuse the notebook cartoon faces)
src = open("notebook_engine.py", encoding="utf-8").read(); a_ = src.index("SKIN_W, SKIN_M"); b_ = src.index("def expr_at")
G = dict(math=math, cairo=cairo, INKC=(40, 32, 36), WHITE=(255, 255, 255), WOM_X=210, MAN_X=210, HY=200, BOT=520)
exec(src[a_:b_], G)
@functools.lru_cache(None)
def avatar(who, expr, size, ring=RED):
    S = 420; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf)
    c.arc(S / 2, S / 2, S / 2 - 2, 0, 2 * math.pi); c.set_source_rgb(*(np.array((250, 214, 206) if who == "w" else (206, 214, 228)) / 255)); c.fill_preserve(); c.clip()
    (G["woman"] if who == "w" else G["man"])(c, expr, 0.5)
    b = np.ndarray((S, S, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]; al = b[..., 3:4].astype(np.float32) / 255
    im = Image.fromarray(np.concatenate([np.where(al > 0, b[..., :3] / np.maximum(al, 1e-3), 0).clip(0, 255), al * 255], 2).astype(np.uint8), "RGBA").resize((size, size), Image.LANCZOS)
    out = Image.new("RGBA", (size + 16, size + 16)); d = ImageDraw.Draw(out); d.ellipse((0, 0, size + 15, size + 15), fill=ring + (255,)); out.alpha_composite(im, (8, 8)); return out

# ---------------------------------------------------------------- stage
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def make_bg():
    a = np.zeros((H, W, 3), np.float32) + np.array((14, 4, 8), np.float32)
    for cx, cy, r, col, k in ((200, 300, 700, (120, 16, 30), .6), (900, 1500, 800, (90, 10, 24), .55), (540, 900, 900, (60, 8, 16), .5)):
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r; a += (np.clip(1 - d, 0, 1) ** 2)[..., None] * np.array(col, np.float32) * k
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA"); r = random.Random(4); g = Image.new("RGBA", (W, H))
    for _ in range(26):
        x, y, rr = r.uniform(0, W), r.uniform(0, H), r.uniform(20, 70); ImageDraw.Draw(g).ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 90, 90, int(r.uniform(14, 40))))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(8))); return im
BG = make_bg()
PX0, PY0, PX1, PY1 = 90, 330, 990, 1330      # phone card
HEAD = 130
@functools.lru_cache(None)
def phone_frame(status):
    w, h = PX1 - PX0, PY1 - PY0; im = Image.new("RGBA", (w + 60, h + 60)); sh = Image.new("RGBA", im.size)
    ImageDraw.Draw(sh).rounded_rectangle((30, 40, w + 30, h + 40), 60, fill=(0, 0, 0, 170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((30, 30, w + 30, h + 30), 60, fill=(16, 16, 22, 255), outline=(70, 60, 66, 255), width=3)
    d.rounded_rectangle((32, 32, w + 28, 30 + HEAD), 58, fill=(30, 28, 36, 255)); d.rectangle((32, 90, w + 28, 30 + HEAD), fill=(30, 28, 36, 255))
    av = avatar("m", "normal", 84, (120, 120, 140)); im.alpha_composite(av, (w + 30 - 30 - av.width, 30 + HEAD // 2 - av.height // 2))
    nm = text_line(SP.get("HIM", "هو"), "Tajawal-ExtraBold.ttf", 42, (245, 245, 250)); im.alpha_composite(nm, (w + 30 - 140 - nm.width, 30 + 22))
    stt = text_line(status, "Tajawal-Medium.ttf", 28, (120, 200, 140) if status == "متصل الآن" else (160, 160, 170)); im.alpha_composite(stt, (w + 30 - 140 - stt.width, 30 + 72))
    d.text((-500, 30 + HEAD // 2), "⋮", font=font("Tajawal-ExtraBold.ttf", 44), fill=(180, 180, 190), anchor="mm")
    return im
@functools.lru_cache(None)
def bubble(side, txt, seen=False):
    t, es = split_emo(txt); f = font("Tajawal-Bold.ttf", 52); maxw = 640
    words = t.split(); lines = [""]
    for w_ in words:
        tt = (lines[-1] + " " + w_).strip()
        if f.getlength(tt, direction="rtl") <= maxw or not lines[-1]: lines[-1] = tt
        else: lines.append(w_)
    lw = max(f.getlength(l, direction="rtl") for l in lines) + (58 * len(es) if es else 0); lh = 68
    w, h = int(lw) + 64, lh * len(lines) + 66
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); col = (196, 38, 44) if side == "me" else (52, 54, 66)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=col + (255,))
    for j, l in enumerate(lines): d.text((w - 32, 24 + j * lh + lh / 2), l, font=f, fill=(255, 255, 255, 255), anchor="rm", direction="rtl")
    x = 30
    for e in es: ei = emo(e, 42); im.alpha_composite(ei, (x, 24 + (len(lines) - 1) * lh + lh // 2 - ei.height // 2)); x += 50
    tf = font("Tajawal-Medium.ttf", 24); d.text((30 if side == "me" else w - 30, h - 22), "11:42", font=tf, fill=(235, 205, 205, 255) if side == "me" else (180, 180, 190, 255), anchor="lm" if side == "me" else "rm")
    if side == "me":
        cc = (110, 200, 255, 255) if seen else (235, 205, 205, 255)
        for dx in (0, 12): d.line([(96 + dx, h - 22), (102 + dx, h - 15), (114 + dx, h - 30)], fill=cc, width=3)
    return im
@functools.lru_cache(None)
def typing_im(side):
    im = Image.new("RGBA", (150, 84)); ImageDraw.Draw(im).rounded_rectangle((0, 0, 149, 83), 34, fill=((196, 38, 44) if side == "me" else (52, 54, 66)) + (255,)); return im
def draw_phone(img, st, t):
    status = "متصل الآن" if (st["typing"] and st["typing"][0] == "him") or any(m[1] == "him" and t - m[0] < 3 for m in st["msgs"]) else ("آخر ظهور قبل ساعتين" if any(m[3] for m in st["msgs"]) else "متصل الآن")
    ph = phone_frame(status).copy()
    chat = Image.new("RGBA", (PX1 - PX0 - 20, PY1 - PY0 - HEAD - 30)); cw, chh = chat.size
    y = chh - 30; items = []
    if st["typing"]: items.append(("typing", st["typing"][0], st["typing"][1]))
    for m in reversed(st["msgs"]): items.append(("msg", m, m[0]))
    pos = {}
    for kind, a, t0 in items:
        if kind == "typing":
            b = typing_im(a).copy(); dd = ImageDraw.Draw(b)
            for j in range(3):
                lift = 8 * max(0, math.sin(t * 9 - j * 0.9)); dd.ellipse((36 + j * 30 - 9, 42 - 9 - lift, 36 + j * 30 + 9, 42 + 9 - lift), fill=(235, 235, 240, 255))
        else:
            b = bubble(a[1], a[2], bool(a[3]))
        u = t - t0; k = eo(u / 0.22); x = cw - 26 - b.width if (a if kind == "typing" else a[1]) == "me" else 26
        yy_ = y - b.height + 30 * (1 - k)
        if kind == "msg": pos[id(a)] = (x + b.width / 2, yy_ + b.height / 2, b.width, b.height)
        bb = b if k > 0.98 else b.resize((max(1, int(b.width * (0.8 + 0.2 * k))), max(1, int(b.height * (0.8 + 0.2 * k)))))
        tmp = Image.new("RGBA", chat.size); tmp.alpha_composite(bb, (int(x + (b.width - bb.width) * (1 if x > cw / 2 else 0)), int(yy_))); chat = Image.alpha_composite(chat, tmp) if k > 0.99 else Image.blend(chat, Image.alpha_composite(chat, tmp), k)
        y -= b.height + 22
        if y < 0: break
    # annotation on the marked message
    if st["mark"] and st["msgs"]:
        t0, kind, lab, idx = st["mark"]; m = st["msgs"][idx] if idx < len(st["msgs"]) else st["msgs"][-1]; p = pos.get(id(m))
        if p:
            u = t - t0; cx, cy, bw, bh = p; col = RED if kind == "x" else GREEN; d = ImageDraw.Draw(chat)
            k = clamp(u / 0.35); steps = int(64 * k)
            pts = [(cx + (bw / 2 + 26) * math.cos(a) * (1 + 0.04 * math.sin(a * 3)), cy + (bh / 2 + 22) * math.sin(a)) for a in np.linspace(-0.6, -0.6 + 2 * math.pi * 1.05, 64)[:max(2, steps)]]
            if col == RED: d.line(pts, fill=(255, 70, 70, 255), width=9, joint="curve")
            else: d.line(pts, fill=(80, 230, 140, 255), width=9, joint="curve")
    ph.alpha_composite(chat, (40, 30 + HEAD + 10))
    img.alpha_composite(ph, (PX0 - 30, PY0 - 30))
    if st["mark"] and st["msgs"]:
        t0, kind, lab, idx = st["mark"]; u = t - t0
        if u > 0.25: tag = mark_tag(kind, lab); paste(img, tag, 540, PY0 + 150, eo((u - 0.25) / 0.2), back((u - 0.25) / 0.3))
@functools.lru_cache(None)
def mark_tag(kind, lab):
    col = RED if kind == "x" else GREEN; tl = text_line(lab + (" ❌" if kind == "x" else " ✅"), "Tajawal-ExtraBold.ttf", 54, (255, 255, 255))
    w = tl.width + 50; im = Image.new("RGBA", (w, 104)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, 103), 32, fill=col + (255,))
    im.alpha_composite(tl, (25, 52 - tl.height // 2)); return im.rotate(-3, expand=True, resample=Image.BICUBIC)

# ---------------------------------------------------------------- header, progress, captions, titles, product
@functools.lru_cache(None)
def header_pill():
    txt = "📱 " + SP.get("TITLE", "القصة"); im = text_line(txt, "Tajawal-ExtraBold.ttf", 44, CREAM); w = im.width + 40
    o = Image.new("RGBA", (w, 84)); ImageDraw.Draw(o).rounded_rectangle((0, 0, w - 1, 83), 42, fill=(150, 24, 36, 255)); o.alpha_composite(im, (20, 42 - im.height // 2)); return o
def draw_header(img, st, t):
    paste(img, header_pill(), W - 70 - header_pill().width / 2, 230, eo(t / 0.3))
    if st["step"] is not None:
        n, t0 = st["step"]; d = ImageDraw.Draw(img); k = eo((t - t0) / 0.3)
        for j in range(3):
            x = 120 + j * 92; on = j < n; d.rounded_rectangle((x, 216, x + 74, 244), 14, fill=((236, 70, 70) if on else (90, 40, 48)) + (255,))
            if on and j == n - 1: d.rounded_rectangle((x - 4 * (1 - k), 212, x + 78 * k, 248), 16, outline=(255, 200, 200, int(255 * (1 - k))), width=3)
@functools.lru_cache(None)
def cap_im(words, hl):
    f = font("Tajawal-ExtraBold.ttf", 70); sp = f.getlength(" ")
    clean = [w for w in words]; lw = sum(f.getlength(w, direction="rtl") for w in clean) + sp * (len(clean) - 1)
    w, h = int(lw) + 90, 140; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); x = w / 2 + lw / 2
    for wd in clean:
        wl = f.getlength(wd, direction="rtl"); red = wd.strip("،.!؟«»:…") in hl
        d.text((x, h / 2), wd, font=f, fill=((255, 86, 86) if red else WHITE) + (255,), anchor="rm", direction="rtl", stroke_width=6, stroke_fill=(10, 0, 4, 255)); x -= wl + sp
    return im
CH = []
for sg, tm in zip(SEGS, TIM):
    ws = [w for w in tm["words"] if w[0].strip("،.!؟«»:…")]; hl = frozenset(sg.get("hl", "").split()); i = 0
    while i < len(ws):
        n = 3 if len(ws) - i > 4 else (2 if len(ws) - i in (2, 4) else len(ws) - i)
        if sum(len(w[0]) for w in ws[i:i + n]) > 15 and n > 2: n = 2
        g = ws[i:i + n]; CH.append((g[0][1], (ws[i + n][1] if i + n < len(ws) else tm["t1"] + 0.12), tuple(w[0] for w in g), hl)); i += n
def draw_caption(img, t, y=1480):
    for a, b, g, hl in CH:
        if a - 0.04 <= t < b:
            u = t - a; paste(img, cap_im(g, hl), W / 2, y, eo(u / 0.08), 1.08 - 0.08 * eo(u / 0.12)); return
@functools.lru_cache(None)
def title_im(txt, col):
    lines = txt.split("\n"); num = None
    if lines[0][:1] in "١٢٣" and len(lines) == 1 and len(lines[0]) > 2: num, lines = lines[0][0], [lines[0][2:]]
    f = font("Tajawal-ExtraBold.ttf", 96 if num is None else 80)
    # wrap long single lines
    out = []
    for l in lines:
        if f.getlength(l, direction="rtl") > 900 and " " in l:
            ws = l.split(); half = len(ws) // 2; out += [" ".join(ws[:half]), " ".join(ws[half:])]
        else: out.append(l)
    lh = int(f.size * 1.3); w = 1000; h = lh * len(out) + (260 if num else 60); im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); y0 = 30
    if num:
        d.ellipse((w / 2 - 95, 10, w / 2 + 95, 200), fill=(214, 44, 48, 255)); d.text((w / 2, 112), num, font=font("Tajawal-ExtraBold.ttf", 130), fill=(255, 255, 255, 255), anchor="mm"); y0 = 230
    c = (255, 92, 92) if col == "r" else WHITE
    for j, l in enumerate(out):
        t_, es = split_emo(l); d.text((w / 2, y0 + j * lh + lh / 2), t_, font=f, fill=c + (255,), anchor="mm", direction="rtl", stroke_width=5, stroke_fill=(10, 0, 4, 255))
        if es: ei = emo(es[0], 80); tw = f.getlength(t_, direction="rtl"); im.alpha_composite(ei, (int(w / 2 - tw / 2 - 100), int(y0 + j * lh + lh / 2 - 40)))
    return im
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BOOK = fit(Image.open("assets/book.png").convert("RGBA"), 620); APP = fit(Image.open("assets/app.png").convert("RGBA"), 660)
@functools.lru_cache(None)
def pill_im(txt):
    im = text_line(txt, "Tajawal-ExtraBold.ttf", 58, (255, 255, 255)); w = im.width + 70; o = Image.new("RGBA", (w, 120))
    ImageDraw.Draw(o).rounded_rectangle((0, 0, w - 1, 119), 60, fill=(214, 40, 44, 255)); o.alpha_composite(im, (35, 60 - im.height // 2)); return o
def draw_product(img, st, t):
    u = t - T_PROD; k = eo(u / 0.5); fl = math.sin(t * 1.7) * 10
    g = Image.new("RGBA", (1100, 1100)); ImageDraw.Draw(g).ellipse((150, 150, 950, 950), fill=(255, 70, 70, int(110 * k))); paste(img, g.filter(ImageFilter.GaussianBlur(110)), 540, 960)
    ttl = text_line("باقة «الهالة المسيطرة»", "Tajawal-ExtraBold.ttf", 78, CREAM); paste(img, ttl, 540, 420, k, 0.9 + 0.1 * k)
    sub = text_line("كتاب «سيكولوجية السيطرة» + تطبيق «طوارئ العلاقة»", "Tajawal-Bold.ttf", 40, (240, 170, 170)); paste(img, sub, 540, 510, eo((u - 0.3) / 0.4))
    paste(img, BOOK, 380, 920 + 60 * (1 - k) + fl, k, 0.8 + 0.12 * k); paste(img, APP, 730, 930 + 60 * (1 - k) - fl, k, 0.8 + 0.12 * k)
    if st["pill"]:
        txt, t0 = st["pill"]; v = t - t0; paste(img, pill_im(txt), 540, 1330, eo(v / 0.2), back(v / 0.35) * (1 + 0.03 * math.sin(t * 6)))

# ---------------------------------------------------------------- frame
GR = np.random.default_rng(5).normal(0, 1, (6, H // 2, W // 2)).astype(np.float32)
def render(t):
    st = state(t); img = BG.copy(); u_prod = t - T_PROD
    if u_prod < 0.4:
        stage = Image.new("RGBA", (W, H)); draw_phone(stage, st, t)
        name, t0 = st["react"]; v = t - t0; av = avatar("w", name, 220); pv = back(v / 0.35) if t0 > 0 else 1
        paste(stage, av, 200, PY0 + 70, 1, pv)
        nm = text_line(SP.get("HERO", "سارة"), "Tajawal-ExtraBold.ttf", 34, (255, 255, 255)); bgp = Image.new("RGBA", (nm.width + 30, 58)); ImageDraw.Draw(bgp).rounded_rectangle((0, 0, bgp.width - 1, 57), 28, fill=(214, 44, 48, 255)); bgp.alpha_composite(nm, (15, 29 - nm.height // 2))
        paste(stage, bgp, 200, PY0 + 200)
        # camera: hook push-in, zoom punches on the latest message, gentle drift
        z = 1.0 + 0.015 * (0.5 + 0.5 * math.sin(t * 0.5)); cy = H / 2
        if t < 2.2: z += 0.12 * (1 - eo(t / 2.2))
        if st["zoom"]:
            t0, t1 = st["zoom"]; k = eo((t - t0) / 0.22) * (1 - eo((t - t1) / 0.3)); z += 0.13 * k; cy = H / 2 + 260 * k
        if abs(z - 1) > 0.002:
            cw, ch = W / z, H / z; y0 = clamp(cy - ch / 2, 0, H - ch); stage = stage.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, y0, (W + cw) / 2, y0 + ch))
        if st["title"] and st["title"][0] <= t < st["title"][3]:
            k = eo((t - st["title"][0]) / 0.2); a = np.asarray(stage).astype(np.float32); a[..., 3] *= 1 - 0.78 * k; stage = Image.fromarray(a.astype(np.uint8))
            if k > 0.5: stage = stage.filter(ImageFilter.GaussianBlur(5 * k))
        if u_prod > 0: a = np.asarray(stage).astype(np.float32); a[..., 3] *= 1 - u_prod / 0.4; stage = Image.fromarray(a.astype(np.uint8))
        img.alpha_composite(stage)
        if st["title"] and st["title"][0] <= t < st["title"][3]:
            t0, txt, col, t1 = st["title"]; v = t - t0; ti = title_im(txt, col); paste(img, ti, W / 2, 880, eo(v / 0.12) * (1 - eo((t - t1 + 0.12) / 0.12)), 1.25 - 0.25 * eo(v / 0.18))
    if u_prod > 0: draw_product(img, st, t)
    draw_header(img, st, t); draw_caption(img, t)
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    if t < 0.12: a = a + (1 - t / 0.12) * 180
    for t0, k, _ in EV:   # flash on title / mark
        if k in ("mark",) and 0 <= t - t0 < 0.12: a = a + (1 - (t - t0) / 0.12) * 50
    g = np.repeat(np.repeat(GR[int(t * 24) % 6], 2, 0), 2, 1)[:H, :W, None]; a = a + g * 5
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ---------------------------------------------------------------- audio: lo-fi minor beat + sfx
SR = 48000
def wr(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16); w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
def audio():
    n = int((DUR + 1) * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(3); mu = np.zeros(n)
    bpm = 88; beat = 60 / bpm; M = lambda d: np.arange(int(d * SR)) / SR
    def add(buf, t0, x):
        i = max(0, int(t0 * SR)); x = x[:max(0, n - i)]; buf[i:i + len(x)] += x
    chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
    for bar in range(int(DUR / (4 * beat)) + 2):
        t0 = bar * 4 * beat; ch = chords[bar % 4]
        for nt in ch:   # soft electric-piano pad
            f = 440 * 2 ** ((nt - 69) / 12); m = M(4 * beat); x = (np.sin(2 * np.pi * f * m) + 0.3 * np.sin(4 * np.pi * f * m)) * np.exp(-m * 0.5) * np.minimum(1, m / 0.02) * 0.1; add(mu, t0, x)
        f = 440 * 2 ** ((ch[0] - 24 - 69) / 12); m = M(4 * beat); add(mu, t0, 0.22 * np.sin(2 * np.pi * f * m) * np.exp(-m * 0.6))
        for b in range(4):
            tb = t0 + b * beat
            if b in (0, 2): m = M(.3); add(mu, tb, 0.5 * np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-m * 30)) / SR) * np.exp(-m * 9))
            if b in (1, 3): m = M(.18); add(mu, tb, 0.16 * rng.normal(0, 1, len(m)) * np.exp(-m * 22))
            for h in (0, 0.5): m = M(.05); add(mu, tb + h * beat, 0.05 * rng.normal(0, 1, len(m)) * np.exp(-m * 80))
    mu *= np.minimum(1, tt / 1.0) * np.minimum(1, np.maximum(0, DUR + 0.5 - tt) / 1.6); mu *= 0.8 / np.abs(mu).max(); wr(f"{VID}/music.wav", mu)
    sx = np.zeros(n)
    def whoosh(t0, d=0.4, a=0.3):
        m = M(d); e = np.sin(np.pi * m / d) ** 2; add(sx, max(0, t0 - d * 0.5), a * np.convolve(rng.normal(0, 1, len(m)), np.ones(20) / 20, "same") * e)
    add(sx, 0, 0.6 * np.sin(2 * np.pi * np.cumsum(55 * np.exp(-M(1.6) * 1.5) + 30) / SR) * np.exp(-M(1.6) * 2.2))
    for t0, k, a in EV:
        if k == "msg":
            if a[0] == "me": whoosh(t0, 0.25, 0.25); m = M(.12); add(sx, t0, 0.2 * np.sin(2 * np.pi * np.cumsum(600 + 900 * m / .12) / SR) * np.exp(-m * 25))
            else: m = M(.6); add(sx, t0, 0.18 * (np.sin(2 * np.pi * 1318 * m) + 0.6 * np.sin(2 * np.pi * 1975 * m) * (m > .1)) * np.exp(-m * 8))
        elif k == "typing":
            for j in np.arange(t0, a[1], 0.11): m = M(.03); add(sx, j, 0.05 * rng.normal(0, 1, len(m)) * np.exp(-m * 150))
        elif k == "title": whoosh(t0, 0.45, 0.35); m = M(.4); add(sx, t0, 0.35 * np.sin(2 * np.pi * (80 - 30 * m) * m) * np.exp(-m * 12))
        elif k == "mark":
            if a[0] == "x": m = M(.35); add(sx, t0, 0.22 * np.sign(np.sin(2 * np.pi * 110 * m)) * np.exp(-m * 9))
            else: m = M(1.0); add(sx, t0, 0.15 * (np.sin(2 * np.pi * 1046 * m) + np.sin(2 * np.pi * 1568 * m) * (m > .12)) * np.exp(-m * 4))
        elif k == "zoom": whoosh(t0, 0.3, 0.3)
        elif k == "clear": whoosh(t0, 0.5, 0.35)
        elif k == "step": m = M(.08); add(sx, t0, 0.15 * np.sin(2 * np.pi * 1500 * m) * np.exp(-m * 50))
        elif k == "react": m = M(.12); add(sx, t0, 0.08 * np.sin(2 * np.pi * np.cumsum(500 + 700 * m / .12) / SR) * np.exp(-m * 20))
        elif k == "product": whoosh(t0, 0.6, 0.4); m = M(1.4); add(sx, t0 + 0.2, 0.14 * (np.sin(2 * np.pi * 1760 * m) + 0.5 * np.sin(2 * np.pi * 2640 * m)) * np.exp(-m * 3.5))
        elif k == "pill": m = M(.1); add(sx, t0, 0.15 * np.sin(2 * np.pi * np.cumsum(700 + 500 * np.exp(-m * 40)) / SR) * np.exp(-m * 40))
    sx *= 0.8 / max(1e-6, np.abs(sx).max()); wr(f"{VID}/sfx.wav", sx)

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "stills":
        for ts in sys.argv[2:]: render(float(ts)).save(f"{VID}/m_{ts}.png")
    elif a == "dur": print(DUR)
    elif a == "audio": audio(); print("audio ok")
    else:
        f0, f1 = int(sys.argv[1]), int(sys.argv[2])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", f"{VID}/part_{f0:05d}.mp4"], stdin=subprocess.PIPE)
        for fi in range(f0, f1): p.stdin.write(np.asarray(render(fi / FPS)).tobytes())
        p.stdin.close(); p.wait()
