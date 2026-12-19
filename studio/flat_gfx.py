"""Motion-graphics layer for the flat cartoon reels: kinetic calligraphy words, ✅/❌ comparison cards,
bar charts (relative, no numbers), gauges, icon rows, checklists, arrows. Called from flat_engine.draw_el.
All elements take x, y (centre) and animate in from their start time u=0."""
import math, functools
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import cairocffi as cairo

FD = "fonts/"
RED, DARK, CREAM, GREEN = (178, 18, 28), (24, 20, 20), (252, 246, 240), (24, 140, 72)
GOLD = (255, 206, 60)
DARKBG = False   # set by flat_engine when the reel uses a dark background (white captions)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 1.70158 * 1.3; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
@functools.lru_cache(None)
def F(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)

def card(w, h, fill, r=34, shadow=True, outline=None):
    im = Image.new("RGBA", (w + 40, h + 50)); d = ImageDraw.Draw(im)
    if shadow:
        sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).rounded_rectangle((20, 34, w + 20, h + 34), r, fill=(0, 0, 0, 70))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(im).rounded_rectangle((20, 20, w + 20, h + 20), r, fill=fill, outline=outline, width=6 if outline else 0)
    return im

@functools.lru_cache(None)
def word_img(txt, style, size):
    fn = {"ruqaa": "ArefRuqaa-Bold.ttf", "bold": "Lalezar-Regular.ttf", "kufi": "Alexandria.ttf"}.get(style, "Lalezar-Regular.ttf")
    f = F(fn, size)
    while f.getlength(txt, direction="rtl") > 900 and size > 60: size -= 6; f = F(fn, size)
    bb = f.getbbox(txt, direction="rtl"); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    if style == "ruqaa":   # calligraphy in red with cream stroke, no box
        im = Image.new("RGBA", (tw + 80, th + 90)); ImageDraw.Draw(im).text((40 - bb[0], 45 - bb[1]), txt, font=f, fill=(GOLD if DARKBG else RED) + (255,), direction="rtl", stroke_width=7, stroke_fill=(DARK if DARKBG else CREAM) + (255,))
        return im
    im = card(tw + 90, th + 70, RED if style != "dark" else DARK, r=28)
    ImageDraw.Draw(im).text((20 + 45 - bb[0], 20 + 35 - bb[1]), txt, font=f, fill=CREAM + (255,), direction="rtl")
    return im

def label(txt, size=46, col=DARK, fn="Tajawal-ExtraBold.ttf"):
    f = F(fn, size); bb = f.getbbox(txt, direction="rtl")
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 24)); ImageDraw.Draw(im).text((10 - bb[0], 12 - bb[1]), txt, font=f, fill=col + (255,), direction="rtl"); return im

def mark(ok, size):   # crisp ✅/❌ disc drawn with cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s); r = size / 2
    c.arc(r, r, r - 3, 0, 2 * math.pi); c.set_source_rgb(*[v / 255 for v in (GREEN if ok else RED)]); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(size * 0.13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if ok: c.move_to(size * .27, size * .53); c.line_to(size * .44, size * .70); c.line_to(size * .74, size * .34)
    else: c.move_to(size * .32, size * .32); c.line_to(size * .68, size * .68); c.move_to(size * .68, size * .32); c.line_to(size * .32, size * .68)
    c.stroke()
    import numpy as np
    b = np.ndarray((size, size, 4), np.uint8, s.get_data()).copy()[..., [2, 1, 0, 3]]
    return Image.fromarray(b, "RGBA")

def draw(img, t, u, kind, p, paste, emoji):
    x, y = p.get("x", 540), p.get("y", 1000)
    out = p.get("out"); fade = 1 - eo((t - out) / 0.25) if out and t > out else 1
    if kind == "word":          # kinetic word: slams in (scale 1.6 -> 1), optional strike / underline
        im = word_img(p["txt"], p.get("style", "bold"), p.get("size", 120)).copy()
        k = clamp(u / 0.22); s = 1.6 - 0.6 * eo(k) if p.get("slam", True) else back(u / 0.3)
        rot = p.get("rot", -4)
        if p.get("strike") and u > 0.35:   # red strike-through drawn across
            d = ImageDraw.Draw(im); v = eo((u - 0.35) / 0.25); d.line((30, im.height * 0.55, 30 + (im.width - 60) * v, im.height * 0.45), fill=(255, 255, 255, 255) if p.get("style") != "ruqaa" else DARK + (255,), width=12)
        if p.get("circle") and u > 0.2:   # hand-drawn red pen circle that draws itself around the word
            pad = 70; c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad)); c.alpha_composite(im, (pad, pad)); im = c
            d = ImageDraw.Draw(im); v = eo((u - 0.2) / 0.45); cx, cy = im.width / 2, im.height / 2 + 8
            rx, ry = im.width / 2 - 14, im.height / 2 - 18; a0 = math.radians(-30); span = (2 * math.pi + math.radians(40)) * v
            for kk in range(2):
                pts = [(cx + 5 * kk + rx * (1 + 0.05 * math.sin(3 * a + kk)) * math.cos(a), cy + 4 * kk + ry * (1 + 0.05 * math.sin(3 * a + kk)) * math.sin(a) * (1 + 0.08 * i / 60))
                       for i in range(61) for a in [a0 + span * i / 60]]
                d.line(pts, fill=(230, 30, 40, 255), width=9 - 3 * kk, joint="curve")
        im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
        paste(img, im, x, y, k * fade, s)
    elif kind == "vs":          # two cards side by side: ❌ left label vs ✅ right label (RTL: right = good)
        for i, (ok, txt, cx) in enumerate(((False, p["bad"], x - 245), (True, p["good"], x + 245))):
            v = (u - i * 0.25) / 0.35
            if v <= 0: continue
            c = card(440, 300, CREAM + (255,), outline=GREEN if ok else RED); d = ImageDraw.Draw(c)
            c.alpha_composite(mark(ok, 110), (20 + 165, 40))
            lb = label(txt, 50 if len(txt) < 12 else 40); c.alpha_composite(lb, (20 + 220 - lb.width // 2, 175))
            paste(img, c, cx, y, eo(v) * fade, back(v))
        if u > 0.5:   # round badge on top of both cards
            bd = Image.new("RGBA", (130, 130), (0, 0, 0, 0)); ImageDraw.Draw(bd).ellipse((4, 4, 126, 126), fill=DARK + (255,), outline=(255, 255, 255, 255), width=6)
            lb = label("VS", 56, (255, 255, 255), "Lalezar-Regular.ttf"); bd.alpha_composite(lb, (65 - lb.width // 2, 65 - lb.height // 2))
            paste(img, bd, x, y, eo((u - 0.5) / 0.2) * fade, back((u - 0.5) / 0.3))
    elif kind == "bars":        # relative bar chart: [(label, 0..1, good?)], grows up; no numbers (illustrative only)
        items = p["items"]; n = len(items); bw = 170; gap = 70; total = n * bw + (n - 1) * gap; base = y + 210
        panel = card(total + 120, 560, CREAM + (235,), r=30); paste(img, panel, x, y + 20, eo(u / 0.25) * fade)
        for i, (lab, val, good) in enumerate(items):
            cx = x + total / 2 - bw / 2 - i * (bw + gap)   # RTL order: first item on the right
            v = eo((u - 0.25 - i * 0.18) / 0.6); hh = max(4, int(380 * val * v))
            bar = Image.new("RGBA", (bw, hh)); ImageDraw.Draw(bar).rounded_rectangle((0, 0, bw - 1, hh - 1), 18, fill=(GREEN if good else RED) + (255,))
            paste(img, bar, cx, base - hh / 2, fade)
            paste(img, label(lab, 40), cx, base + 42, eo((u - 0.3 - i * 0.18) / 0.3) * fade)
            if v > 0.95 and p.get("marks", True): paste(img, mark(good, 70), cx, base - hh - 48, fade, back((u - 0.85 - i * 0.18) / 0.3))
    elif kind == "gauge":       # semicircle meter, needle sweeps from a to b (0..1), red zone on the right end
        R = 230; w_, h_ = 2 * R + 80, R + 120
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_); c = cairo.Context(s); cx, cy = w_ / 2, R + 40
        for k_, col in enumerate(((24, 140, 72), (240, 180, 40), (178, 18, 28))):
            c.arc(cx, cy, R, math.pi + k_ * math.pi / 3, math.pi + (k_ + 1) * math.pi / 3); c.set_line_width(46); c.set_source_rgb(*[v_ / 255 for v_ in col]); c.stroke()
        v = p.get("a", 0.1) + (p.get("b", 0.9) - p.get("a", 0.1)) * eo((u - 0.2) / 0.8) + 0.015 * math.sin(t * 20) * (u > 1)
        ang = math.pi + v * math.pi; c.set_source_rgb(.1, .08, .08); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx, cy); c.line_to(cx + (R - 40) * math.cos(ang), cy + (R - 40) * math.sin(ang)); c.stroke(); c.arc(cx, cy, 24, 0, 2 * math.pi); c.fill()
        import numpy as np
        b = np.ndarray((h_, w_, 4), np.uint8, s.get_data()).copy()[..., [2, 1, 0, 3]]; g = Image.fromarray(b, "RGBA")
        paste(img, g, x, y, eo(u / 0.25) * fade, back(u / 0.35))
        if p.get("txt"): paste(img, label(p["txt"], 52, GOLD if DARKBG else RED), x, y + h_ / 2 + 20, eo((u - 0.3) / 0.3) * fade)
    elif kind == "icons":       # row of emoji icons with small labels popping one by one
        its = p["items"]; n = len(its); sp = p.get("sp", 250)
        for i, it in enumerate(its):
            ch, lab = (it, None) if isinstance(it, str) else it
            cx = x + (n - 1) * sp / 2 - i * sp; v = (u - i * 0.2) / 0.3
            if v <= 0: continue
            bub = card(190, 190, CREAM + (255,), r=95); bub.alpha_composite(emoji(ch, 120), (20 + 35, 20 + 35))
            paste(img, bub, cx, y + 6 * math.sin(t * 3 + i), eo(v) * fade, back(v))
            if lab: paste(img, label(lab, 40), cx, y + 140, eo(v) * fade)
    elif kind == "checks":      # vertical checklist [(ok, text)] ticking in
        for i, (ok, txt) in enumerate(p["items"]):
            v = (u - i * 0.3) / 0.3
            if v <= 0: continue
            row = card(760, 110, CREAM + (250,), r=26); row.alpha_composite(mark(ok, 80), (20 + 660, 35))
            lb = label(txt, 46); row.alpha_composite(lb, (20 + 640 - lb.width, 20 + 55 - lb.height // 2))
            paste(img, row, x + 60 * (1 - eo(v)), y + i * 135, eo(v) * fade)
    elif kind == "arrow":       # curved arrow from a to b (drawn on)
        (x0, y0), (x1, y1) = p["a"], p["b"]; v = eo(u / 0.45)
        lay = Image.new("RGBA", img.size); d = ImageDraw.Draw(lay); pts = []
        for k_ in range(31):
            s_ = k_ / 30 * v; mx, my = (x0 + x1) / 2, min(y0, y1) - p.get("bend", 160)
            pts.append(((1 - s_) ** 2 * x0 + 2 * (1 - s_) * s_ * mx + s_ ** 2 * x1, (1 - s_) ** 2 * y0 + 2 * (1 - s_) * s_ * my + s_ ** 2 * y1))
        d.line(pts, fill=RED + (int(255 * fade),), width=12, joint="curve")
        if v > 0.9:
            (ax, ay), (bx, by) = pts[-3], pts[-1]; ang = math.atan2(by - ay, bx - ax)
            d.polygon([(bx + 30 * math.cos(ang), by + 30 * math.sin(ang)), (bx + 26 * math.cos(ang + 2.3), by + 26 * math.sin(ang + 2.3)), (bx + 26 * math.cos(ang - 2.3), by + 26 * math.sin(ang - 2.3))], fill=RED + (int(255 * fade),))
        img.alpha_composite(lay)
    elif kind == "flashword":   # full-frame typographic punch: red band across the screen with a word
        k = eo(u / 0.15); band = Image.new("RGBA", (1080, 300), RED + (int(235 * k * fade),))
        img.alpha_composite(band, (0, int(y - 150)))
        paste(img, word_img(p["txt"], "ruqaa" if p.get("ruqaa") else "bold", 150) if p.get("ruqaa") else label(p["txt"], 130, CREAM, "Lalezar-Regular.ttf"), 540 + 60 * (1 - k), y, k * fade)
