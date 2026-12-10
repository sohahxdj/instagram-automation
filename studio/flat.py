"""Flat faceless characters (abaya woman + man) in the 'dark maroon reel' style.
Units = reference px (576x1024 frame); pass k = scale (1080/576 = 1.875 for full frame size).
person(c, kind, x, yb, k=1.875, flip=1, a=1.0) ; x = centre, yb = bottom of feet."""
import math
import cairocffi as cairo

C = dict(
    hijab=(47, 42, 37), face_w=(212, 148, 106), abaya=(56, 49, 42), inner=(208, 148, 107), cream=(215, 179, 138),
    phone_w=(176, 161, 149), hair=(17, 15, 13), face_m=(191, 124, 81), beard=(89, 63, 46), collar=(126, 105, 85),
    top=(170, 147, 121), pants=(36, 37, 42), phone_d=(20, 18, 18), screen=(214, 120, 70))

def col(c, rgb, a=1.0): c.set_source_rgba(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()
def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

def woman(c, a=1.0):
    # local coords: feet bottom at y=0, centre x=0, height ~300
    col(c, C["cream"], a); ell(c, -18, -7, 15, 7.5); c.fill(); ell(c, 18, -7, 15, 7.5); c.fill()
    # abaya body (slight A-line)
    col(c, C["abaya"], a); c.move_to(-34, -190); c.curve_to(-46, -186, -50, -170, -50, -150)
    c.line_to(-55, -12); c.line_to(55, -12); c.line_to(50, -150); c.curve_to(50, -170, 46, -186, 34, -190); c.close_path(); c.fill()
    # open front -> inner dress strip
    col(c, C["inner"], a); c.move_to(-12, -190); c.line_to(6, -190); c.line_to(2, -12); c.line_to(-14, -12); c.close_path(); c.fill()
    # abaya front panel edge over strip (left lapel)
    col(c, C["abaya"], a); c.move_to(-30, -188); c.line_to(-11, -188); c.line_to(-15, -12); c.line_to(-34, -12); c.close_path(); c.fill()
    # hijab (head + drape over shoulders)
    col(c, C["hijab"], a); c.move_to(-36, -196); c.curve_to(-46, -236, -44, -292, 0, -294); c.curve_to(44, -292, 46, -236, 36, -196)
    c.curve_to(20, -186, -20, -186, -36, -196); c.close_path(); c.fill()
    # face (oval) + side-swept hijab front
    col(c, C["face_w"], a); ell(c, 0, -240, 25, 27); c.fill()
    c.save(); ell(c, 0, -240, 25.5, 27.5); c.clip()
    col(c, C["hijab"], a); c.move_to(-30, -272); c.curve_to(-8, -274, 6, -262, 4, -246); c.curve_to(-4, -252, -18, -250, -30, -238); c.close_path(); c.fill()
    c.restore()
    # right arm (viewer right) holding phone
    col(c, C["abaya"], a); c.move_to(30, -186); c.curve_to(46, -180, 50, -150, 42, -112); c.line_to(26, -112); c.curve_to(30, -140, 28, -160, 22, -180); c.close_path(); c.fill()
    col(c, C["phone_w"], a); rr(c, 16, -150, 22, 38, 4); c.fill()
    col(c, C["face_w"], a); rr(c, 18, -120, 20, 14, 6); c.fill()

def man(c, a=1.0):
    col(c, C["cream"], a); ell(c, -17, -7, 15, 7.5); c.fill(); ell(c, 17, -7, 15, 7.5); c.fill()
    # pants
    col(c, C["pants"], a); rr(c, -32, -108, 30, 98, 3); c.fill(); rr(c, 2, -108, 30, 98, 3); c.fill(); c.rectangle(-32, -112, 64, 24); c.fill()
    # top (long sleeve, high neck)
    col(c, C["top"], a); rr(c, -42, -206, 84, 110, 16); c.fill()
    col(c, C["collar"], a); rr(c, -17, -214, 34, 16, 6); c.fill()
    col(c, C["top"], a); rr(c, -14, -206, 28, 10, 3); c.fill()
    # sleeve seams (subtle)
    col(c, (150, 128, 104), a); c.set_line_width(1.6); c.move_to(-28, -194); c.line_to(-28, -100); c.stroke(); c.move_to(28, -194); c.line_to(28, -100); c.stroke()
    # head
    col(c, C["face_m"], a); ell(c, 0, -244, 25, 27); c.fill()
    c.save(); ell(c, 0, -244, 25.4, 27.4); c.clip()
    col(c, C["hair"], a); c.move_to(-30, -250); c.curve_to(-26, -280, 26, -282, 30, -250); c.curve_to(18, -262, -14, -264, -30, -250); c.close_path(); c.fill()
    col(c, C["beard"], a); c.move_to(-26, -238); c.curve_to(-22, -210, 22, -210, 26, -238); c.curve_to(18, -222, -18, -222, -26, -238); c.close_path(); c.fill()
    c.restore()
    col(c, C["hair"], a); ell(c, 0, -268, 24, 10); c.fill(); ell(c, -10, -270, 14, 9); c.fill()
    # ear
    col(c, C["face_m"], a); ell(c, 25, -242, 4, 6); c.fill()
    # phone in left hand (viewer left) at chest
    col(c, C["phone_d"], a); rr(c, -36, -170, 22, 40, 4); c.fill(); col(c, C["screen"], a); rr(c, -33, -166, 16, 32, 2); c.fill()
    col(c, C["face_m"], a); rr(c, -36, -138, 20, 14, 6); c.fill()

def person(c, kind, x, yb, k=1.875, flip=1, a=1.0, rot=0.0, sc=1.0):
    c.save(); c.translate(x, yb); c.rotate(rot); c.scale(k * sc * flip, k * sc)
    (woman if kind == "w" else man)(c, a); c.restore()
