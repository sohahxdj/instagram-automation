"""Hoppo & Pip channel art, rendered from the same 3D scene as the videos (kids3d.py).
  OUT=dir python kids3d_brand.py avatar | banner      (words are added by kids3d_brand_text.py)"""
import os, sys, math
os.environ.setdefault("RW", "800" if sys.argv[1] == "avatar" else "1280"); os.environ.setdefault("RH", "800" if sys.argv[1] == "avatar" else "720"); os.environ.setdefault("SPP", "24")
import kids3d as k, bpy
from mathutils import Vector
def look(loc, tgt, lens):
    k.cam.location = loc; k.cam.data.lens = lens; k.cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
def family(o): return {o} | {c for x in o.children for c in family(x)}
k.pose(11.4)                                      # mouth open, arms up, mid-celebration
for o, *_ in k.conf: o.hide_render = True
for w, s in zip(k.wings, (-1, 1)): w.rotation_euler = (0, s*-.5, 0)
if sys.argv[1] == "avatar":
    keep = family(k.pogo) | family(k.pip) | {k.key, k.cam}
    for o in bpy.data.objects:
        if o.type == "MESH" and o not in keep: o.hide_render = True
    k.pogo.location = (0, 0, 0); k.pogo.rotation_euler = (0, 0, 0); k.key.location.x = -2; k.pip.location = (-1.02, -.25, 2.05); k.pip.rotation_euler = (0, 0, .35)
    k.r.film_transparent = True; k.r.image_settings.color_mode = "RGBA"      # backdrop is added with the words
    k.pip.location = (-.98, -.3, 2.2); look((0, -9, 1.75), (-.06, 0, 1.52), 98)
else:
    x = k.RX[2]; k.pogo.location = (x, 0, 0); k.pogo.rotation_euler = (0, 0, .15); k.pip.location = (x - 1.45, -.3, 1.75); k.key.location.x = x - 2
    look((x + 2.9, -21, 3.4), (x + 2.9, 0, 1.05), 38)
k.r.filepath = f"{k.OUT}/{sys.argv[1]}.png"; bpy.ops.render.render(write_still=True)
