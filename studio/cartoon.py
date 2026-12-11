"""Type-11 romantic cartoon couple (flat, dark outline, brand colours).
person(c, kind 'w'|'m', x, y=feet, s=px per unit, pose, expr, f=+1/-1 facing, look=-1..1, extra=None, t=time)
Body is ~8.2 units tall (feet at y, head centre at y-6.9*s)."""
import math

OUT = (42, 20, 24); SKIN = (241, 199, 168); SKIN_D = (222, 170, 138); BLUSH = (236, 140, 140)
BURG = (128, 26, 48); BURG_D = (100, 18, 36); CREAM = (246, 236, 220); GOLD = (226, 182, 98)
HAIR_W = (96, 54, 36); HAIR_M = (40, 28, 24); BEARD = (58, 38, 30); PANTS = (112, 74, 50); SHOE = (46, 30, 28)
LW = 0.10

def col(c, rgb, a=1.0): c.set_source_rgba(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
def fs(c, rgb, s, lw=LW):
    col(c, rgb); c.fill_preserve(); col(c, OUT); c.set_line_width(lw * s); c.stroke()
def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def limb(c, pts, w, rgb, s):
    c.set_line_cap(1); c.set_line_join(1)
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    col(c, OUT); c.set_line_width((w + 2 * LW) * s); c.stroke_preserve(); col(c, rgb); c.set_line_width(w * s); c.stroke()
def heart(c, x, y, r, rgb=(214, 40, 60)):
    c.move_to(x, y + r * 0.9)
    c.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.7, y - r * 1.4, x, y - r * 0.5)
    c.curve_to(x + r * 0.7, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); c.close_path(); col(c, rgb); c.fill()

# arm targets (elbow, hand) for the RIGHT arm in units relative to shoulder-centre; mirrored for left
POSES = {
    "down":  [((1.30, -4.45), (1.35, -3.45)), ((1.30, -4.45), (1.35, -3.45))],
    "hips":  [((1.95, -4.55), (1.15, -3.75)), ((1.95, -4.55), (1.15, -3.75))],
    "cross": [((1.25, -4.30), (-0.55, -4.45)), ((1.25, -4.45), (-0.45, -4.65))],
    "phone": [((1.10, -4.10), (0.45, -4.85)), ((1.30, -4.45), (1.35, -3.45))],
    "call":  [((1.55, -5.00), (0.95, -6.55)), ((1.30, -4.45), (1.35, -3.45))],
    "give":  [((1.25, -4.20), (0.45, -4.55)), ((1.25, -4.20), (0.45, -4.55))],
    "wave":  [((1.85, -5.90), (1.70, -7.10)), ((1.30, -4.45), (1.35, -3.45))],
    "point": [((1.70, -5.25), (2.45, -5.55)), ((1.30, -4.45), (1.35, -3.45))],
    "face":  [((1.25, -5.00), (0.42, -6.55)), ((1.25, -5.00), (0.42, -6.55))],
    "shrug": [((1.75, -4.60), (2.05, -5.30)), ((1.75, -4.60), (2.05, -5.30))],
    "heart": [((1.20, -5.30), (0.25, -6.0)), ((1.20, -5.30), (0.25, -6.0))],
}

def person(c, kind, x, y, s, pose="down", expr="smile", f=1, look=0.0, extra=None, t=0.0, tilt=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if tilt: c.rotate(math.radians(tilt))
    LWs = 1.0  # line widths already in units
    arms = POSES.get(pose, POSES["down"])
    # right arm = side f (towards facing direction)
    def arm_pts(i):
        sgn = f if i == 0 else -f
        (ex, ey), (hx, hy) = arms[i]
        return [(sgn * 0.95, -5.35), (sgn * ex, ey), (sgn * hx, hy)]
    sleeve = BURG if kind == "w" else SKIN
    # --- back hair (woman)
    if kind == "w":
        c.move_to(-1.15, -7.2); c.curve_to(-1.45, -6.0, -1.35, -5.3, -1.05, -4.95); c.line_to(1.05, -4.95)
        c.curve_to(1.35, -5.3, 1.45, -6.0, 1.15, -7.2); c.close_path(); fs(c, HAIR_W, 1, LW)
    # --- legs
    if kind == "w":
        for sx in (-0.42, 0.42):
            limb(c, [(sx, -2.6), (sx, -0.45)], 0.42, SKIN, 1)
            ell(c, sx + 0.08 * f, -0.28, 0.36, 0.2); fs(c, BURG_D, 1)
        c.move_to(-1.05, -3.3); c.line_to(1.05, -3.3); c.line_to(1.4, -2.05); c.curve_to(0.5, -1.85, -0.5, -1.85, -1.4, -2.05); c.close_path(); fs(c, BURG_D, 1)
    else:
        for sx in (-0.45, 0.45):
            rr(c, sx - 0.36, -3.45, 0.72, 3.05, 0.2); fs(c, PANTS, 1)
            ell(c, sx + 0.1 * f, -0.3, 0.45, 0.22); fs(c, SHOE, 1)
    # --- back arm (drawn before torso)
    limb(c, arm_pts(1), 0.46, sleeve, 1); hp = arm_pts(1)[-1]; ell(c, hp[0], hp[1], 0.24, 0.24); fs(c, SKIN, 1)
    if kind == "m":  # short sleeve over upper arm
        pts = arm_pts(1); mx = (pts[0][0] * 0.45 + pts[1][0] * 0.55); my = (pts[0][1] * 0.45 + pts[1][1] * 0.55)
        limb(c, [pts[0], (mx, my)], 0.62, CREAM, 1)
    # --- torso
    if kind == "w":
        rr(c, -1.05, -5.75, 2.1, 2.55, 0.45); fs(c, CREAM, 1)
        for sg in (-1, 1):  # open jacket panels
            c.move_to(sg * 1.05, -5.6); c.line_to(sg * 0.35, -5.6); c.line_to(sg * 0.55, -4.6); c.line_to(sg * 0.35, -3.2); c.line_to(sg * 1.1, -3.2); c.close_path(); fs(c, BURG, 1)
        ell(c, 0, -3.25, 1.08, 0.12); col(c, GOLD); c.fill()
    else:
        rr(c, -1.1, -5.8, 2.2, 2.6, 0.45); c.save(); c.clip_preserve(); col(c, CREAM); c.fill_preserve()
        c.new_path(); col(c, BURG)
        for yy in (-5.3, -4.7, -4.1, -3.5): c.rectangle(-1.2, yy, 2.4, 0.18); c.fill()
        c.restore(); rr(c, -1.1, -5.8, 2.2, 2.6, 0.45); col(c, OUT); c.set_line_width(LW); c.stroke()
    # neck
    rr(c, -0.28, -6.15, 0.56, 0.5, 0.12); fs(c, SKIN_D, 1)
    # --- head
    hx, hy = 0.08 * look, -6.95
    ell(c, hx - 1.0, hy + 0.05, 0.22, 0.3); fs(c, SKIN, 1); ell(c, hx + 1.0, hy + 0.05, 0.22, 0.3); fs(c, SKIN, 1)
    ell(c, hx, hy, 1.02, 1.08); fs(c, SKIN, 1)
    if kind == "m":
        c.move_to(hx - 0.99, hy + 0.0); c.curve_to(hx - 0.95, hy + 1.4, hx + 0.95, hy + 1.4, hx + 0.99, hy + 0.0)
        c.curve_to(hx + 0.75, hy + 0.35, hx + 0.55, hy + 0.85, hx, hy + 0.85); c.curve_to(hx - 0.55, hy + 0.85, hx - 0.75, hy + 0.35, hx - 0.99, hy + 0.0)
        c.close_path(); fs(c, BEARD, 1)
        c.move_to(hx - 0.32, hy + 0.36); c.curve_to(hx - 0.15, hy + 0.26, hx + 0.15, hy + 0.26, hx + 0.32, hy + 0.36); col(c, BEARD); c.set_line_width(0.13); c.stroke()
        c.move_to(hx - 1.02, hy - 0.15); c.curve_to(hx - 1.15, hy - 1.45, hx + 1.15, hy - 1.45, hx + 1.02, hy - 0.15)
        c.curve_to(hx + 0.7, hy - 0.75, hx - 0.4, hy - 0.95, hx - 1.02, hy - 0.15); c.close_path(); fs(c, HAIR_M, 1)
    else:
        c.move_to(hx - 1.08, hy + 0.1); c.curve_to(hx - 1.25, hy - 1.5, hx + 1.25, hy - 1.5, hx + 1.08, hy + 0.1)
        c.curve_to(hx + 0.85, hy - 0.55, hx + 0.1, hy - 0.75, hx - 0.15, hy - 0.45); c.curve_to(hx - 0.45, hy - 0.75, hx - 0.9, hy - 0.5, hx - 1.08, hy + 0.1)
        c.close_path(); fs(c, HAIR_W, 1)
        fx_, fy_ = hx + 0.72 * f, hy - 0.78   # flower clip
        for k in range(5):
            a = k * 2 * math.pi / 5 + 0.3; ell(c, fx_ + 0.17 * math.cos(a), fy_ + 0.17 * math.sin(a), 0.13, 0.13); fs(c, GOLD, 1, 0.05)
        ell(c, fx_, fy_, 0.08, 0.08); col(c, BURG); c.fill()
    face(c, hx, hy, expr, look, t, kind)
    # --- front arm
    pts = arm_pts(0); limb(c, pts, 0.46, sleeve, 1)
    if kind == "m":
        mx = (pts[0][0] * 0.45 + pts[1][0] * 0.55); my = (pts[0][1] * 0.45 + pts[1][1] * 0.55); limb(c, [pts[0], (mx, my)], 0.62, CREAM, 1)
    hp = pts[-1]
    if pose in ("phone", "call"):
        c.save(); c.translate(hp[0], hp[1]); c.rotate(-0.25 * f if pose == "phone" else 0.15 * f)
        rr(c, -0.24, -0.5, 0.48, 0.86, 0.09); fs(c, (34, 30, 36), 1, 0.06)
        rr(c, -0.17, -0.42, 0.34, 0.68, 0.05); col(c, (120, 190, 230) if pose == "phone" else (34, 30, 36)); c.fill(); c.restore()
    ell(c, hp[0], hp[1], 0.24, 0.24); fs(c, SKIN, 1)
    if extra == "bouquet":
        bx, by = hp[0] + 0.55 * f, hp[1] + 0.35
        limb(c, [(bx, by), (bx + 0.1, by - 1.0)], 0.12, (70, 120, 60), 1)
        for k, (dx, dy) in enumerate(((0, -1.3), (-0.38, -1.05), (0.38, -1.05), (-0.2, -1.55), (0.25, -1.55))):
            ell(c, bx + dx + 0.1, by + dy, 0.27, 0.27); fs(c, (200, 34, 60) if k % 2 == 0 else (236, 120, 140), 1, 0.06)
        c.move_to(bx - 0.4, by - 0.75); c.line_to(bx + 0.6, by - 0.75); c.line_to(bx + 0.15, by + 0.25); c.close_path(); fs(c, CREAM, 1, 0.06)
    elif extra == "gift":
        gx, gy = hp[0] - 0.45 * f, hp[1] - 0.45
        rr(c, gx - 0.55, gy - 0.5, 1.1, 0.95, 0.08); fs(c, BURG, 1, 0.06); col(c, GOLD); c.rectangle(gx - 0.08, gy - 0.5, 0.16, 0.95); c.fill()
        c.rectangle(gx - 0.55, gy - 0.1, 1.1, 0.16); c.fill()
    elif extra == "ring":
        ell(c, hp[0], hp[1] - 0.45, 0.22, 0.22); col(c, GOLD); c.set_line_width(0.09); c.stroke(); ell(c, hp[0], hp[1] - 0.72, 0.09, 0.09); col(c, (200, 240, 255)); c.fill()
    elif extra == "cup":
        rr(c, hp[0] - 0.3, hp[1] - 0.75, 0.6, 0.65, 0.1); fs(c, CREAM, 1, 0.06)
    c.restore()

def face(c, hx, hy, expr, look, t, kind):
    ex = 0.36; ey = hy - 0.05; lx = 0.1 * look
    blink = (t % 3.7) < 0.12 and expr not in ("happy", "love", "shock")
    col(c, OUT); c.set_line_width(0.09); c.set_line_cap(1)
    # brows
    for sg in (-1, 1):
        bx = hx + sg * ex + lx
        if expr == "angry": c.move_to(bx - sg * 0.2, ey - 0.42); c.line_to(bx + sg * 0.18, ey - 0.3)
        elif expr in ("sad", "cry", "worried"): c.move_to(bx - sg * 0.2, ey - 0.3); c.line_to(bx + sg * 0.18, ey - 0.42)
        elif expr == "shock": c.move_to(bx - 0.18, ey - 0.52); c.line_to(bx + 0.18, ey - 0.52)
        else: c.move_to(bx - 0.18, ey - 0.38); c.curve_to(bx - 0.05, ey - 0.45, bx + 0.05, ey - 0.45, bx + 0.18, ey - 0.38)
        c.stroke()
    # eyes
    for sg in (-1, 1):
        bx = hx + sg * ex + lx
        if expr in ("happy",) or blink:
            c.move_to(bx - 0.14, ey); c.curve_to(bx - 0.07, ey - 0.12, bx + 0.07, ey - 0.12, bx + 0.14, ey); c.stroke()
        elif expr == "love":
            heart(c, bx, ey, 0.13)
        elif expr == "shock":
            ell(c, bx, ey, 0.16, 0.2); col(c, (255, 255, 255)); c.fill_preserve(); col(c, OUT); c.set_line_width(0.06); c.stroke()
            ell(c, bx + 0.03 * look, ey, 0.07, 0.07); c.fill(); c.set_line_width(0.09)
        elif expr == "bored":
            c.move_to(bx - 0.14, ey - 0.02); c.line_to(bx + 0.14, ey - 0.02); c.stroke(); ell(c, bx + 0.03 * look, ey + 0.05, 0.06, 0.05); c.fill()
        elif expr == "smirk" and sg == 1:
            c.move_to(bx - 0.14, ey); c.line_to(bx + 0.14, ey); c.stroke()
        else:
            ell(c, bx + 0.03 * look, ey, 0.085, 0.11); col(c, OUT); c.fill()
            ell(c, bx + 0.03 * look + 0.03, ey - 0.04, 0.03, 0.03); col(c, (255, 255, 255)); c.fill(); col(c, OUT)
    # blush
    if expr in ("smile", "happy", "love", "shy", "smirk"):
        for sg in (-1, 1): ell(c, hx + sg * 0.62 + lx, hy + 0.3, 0.17, 0.09); col(c, BLUSH, 0.75); c.fill()
    # mouth
    mx, my = hx + lx * 0.8, hy + 0.5; col(c, OUT); c.set_line_width(0.08)
    if expr in ("smile", "shy", "love"):
        c.move_to(mx - 0.22, my - 0.04); c.curve_to(mx - 0.1, my + 0.12, mx + 0.1, my + 0.12, mx + 0.22, my - 0.04); c.stroke()
    elif expr == "happy":
        c.move_to(mx - 0.26, my - 0.08); c.curve_to(mx - 0.15, my + 0.28, mx + 0.15, my + 0.28, mx + 0.26, my - 0.08); c.close_path()
        col(c, (150, 40, 50)); c.fill_preserve(); col(c, OUT); c.stroke()
    elif expr in ("sad", "cry", "worried"):
        c.move_to(mx - 0.2, my + 0.08); c.curve_to(mx - 0.08, my - 0.06, mx + 0.08, my - 0.06, mx + 0.2, my + 0.08); c.stroke()
    elif expr == "angry":
        c.move_to(mx - 0.22, my + 0.06); c.line_to(mx + 0.22, my + 0.0); c.stroke()
    elif expr == "shock":
        ell(c, mx, my + 0.05, 0.13, 0.17); col(c, (110, 30, 40)); c.fill_preserve(); col(c, OUT); c.stroke()
    elif expr == "smirk":
        c.move_to(mx - 0.18, my + 0.02); c.curve_to(mx, my + 0.06, mx + 0.15, my, mx + 0.25, my - 0.1); c.stroke()
    else:
        c.move_to(mx - 0.15, my + 0.02); c.line_to(mx + 0.15, my + 0.02); c.stroke()
    if expr == "cry":
        k = (t * 1.3) % 1.0
        for sg in (-1, 1):
            bx = hx + sg * ex + lx; ty = ey + 0.2 + k * 0.6
            c.move_to(bx, ty - 0.12); c.curve_to(bx + 0.1, ty, bx + 0.1, ty + 0.1, bx, ty + 0.12); c.curve_to(bx - 0.1, ty + 0.1, bx - 0.1, ty, bx, ty - 0.12)
            col(c, (120, 190, 240), 0.9); c.fill()
