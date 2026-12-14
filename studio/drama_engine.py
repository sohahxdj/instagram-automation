"""DRAMA-SCENES voiceover reels (reference: tasliya_final.mp4).
Black frame + one coloured spotlight pool per scene (pink / moon-blue / amber / fog / wine / violet / split red|amber),
slim black silhouettes with rim light, paper grain + film scratches + dust, minimal props (moon, balloons, lit window,
stairs, rain, house, sofa + thought bubbles, falling notes, firework, sunset), short centred captions (2-3 words) with
red key words, hard cuts, and THE HOOK PAUSE: after the hook sentence the screen cuts to black (one grey glitch bar) and
both voice and music go silent for FREEZE[1] s, then the story carries on.
usage (from studio/): VID=../reels/x python3 drama_engine.py stills t.. | dur | audio | <f0> <f1>
spec.py (times = ORIGINAL voice time): VDUR, FREEZE=(t_pause, gap), PH=[(t, 'phrase', 'red words')],
  SCENES=[dict(t=, set=, figs=[dict(k='m'|'w', pose=, x=, s=1, flip=0, walk=(x1, t1, d), t0=)], props=[(name, {..})], cy=)]"""
import os, sys, math, functools, random, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
VID = os.environ.get("VID", "f01")
SP = {}; exec(open(f"{VID}/spec.py", encoding="utf-8").read(), SP)
W, H, FPS = 1080, 1920, 30
TP, GAP = SP.get("FREEZE", (0, 0)); VDUR = SP["VDUR"]; DUR = VDUR + GAP
SC = SP["SCENES"]; PH = SP["PH"]
for i, s in enumerate(SC): s["e"] = SC[i + 1]["t"] if i + 1 < len(SC) else VDUR + 1
RED = (236, 72, 64); WHITE = (250, 244, 236)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t): t = clamp(t); c = 2.0; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
@functools.lru_cache(None)
def font(n, s): return ImageFont.truetype("fonts/" + n, s, layout_engine=ImageFont.Layout.RAQM)
def v2s(t): return t if t < TP else (TP if t < TP + GAP else t - GAP)
def s2v(t): return t if t < TP else t + GAP
def paste(img, im, cx, cy, a=1.0, s=1.0, anchor="c"):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.01: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 0.99: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x = int(cx - im.width / 2); y = int(cy - im.height / 2) if anchor == "c" else int(cy - im.height)
    img.alpha_composite(im, (x, y)) if x >= 0 and y >= 0 and x + im.width <= img.width and y + im.height <= img.height else _safe(img, im, x, y)
def _safe(img, im, x, y):
    l, t_ = max(0, -x), max(0, -y); r, b = min(im.width, img.width - x), min(im.height, img.height - y)
    if r > l and b > t_: img.alpha_composite(im.crop((l, t_, r, b)), (x + l, y + t_))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------------------------------------------------------------- sets: spotlight pools on black + paper texture
PAPER = np.asarray(Image.fromarray((np.random.default_rng(2).normal(128, 16, (H // 3, W // 3))).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5)), np.float32)[..., None] / 128
def pool(cols, cx=540, cy=900, rx=620, ry=900, p=1.3):
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2); k = np.clip(1 - d, 0, 1) ** p
    c0, c1 = np.array(cols[0], np.float32), np.array(cols[1], np.float32)
    return k[..., None] * (c1 + (c0 - c1) * k[..., None])
SETS = {   # name: (pool colours (centre, edge), rim colour, rim side)
    "pink": (((235, 120, 190), (120, 30, 90)), (255, 150, 210), 1),
    "moon": (((70, 80, 140), (24, 26, 60)), (200, 210, 255), 1),
    "blue": (((150, 170, 220), (50, 60, 110)), (230, 236, 255), 0),
    "amber": (((236, 170, 100), (140, 80, 40)), (255, 214, 150), 1),
    "fog": (((150, 148, 150), (60, 58, 62)), (220, 220, 220), 0),
    "violet": (((120, 90, 130), (40, 28, 56)), (255, 210, 150), 1),
    "rain": (((60, 70, 120), (20, 22, 50)), (240, 230, 220), -1),
    "wine": (((190, 50, 70), (90, 14, 34)), (255, 160, 150), 1),
    "room": (((160, 160, 170), (60, 60, 70)), (230, 230, 240), 0),
    "split": (((0, 0, 0), (0, 0, 0)), (255, 200, 140), 1),
    "night": (((40, 30, 70), (16, 12, 34)), (255, 200, 140), 1),
    "sunset": (((120, 60, 50), (40, 16, 20)), (255, 180, 120), 0),
}
@functools.lru_cache(None)
def set_bg(name):
    cols = SETS[name][0]
    if name == "split":
        a = np.zeros((H, W, 3), np.float32)
        l = pool(((210, 50, 80), (110, 20, 40)), 300, 900, 520, 1000); r = pool(((230, 170, 90), (120, 70, 30)), 780, 900, 520, 1000)
        a[:, :540] = l[:, :540]; a[:, 540:] = r[:, 540:]; a[:, 538:541] = 200
    elif name == "fog":
        a = pool(cols, 540, 820, 700, 900)
        for y, rx, k in ((620, 420, .5), (700, 380, .45), (780, 440, .4)): a += pool(((200, 200, 205), (120, 120, 125)), 540, y, rx, 60, 1.0) * k
    elif name == "sunset":
        a = pool(cols, 540, 1050, 700, 900); a += pool(((255, 190, 120), (200, 90, 60)), 540, 1180, 420, 420, 0.8) * 0.9
        a[1180:] *= 0.35
    else:
        a = pool(cols, 540, 860 if name != "pink" else 700, 640, 980)
    return a * PAPER

# ---------------------------------------------------------------- silhouettes (cairo) + rim light
def catmull(c, pts, close=True):
    n = len(pts); c.move_to(*pts[0])
    rng = range(n if close else n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        if not close: p0 = pts[max(i - 1, 0)]; p3 = pts[min(i + 2, n - 1)]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if close: c.close_path()
POSES = {  # right arm (a1, a2), left arm (a1, a2) degrees from 'down', + = outward ; legs (r, l) ; head drop
    "stand": ((7, 3), (7, 3), (3, 3), 0), "reach": ((78, 86), (6, 2), (3, 3), 0), "up": ((158, 172), (8, 4), (3, 3), 0),
    "phone": ((10, 200), (7, 3), (3, 3), 6), "cross": ((22, 248), (22, 248), (3, 3), 0), "sad": ((3, -2), (3, -2), (2, 2), 22),
    "walk": ((7, 3), (7, 3), (16, -16), 0), "face": ((14, 196), (14, 196), (3, 3), 18), "point": ((65, 70), (7, 3), (3, 3), 0),
    "wait": ((10, 4), (12, 200), (2, 6), 4), "hold": ((40, 70), (7, 3), (3, 3), 0),
}
def limb(c, x, y, a1, a2, L1, L2, wd, side):
    ex = x + side * L1 * math.sin(math.radians(a1)); ey = y + L1 * math.cos(math.radians(a1))
    hx = ex + side * L2 * math.sin(math.radians(a2)); hy = ey + L2 * math.cos(math.radians(a2))
    c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x, y); c.line_to(ex, ey); c.line_to(hx, hy); c.stroke(); return hx, hy
def figure(c, kind, pose, ph=0.0):
    ra, la, legs, drop = POSES[pose]; c.set_source_rgb(0, 0, 0)
    sw = math.sin(ph) if pose == "walk" else 0
    if pose == "walk": ra = (7 - 18 * sw, 3 - 22 * sw); la = (7 + 18 * sw, 3 + 22 * sw); legs = (20 * sw, -20 * sw)
    hx, hy = 6 * drop / 22, -700 + drop
    if kind == "m":
        c.save(); c.translate(hx, hy); c.scale(1, 1.22); c.arc(0, 0, 33, 0, 2 * math.pi); c.restore(); c.fill()
        c.rectangle(-13, -668 + drop * .5, 26, 40); c.fill()
        catmull(c, [(-60, -628), (0, -640), (60, -628), (64, -560), (48, -470), (42, -380), (-42, -380), (-48, -470), (-64, -560)]); c.fill()
        for side, (a, b) in ((1, legs), (-1, legs[::-1])):
            limb(c, 20 * side, -400, a if side == 1 else -a, (a if side == 1 else -a) * 0.6, 200, 200, 40, side)
        for side, (a1, a2) in ((1, ra), (-1, la)): hand = limb(c, 54 * side, -612, a1, a2, 150, 140, 28, side)
        for side in (1, -1):
            fx = 20 * side + side * 400 * math.sin(math.radians((legs[0] if side == 1 else -legs[1]) * 0.8)); c.save(); c.translate(fx + 14 * side, -6); c.scale(1.9, 1); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore(); c.fill()
    else:
        hem = 74 + 8 * abs(sw); k = 14 * sw
        catmull(c, [(-44, -628), (0, -636), (44, -628), (52, -560), (46, -470), (40, -400), (52 + k * .3, -260), (hem - 6 + k, -110), (hem + k, -12), (0, -6), (-hem + k, -12), (-hem + 6 + k, -110), (-52 + k * .3, -260), (-40, -400), (-46, -470), (-52, -560)]); c.fill()
        catmull(c, [(hx - 38, hy + 6), (hx - 34, hy - 38), (hx, hy - 52), (hx + 34, hy - 38), (hx + 38, hy + 6), (hx + 50, hy + 70), (hx + 52, hy + 104), (hx, hy + 112), (hx - 52, hy + 104), (hx - 50, hy + 70)]); c.fill()
        for side, (a1, a2) in ((1, ra), (-1, la)): limb(c, 44 * side, -600, a1, a2, 150, 140, 24, side)
@functools.lru_cache(None)
def sil(kind, pose, sc, flip, setn, phq=0):
    w, h = int(520 * sc), int(820 * sc)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.translate(w / 2, h - 6 * sc); c.scale(sc * (-1 if flip else 1), sc)
    figure(c, kind, pose, phq * 2 * math.pi / 12)
    al = np.ndarray((h, w, 4), np.uint8, sf.get_data())[..., 3].astype(np.float32) / 255
    rim, side = SETS[setn][1], SETS[setn][2]; sh = max(3, int(6 * sc))
    if side: e = np.clip(al - np.roll(al, side * sh, 1), 0, 1)
    else: e = np.clip(al - np.roll(al, sh, 0), 0, 1) + 0.5 * np.clip(al - np.roll(al, sh, 1), 0, 1) + 0.5 * np.clip(al - np.roll(al, -sh, 1), 0, 1)
    ring = np.clip(al - np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)), np.float32) / 255, 0, 1) * 0.35
    e = np.clip(np.asarray(Image.fromarray((np.clip(e + ring, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255 * al * 1.4, 0, 1)
    rgb = np.zeros((h, w, 3), np.float32) + 6; rgb = rgb * (1 - e[..., None]) + e[..., None] * np.array(rim, np.float32)
    return Image.fromarray(np.concatenate([rgb, al[..., None] * 255], 2).clip(0, 255).astype(np.uint8), "RGBA")
@functools.lru_cache(None)
def phone_glow():
    im = Image.new("RGBA", (200, 200)); d = ImageDraw.Draw(im); d.ellipse((20, 20, 180, 180), fill=(120, 150, 255, 150)); im = im.filter(ImageFilter.GaussianBlur(24))
    ImageDraw.Draw(im).rounded_rectangle((84, 70, 116, 128), 6, fill=(200, 215, 255, 255)); return im
def hand_pos(kind, pose, sc, flip, x, y):
    ra = POSES[pose][0]; s = -1 if flip else 1
    ex = 54 + 150 * math.sin(math.radians(ra[0])); ey = -612 + 150 * math.cos(math.radians(ra[0]))
    hx = ex + 140 * math.sin(math.radians(ra[1])); hy = ey + 140 * math.cos(math.radians(ra[1]))
    return x + s * hx * sc, y - 6 * sc + hy * sc
def draw_figs(img, s, t):
    for f in s.get("figs", []):
        t0 = f.get("t0", s["t"]); u = t - t0
        if u < 0: continue
        x = f["x"]; y = f.get("y", 1560); sc = f.get("s", 1.0); pose = f.get("pose", "stand"); phq = 0
        if f.get("walk"):
            x1, t1, d = f["walk"]
            if t > t1: k = clamp((t - t1) / d); x = x + (x1 - x) * k; pose = "walk" if k < 1 else pose; phq = int((t - t1) * 1.7 * 12) % 12 if k < 1 else 0
        a = eo(u / 0.35); out = f.get("out")
        if out and t > out: a *= 1 - eo((t - out) / 0.4)
        im = sil(f.get("k", "m"), pose, round(sc, 2), f.get("flip", 0), s["set"], phq)
        paste(img, im, x, y, a, anchor="b")
        if pose == "phone":
            hx, hy = hand_pos(f.get("k", "m"), pose, sc, f.get("flip", 0), x, y); paste(img, phone_glow(), hx, hy - 20 * sc, a * (0.85 + 0.15 * math.sin(t * 5)), sc)

# ---------------------------------------------------------------- big profiles (hook close-up)
def profile_pts(x0, flip):
    P = [(-20, 330), (40, 430), (58, 560), (70, 640), (130, 760), (90, 800), (104, 838), (84, 858), (100, 890), (70, 950), (10, 1000), (-10, 1120), (20, 1250),
         (60, 1400), (80, 1920), (-560, 1920), (-520, 1300), (-380, 1150), (-280, 980), (-320, 720), (-300, 480), (-200, 340), (-100, 300)]
    return [(x0 + (-px if flip else px), py) for px, py in P]
@functools.lru_cache(None)
def faces_layer():
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
    lin = cairo.LinearGradient(0, 0, 540, 0); lin.add_color_stop_rgba(0, .14, .02, .1, 1); lin.add_color_stop_rgba(1, .45, .1, .32, 1)
    catmull(c, profile_pts(430, False)); c.set_source(lin); c.fill_preserve(); c.set_source_rgba(1, .62, .85, .9); c.set_line_width(5); c.stroke()
    rad = cairo.RadialGradient(800, 760, 60, 800, 760, 520); rad.add_color_stop_rgba(0, .93, .88, .82, 1); rad.add_color_stop_rgba(1, .55, .47, .42, 1)
    catmull(c, profile_pts(650, True)); c.set_source(rad); c.fill_preserve(); c.save(); c.clip(); c.set_source_rgba(.16, .04, .1, 1); c.move_to(400, 1000); c.line_to(560, 990); c.curve_to(640, 1010, 760, 1010, 860, 960); c.line_to(1080, 880); c.line_to(1080, 1920); c.line_to(400, 1920); c.close_path(); c.fill(); c.restore()
    catmull(c, profile_pts(650, True)); c.set_source_rgba(1, .8, .75, .5); c.set_line_width(3); c.stroke()
    c.set_source_rgba(.13, .04, .08, 1); catmull(c, [(560, 360), (700, 230), (900, 210), (1080, 300), (1120, 700), (1080, 1150), (900, 1040), (850, 800), (830, 560), (720, 410)]); c.fill()   # hijab
    c.set_source_rgba(.6, .12, .25, 1); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.arc_negative(700, 640, 40, math.radians(160), math.radians(20)); c.stroke()
    b = np.ndarray((H, W, 4), np.uint8, sf.get_data()).copy()[..., [2, 1, 0, 3]]; a = b[..., 3:4].astype(np.float32) / 255
    rgb = np.where(a > 0, b[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255)
    return Image.fromarray(np.concatenate([rgb, a * 255], 2).astype(np.uint8), "RGBA")

# ---------------------------------------------------------------- props
@functools.lru_cache(None)
def moon_im():
    im = Image.new("RGBA", (420, 420)); d = ImageDraw.Draw(im); d.ellipse((60, 60, 360, 360), fill=(240, 230, 200, 110)); im = im.filter(ImageFilter.GaussianBlur(40))
    ImageDraw.Draw(im).ellipse((125, 125, 295, 295), fill=(232, 226, 204, 255)); return im
@functools.lru_cache(None)
def balloon(col):
    im = Image.new("RGBA", (90, 300)); d = ImageDraw.Draw(im); d.ellipse((5, 5, 85, 100), fill=col + (235,)); d.line((45, 100, 40, 290), fill=(200, 190, 180, 160), width=2); return im
@functools.lru_cache(None)
def window_im(n=2, figs=True):
    w = 130 * n + 30 * (n - 1); im = Image.new("RGBA", (w + 80, 280)); d = ImageDraw.Draw(im)
    g = Image.new("RGBA", im.size); ImageDraw.Draw(g).rectangle((30, 30, w + 50, 250), fill=(255, 190, 100, 110)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(im)
    for i in range(n):
        x = 40 + i * 160; d.rectangle((x, 60, x + 130, 230), fill=(240, 190, 110, 255)); d.rectangle((x + 62, 60, x + 68, 230), fill=(60, 30, 20, 255))
        if figs: d.ellipse((x + 30, 120, x + 52, 145), fill=(30, 14, 10, 255)); d.rectangle((x + 26, 145, x + 56, 230), fill=(30, 14, 10, 255))
    return im
@functools.lru_cache(None)
def house_im():
    im = Image.new("RGBA", (520, 460)); d = ImageDraw.Draw(im); d.polygon([(260, 20), (500, 200), (20, 200)], fill=(70, 50, 40, 255)); d.rectangle((60, 200, 460, 440), fill=(60, 44, 36, 255))
    g = Image.new("RGBA", im.size); ImageDraw.Draw(g).rectangle((110, 250, 410, 360), fill=(255, 200, 110, 140)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(im); d.rectangle((120, 260, 210, 350), fill=(250, 200, 110, 255)); d.rectangle((310, 260, 400, 350), fill=(250, 200, 110, 255)); return im
@functools.lru_cache(None)
def sofa_im():
    im = Image.new("RGBA", (620, 300)); d = ImageDraw.Draw(im); d.rounded_rectangle((40, 20, 580, 200), 50, fill=(10, 10, 12, 255)); d.rounded_rectangle((0, 110, 620, 260), 50, fill=(14, 14, 16, 255))
    d.rectangle((40, 250, 70, 296), fill=(10, 10, 12, 255)); d.rectangle((550, 250, 580, 296), fill=(10, 10, 12, 255)); return im
@functools.lru_cache(None)
def thought(ch):
    im = Image.new("RGBA", (130, 110)); d = ImageDraw.Draw(im); d.ellipse((5, 5, 125, 85), fill=(240, 236, 230, 240)); d.ellipse((20, 82, 40, 102), fill=(240, 236, 230, 200))
    d.text((65, 45), ch, font=font("Tajawal-ExtraBold.ttf", 44), fill=(120, 30, 40, 255), anchor="mm"); return im
@functools.lru_cache(None)
def note_im(seed, txt=""):
    r = random.Random(seed); im = Image.new("RGBA", (190, 170)); d = ImageDraw.Draw(im); d.rectangle((10, 10, 180, 160), fill=(236, 226, 214, 240))
    for j in range(4): d.line((30, 50 + j * 26, 160 - r.randint(0, 50), 50 + j * 26), fill=(150, 140, 130, 200), width=4)
    return im.rotate(r.uniform(-25, 25), expand=True, resample=Image.BICUBIC)
@functools.lru_cache(None)
def card_im(title, txt):
    f1 = font("Tajawal-ExtraBold.ttf", 34); f2 = font("Tajawal-Bold.ttf", 38)
    w = int(max(f1.getlength(title, direction="rtl"), f2.getlength(txt, direction="rtl"))) + 70; im = Image.new("RGBA", (w, 140)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 139), 26, fill=(246, 240, 234, 250))
    d.text((w - 34, 42), title, font=f1, fill=(190, 40, 44, 255), anchor="rm", direction="rtl"); d.text((w - 34, 98), txt, font=f2, fill=(30, 20, 20, 255), anchor="rm", direction="rtl"); return im
@functools.lru_cache(None)
def speech(txt):
    f = font("Tajawal-Bold.ttf", 46); w = int(f.getlength(txt, direction="rtl")) + 56; im = Image.new("RGBA", (w, 96)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 78), 20, fill=(246, 242, 236, 250)); d.polygon([(w / 2 - 14, 76), (w / 2 + 14, 76), (w / 2 - 4, 95)], fill=(246, 242, 236, 250))
    d.text((w / 2, 40), txt, font=f, fill=(30, 20, 20, 255), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def label(txt, col, size=84):
    f = font("Tajawal-ExtraBold.ttf", size); w = int(f.getlength(txt, direction="rtl")) + 60; h = int(size * 1.7); im = Image.new("RGBA", (w, h))
    ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=f, fill=col + (255,), anchor="mm", direction="rtl")
    g = im.filter(ImageFilter.GaussianBlur(14)); o = Image.new("RGBA", im.size); o.alpha_composite(g); o.alpha_composite(im); return o
@functools.lru_cache(None)
def heart_im(broken=False):
    im = Image.new("RGBA", (300, 280)); d = ImageDraw.Draw(im); d.ellipse((20, 20, 160, 160), fill=RED + (255,)); d.ellipse((140, 20, 280, 160), fill=RED + (255,)); d.polygon([(28, 120), (272, 120), (150, 270)], fill=RED + (255,))
    if broken: d.line((150, 40, 125, 110, 175, 160, 140, 260), fill=(0, 0, 0, 0), width=16)
    g = im.filter(ImageFilter.GaussianBlur(20)); o = Image.new("RGBA", im.size); o.alpha_composite(g); o.alpha_composite(im); return o
PRODUCT = None
def product_ims():
    global PRODUCT
    if PRODUCT is None:
        def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
        PRODUCT = (fit(Image.open("assets/book.png").convert("RGBA"), 560), fit(Image.open("assets/app.png").convert("RGBA"), 620))
    return PRODUCT
def draw_props(img, s, t):
    for name, p in s.get("props", []):
        t0 = p.get("t", s["t"]); u = t - t0
        if u < 0: continue
        a = eo(u / 0.4)
        if name == "moon": paste(img, moon_im(), p.get("x", 800), p.get("y", 430), a)
        elif name == "balloons":
            cols = [(236, 90, 120), (240, 200, 80), (120, 180, 240), (240, 110, 150), (250, 190, 70), (230, 80, 100)]
            for j, cc in enumerate(cols[:p.get("n", 6)]):
                bx = p["x"] + (j - 2.5) * 52 + math.sin(t * 1.3 + j) * 8; by = p["y"] + (j % 2) * 30 - (u * p.get("rise", 0)) + math.sin(t * 1.7 + j) * 6
                paste(img, balloon(cc), bx, by + 100, a)
        elif name == "window": paste(img, window_im(p.get("n", 2), p.get("figs", True)), p["x"], p["y"], a)
        elif name == "house": paste(img, house_im(), p["x"], p["y"], a)
        elif name == "sofa": paste(img, sofa_im(), p["x"], p["y"], a)
        elif name == "stairs":
            for j in range(9):
                k = eo((u - j * 0.08) / 0.3); paste(img, label("▬", (250, 210, 140)) if False else step_im(), p["x"] + j * 70, p["y"] - j * 82, k)
        elif name == "rain":
            d = ImageDraw.Draw(img); r = random.Random(1)
            for j in range(90):
                x = r.uniform(0, W); sp = r.uniform(1100, 1600); y = (r.uniform(0, H) + t * sp) % H; d.line((x, y, x - 5, y + 40), fill=(180, 190, 230, 70), width=2)
        elif name == "thoughts":
            for j, ch in enumerate(p["ch"]):
                k = back((u - j * 0.35) / 0.35); paste(img, thought(ch), p["x"] + (j - 1) * 150, p["y"] - abs(j - 1) * -40 - j * 40 + math.sin(t * 2 + j) * 6, clamp(k), k)
        elif name == "notes":
            for j in range(p.get("n", 9)):
                r = random.Random(j); x = r.uniform(140, 940); y0 = r.uniform(-300, 100); y = y0 + (u * r.uniform(220, 380)); y = min(y, r.uniform(500, 1100))
                paste(img, note_im(j), x, y, a)
        elif name == "firework":
            k = eo(u / 0.6); d = ImageDraw.Draw(img); cx, cy = p["x"], p["y"]
            for j in range(18):
                an = j * 2 * math.pi / 18; r0, r1 = 40 * k, 150 * k; d.line((cx + r0 * math.cos(an), cy + r0 * math.sin(an), cx + r1 * math.cos(an), cy + r1 * math.sin(an)), fill=(220, 80, 120, int(230 * (1 - 0.5 * clamp((u - 1) / 1.5)))), width=4)
        elif name == "line": ImageDraw.Draw(img).line((p["x"], 300, p["x"], 1650), fill=(230, 220, 210, int(180 * a)), width=3)
        elif name == "label": paste(img, label(p["txt"], p.get("col", (236, 110, 110)), p.get("size", 84)), p["x"], p["y"], a, back(u / 0.35))
        elif name == "speech": paste(img, speech(p["txt"]), p["x"], p["y"], a, back(u / 0.3))
        elif name == "card": paste(img, card_im(p["title"], p["txt"]), p["x"], p["y"] + 20 * (1 - a), a, back(u / 0.3))
        elif name == "heart":
            k = back(u / 0.45); beat = 1 + 0.05 * max(0, math.sin(t * 6)); paste(img, heart_im(p.get("broken", False)), p["x"], p["y"], a, k * beat * p.get("s", 1))
        elif name == "brain":
            b = brain_im(); pul = 1 + 0.025 * max(0, math.sin(t * 5)); g = Image.new("RGBA", (900, 900)); ImageDraw.Draw(g).ellipse((150, 150, 750, 750), fill=(255, 40, 30, int(100 * a)))
            paste(img, g.filter(ImageFilter.GaussianBlur(80)), p.get("x", 540), p.get("y", 560)); paste(img, b, p.get("x", 540), p.get("y", 560), a, pul)
        elif name == "faces": paste(img, faces_layer(), W / 2, H / 2, a, 1 + 0.03 * eo(u / 4))
        elif name == "product":
            b, ap = product_ims(); k = eo(u / 0.6); fl = math.sin(t * 1.6) * 8
            g = Image.new("RGBA", (1000, 1000)); ImageDraw.Draw(g).ellipse((150, 150, 850, 850), fill=(255, 120, 110, int(90 * k))); paste(img, g.filter(ImageFilter.GaussianBlur(90)), 540, p.get("y", 1100))
            paste(img, b, 390, p.get("y", 1100) + 40 * (1 - k) + fl, k, 0.85 + 0.15 * k); paste(img, ap, 730, p.get("y", 1100) + 40 * (1 - k) - fl, k, 0.85 + 0.15 * k)
        elif name == "pill":
            f = font("Tajawal-ExtraBold.ttf", 52); w = int(f.getlength(p["txt"], direction="rtl")) + 80; im = pill_im(p["txt"])
            paste(img, im, 540, p.get("y", 1640), a, back(u / 0.35) * (1 + 0.03 * math.sin(t * 5)))
@functools.lru_cache(None)
def brain_im():
    im = Image.open("assets/brain_cut.png").convert("RGBA"); im = im.crop(im.getbbox()); r = 520 / max(im.size); return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
@functools.lru_cache(None)
def pill_im(txt):
    f = font("Tajawal-ExtraBold.ttf", 52); w = int(f.getlength(txt, direction="rtl")) + 90; h = 104; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 52, fill=(214, 40, 40, 255)); d.text((w / 2, h / 2 + 3), txt, font=f, fill=(255, 255, 255, 255), anchor="mm", direction="rtl"); return im
@functools.lru_cache(None)
def step_im():
    im = Image.new("RGBA", (160, 60)); g = Image.new("RGBA", im.size); ImageDraw.Draw(g).rectangle((20, 18, 140, 40), fill=(255, 200, 120, 160)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rectangle((30, 24, 130, 34), fill=(250, 220, 160, 255)); return im

# ---------------------------------------------------------------- captions (2-3 words, red key words)
def chunks():
    out = []
    for j, (t0, txt, *hl) in enumerate(PH):
        t1 = PH[j + 1][0] - 0.05 if j + 1 < len(PH) else VDUR
        words = txt.split(); grp = []; i = 0
        while i < len(words):
            n = 2 if len(words) - i in (2, 4) else 3
            if sum(len(w) for w in words[i:i + n]) > 16: n = 2
            grp.append(words[i:i + n]); i += n
        tot = sum(len(" ".join(g)) for g in grp); a = t0
        for g in grp:
            d = (t1 - t0) * len(" ".join(g)) / tot; out.append((a, a + d, g, set((hl[0] if hl else "").split()))); a += d
    return out
CH = chunks()
@functools.lru_cache(None)
def cap_im(words, hl):
    f = font("Tajawal-ExtraBold.ttf", 66); sp = f.getlength(" "); lw = sum(f.getlength(w, direction="rtl") for w in words) + sp * (len(words) - 1)
    w, h = int(lw) + 80, 130; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); x = w / 2 + lw / 2
    sh = Image.new("RGBA", (w, h)); ds = ImageDraw.Draw(sh)
    for wd in words:
        wl = f.getlength(wd, direction="rtl"); red = wd.strip("،.!؟«»:") in hl
        ds.text((x, h / 2 + 4), wd, font=f, fill=(0, 0, 0, 230), anchor="rm", direction="rtl")
        d.text((x, h / 2), wd, font=f, fill=(RED if red else WHITE) + (255,), anchor="rm", direction="rtl"); x -= wl + sp
    o = sh.filter(ImageFilter.GaussianBlur(6)); o.alpha_composite(im); return o
@functools.lru_cache(None)
def wm():
    im = Image.new("RGBA", (400, 90)); d = ImageDraw.Draw(im)
    d.text((200, 24), "د. مها أحمد", font=font("Tajawal-Bold.ttf", 24), fill=(200, 190, 180, 70), anchor="mm", direction="rtl")
    d.text((200, 60), "سيكولوجية السيطرة", font=font("Tajawal-Bold.ttf", 30), fill=(200, 190, 180, 80), anchor="mm", direction="rtl"); return im
def draw_caption(img, s, ts):
    cy = s.get("cy", 960)
    for a, b, g, hl in CH:
        if a <= ts < b + (0.25 if ts > VDUR - 6 else 0):
            k = eo((ts - a) / 0.12); paste(img, cap_im(tuple(g), frozenset(hl)), W / 2, cy + 8 * (1 - k), k)
            break
    paste(img, wm(), W / 2, cy + 125)

# ---------------------------------------------------------------- frame
def scene_idx(ts): return max([j for j, s in enumerate(SC) if s["t"] <= ts] or [0])
SCR = [(random.Random(i).uniform(60, W - 60), random.Random(i + 5).uniform(0.2, 1.0)) for i in range(40)]
DUST = [(random.Random(i * 3).uniform(0, W), random.Random(i * 7).uniform(0, H), random.Random(i).uniform(1.5, 3.5)) for i in range(60)]
VIG = (1 - np.clip(np.sqrt(((xx - W / 2) / (W * 0.58)) ** 2 + ((yy - H * 0.47) / (H * 0.56)) ** 2) - 0.45, 0, 1) * 1.6).clip(0, 1)[..., None] ** 1.3
GR = np.random.default_rng(5).normal(0, 1, (8, H // 2, W // 2)).astype(np.float32)
def render(t):
    if TP <= t < TP + GAP:   # ---- the hook pause: black + one grey glitch bar
        a = np.zeros((H, W, 3), np.uint8); u = t - TP
        if 0.12 <= u < 0.2: a[560:700, 0:470] = 178
        return Image.fromarray(a)
    ts = v2s(t); i = scene_idx(ts); s = SC[i]; u = ts - s["t"]
    img = Image.fromarray(set_bg(s["set"]).clip(0, 255).astype(np.uint8)).convert("RGBA")
    draw_props(img, dict(s, props=[p for p in s.get("props", []) if p[0] in ("moon", "rain", "house", "window", "stairs", "line", "firework", "faces", "notes")]), ts)
    draw_figs(img, s, ts)
    draw_props(img, dict(s, props=[p for p in s.get("props", []) if p[0] not in ("moon", "rain", "house", "window", "stairs", "line", "firework", "faces", "notes")]), ts)
    z = 1 + s.get("zoom", 0.05) * eo(u / max(0.5, s["e"] - s["t"]))
    out = img.convert("RGB")
    if z > 1.001:
        cw, ch = W / z, H / z; out = out.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2 * 0.9, (W + cw) / 2, (H - ch) / 2 * 0.9 + ch))
    img = out.convert("RGBA"); draw_caption(img, s, ts)
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    fl = 1 + 0.035 * math.sin(t * 23) * math.sin(t * 7.1)   # projector flicker
    if i and u < 0.1: fl *= 0.55 + 4.5 * u                    # cut dip
    a = a * VIG * fl
    g = np.repeat(np.repeat(GR[int(t * 24) % 8], 2, 0), 2, 1)[:H, :W, None]; a = a + g * 9
    r = random.Random(int(t * 12))
    for _ in range(r.randint(0, 2)):   # film scratches
        x = int(r.uniform(40, W - 40)); a[:, x:x + 2] = a[:, x:x + 2] * 0.5 + 70
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(out)
    for x, y, rr in DUST:
        yy_ = (y + t * 25 * rr) % H; xx_ = (x + math.sin(t + y) * 30) % W
        if (int(t * 3 + x) % 5) == 0: d.ellipse((xx_, yy_, xx_ + rr, yy_ + rr), fill=(200, 190, 180))
    return out

# ---------------------------------------------------------------- audio: voice with the real pause, dark piano bed, sfx
SR = 48000
def wr(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16); w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
def rd(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def audio():
    v = rd(f"{VID}/voice.wav"); i = int(TP * SR); f_ = np.linspace(1, 0, int(0.03 * SR))
    pre = v[:i].copy(); pre[-len(f_):] *= f_
    v = np.concatenate([pre, np.zeros(int(GAP * SR)), v[i:]]); wr(f"{VID}/voice_f.wav", v)
    n = int((DUR + 1) * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(3); mu = np.zeros(n)
    for f, a in ((55.0, .45), (82.41, .25), (110.0, .2), (130.81, .1)):   # A-minor pad
        mu += a * (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * tt + f)) * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 1.003 * tt))
    nz = rng.normal(0, 1, n); k = np.exp(-np.arange(3000) / 900); mu += np.convolve(nz, k / k.sum(), "same") * 1.4 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * tt))
    chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]; pn = np.zeros(n); tq = 0.3; ci = 0; r = random.Random(5)
    while tq < DUR:   # slow sad piano arpeggios
        ch = chords[ci % 4]; ci += 1
        for j, nt in enumerate(ch + (ch[0] + 12,)):
            f = 440 * 2 ** ((nt + 12 - 69) / 12); m = np.arange(int(3.0 * SR)) / SR
            x = (np.sin(2 * np.pi * f * m) + 0.35 * np.sin(4 * np.pi * f * m) + 0.12 * np.sin(6 * np.pi * f * m)) * np.exp(-m * 1.6) * np.minimum(1, m / 0.008)
            i0 = int((tq + j * 0.5) * SR); pn[i0:i0 + len(x)] += x[:max(0, n - i0)] * 0.16
        tq += 2.4
    D = int(0.38 * SR); ech = pn.copy()
    for k_ in range(1, 4): ech[D * k_:] += pn[:-D * k_] * (0.35 ** k_)
    mu += ech
    gate = np.ones(n); a0, a1 = int(TP * SR), int((TP + GAP) * SR); gate[a0:a1] = 0; ramp = np.linspace(0, 1, int(0.12 * SR)); gate[a1:a1 + len(ramp)] = ramp
    gate[max(0, a0 - 600):a0] *= np.linspace(1, 0, min(600, a0))
    mu *= gate * np.minimum(1, tt / 0.4) * np.minimum(1, np.maximum(0, DUR + 0.8 - tt) / 2.0); mu *= 0.8 / np.abs(mu).max()
    wr(f"{VID}/music.wav", mu)
    sx = np.zeros(n)
    def add(t0, x):
        i = int(t0 * SR); x = x[:max(0, n - i)]; sx[i:i + len(x)] += x
    M = lambda d: np.arange(int(d * SR)) / SR
    m = M(0.08); add(TP + 0.12, 0.35 * rng.normal(0, 1, len(m)))   # glitch bar click
    for i, s in enumerate(SC):
        if not i: continue
        t0 = s2v(s["t"]); m = M(0.5); e = np.sin(np.pi * m / 0.5) ** 2; add(max(0, t0 - 0.3), 0.18 * np.convolve(rng.normal(0, 1, len(m)), np.ones(30) / 30, "same") * e)
        if s.get("hit"): m = M(1.6); add(t0, 0.5 * np.sin(2 * np.pi * np.cumsum(58 * np.exp(-m * 1.5) + 32) / SR) * np.exp(-m * 2.2))
        for name, p in s.get("props", []):
            tp = s2v(p.get("t", s["t"]))
            if name in ("card", "speech", "thoughts", "pill"): m = M(.09); f = 800 + 500 * np.exp(-m * 40); add(tp, 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-m * 45))
            if name == "product": m = M(1.4); add(tp, 0.12 * (np.sin(2 * np.pi * 1760 * m) + 0.5 * np.sin(2 * np.pi * 2640 * m)) * np.exp(-m * 3.5))
            if name == "heart": m = M(.3); add(tp, 0.3 * np.sin(2 * np.pi * (70 - 30 * m) * m) * np.exp(-m * 14))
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
