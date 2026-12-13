"""Profile logos from the brain-puppet image: 5 with «مها», 5 with «سيكولوجية السيطرة».
Run from studio/. Output: ../brand/logos/"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

S = 1080
RED = (176, 16, 26); RED_D = (110, 6, 14); INK = (17, 16, 20); WHITE = (255, 255, 255); CREAM = (251, 248, 244)
OUT = "../brand/logos"
CUT = Image.open("assets/brain_cut.png").convert("RGBA")


def font(name, size, wght=None):
    f = ImageFont.truetype(f"fonts/{name}", size, layout_engine=ImageFont.Layout.RAQM)
    if wght:
        f.set_variation_by_axes([wght])
    return f

RUQAA = lambda s: font("ArefRuqaa-Bold.ttf", s)
ALEX = lambda s: font("Alexandria.ttf", s, 900)
TAJ = lambda s: font("Tajawal-ExtraBold.ttf", s)


def piece(kind):
    box = {"full": (150, 0, 1120, 1590), "strings": (150, 330, 1120, 1590), "brain": (165, 780, 1110, 1590)}[kind]
    return CUT.crop(box)


def put(canvas, img, w, cx, top):
    h = int(img.height * w / img.width)
    im = img.resize((w, h), Image.LANCZOS)
    canvas.alpha_composite(im, (int(cx - w / 2), int(top)))
    return top + h


def mono(img, color=WHITE, lo=0.35):
    """Recolour the cut-out into a single-colour engraving (keeps shading)."""
    a = img.split()[3]
    l = ImageOps.autocontrast(img.convert("L"))
    arr = np.asarray(l).astype(float) / 255
    shade = lo + (1 - lo) * arr
    rgb = np.zeros((img.height, img.width, 4), np.uint8)
    for i in range(3):
        rgb[..., i] = (np.array(color[i]) * shade).clip(0, 255)
    rgb[..., 3] = np.asarray(a)
    return Image.fromarray(rgb, "RGBA")


def text(d, xy, s, f, fill, anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, direction="rtl")


def fit_font(maker, s, maxw, start):
    size = start
    while size > 20:
        f = maker(size)
        if f.getlength(s, direction="rtl") <= maxw:
            return f
        size -= 4
    return maker(size)


def radial(c1, c2, power=1.6):
    y, x = np.mgrid[0:S, 0:S]
    r = np.sqrt((x - S / 2) ** 2 + (y - S / 2) ** 2) / (S * 0.72)
    t = np.clip(r, 0, 1) ** power
    arr = np.zeros((S, S, 4), np.uint8)
    for i in range(3):
        arr[..., i] = c1[i] * (1 - t) + c2[i] * t
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")


def ring_text(canvas, s, f, color, r_out, r_in, gap="  •  ", reps=2):
    """Wrap an RTL string around a ring (reads correctly clockwise across the top)."""
    unit = s + gap
    full = unit * reps
    circ = 2 * math.pi * (r_out + r_in) / 2
    h = r_out - r_in
    strip = Image.new("L", (int(circ), int(h)), 0)
    sd = ImageDraw.Draw(strip)
    # scale font so the repeated text exactly fills the circumference
    L = f.getlength(full, direction="rtl")
    f2 = f.font_variant(size=max(10, int(f.size * circ * 0.985 / L)))
    sd.text((circ / 2, h / 2 + 2), full, font=f2, fill=255, anchor="mm", direction="rtl")
    sa = np.asarray(strip)
    y, x = np.mgrid[0:S, 0:S]
    dx, dy = x - S / 2, y - S / 2
    r = np.sqrt(dx ** 2 + dy ** 2)
    ang = (np.arctan2(dy, dx) + math.pi / 2) % (2 * math.pi)  # 0 at top, clockwise
    sx = ((ang / (2 * math.pi)) * circ + circ / 2) % circ
    sy = r_out - r
    m = (sy >= 0) & (sy < h)
    out = np.zeros((S, S), np.uint8)
    out[m] = sa[sy[m].astype(int).clip(0, int(h) - 1), sx[m].astype(int).clip(0, int(circ) - 1)]
    mask = Image.fromarray(out).filter(ImageFilter.GaussianBlur(0.6))
    canvas.paste(Image.new("RGBA", (S, S), color + (255,)), (0, 0), mask)


def shadow(canvas, img_top, w, cx, top, blur=30, alpha=90):
    pass


def disc(canvas, r, color, cx=S / 2, cy=S / 2):
    ImageDraw.Draw(canvas).ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)


AMIRI = lambda s: font("Amiri-Bold.ttf", s)


def glow(img, color=WHITE, rad=14, strength=2.2):
    a = img.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(rad))
    a = a.point(lambda v: min(255, int(v * strength)))
    g = Image.new("RGBA", img.size, color + (0,)); g.putalpha(a)
    pad = Image.new("RGBA", img.size); pad.alpha_composite(g); pad.alpha_composite(img)
    return pad


def soft_shadow(c, cx, cy, w, h, alpha=70):
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=alpha)
    c.paste(Image.new("RGBA", (S, S), (0, 0, 0, 255)), (0, 0), m.filter(ImageFilter.GaussianBlur(22)))


def BS():  # brain with the lower part of the strings
    return CUT.crop((165, 560, 1110, 1590))


def fade_bottom(c, y0, span, color):
    m = Image.new("L", (S, S), 0); md = ImageDraw.Draw(m)
    for i in range(S - y0):
        md.line((0, y0 + i, S, y0 + i), fill=int(255 * min(1, i / span)))
    c.paste(Image.new("RGBA", (S, S), color + (255,)), (0, 0), m)


def ring_two(c, top_s, bot_s, f, color, r_out, r_in):
    """Text on the top arc (clockwise) and bottom arc (readable, counter-clockwise), dots between."""
    h = int(r_out - r_in); rm = (r_out + r_in) / 2
    y, x = np.mgrid[0:S, 0:S]
    dx, dy = x - S / 2, y - S / 2
    r = np.sqrt(dx ** 2 + dy ** 2)
    ang = np.arctan2(dy, dx)  # 0 = right, +pi/2 = bottom
    out = np.zeros((S, S), np.uint8)
    span = math.radians(150)
    for s_, top in ((top_s, True), (bot_s, False)):
        L = int(rm * span)
        strip = Image.new("L", (L, h), 0); sd = ImageDraw.Draw(strip)
        ff = fit_font(lambda z: f.font_variant(size=z), s_, L * 0.98, f.size)
        sd.text((L / 2, h / 2 + 4), s_, font=ff, fill=255, anchor="mm", direction="rtl")
        sa = np.asarray(strip)
        if top:
            t = ang + math.pi / 2              # 0 at top, clockwise positive
            sx = (t + span / 2) * rm; sy = r_out - r
        else:
            t = math.pi / 2 - ang              # 0 at bottom, increases toward the left
            t = (t + math.pi) % (2 * math.pi) - math.pi
            sx = (span / 2 - t) * rm; sx = L - sx; sy = r - r_in
            sx = (t + span / 2) * rm
            sx = L - 1 - sx
            sx = (span / 2 + t) * rm
        m = (sy >= 0) & (sy < h) & (sx >= 0) & (sx < L)
        out[m] = np.maximum(out[m], sa[sy[m].astype(int), sx[m].astype(int)])
    mask = Image.fromarray(out).filter(ImageFilter.GaussianBlur(0.6))
    c.paste(Image.new("RGBA", (S, S), color + (255,)), (0, 0), mask)
    d = ImageDraw.Draw(c)
    for a_ in (0, math.pi):
        px, py = S / 2 + rm * math.cos(a_), S / 2 + rm * math.sin(a_)
        d.ellipse((px - 11, py - 11, px + 11, py + 11), fill=color)


# ---------------- «مها» ----------------
def n1():  # clean white, calligraphic signature
    c = Image.new("RGBA", (S, S), WHITE + (255,)); d = ImageDraw.Draw(c)
    soft_shadow(c, S / 2, 630, 420, 40, 60)
    put(c, BS(), 470, S / 2, 70)
    text(d, (S / 2, 790), "د. مها", AMIRI(190), RED)
    text(d, (S / 2, 935), "سيكولوجية الرجل", TAJ(46), INK)
    return c

def n2():  # blood red, brain lifted by a white halo
    c = radial((205, 26, 38), RED_D); d = ImageDraw.Draw(c)
    put(c, glow(BS(), WHITE, 18, 1.6), 480, S / 2, 70)
    text(d, (S / 2, 790), "د. مها", AMIRI(190), WHITE)
    text(d, (S / 2, 935), "سيكولوجية الرجل", TAJ(46), (255, 214, 214))
    return c

def n3():  # black luxe, the hand holding the strings
    c = radial((90, 10, 18), (8, 6, 8), 1.1); d = ImageDraw.Draw(c)
    put(c, piece("full"), 470, S / 2 + 10, 40)
    fade_bottom(c, 690, 60, (8, 6, 8))
    text(d, (S / 2, 800), "مها", AMIRI(210), WHITE)
    d.line((S / 2 - 200, 935, S / 2 - 95, 935), fill=RED, width=5); d.line((S / 2 + 95, 935, S / 2 + 200, 935), fill=RED, width=5)
    text(d, (S / 2, 935), "د. مها أحمد", TAJ(36), (230, 60, 70))
    return c

def n4():  # bold modern type, brain hanging over the name
    c = Image.new("RGBA", (S, S), CREAM + (255,)); d = ImageDraw.Draw(c)
    text(d, (S / 2, 730), "مها", ALEX(310), INK)
    put(c, piece("full"), 400, S / 2 + 10, 40)
    text(d, (S / 2, 975), "سيكولوجية السيطرة", TAJ(44), RED)
    return c

def n5():  # seal / badge
    c = Image.new("RGBA", (S, S), WHITE + (255,)); d = ImageDraw.Draw(c)
    disc(c, 540, RED)
    ring_two(c, "د. مها أحمد", "سيكولوجية الرجل", TAJ(74), WHITE, 528, 420)
    disc(c, 412, WHITE)
    d.ellipse((S / 2 - 394, S / 2 - 394, S / 2 + 394, S / 2 + 394), outline=RED, width=5)
    put(c, BS(), 520, S / 2, 250)
    return c

# ---------------- «سيكولوجية السيطرة» ----------------
def t1():  # exactly the book's look
    c = Image.new("RGBA", (S, S), WHITE + (255,)); d = ImageDraw.Draw(c)
    soft_shadow(c, S / 2, 610, 400, 36, 60)
    put(c, BS(), 450, S / 2, 70)
    text(d, (S / 2, 735), "سيكولوجية", ALEX(112), INK)
    text(d, (S / 2, 880), "السيطرة", RUQAA(190), RED)
    return c

def t2():
    c = radial((205, 26, 38), RED_D); d = ImageDraw.Draw(c)
    put(c, glow(BS(), WHITE, 18, 1.6), 460, S / 2, 70)
    text(d, (S / 2, 735), "سيكولوجية", ALEX(112), WHITE)
    text(d, (S / 2, 880), "السيطرة", RUQAA(190), (255, 222, 222))
    return c

def t3():
    c = radial((90, 10, 18), (8, 6, 8), 1.1); d = ImageDraw.Draw(c)
    put(c, piece("full"), 430, S / 2 + 10, 30)
    fade_bottom(c, 640, 60, (8, 6, 8))
    text(d, (S / 2, 745), "سيكولوجية", ALEX(112), WHITE)
    text(d, (S / 2, 890), "السيطرة", RUQAA(190), (235, 32, 44))
    return c

def t4():
    c = Image.new("RGBA", (S, S), WHITE + (255,)); d = ImageDraw.Draw(c)
    disc(c, 540, INK)
    ring_two(c, "سيكولوجية السيطرة", "د. مها أحمد", TAJ(74), WHITE, 528, 420)
    disc(c, 412, WHITE)
    d.ellipse((S / 2 - 396, S / 2 - 396, S / 2 + 396, S / 2 + 396), outline=RED, width=9)
    put(c, piece("full"), 470, S / 2 + 8, 150)
    return c

def t5():
    c = Image.new("RGBA", (S, S), WHITE + (255,)); d = ImageDraw.Draw(c)
    d.rectangle((0, 660, S, S), fill=RED)
    put(c, piece("full"), 400, S / 2 + 8, 30)
    text(d, (S / 2, 770), "سيكولوجية السيطرة", fit_font(ALEX, "سيكولوجية السيطرة", 720, 92), WHITE)
    text(d, (S / 2, 880), "د. مها أحمد", TAJ(50), (255, 214, 214))
    return c


NAME = [n1, n2, n3, n4, n5]
TITLE = [t1, t2, t3, t4, t5]


def circle(im, size):
    r = im.convert("RGB").resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    return r, m


def sheet(imgs, title, path):
    W = 5 * 300 + 60
    sh = Image.new("RGB", (W, 560), (250, 250, 250)); d = ImageDraw.Draw(sh)
    text(d, (W / 2, 34), title, TAJ(34), INK)
    for i, im in enumerate(imgs):
        x = W - 30 - (i + 1) * 300 + 20
        r, m = circle(im, 260); sh.paste(r, (x, 70), m)
        d.ellipse((x - 2, 68, x + 262, 332), outline=(220, 220, 220), width=2)
        r, m = circle(im, 110); sh.paste(r, (x + 20, 370), m)
        r, m = circle(im, 56); sh.paste(r, (x + 160, 397), m)
        text(d, (x + 130, 520), f"نموذج {i + 1}", TAJ(30), RED)
    sh.save(path)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    names = []
    for i, fn in enumerate(NAME, 1):
        im = fn(); im.convert("RGB").save(f"{OUT}/maha_{i}.png"); names.append(im)
    titles = []
    for i, fn in enumerate(TITLE, 1):
        im = fn(); im.convert("RGB").save(f"{OUT}/saytara_{i}.png"); titles.append(im)
    sheet(names, "شعارات «مها» — بالحجم الكبير وحجم انستقرام", f"{OUT}/sheet_maha.png")
    sheet(titles, "شعارات «سيكولوجية السيطرة» — بالحجم الكبير وحجم انستقرام", f"{OUT}/sheet_saytara.png")
