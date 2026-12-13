"""«دفتر العبارات» reel engine — beige ruled-notebook background, two bust characters, numbered speech bubbles.
SFX only (no music).  usage (from studio/): VID=../reels/x python3 notebook_engine.py stills t.. | dur | audio | <f0> <f1>
$VID/spec.py defines HOOK, ITEMS, CTA (see reels/notebook-*/spec.py)."""
import os, sys, math, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VID = os.environ.get("VID", "n01"); W, H, FPS = 1080, 1920, 30
SPEC = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SPEC)
BG = (233, 225, 206); LINE = (216, 206, 186); INKC = (40, 32, 36); YEL = (246, 212, 62); BURG = (128, 26, 48)
GREY = (120, 110, 104); WHITE = (255, 255, 255)
FD = "fonts/"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 1.9; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

@functools.lru_cache(None)
def font(name, size, wt=None):
    f = ImageFont.truetype(FD + name, size, layout_engine=ImageFont.Layout.RAQM)
    if wt: f.set_variation_by_axes([wt])
    return f
def BALOO(size, wt=760): return font("BalooBhaijaan2.ttf", size, wt)
def RUQ(size): return font("ArefRuqaa-Bold.ttf", size)

# ---------------------------------------------------------------- timeline
HOOK, ITEMS, CTA = SPEC["HOOK"], SPEC["ITEMS"], SPEC["CTA"]
HOOK_D = HOOK.get("d", 4.8); ITEM_D = SPEC.get("ITEM_D", 6.4)
T_ITEMS = SPEC.get("T_ITEMS") or [HOOK_D + i * ITEM_D for i in range(len(ITEMS))]
T_CTA = SPEC.get("T_CTA") or HOOK_D + len(ITEMS) * ITEM_D; CTA_D = CTA.get("d", 6.0); T_END = T_CTA + CTA_D; DUR = T_END + 2.6
T_NEXT = T_ITEMS[1:] + [T_CTA]
MAN_X, WOM_X, HY, BOT = 800, 280, 1280, 1576

# ---------------------------------------------------------------- background
def make_bg():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(300, H - 120, 72): d.line((42, y, W - 42, y), fill=LINE, width=2)
    a = np.asarray(im).astype(np.float32); a += np.random.default_rng(2).normal(0, 2.2, (H, W, 1)); return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
BGIMG = make_bg()

# ---------------------------------------------------------------- characters (cairo)
SKIN_W, SKIN_M = (249, 228, 212), (228, 180, 140); HAIR_W, HAIR_M = (110, 62, 40), (46, 34, 30)
TOP_W, TOP_M = (128, 26, 48), (44, 42, 48); CHEEK = (240, 150, 150)
def C(c, rgb, a=1.0): c.set_source_rgba(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
def fo(c, rgb, lw=4.2):
    C(c, rgb); c.fill_preserve(); C(c, INKC); c.set_line_width(lw); c.set_line_join(1); c.stroke()
def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def heart_path(c, x, y, r):
    c.move_to(x, y + r * 0.9); c.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.7, y - r * 1.4, x, y - r * 0.5)
    c.curve_to(x + r * 0.7, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); c.close_path()
def star_path(c, x, y, r):
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr_ = r if i % 2 == 0 else r * 0.45
        (c.move_to if i == 0 else c.line_to)(x + rr_ * math.cos(a), y + rr_ * math.sin(a))
    c.close_path()

def body(c, cx, col, vneck_skin=None):
    c.move_to(cx - 158, BOT); c.line_to(cx - 158, BOT - 70); c.curve_to(cx - 150, BOT - 170, cx - 70, BOT - 190, cx, BOT - 190)
    c.curve_to(cx + 70, BOT - 190, cx + 150, BOT - 170, cx + 158, BOT - 70); c.line_to(cx + 158, BOT); c.close_path(); fo(c, col)
    if vneck_skin:
        c.move_to(cx - 34, BOT - 189); c.line_to(cx, BOT - 140); c.line_to(cx + 34, BOT - 189); C(c, vneck_skin); c.fill_preserve(); C(c, INKC); c.set_line_width(3.5); c.stroke()

def woman(c, expr, t):
    cx = WOM_X
    # back hair (shoulder-long, wavy ends)
    c.move_to(cx - 118, HY - 30); c.curve_to(cx - 130, HY - 190, cx + 130, HY - 190, cx + 118, HY - 30)
    c.curve_to(cx + 128, HY + 90, cx + 150, HY + 150, cx + 120, HY + 185); c.curve_to(cx + 100, HY + 200, cx + 80, HY + 180, cx + 70, HY + 170)
    c.line_to(cx - 70, HY + 170); c.curve_to(cx - 80, HY + 180, cx - 100, HY + 200, cx - 120, HY + 185); c.curve_to(cx - 150, HY + 150, cx - 128, HY + 90, cx - 118, HY - 30)
    c.close_path(); fo(c, HAIR_W)
    body(c, cx, TOP_W)
    c.move_to(cx - 40, BOT - 188); c.curve_to(cx - 30, BOT - 160, cx + 30, BOT - 160, cx + 40, BOT - 188); C(c, (246, 236, 220)); c.fill_preserve(); C(c, INKC); c.set_line_width(3.5); c.stroke()
    c.rectangle(cx - 24, HY + 100, 48, 70); fo(c, SKIN_W, 3.5)
    ell(c, cx, HY, 104, 124); fo(c, SKIN_W)
    # side-swept bangs
    c.move_to(cx - 108, HY + 10); c.curve_to(cx - 118, HY - 150, cx + 110, HY - 165, cx + 108, HY - 10)
    c.curve_to(cx + 90, HY - 70, cx + 40, HY - 92, cx - 10, HY - 92); c.curve_to(cx - 50, HY - 80, cx - 85, HY - 50, cx - 108, HY + 10); c.close_path(); fo(c, HAIR_W)
    c.move_to(cx + 20, HY - 128); c.curve_to(cx + 30, HY - 105, cx + 60, HY - 88, cx + 92, HY - 70); C(c, (86, 46, 30)); c.set_line_width(3); c.stroke()
    for k in range(3):  # gold clip
        ell(c, cx - 62 + k * 16, HY - 108 + k * 5, 7, 7); C(c, (226, 178, 70)); c.fill()
    ell(c, cx - 104, HY + 36, 10, 10); C(c, (214, 168, 60)); c.set_line_width(3.5); c.stroke()   # hoop earring
    face(c, cx, expr, t, woman=True)

def man(c, expr, t):
    cx = MAN_X
    body(c, cx, TOP_M, vneck_skin=SKIN_M)
    c.rectangle(cx - 26, HY + 96, 52, 76); fo(c, SKIN_M, 3.5)
    for sg in (-1, 1): ell(c, cx + sg * 103, HY + 10, 16, 24); fo(c, SKIN_M, 3.5)
    ell(c, cx, HY, 102, 124); fo(c, SKIN_M)
    c.move_to(cx - 104, HY - 20); c.curve_to(cx - 120, HY - 170, cx + 115, HY - 178, cx + 104, HY - 25)
    c.curve_to(cx + 96, HY - 70, cx + 70, HY - 78, cx + 40, HY - 76); c.curve_to(cx + 10, HY - 96, cx - 40, HY - 92, cx - 70, HY - 74)
    c.curve_to(cx - 88, HY - 66, cx - 98, HY - 50, cx - 104, HY - 20); c.close_path(); fo(c, HAIR_M)
    face(c, cx, expr, t, woman=False)

def face(c, cx, expr, t, woman):
    ey = HY - 2; ex = 40; c.set_line_cap(1)
    blink = (t % (4.1 if woman else 3.6)) < 0.13 and expr in ("normal", "smile", "blush")
    C(c, INKC); c.set_line_width(4)
    for sg in (-1, 1):   # brows
        bx = cx + sg * ex; up = 10 if expr == "shock" else 0
        c.move_to(bx - 18, ey - 40 - up); c.curve_to(bx - 6, ey - 48 - up, bx + 8, ey - 48 - up, bx + 18, ey - 42 - up); c.stroke()
    for sg in (-1, 1):   # eyes
        bx = cx + sg * ex
        if expr == "laugh" or blink or (expr == "wink" and sg == 1):
            c.move_to(bx - 14, ey + 2); c.curve_to(bx - 6, ey - 10, bx + 6, ey - 10, bx + 14, ey + 2); C(c, INKC); c.set_line_width(4); c.stroke()
        elif expr == "hearts":
            heart_path(c, bx, ey, 21); C(c, (232, 70, 90)); c.fill_preserve(); C(c, INKC); c.set_line_width(3); c.stroke()
        elif expr == "shock":
            ell(c, bx, ey, 17, 19); C(c, WHITE); c.fill_preserve(); C(c, INKC); c.set_line_width(3.5); c.stroke(); ell(c, bx, ey + 1, 7, 7); C(c, INKC); c.fill()
        else:
            ell(c, bx, ey, 9.5, 11.5); C(c, INKC); c.fill(); ell(c, bx + 3, ey - 4, 3, 3); C(c, WHITE); c.fill()
    c.move_to(cx + 4, ey + 20); c.curve_to(cx - 6, ey + 34, cx - 8, ey + 44, cx + 6, ey + 46); C(c, INKC); c.set_line_width(3.2); c.stroke()  # nose
    ca = 0.85 if expr in ("blush", "hearts", "laugh", "wink") else (0.55 if woman else 0.0)
    if ca:
        for sg in (-1, 1): ell(c, cx + sg * 62, ey + 40, 20 if ca > 0.6 else 17, 15 if ca > 0.6 else 13); C(c, CHEEK, ca); c.fill()
    my = ey + 66
    if expr == "shock":
        ell(c, cx, my + 4, 13, 17); C(c, (70, 30, 34)); c.fill_preserve(); C(c, INKC); c.set_line_width(3); c.stroke()
    elif expr == "laugh":
        c.move_to(cx - 30, my - 6); c.curve_to(cx - 26, my + 34, cx + 26, my + 34, cx + 30, my - 6); c.close_path(); C(c, (150, 40, 50)); c.fill_preserve(); C(c, INKC); c.set_line_width(3.5); c.stroke()
        ell(c, cx, my + 16, 12, 6); C(c, (232, 120, 120)); c.fill()
    else:
        w_ = 30 if expr in ("blush", "hearts", "wink", "smile") else 24
        c.move_to(cx - w_, my - 6); c.curve_to(cx - 10, my + 12, cx + 10, my + 12, cx + w_, my - 6); C(c, INKC); c.set_line_width(4); c.stroke()

def expr_at(who, t):
    ex = "normal"
    for t0, w_, e in EXPR:
        if w_ == who and t >= t0: ex = e
    return ex

def chars_layer(t):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, 820); c = cairo.Context(sf); c.translate(0, -(H - 820 - 100))
    woman(c, expr_at("w", t), t); man(c, expr_at("m", t), t)
    # reactions around the man
    for t0, kind in REACT:
        u = t - t0
        if u < 0 or u > 99: continue
        if kind == "stars":
            for i, (dx, dy, r) in enumerate(((-280, -260, 34), (-170, -250, 24), (-205, -150, 18))):
                k = back((u - i * 0.12) / 0.3); tw = 0.75 + 0.25 * math.sin(t * 6 + i)
                if k > 0: star_path(c, MAN_X + dx, HY + dy, r * k * tw); C(c, YEL); c.fill_preserve(); C(c, INKC); c.set_line_width(2.5); c.stroke()
        elif kind == "stars_w":
            for i, (dx, dy, r) in enumerate(((-150, -120, 22), (130, -110, 18))):
                k = back((u - i * 0.12) / 0.3) * (0.75 + 0.25 * math.sin(t * 6 + i))
                if k > 0: star_path(c, WOM_X + dx, HY + dy, r * k); C(c, YEL); c.fill_preserve(); C(c, INKC); c.set_line_width(2.5); c.stroke()
        elif kind == "crown":
            k = back(u / 0.35); y0 = HY - 168 - 60 * (1 - eo(u / 0.3)); s = 46 * k
            if s > 1:
                cx = MAN_X; c.move_to(cx - s, y0 + s * 0.55); c.line_to(cx - s, y0 - s * 0.35); c.line_to(cx - s * 0.5, y0 + s * 0.05); c.line_to(cx, y0 - s * 0.55)
                c.line_to(cx + s * 0.5, y0 + s * 0.05); c.line_to(cx + s, y0 - s * 0.35); c.line_to(cx + s, y0 + s * 0.55); c.close_path(); C(c, YEL); c.fill_preserve(); C(c, INKC); c.set_line_width(3.5); c.stroke()
        elif kind == "hearts":
            for i in range(6):
                v = (u - i * 0.35) % 2.1 if u > i * 0.35 else -1
                if v < 0: continue
                x = MAN_X + 80 + math.sin(v * 3 + i) * 22; y = HY - 150 - v * 120; r = 16 + (i % 3) * 3; a = clamp(1.6 - v * 0.8)
                heart_path(c, x, y, r); C(c, (236, 90, 110), a); c.fill_preserve(); C(c, INKC, a); c.set_line_width(2.5); c.stroke()
    b = np.ndarray((820, W, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]
    a = b[..., 3:4].astype(np.float32) / 255; rgb = np.where(a > 0, b[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255)
    return Image.fromarray(np.concatenate([rgb, a * 255], 2).astype(np.uint8), "RGBA")

# ---------------------------------------------------------------- text sprites
@functools.lru_cache(None)
def txt(s, size, col=INKC, ruq=False, wt=760):
    f = RUQ(size) if ruq else BALOO(size, wt); bb = f.getbbox(s, direction="rtl")
    im = Image.new("RGBA", (bb[2] - bb[0] + 30, bb[3] - bb[1] + 30)); ImageDraw.Draw(im).text((15 - bb[0], 15 - bb[1]), s, font=f, fill=col + (255,), direction="rtl"); return im
@functools.lru_cache(None)
def marker(w, h):
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.polygon([(4, 6), (w, 0), (w - 4, h - 4), (0, h)], fill=YEL + (255,)); return im
def hl_line(img, cy, pre, hl, size, t0, t, cx=540, dx=0):
    """«pre [hl]» right-to-left with a yellow marker sweeping behind hl"""
    u = t - t0
    if u < 0: return
    a = eo(u / 0.3); P = txt(pre, size) if pre else None; Hh = txt(hl, size)
    gap = 18 if pre else 0; wp = P.width - 30 if P else 0; wh = Hh.width - 30; tot = wp + gap + wh
    xr = cx + tot / 2 + dx
    if P: paste(img, P, xr - wp / 2, cy, a)
    hx = xr - wp - gap - wh / 2; mk = clamp((u - 0.15) / 0.35)
    if mk > 0:
        mw = int((wh + 24) * eo(mk)); M = marker(max(2, mw), int(size * 0.62))
        paste(img, M, hx + (wh + 24) / 2 - mw / 2, cy + size * 0.12, 1)
    paste(img, Hh, hx, cy, a)
@functools.lru_cache(None)
def bubble_img(text, tail_x):
    f = BALOO(50, 720); lines = [text]
    if f.getlength(text, direction="rtl") > 880:
        ws = text.split(); best = None
        for i in range(1, len(ws)):
            a_, b_ = " ".join(ws[:i]), " ".join(ws[i:]); m = max(f.getlength(a_, direction="rtl"), f.getlength(b_, direction="rtl"))
            if best is None or m < best[0]: best = (m, [a_, b_])
        lines = best[1]
    bw, lh = 960, 64; bh = 70 + lh * len(lines); im = Image.new("RGBA", (bw + 30, bh + 70)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 14, bw + 12, bh + 14), 40, fill=(196, 186, 206, 255))
    tri = [(tail_x - 26, bh - 2), (tail_x + 26, bh - 2), (tail_x, bh + 52)]
    d.rounded_rectangle((2, 2, bw, bh), 40, fill=WHITE + (255,), outline=INKC + (255,), width=5)
    d.polygon(tri, fill=WHITE + (255,)); d.line([tri[0], tri[2], tri[1]], fill=INKC + (255,), width=5, joint="curve")
    for j, l in enumerate(lines): d.text((bw / 2, 35 + lh * j + lh / 2), l, font=f, fill=INKC + (255,), anchor="mm", direction="rtl")
    return im
@functools.lru_cache(None)
def num_img(n):
    im = Image.new("RGBA", (130, 130)); d = ImageDraw.Draw(im); d.ellipse((8, 8, 122, 122), fill=YEL + (255,), outline=INKC + (255,), width=5)
    d.text((65, 70), n, font=BALOO(64, 800), fill=INKC + (255,), anchor="mm"); return im
@functools.lru_cache(None)
def stamp_img(s):
    f = RUQ(118); w = int(f.getlength(s, direction="rtl")) + 110; h = 190
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, w - 8, h - 8), 22, outline=BURG + (255,), width=8)
    d.text((w / 2, h / 2 + 6), s, font=f, fill=BURG + (255,), anchor="mm", direction="rtl"); return im.rotate(8, expand=True, resample=Image.BICUBIC)
@functools.lru_cache(None)
def pill(s):
    f = BALOO(52, 800); w = int(f.getlength(s, direction="rtl")) + 90; h = 104
    im = Image.new("RGBA", (w + 14, h + 14)); d = ImageDraw.Draw(im); d.rounded_rectangle((10, 12, w + 10, h + 12), 52, fill=(150, 120, 60, 255))
    d.rounded_rectangle((2, 2, w, h), 52, fill=YEL + (255,), outline=INKC + (255,), width=5); d.text((w / 2, h / 2 + 4), s, font=f, fill=INKC + (255,), anchor="mm", direction="rtl"); return im
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
BOOK = fit(Image.open("assets/book.png").convert("RGBA"), 380); APP = fit(Image.open("assets/app.png").convert("RGBA"), 360)
LOGO = fit(Image.open("assets/logo.png").convert("RGBA"), 190); LOGO_S = fit(LOGO, 58)

def paste(img, im, cx, cy, a=1.0, s=1.0, rot=0.0):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if abs(rot) > 0.05: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if a < 0.999: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x = int(cx - im.width / 2); y = int(cy - im.height / 2)
    l, t_ = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t_: img.alpha_composite(im.crop((l, t_, r, b)), (x + l, y + t_))

# ---------------------------------------------------------------- expression / reaction schedule
EXPR = [(0, "w", "smile"), (0, "m", "normal")]; REACT = []
EXPR += [(HOOK.get("shock", 1.4), "m", "shock"), (HOOK.get("shock", 1.4) + 1.1, "m", "blush")]; REACT += [(HOOK.get("shock", 1.4) + 1.1, "stars")]
for i, it in enumerate(ITEMS):
    t0 = T_ITEMS[i]; EXPR += [(t0, "m", "normal"), (t0, "w", "smile")]
    for off, who, e in it.get("expr", []): EXPR.append((t0 + off, who, e))
    for off, k in it.get("react", []): REACT.append((t0 + off, k))
EXPR += [(T_CTA, "m", "hearts"), (T_CTA + 0.4, "w", "wink")]; REACT += [(T_CTA, "hearts")]
EXPR.sort(key=lambda e: e[0]); REACT.sort()
def react_alive():   # reactions end when the next item starts
    out = []
    for t0, k in REACT:
        nxt = min([s for s in T_ITEMS + [T_CTA, DUR + 9] if s > t0 + 0.01])
        out.append((t0, k, nxt))
    return out
RA = react_alive()

# ---------------------------------------------------------------- render
def slide(t, t_end):   # block slides out to the left during the last 0.4 s
    return -1150 * eo((t - (t_end - 0.4)) / 0.4)

def render(t):
    img = BGIMG.copy()
    ImageDraw.Draw(img).text((540, 165), SPEC.get("HANDLE", "د. مها أحمد"), font=BALOO(34, 700), fill=GREY + (255,), anchor="mm", direction="rtl")
    global REACT
    REACT = [(t0, k) for t0, k, end in RA if t < end]
    img.alpha_composite(chars_layer(t), (0, H - 820 - 100))
    for t0, k in REACT:
        if k == "haha" and t >= t0:
            u = t - t0; a_ = eo(u / 0.2) * (1 if u < 2.6 else clamp(1 - (u - 2.6) / 0.3))
            paste(img, txt("ههه", 46, BURG, wt=800), MAN_X + 135, HY - 160 + math.sin(t * 10) * 5, a_, back(u / 0.3), rot=18)
    if t < HOOK_D:
        dx = slide(t, HOOK_D); h = HOOK
        u = t - h.get("t_title", 0.15)
        if u > 0:
            T = txt(h["title"], 120, wt=800); k = back(u / 0.35)
            paste(img, marker(T.width - 10, 58), 540 + dx, 372, eo((u - 0.15) / 0.3))
            paste(img, T, 540 + dx, 345, 1, k)
        u = t - h.get("t_sub", 0.6)
        if u > 0: paste(img, txt(h["sub"], 62), 540 + dx, 455 + 16 * (1 - eo(u / 0.3)), eo(u / 0.3))
        u = t - h.get("shock", 1.4)
        if u > 0: k = clamp(u / 0.2); paste(img, stamp_img(h["stamp"]), 540 + dx, 600, k, 1.9 - 0.9 * eo(k))
        u = t - h.get("t_line", 2.2)
        if u > 0: paste(img, txt(h["line"], 62), 540 + dx, 760 + 16 * (1 - eo(u / 0.3)), eo(u / 0.3))
    for i, it in enumerate(ITEMS):
        t0 = T_ITEMS[i]; t1 = T_NEXT[i]
        if not (t0 <= t < t1): continue
        u = t - t0; dx = slide(t, t1) if i < len(ITEMS) else 0
        paste(img, num_img(it["n"]), 540 + dx, 315, 1, back(u / 0.3))
        ub = u - it.get("t_bubble", 0.55)
        if ub > 0:
            B = bubble_img(it["bubble"], it.get("tail", 330)); k = back(ub / 0.45); rot = -7 * (1 - eo(ub / 0.5)) + 1.5 * math.sin(ub * 9) * max(0, 1 - ub / 0.6)
            paste(img, B, 540 + dx + 60 * (1 - eo(ub / 0.3)), 690 + B.height / 2 - 70, eo(ub / 0.15), 0.85 + 0.15 * k, rot)
        hl_line(img, 470, it["pre"], it["hl"], 58, t0 + it.get("t_line", 3.0), t, dx=dx)
    if t >= T_CTA:
        u = t - T_CTA; c = CTA
        paste(img, txt(c["l1"], 62), 690, 330 + 14 * (1 - eo(u / 0.3)), eo(u / 0.3))
        if u > 1.2: v = u - 1.2; paste(img, txt(c["l2"], 62, BURG), 690, 420 + 14 * (1 - eo(v / 0.3)), eo(v / 0.3))
        if u > 2.0:
            v = u - 2.0; k = eo(v / 0.45)
            paste(img, BOOK, 245 - 420 * (1 - k), 560 + 6 * math.sin(t * 2), 1); paste(img, APP, 375 - 420 * (1 - k), 600 - 6 * math.sin(t * 2), 1)
            paste(img, txt(c["l3"], 66, ruq=True), 690, 515 + 14 * (1 - k), k)
        if u > 3.2:
            v = u - 3.2; paste(img, pill(c.get("link", "الرابط أعلى صفحتي")), 690, 640, eo(v / 0.12), back(v / 0.35) * (1 + 0.025 * math.sin(t * 6)))
    # floating watermark (logo + name), like the reference's handle tag
    wa = 0.55 * (0.6 + 0.4 * math.sin(t * 1.3)) * (1 - eo((t - T_CTA) / 0.3))
    paste(img, LOGO_S, 972, 492, wa); paste(img, txt("د. مها أحمد", 30, (150, 140, 130), wt=600), 972, 548, wa)
    if t >= T_END:
        u = t - T_END; k = eo(u / 0.4)
        ov = Image.new("RGBA", (W, H), (34, 30, 28, int(200 * k))); img.alpha_composite(ov)
        paste(img, LOGO, 540, 740, k, 0.85 + 0.15 * back(u / 0.4)); paste(img, txt("د. مها أحمد", 56, (240, 226, 200), wt=800), 540, 880, k)
    return img.convert("RGB")

# ---------------------------------------------------------------- SFX
def sfx_times():
    h = HOOK; ev = [(h.get("t_title", 0.15), "pop"), (h.get("t_sub", 0.6), "tick"), (h.get("shock", 1.4), "stamp"), (h.get("t_line", 2.2), "tick"),
                    (h.get("shock", 1.4) + 1.1, "sparkle"), (HOOK_D - 0.4, "swoosh")]
    for i, it in enumerate(ITEMS):
        t0 = T_ITEMS[i]; ev += [(t0, "pop"), (t0 + it.get("t_bubble", 0.55), "bubble"), (t0 + it.get("t_line", 3.0), "tick"), (t0 + it.get("t_line", 3.0) + 0.15, "marker")]
        for off, k in it.get("react", []): ev.append((t0 + off, {"crown": "ding", "stars": "sparkle", "stars_w": "sparkle", "hearts": "hearts", "haha": "giggle"}[k]))
        for off, who, e in it.get("expr", []):
            if e == "shock": ev.append((t0 + off, "boing"))
        ev.append((T_NEXT[i] - 0.4, "swoosh"))
    ev += [(T_CTA, "hearts"), (T_CTA, "tick"), (T_CTA + 1.2, "tick"), (T_CTA + 2.0, "whoosh"), (T_CTA + 3.2, "ting"), (T_END, "shimmer")]
    return sorted(ev)
def audio():
    SR = 48000; n = int((DUR + 0.5) * SR); out = np.zeros(n); rng = np.random.default_rng(1)
    def add(t0, x):
        i = int(t0 * SR); x = x[:max(0, n - i)]; out[i:i + len(x)] += x
    def M(d): return np.arange(int(d * SR)) / SR
    def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
    for t0, kd in sfx_times():
        if kd == "pop":
            m = M(.1); f = 600 + 600 * np.exp(-m * 35); add(t0, 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 40))
        elif kd == "bubble":
            m = M(.16); f = 300 + 900 * (m / .16); add(t0, 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 18))
        elif kd == "tick":
            for k in range(4): m = M(.025); add(t0 + k * 0.06, 0.05 * rng.normal(0, 1, len(m)) * np.exp(-m * 220))
        elif kd == "marker":
            m = M(.32); add(t0, 0.07 * lp(rng.normal(0, 1, len(m)), 3) * np.sin(np.pi * m / .32))
        elif kd == "stamp":
            m = M(.45); add(t0, 0.55 * np.sin(2 * np.pi * (110 - 60 * m) * m) * np.exp(-m * 10) + 0.18 * lp(rng.normal(0, 1, len(m)), 2) * np.exp(-m * 45))
        elif kd == "sparkle":
            for k, f in enumerate((2637, 3136, 3951, 4699)): m = M(.35); add(t0 + k * 0.05, 0.05 * np.sin(2 * np.pi * f * m) * np.exp(-m * 10))
        elif kd == "ding":
            for k, f in enumerate((1568, 2093)): m = M(.8); add(t0 + k * 0.09, 0.14 * (np.sin(2 * np.pi * f * m) + 0.3 * np.sin(4 * np.pi * f * m)) * np.exp(-m * 5))
        elif kd == "hearts":
            for k in range(3): m = M(.12); f = 900 + 300 * k; add(t0 + k * 0.12, 0.12 * np.sin(2 * np.pi * np.cumsum(f + 600 * m) / SR) * np.exp(-m * 25))
        elif kd == "giggle":
            for k in range(4): m = M(.07); add(t0 + k * 0.1, 0.12 * np.sin(2 * np.pi * (700 + 80 * k) * m) * np.exp(-m * 40))
        elif kd == "boing":
            m = M(.4); add(t0, 0.2 * np.sin(2 * np.pi * np.cumsum(200 + 150 * np.sin(m * 40) * np.exp(-m * 6)) / SR) * np.exp(-m * 7))
        elif kd in ("swoosh", "whoosh"):
            d = .32 if kd == "swoosh" else .6; m = M(d); e = np.sin(np.pi * m / d) ** 2; add(max(0, t0 - 0.05), (0.35 if kd == "swoosh" else 0.5) * lp(rng.normal(0, 1, len(m)), 14) * e)
        elif kd == "ting":
            m = M(1.2); add(t0, 0.14 * (np.sin(2 * np.pi * 1760 * m) + 0.5 * np.sin(2 * np.pi * 2640 * m)) * np.exp(-m * 3.5))
        elif kd == "shimmer":
            for k, f in enumerate((2093, 2637, 3136, 4186, 3520)): m = M(.5); add(t0 + k * 0.06, 0.05 * np.sin(2 * np.pi * f * m) * np.exp(-m * 8))
    out *= 0.9 / max(1e-6, np.abs(out).max())
    w = wave.open(f"{VID}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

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
