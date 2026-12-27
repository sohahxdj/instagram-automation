"""Expressive rig for the flat characters: faces with moods, IK arms with poses + props, body motion.
draw(c, kind, mood, hands, props, t, blink) draws a character in local coords (feet y=0, centre x=0)
POSES[name] = (L target, R target, props, elbow-pref)  ;  MOODS = face presets."""
import math
import flat
from flat import col, rr, ell

def _lit(rgb, d): return tuple(max(0, min(255, v + d)) for v in rgb)

# ------------------------------------------------------------------ bodies (no arms)
def woman_body(c):
    C = flat.C
    col(c, C["cream"]); ell(c, -18, -7, 15, 7.5); c.fill(); ell(c, 18, -7, 15, 7.5); c.fill()
    col(c, C["abaya"]); c.move_to(-34, -190); c.curve_to(-46, -186, -50, -170, -50, -150)
    c.line_to(-55, -12); c.line_to(55, -12); c.line_to(50, -150); c.curve_to(50, -170, 46, -186, 34, -190); c.close_path(); c.fill()
    col(c, C["inner"]); c.move_to(-12, -190); c.line_to(6, -190); c.line_to(2, -12); c.line_to(-14, -12); c.close_path(); c.fill()
    col(c, C["abaya"]); c.move_to(-30, -188); c.line_to(-11, -188); c.line_to(-15, -12); c.line_to(-34, -12); c.close_path(); c.fill()
    col(c, C["hijab"]); c.move_to(-36, -196); c.curve_to(-46, -236, -44, -292, 0, -294); c.curve_to(44, -292, 46, -236, 36, -196)
    c.curve_to(20, -186, -20, -186, -36, -196); c.close_path(); c.fill()
    col(c, C["face_w"]); ell(c, 0, -240, 25, 27); c.fill()

def woman_fringe(c):
    c.save(); ell(c, 0, -240, 25.5, 27.5); c.clip()
    col(c, flat.C["hijab"]); c.move_to(-30, -272); c.curve_to(-8, -274, 6, -262, 4, -248); c.curve_to(-4, -254, -18, -253, -30, -244); c.close_path(); c.fill()
    c.restore()

def man_body(c):
    C = flat.C
    col(c, C["cream"]); ell(c, -17, -7, 15, 7.5); c.fill(); ell(c, 17, -7, 15, 7.5); c.fill()
    col(c, C["pants"]); rr(c, -32, -108, 30, 98, 3); c.fill(); rr(c, 2, -108, 30, 98, 3); c.fill(); c.rectangle(-32, -112, 64, 24); c.fill()
    col(c, C["top"]); rr(c, -42, -206, 84, 110, 16); c.fill()
    col(c, C["collar"]); rr(c, -17, -214, 34, 16, 6); c.fill()
    col(c, C["top"]); rr(c, -14, -206, 28, 10, 3); c.fill()
    col(c, C["face_m"]); ell(c, 0, -244, 25, 27); c.fill()
    col(c, C["face_m"]); ell(c, 25, -242, 4, 6); c.fill(); ell(c, -25, -242, 4, 6); c.fill()

def man_hair(c):
    C = flat.C
    c.save(); ell(c, 0, -244, 25.4, 27.4); c.clip()
    col(c, C["hair"]); c.move_to(-30, -252); c.curve_to(-26, -282, 26, -284, 30, -252); c.curve_to(18, -264, -14, -266, -30, -252); c.close_path(); c.fill()
    col(c, C["beard"]); c.move_to(-26, -236); c.curve_to(-22, -206, 22, -206, 26, -236); c.curve_to(20, -218, -20, -218, -26, -236); c.close_path(); c.fill()
    c.restore()
    col(c, C["hair"]); ell(c, 0, -268, 24, 10); c.fill(); ell(c, -10, -270, 14, 9); c.fill()

# ------------------------------------------------------------------ faces
INK = (28, 18, 18); RED = (175, 20, 30); TEAR = (120, 190, 235)
MOODS = {}   # mood -> dict(eyes, brows, mouth, extra)
for _n, _e, _b, _m, _x in [
        ("neutral", "dot", "flat", "smile_s", ""), ("happy", "arc_up", "up", "grin", "blush"), ("laugh", "arc_up", "up", "open_big", "blush"),
        ("smug", "lid", "raise", "smirk", ""), ("sad", "dot", "sad", "frown", ""), ("cry", "arc_dn", "sad", "frown_o", "tears"),
        ("angry", "dot", "angry", "tight", "vein"), ("shock", "big", "high", "o", "sweat"), ("think", "up", "raise", "side", ""),
        ("love", "heart", "up", "grin", "blush"), ("wink", "wink", "raise", "grin", ""), ("worry", "dot", "sad", "wavy", "sweat"),
        ("bored", "lid", "flat", "flat", ""), ("shy", "arc_dn", "up", "smile_s", "blush"), ("cool", "lid", "flat", "smirk", ""),
        ("hurt", "big", "sad", "frown", ""), ("excited", "big", "high", "open_big", "blush"), ("confused", "dot", "raise", "wavy", ""),
        ("down", "down", "sad", "flat", "")]:
    MOODS[_n] = dict(eyes=_e, brows=_b, mouth=_m, extra=_x)

def face(c, kind, mood, t, blink=False, gaze=(0, 0)):
    f = MOODS.get(mood, MOODS["neutral"]); cy = -240 if kind == "w" else -244
    ey, ex = cy + 2, 9.5; gx, gy = gaze
    c.set_line_cap(1); c.set_line_join(1)
    e = f["eyes"]
    if blink and e in ("dot", "big", "up", "down", "lid"): e = "shut"
    for s in (-1, 1):
        x = s * ex
        col(c, INK)
        if e == "dot": ell(c, x + gx, ey + gy, 2.6, 3.4); c.fill()
        elif e == "up": ell(c, x + 1.5, ey - 2.5, 2.6, 3.2); c.fill()
        elif e == "down": ell(c, x, ey + 2, 2.6, 2.2); c.fill()
        elif e == "big":
            col(c, (255, 255, 255)); ell(c, x, ey, 5.6, 6.4); c.fill(); col(c, INK); ell(c, x + gx, ey + gy, 2.8, 3.4); c.fill()
        elif e == "lid":
            ell(c, x + gx, ey + 1 + gy, 2.6, 2.6); c.fill(); c.set_line_width(1.8); c.move_to(x - 4, ey - 1); c.line_to(x + 4, ey - 1); c.stroke()
        elif e == "shut": c.set_line_width(1.8); c.move_to(x - 3.5, ey); c.line_to(x + 3.5, ey); c.stroke()
        elif e == "arc_up": c.set_line_width(2); c.arc(x, ey + 2, 4, math.pi * 1.15, math.pi * 1.85); c.stroke()
        elif e == "arc_dn": c.set_line_width(2); c.arc(x, ey - 2, 4, math.pi * 0.15, math.pi * 0.85); c.stroke()
        elif e == "heart":
            col(c, RED); c.move_to(x, ey + 4); c.curve_to(x - 7, ey - 1, x - 4, ey - 6, x, ey - 3); c.curve_to(x + 4, ey - 6, x + 7, ey - 1, x, ey + 4); c.fill()
        elif e == "wink":
            if s < 0: c.set_line_width(2); c.arc(x, ey + 2, 4, math.pi * 1.15, math.pi * 1.85); c.stroke()
            else: ell(c, x, ey, 2.6, 3.4); c.fill()
    # brows
    b = f["brows"]; by = ey - 8; col(c, INK); c.set_line_width(2.1)
    for s in (-1, 1):
        x0, x1 = s * 5, s * 13
        if b == "flat": y0, y1 = by, by
        elif b == "up": y0, y1 = by - 1, by - 2
        elif b == "high": y0, y1 = by - 4, by - 4
        elif b == "sad": y0, y1 = by - 3, by + 1
        elif b == "angry": y0, y1 = by + 3, by - 2
        elif b == "raise": y0, y1 = (by - 4, by - 5) if s > 0 else (by, by)
        else: y0, y1 = by, by
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    # mouth
    m = f["mouth"]; my = cy + 16; c.set_line_width(2.1); col(c, INK)
    if m == "smile_s": c.arc(0, my - 5, 6, math.pi * 0.25, math.pi * 0.75); c.stroke()
    elif m == "grin":
        c.move_to(-8, my - 2); c.curve_to(-5, my + 7, 5, my + 7, 8, my - 2); c.close_path(); col(c, (120, 20, 26)); c.fill_preserve(); col(c, INK); c.stroke()
    elif m == "open_big":
        k = 1 + 0.25 * abs(math.sin(t * 11))
        c.move_to(-9, my - 3); c.curve_to(-6, my + 9 * k, 6, my + 9 * k, 9, my - 3); c.close_path(); col(c, (120, 20, 26)); c.fill_preserve(); col(c, INK); c.stroke()
    elif m == "smirk": c.move_to(-6, my + 1); c.curve_to(-1, my + 3, 4, my + 1, 8, my - 3); c.stroke()
    elif m == "frown": c.arc(0, my + 7, 6.5, math.pi * 1.2, math.pi * 1.8); c.stroke()
    elif m == "frown_o":
        k = 1 + 0.2 * math.sin(t * 9); ell(c, 0, my + 2, 5, 3.6 * k); col(c, (120, 20, 26)); c.fill_preserve(); col(c, INK); c.stroke()
    elif m == "tight": c.move_to(-7, my + 1); c.line_to(7, my + 1); c.stroke(); c.move_to(-7, my + 1); c.line_to(-9, my + 3); c.stroke()
    elif m == "o": ell(c, 0, my + 1, 4.5, 6); col(c, (120, 20, 26)); c.fill_preserve(); col(c, INK); c.stroke()
    elif m == "side": c.move_to(-1, my + 1); c.line_to(7, my - 1); c.stroke()
    elif m == "flat": c.move_to(-6, my + 1); c.line_to(6, my + 1); c.stroke()
    elif m == "wavy":
        c.move_to(-8, my + 1); c.curve_to(-5, my - 3, -2, my + 4, 0, my + 1); c.curve_to(2, my - 3, 5, my + 4, 8, my + 1); c.stroke()
    # extras
    x_ = f["extra"]
    if "blush" in x_:
        col(c, (230, 90, 100), 0.45); ell(c, -15, ey + 8, 5, 3); c.fill(); ell(c, 15, ey + 8, 5, 3); c.fill()
    if "tears" in x_:
        col(c, TEAR, 0.9)
        for s in (-1, 1):
            for i in range(2):
                ph = (t * 1.6 + i * 0.5 + (s > 0) * 0.25) % 1
                ell(c, s * (11 + ph * 2), ey + 5 + ph * 30, 2.4, 3.4); c.fill()
            c.set_line_width(2.2); c.move_to(s * 10, ey + 4); c.line_to(s * 11, ey + 16); c.stroke()
    if "sweat" in x_:
        col(c, TEAR, 0.95); y = cy - 22 + (t * 14 % 10)
        c.move_to(30, y - 8); c.curve_to(36, y, 35, y + 5, 30, y + 5); c.curve_to(25, y + 5, 24, y, 30, y - 8); c.fill()
    if "vein" in x_:
        col(c, RED); c.set_line_width(2.6); x, y = 26, cy - 26; p = 1 + 0.15 * math.sin(t * 12)
        for a in range(4):
            r = a * math.pi / 2 + math.pi / 4; c.move_to(x + math.cos(r) * 3 * p, y + math.sin(r) * 3 * p)
            c.line_to(x + math.cos(r) * 8 * p, y + math.sin(r) * 8 * p); c.stroke()

# ------------------------------------------------------------------ arms
SH = {"w": (35, -181), "m": (38, -195)}
LEN = {"w": (50, 47), "m": (52, 49)}
# name: (L hand, R hand, (propL, propR), elbow-pref)   coords: woman local, face-relative ones get shifted for the man
POSES = {
    "idle": ((-46, -90), (46, -90), (None, None), "out"),
    "hips": ((-52, -112), (52, -112), (None, None), "out"),
    "cross": ((24, -142), (-24, -138), (None, None), "down"),
    "think": ((22, -148), (8, -213), (None, None), "down"),
    "facepalm": ((-46, -90), (6, -246), (None, None), "down"),
    "mouth": ((-7, -226), (7, -228), (None, None), "down"),
    "cover": ((-12, -242), (12, -242), (None, None), "down"),
    "chest": ((-46, -90), (-6, -165), (None, None), "down"),
    "heart": ((-9, -168), (9, -164), (None, "heart"), "down"),
    "point": ((-52, -112), (122, -205), (None, "finger"), "out"),
    "pointin": ((-46, -90), (-118, -200), (None, "finger"), "down"),
    "pointup": ((-46, -90), (50, -308), (None, "finger"), "out"),
    "shrug": ((-84, -176), (84, -176), (None, None), "down"),
    "up": ((-74, -302), (74, -302), (None, None), "out"),
    "wave": ((-46, -90), (80, -288), (None, None), "out"),
    "phone": ((-46, -90), (14, -176), (None, "phone"), "down"),
    "text": ((-10, -170), (14, -176), (None, "phone"), "down"),
    "ear": ((-46, -90), (30, -238), (None, "phone"), "down"),
    "stop": ((-46, -90), (108, -200), (None, "palm"), "out"),
    "reach": ((-46, -90), (112, -150), (None, None), "out"),
    "fists": ((-50, -132), (50, -132), (None, None), "out"),
    "count": ((-46, -90), (54, -236), (None, "count"), "out"),
    "wipe": ((-46, -90), (13, -236), (None, None), "down"),
    "hug": ((30, -132), (-30, -128), (None, None), "down"),
    "nails": ((-46, -90), (24, -186), (None, None), "down"),
    "cup": ((-46, -90), (18, -168), (None, "cup"), "down"),
    "gift": ((-16, -150), (16, -150), (None, "gift"), "down"),
    "head": ((-30, -266), (30, -266), (None, None), "out"),
    "shh": ((-46, -90), (3, -228), (None, "finger"), "down"),
    "door": ((-46, -90), (104, -130), (None, None), "out"),
    "bag": ((-46, -90), (50, -96), (None, "bag"), "out"),
    "flower": ((-46, -90), (20, -170), (None, "rose"), "down"),
    "ring": ((-46, -90), (30, -200), (None, "ring"), "down"),
    "money": ((-46, -90), (30, -190), (None, "money"), "down"),
    "chinup": ((-52, -112), (14, -212), (None, None), "down"),
}
FACE_REL = {"think", "facepalm", "mouth", "cover", "wipe", "head", "shh", "ear", "chinup"}

def hand_targets(kind, pose):
    L, R, props, eb = POSES.get(pose, POSES["idle"])
    if kind == "m" and pose in FACE_REL: L = (L[0], L[1] - 4); R = (R[0], R[1] - 4)
    return L, R, props, eb

def ik(S, P, a, b, s, eb):
    dx, dy = P[0] - S[0], P[1] - S[1]; d = max(abs(a - b) + 1, min(a + b - 0.5, math.hypot(dx, dy)))
    base = math.atan2(dy, dx); off = math.acos(max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d))))
    best = None
    for sg in (1, -1):
        an = base + sg * off; e = (S[0] + a * math.cos(an), S[1] + a * math.sin(an))
        sc = {"out": s * e[0] * 1.0 + e[1] * 0.3, "down": e[1] + s * e[0] * 0.3, "in": -s * e[0]}[eb]
        if best is None or sc > best[0]: best = (sc, e)
    e = best[1]; h = (e[0] + b * math.cos(math.atan2(P[1] - e[1], P[0] - e[0])), e[1] + b * math.sin(math.atan2(P[1] - e[1], P[0] - e[0])))
    return e, h

def prop(c, name, h, s, kind, t):
    x, y = h
    if name == "phone":
        col(c, flat.C["phone_d"]); rr(c, x - 9, y - 30, 20, 36, 4); c.fill(); col(c, flat.C["screen"]); rr(c, x - 6.5, y - 27, 15, 28, 2); c.fill()
    elif name == "finger":
        col(c, flat.C["face_w" if kind == "w" else "face_m"]); c.set_line_width(4.2); c.set_line_cap(1)
        ang = math.atan2(y - SH[kind][1], x - s * SH[kind][0]); c.move_to(x, y); c.line_to(x + 10 * math.cos(ang), y + 10 * math.sin(ang)); c.stroke()
    elif name == "palm":
        col(c, flat.C["face_w" if kind == "w" else "face_m"]); rr(c, x - 7, y - 14, 14, 20, 6); c.fill()
    elif name == "count":
        col(c, flat.C["face_w" if kind == "w" else "face_m"]); c.set_line_width(3.6); c.set_line_cap(1)
        for i in range(3): c.move_to(x - 5 + i * 5, y - 2); c.line_to(x - 6 + i * 6, y - 15); c.stroke()
    elif name == "heart":
        col(c, RED); p = 1 + 0.12 * abs(math.sin(t * 5)); c.save(); c.translate(x - 0 * s, y - 4); c.scale(p, p)
        c.move_to(0, 9); c.curve_to(-14, 0, -9, -11, 0, -4); c.curve_to(9, -11, 14, 0, 0, 9); c.fill(); c.restore()
    elif name == "cup":
        col(c, (245, 242, 238)); rr(c, x - 8, y - 22, 17, 22, 3); c.fill(); col(c, RED); c.rectangle(x - 8, y - 14, 17, 6); c.fill()
        col(c, (200, 200, 200), 0.5); c.set_line_width(1.5)
        for i in (-3, 3): c.move_to(x + i, y - 26); c.curve_to(x + i - 3, y - 32, x + i + 3, y - 36, x + i, y - 42); c.stroke()
    elif name == "gift":
        col(c, RED); rr(c, x - 22 * s - 0, y - 30, 44, 30, 3); c.fill(); col(c, (245, 240, 236)); c.rectangle(x - 3, y - 30, 6, 30); c.fill()
        c.rectangle(x - 22, y - 18, 44, 5); c.fill()
    elif name == "bag":
        col(c, RED); rr(c, x - 14, y, 30, 34, 3); c.fill(); col(c, INK); c.set_line_width(2); c.arc(x + 1, y + 2, 8, math.pi, 2 * math.pi); c.stroke()
    elif name == "rose":
        col(c, (40, 110, 50)); c.set_line_width(2.5); c.move_to(x, y); c.line_to(x + 2, y - 34); c.stroke()
        col(c, RED); ell(c, x + 2, y - 38, 7, 6); c.fill()
    elif name == "ring":
        col(c, (230, 190, 70)); c.set_line_width(2.6); c.arc(x, y - 12, 6, 0, 2 * math.pi); c.stroke(); col(c, (180, 230, 255)); ell(c, x, y - 20, 3.5, 3); c.fill()
    elif name == "money":
        for i in range(3):
            c.save(); c.translate(x, y - 6); c.rotate((i - 1) * 0.35); col(c, (90, 160, 90)); rr(c, -6, -26, 12, 24, 2); c.fill()
            col(c, (60, 120, 60)); c.set_line_width(1); c.rectangle(-4, -23, 8, 18); c.stroke(); c.restore()

def arms(c, kind, L, R, props, eb, t):
    sx, sy = SH[kind]; a, b = LEN[kind]
    sleeve = flat.C["abaya"] if kind == "w" else flat.C["top"]
    edge = _lit(sleeve, 42) if kind == "w" else _lit(sleeve, -45)
    skin = flat.C["face_w" if kind == "w" else "face_m"]
    wd = 15 if kind == "w" else 14
    for s, P, pr in ((-1, L, props[0]), (1, R, props[1])):
        S = (s * sx, sy); e, h = ik(S, P, a, b, s, eb)
        c.set_line_cap(1); c.set_line_join(1)
        for w, cl in ((wd + 3.2, edge), (wd, sleeve)):
            col(c, cl); c.set_line_width(w); c.move_to(*S); c.line_to(*e); c.line_to(*h); c.stroke()
        if pr not in ("cup", "gift"): col(c, skin); ell(c, h[0], h[1], 7.5, 7.5); c.fill()
        if pr: prop(c, pr, h, s, kind, t)
        if pr in ("cup",): col(c, skin); ell(c, h[0] - 6 * s, h[1] - 8, 6.5, 6.5); c.fill()

def draw(c, kind, mood="neutral", L=None, R=None, props=(None, None), eb="out", t=0.0, blink=False, gaze=(0, 0), front=False):
    """front=True: arms drawn behind head (no) - arms always over body; face-covering poses drawn over face."""
    if kind == "w": woman_body(c)
    else: man_body(c)
    if kind == "w": woman_fringe(c)
    else: man_hair(c)
    face(c, kind, mood, t, blink, gaze)
    if L is None: L, R, props, eb = hand_targets(kind, "idle")
    arms(c, kind, L, R, props, eb, t)
