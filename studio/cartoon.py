"""Type-11 romantic cartoon couple — matches the original type-11 reels (tall slim chibi, dark outline).
person(c, kind 'w'|'m', x, y=feet, s=px per unit, pose, expr, f=+1/-1, look=-1..1, extra=None, t=time)
Body ≈ 9.3 units tall (feet at y, head centre at y-8.0*s).  Props: sofa(), cafe(), chair()."""
import math

OUT = (40, 22, 26); SKIN = (246, 214, 190); BLUSH = (240, 150, 150)
BURG = (124, 24, 44); BURG_D = (104, 18, 36); CREAM = (247, 238, 222); GOLD = (222, 178, 92)
HAIR_W = (150, 96, 60); HAIR_WD = (120, 74, 46); HAIR_M = (76, 50, 36); BEARD = (82, 56, 40); PANTS = (98, 70, 52)
SHOE_W = (252, 250, 246); SHOE_M = (60, 40, 32); LIPS = (200, 60, 70)
LW = 0.075

def col(c, rgb, a=1.0): c.set_source_rgba(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
def fs(c, rgb, lw=LW):
    col(c, rgb); c.fill_preserve(); col(c, OUT); c.set_line_width(lw); c.stroke()
def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def limb(c, pts, w, rgb):
    c.set_line_cap(1); c.set_line_join(1); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    col(c, OUT); c.set_line_width(w + 2 * LW); c.stroke_preserve(); col(c, rgb); c.set_line_width(w); c.stroke()
def heart(c, x, y, r, rgb=(214, 40, 60)):
    c.move_to(x, y + r * 0.9); c.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.7, y - r * 1.4, x, y - r * 0.5)
    c.curve_to(x + r * 0.7, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); c.close_path(); col(c, rgb); c.fill()

SH = (0.9, -6.5)   # right shoulder
POSES = {  # (elbow, hand) of the arm on the facing side, then the other arm (both in "right-side" coords)
    "down":  [((1.02, -5.4), (0.68, -4.3)), ((1.02, -5.4), (0.68, -4.3))],
    "hips":  [((1.6, -5.45), (0.95, -4.55)), ((1.6, -5.45), (0.95, -4.55))],
    "cross": [((1.0, -5.25), (-0.45, -5.3)), ((1.0, -5.45), (-0.35, -5.55))],
    "phone": [((1.0, -5.2), (0.35, -5.85)), ((1.02, -5.4), (0.68, -4.3))],
    "call":  [((1.35, -6.0), (0.88, -7.55)), ((1.02, -5.4), (0.68, -4.3))],
    "give":  [((1.0, -5.2), (0.42, -5.45)), ((1.0, -5.2), (0.42, -5.45))],
    "wave":  [((1.6, -7.0), (1.45, -8.3)), ((1.02, -5.4), (0.68, -4.3))],
    "point": [((1.5, -6.15), (2.3, -6.45)), ((1.02, -5.4), (0.68, -4.3))],
    "face":  [((1.05, -6.0), (0.42, -7.45)), ((1.05, -6.0), (0.42, -7.45))],
    "heart": [((1.0, -5.9), (0.22, -6.55)), ((1.0, -5.9), (0.22, -6.55))],
    "shrug": [((1.55, -5.6), (1.85, -6.35)), ((1.55, -5.6), (1.85, -6.35))],
    "chin":  [((1.0, -5.6), (0.3, -6.95)), ((1.02, -5.4), (0.68, -4.3))],
}

def person(c, kind, x, y, s, pose="down", expr="smile", f=1, look=0.0, extra=None, t=0.0, tilt=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if tilt: c.rotate(math.radians(tilt))
    arms = POSES.get(pose, POSES["down"])
    def arm(i):
        sg = f if i == 0 else -f; (ex, ey), (hx, hy) = arms[i]
        return [(sg * SH[0], SH[1]), (sg * ex, ey), (sg * hx, hy)]
    sleeve = BURG if kind == "w" else CREAM
    if kind == "w":
        rr(c, -1.12, -9.0, 2.24, 4.6, 0.9); fs(c, HAIR_W)                         # long back hair
        for sx in (-0.32, 0.32):
            limb(c, [(sx, -2.6), (sx, -0.32)], 0.26, SKIN); ell(c, sx + 0.05 * f, -0.2, 0.25, 0.13); fs(c, SHOE_W)
    else:
        for sx in (-0.3, 0.3):
            rr(c, sx - 0.24, -4.2, 0.48, 3.9, 0.12); fs(c, PANTS)
            c.move_to(sx - 0.24, -2.5); c.line_to(sx + 0.24, -2.5); col(c, OUT); c.set_line_width(0.04); c.stroke()
            ell(c, sx + 0.05 * f, -0.22, 0.3, 0.15); fs(c, SHOE_M)
    # back arm
    p = arm(1); limb(c, p, 0.36, sleeve)
    if kind == "m": _band(c, p)
    ell(c, p[2][0], p[2][1], 0.19, 0.19); fs(c, SKIN)
    # torso
    if kind == "w":
        c.move_to(-0.78, -4.45); c.line_to(0.78, -4.45); c.line_to(0.95, -2.4); c.curve_to(0.3, -2.3, -0.3, -2.3, -0.95, -2.4); c.close_path(); fs(c, BURG)
        col(c, BURG_D); c.set_line_width(0.035)
        for k in range(-4, 5): c.move_to(k * 0.17, -4.3); c.line_to(k * 0.2, -2.45); c.stroke()
        c.move_to(-0.95, -6.75); c.curve_to(-0.95, -6.95, 0.95, -6.95, 0.95, -6.75); c.line_to(0.85, -4.35); c.line_to(-0.85, -4.35); c.close_path(); fs(c, BURG)
        c.move_to(-0.28, -6.88); c.line_to(0.28, -6.88); c.line_to(0, -6.05); c.close_path(); fs(c, CREAM, 0.05)
        for by in (-5.7, -5.05): ell(c, 0, by, 0.06, 0.06); col(c, GOLD); c.fill()
    else:
        c.move_to(-1.0, -6.75); c.curve_to(-1.0, -6.95, 1.0, -6.95, 1.0, -6.75); c.line_to(0.92, -4.05); c.line_to(-0.92, -4.05); c.close_path()
        c.save(); c.clip_preserve(); col(c, CREAM); c.fill_preserve(); c.new_path(); col(c, BURG)
        for yy in (-6.35, -5.95, -5.55, -5.15, -4.75, -4.35): c.rectangle(-1.2, yy, 2.4, 0.13); c.fill()
        c.restore()
        c.move_to(-1.0, -6.75); c.curve_to(-1.0, -6.95, 1.0, -6.95, 1.0, -6.75); c.line_to(0.92, -4.05); c.line_to(-0.92, -4.05); c.close_path()
        col(c, OUT); c.set_line_width(LW); c.stroke()
        c.move_to(-0.32, -6.88); c.curve_to(-0.2, -6.7, 0.2, -6.7, 0.32, -6.88); col(c, OUT); c.set_line_width(0.05); c.stroke()
    rr(c, -0.17, -7.15, 0.34, 0.35, 0.08); fs(c, SKIN, 0.05)
    head(c, kind, expr, f, look, t)
    # front arm
    p = arm(0); hp = p[2]
    if pose in ("phone", "call"):
        c.save(); c.translate(hp[0], hp[1]); c.rotate(-0.2 * f if pose == "phone" else 0.15 * f)
        rr(c, -0.2, -0.42, 0.4, 0.72, 0.08); fs(c, (36, 32, 40), 0.05)
        rr(c, -0.14, -0.35, 0.28, 0.58, 0.04); col(c, (130, 196, 236) if pose == "phone" else (36, 32, 40)); c.fill(); c.restore()
    limb(c, p, 0.36, sleeve)
    if kind == "m": _band(c, p)
    ell(c, hp[0], hp[1], 0.19, 0.19); fs(c, SKIN)
    if extra == "roses":
        bx, by = hp[0] + 0.15 * f, hp[1] - 0.05
        for k, (dx, dy) in enumerate(((0, -0.55), (-0.3, -0.35), (0.3, -0.35), (-0.15, -0.8), (0.18, -0.78), (0.42, -0.6), (-0.42, -0.62))):
            ell(c, bx + dx, by + dy, 0.17, 0.17); fs(c, (196, 28, 48), 0.04)
            c.move_to(bx + dx - 0.08, by + dy); c.curve_to(bx + dx, by + dy - 0.1, bx + dx + 0.08, by + dy, bx + dx, by + dy + 0.06); col(c, (130, 10, 30)); c.set_line_width(0.03); c.stroke()
        for dx in (-0.12, 0, 0.12): limb(c, [(bx + dx, by - 0.2), (bx + dx * 0.5, by + 0.55)], 0.05, (70, 120, 60))
    elif extra == "gift":
        gx, gy = hp[0] - 0.3 * f, hp[1] - 0.35
        rr(c, gx - 0.45, gy - 0.4, 0.9, 0.78, 0.06); fs(c, BURG, 0.05); col(c, GOLD); c.rectangle(gx - 0.06, gy - 0.4, 0.12, 0.78); c.fill(); c.rectangle(gx - 0.45, gy - 0.06, 0.9, 0.12); c.fill()
    elif extra == "ring":
        ell(c, hp[0], hp[1] - 0.42, 0.18, 0.18); col(c, GOLD); c.set_line_width(0.08); c.stroke(); ell(c, hp[0], hp[1] - 0.64, 0.08, 0.08); col(c, (210, 240, 255)); c.fill()
    elif extra == "cup":
        rr(c, hp[0] - 0.22, hp[1] - 0.55, 0.44, 0.5, 0.08); fs(c, CREAM, 0.05)
    c.restore()

def _band(c, p):
    mx = p[0][0] * 0.35 + p[1][0] * 0.65; my = p[0][1] * 0.35 + p[1][1] * 0.65
    dx, dy = p[1][0] - p[0][0], p[1][1] - p[0][1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * 0.2, dx / L * 0.2
    c.move_to(mx - nx, my - ny); c.line_to(mx + nx, my + ny); col(c, GOLD); c.set_line_width(0.1); c.set_line_cap(0); c.stroke(); c.set_line_cap(1)

def head(c, kind, expr, f, look, t):
    hx, hy = 0.06 * look, -8.0
    for sg in (-1, 1): ell(c, hx + sg * 0.93, hy + 0.1, 0.16, 0.22); fs(c, SKIN, 0.05)
    ell(c, hx, hy, 0.95, 1.08); fs(c, SKIN)
    if kind == "w":
        c.move_to(hx - 1.0, hy + 0.35); c.curve_to(hx - 1.15, hy - 1.45, hx + 1.15, hy - 1.45, hx + 1.0, hy + 0.2)
        c.curve_to(hx + 0.95, hy - 0.4, hx + 0.6, hy - 0.62, hx + 0.1, hy - 0.62)
        c.curve_to(hx - 0.45, hy - 0.6, hx - 0.85, hy - 0.35, hx - 1.0, hy + 0.35); c.close_path(); fs(c, HAIR_W)
        c.move_to(hx - 0.2, hy - 0.95); c.curve_to(hx - 0.1, hy - 0.75, hx + 0.3, hy - 0.62, hx + 0.6, hy - 0.58); col(c, HAIR_WD); c.set_line_width(0.04); c.stroke()
        fx, fy = hx + 0.52 * f, hy - 0.92
        for k, (dx, dy, cc) in enumerate(((-0.24, 0.05, (250, 236, 240)), (0.0, -0.06, (236, 150, 170)), (0.24, 0.07, (190, 40, 70)), (0.12, 0.22, (250, 236, 240)))):
            for a in range(5):
                an = a * 2 * math.pi / 5; ell(c, fx + dx * f + 0.075 * math.cos(an), fy + dy + 0.075 * math.sin(an), 0.065, 0.065); fs(c, cc, 0.025)
            ell(c, fx + dx * f, fy + dy, 0.035, 0.035); col(c, GOLD); c.fill()
    else:
        c.move_to(hx - 0.98, hy - 0.05); c.curve_to(hx - 1.12, hy - 1.55, hx + 1.12, hy - 1.55, hx + 0.98, hy - 0.05)
        c.curve_to(hx + 0.7, hy - 0.42, hx - 0.7, hy - 0.42, hx - 0.98, hy - 0.05); c.close_path(); fs(c, HAIR_M)
        c.move_to(hx - 0.93, hy + 0.2); c.curve_to(hx - 0.9, hy + 1.05, hx - 0.35, hy + 1.55, hx, hy + 1.62)
        c.curve_to(hx + 0.35, hy + 1.55, hx + 0.9, hy + 1.05, hx + 0.93, hy + 0.2)
        c.curve_to(hx + 0.75, hy + 0.55, hx + 0.5, hy + 0.62, hx + 0.32, hy + 0.5); c.curve_to(hx + 0.15, hy + 0.38, hx - 0.15, hy + 0.38, hx - 0.32, hy + 0.5)
        c.curve_to(hx - 0.5, hy + 0.62, hx - 0.75, hy + 0.55, hx - 0.93, hy + 0.2); c.close_path(); fs(c, BEARD)
    face(c, kind, hx, hy, expr, look, t)

def face(c, kind, hx, hy, expr, look, t):
    ex, ey = 0.36, hy + 0.05; lx = 0.08 * look
    blink = (t % 3.9) < 0.12 and expr not in ("happy", "love", "shock", "cry")
    col(c, OUT); c.set_line_cap(1)
    for sg in (-1, 1):   # brows
        bx = hx + sg * ex + lx; c.set_line_width(0.07 if kind == "w" else 0.1)
        if expr == "angry": c.move_to(bx - sg * 0.18, ey - 0.42); c.line_to(bx + sg * 0.16, ey - 0.3)
        elif expr in ("sad", "cry", "worried"): c.move_to(bx - sg * 0.18, ey - 0.3); c.line_to(bx + sg * 0.16, ey - 0.42)
        elif expr == "shock": c.move_to(bx - 0.16, ey - 0.5); c.curve_to(bx - 0.05, ey - 0.58, bx + 0.05, ey - 0.58, bx + 0.16, ey - 0.5)
        else: c.move_to(bx - 0.17, ey - 0.33); c.curve_to(bx - 0.05, ey - 0.43, bx + 0.07, ey - 0.43, bx + 0.17, ey - 0.36)
        c.stroke()
    c.set_line_width(0.06)
    for sg in (-1, 1):   # eyes
        bx = hx + sg * ex + lx
        if expr == "happy" or blink:
            c.move_to(bx - 0.13, ey); c.curve_to(bx - 0.06, ey - 0.12, bx + 0.06, ey - 0.12, bx + 0.13, ey); c.stroke()
        elif expr == "love": heart(c, bx, ey, 0.12)
        elif expr == "shock":
            ell(c, bx, ey, 0.15, 0.19); col(c, (255, 255, 255)); c.fill_preserve(); col(c, OUT); c.set_line_width(0.05); c.stroke()
            ell(c, bx + 0.03 * look, ey + 0.02, 0.065, 0.065); c.fill(); c.set_line_width(0.06)
        elif expr == "bored":
            c.move_to(bx - 0.13, ey - 0.03); c.line_to(bx + 0.13, ey - 0.03); c.stroke(); ell(c, bx + 0.03 * look, ey + 0.04, 0.07, 0.05); c.fill()
        elif expr == "smirk" and sg == 1:
            c.move_to(bx - 0.13, ey); c.curve_to(bx - 0.05, ey + 0.06, bx + 0.05, ey + 0.06, bx + 0.13, ey); c.stroke()
        else:
            ell(c, bx + 0.025 * look, ey, 0.105, 0.135); col(c, (20, 14, 16)); c.fill()
            ell(c, bx + 0.025 * look + 0.035, ey - 0.05, 0.035, 0.035); col(c, (255, 255, 255)); c.fill(); col(c, OUT)
        if kind == "w" and expr not in ("happy", "love") and not blink:
            ox = bx + sg * 0.1; c.move_to(ox, ey - 0.1); c.line_to(ox + sg * 0.08, ey - 0.17); c.stroke()
    c.move_to(hx + lx + 0.02, ey + 0.2); c.line_to(hx + lx - 0.03, ey + 0.32); col(c, (210, 140, 120)); c.set_line_width(0.04); c.stroke()
    if expr not in ("angry", "bored", "shock"):
        for sg in (-1, 1): ell(c, hx + sg * 0.58 + lx, hy + 0.32, 0.14, 0.085); col(c, BLUSH, 0.8); c.fill()
    mx, my = hx + lx * 0.8, hy + 0.55; c.set_line_width(0.06)
    lc = LIPS if kind == "w" else (120, 40, 40)
    if expr in ("smile", "shy", "love", "worried") and expr != "worried":
        c.move_to(mx - 0.17, my - 0.03); c.curve_to(mx - 0.08, my + 0.1, mx + 0.08, my + 0.1, mx + 0.17, my - 0.03); col(c, lc); c.stroke()
    elif expr == "happy":
        c.move_to(mx - 0.2, my - 0.06); c.curve_to(mx - 0.12, my + 0.22, mx + 0.12, my + 0.22, mx + 0.2, my - 0.06); c.close_path(); col(c, (170, 40, 56)); c.fill()
    elif expr in ("sad", "cry", "worried"):
        c.move_to(mx - 0.15, my + 0.07); c.curve_to(mx - 0.06, my - 0.04, mx + 0.06, my - 0.04, mx + 0.15, my + 0.07); col(c, lc); c.stroke()
    elif expr == "angry":
        c.move_to(mx - 0.16, my + 0.05); c.line_to(mx + 0.16, my); col(c, lc); c.stroke()
    elif expr == "shock":
        ell(c, mx, my + 0.04, 0.1, 0.13); col(c, (120, 30, 40)); c.fill()
    elif expr == "smirk":
        c.move_to(mx - 0.14, my + 0.02); c.curve_to(mx, my + 0.05, mx + 0.12, my, mx + 0.2, my - 0.08); col(c, lc); c.stroke()
    else:
        c.move_to(mx - 0.12, my + 0.02); c.line_to(mx + 0.12, my + 0.02); col(c, lc); c.stroke()
    if expr == "cry":
        k = (t * 1.3) % 1.0
        for sg in (-1, 1):
            bx = hx + sg * ex + lx; ty = ey + 0.2 + k * 0.55
            c.move_to(bx, ty - 0.1); c.curve_to(bx + 0.09, ty, bx + 0.09, ty + 0.08, bx, ty + 0.1); c.curve_to(bx - 0.09, ty + 0.08, bx - 0.09, ty, bx, ty - 0.1)
            col(c, (120, 190, 240), 0.95); c.fill()

# ---------------------------------------------------------------- props (same unit scale)
def sofa(c, cx, y, s, w=11.0):
    c.save(); c.translate(cx, y); c.scale(s, s); B = (222, 210, 194); B2 = (204, 190, 172)
    for sx in (-w / 2 + 0.6, w / 2 - 0.6): rr(c, sx - 0.12, -1.3, 0.24, 1.0, 0.05); fs(c, (110, 80, 60))
    rr(c, -w / 2 + 0.9, -6.4, w - 1.8, 3.4, 0.55); fs(c, B)
    rr(c, -w / 2 + 1.1, -3.4, w - 2.2, 1.6, 0.35); fs(c, B)
    for sg in (-1, 1): rr(c, sg * (w / 2 - 0.65) - 0.75, -4.4, 1.5, 3.1, 0.55); fs(c, B2)
    c.restore()
def chair(c, cx, y, s, f=1):
    c.save(); c.translate(cx, y); c.scale(s, s); WD = (150, 104, 72)
    limb(c, [(-0.6 * f, -6.6), (-0.65 * f, 0)], 0.16, WD); limb(c, [(0.6 * f, -3.6), (0.62 * f, 0)], 0.16, WD)
    rr(c, -0.8, -3.75, 1.6, 0.25, 0.08); fs(c, WD); c.restore()
def cafe(c, cx, y, s, t=0.0):
    c.save(); c.translate(cx, y); c.scale(s, s); WD = (130, 90, 62)
    limb(c, [(0, -4.6), (0, -0.25)], 0.16, WD); ell(c, 0, -0.18, 0.95, 0.16); fs(c, WD)
    ell(c, 0, -4.65, 2.1, 0.38); fs(c, WD)
    for cxp in (-0.8, 0.8):
        ell(c, cxp, -4.75, 0.42, 0.1); fs(c, CREAM, 0.04); rr(c, cxp - 0.24, -5.25, 0.48, 0.5, 0.08); fs(c, CREAM, 0.04)
        for k in range(2):
            ph = t * 2 + k * 2 + cxp; c.move_to(cxp - 0.06 + k * 0.12, -5.4)
            for j in range(1, 7): c.line_to(cxp - 0.06 + k * 0.12 + 0.08 * math.sin(ph + j * 0.9), -5.4 - j * 0.18)
            col(c, (220, 210, 200), 0.6); c.set_line_width(0.035); c.stroke()
    c.restore()
