"""3D kids "move-along" engine: Blender (bpy, Cycles CPU).  Pogo hops over lava with Pip the chick.
  OUT=dir python kids3d.py still T...            render single frames at times T (s)
  OUT=dir python kids3d.py part K N              render every N-th frame starting at K (resumable)
  RW=540 RH=960 gives the vertical Shorts framing."""
import bpy, math, os, sys, random
from mathutils import Vector
OUT = os.environ["OUT"]; os.makedirs(OUT, exist_ok=True)
FPS, DUR = 24, 13.0; W, H = int(os.environ.get("RW", 1280)), int(os.environ.get("RH", 720)); SPP = int(os.environ.get("SPP", 20))
VERT = H > W
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
def lin(h):
    return tuple(((v/12.92) if v <= .04045 else ((v + .055)/1.055)**2.4) for v in (int(h[i:i+2], 16)/255 for i in (0, 2, 4))) + (1,)
def setin(n, k, v):
    if k in n.inputs: n.inputs[k].default_value = v
def mat(name, hexc, rough=.45, emit=0, coat=.25):
    m = bpy.data.materials.new(name); b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    setin(b, "Base Color", lin(hexc)); setin(b, "Roughness", rough); setin(b, "Coat Weight", coat)
    if emit: setin(b, "Emission Color", lin(hexc)); setin(b, "Emission Strength", emit)
    return m
M = {k: mat(k, *v) for k, v in dict(blue=("2FB4F0", .5), belly=("CFF3FF", .55), orange=("FF8A1F", .45), white=("FFFFFF", .12), pupil=("1A1020", .1), mouth=("7A1030", .5), tongue=("FF6F8E", .4), cheek=("FF8FB0", .7),
     yellow=("FFD02E", .5), rock=("6E5A86", .8, 0, 0), grass=("6FD64B", .75, 0, 0), volc=("8A5A7A", .85, 0, 0), stem=("FFF1DA", .7), cap=("FF4F6D", .4), glow=("FF7A18", .5, 6), cloud=("FFFFFF", .9, .25, 0), star=("FFE04A", .35, 1.2)).items()}
def obj(me, m, parent=None):
    o = bpy.data.objects.new(me.name, me); S.collection.objects.link(o); o.data.materials.append(M[m] if isinstance(m, str) else m); o.parent = parent
    for p in me.polygons: p.use_smooth = True
    return o
import bmesh
def ball(m, loc=(0, 0, 0), sc=(1, 1, 1), parent=None, rot=(0, 0, 0), fn=None, seg=40):
    me = bpy.data.meshes.new("b"); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=1)
    if fn:
        for v in bm.verts: v.co = fn(v.co)
    bm.to_mesh(me); bm.free(); o = obj(me, m, parent); o.location = loc; o.scale = sc if hasattr(sc, "__len__") else (sc,)*3; o.rotation_euler = rot; return o
def cone(m, loc, r1, r2, h, parent=None, rot=(0, 0, 0), bev=.12, seg=48):
    me = bpy.data.meshes.new("c"); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h); bm.to_mesh(me); bm.free()
    o = obj(me, m, parent); o.location = loc; o.rotation_euler = rot
    if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 5; b.limit_method = "ANGLE"
    return o
def empty(parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new("e", None); S.collection.objects.link(o); o.parent = parent; o.location = loc; return o

# ---------- Pogo (faces -Y, feet at z=0, about 2 units tall) ----------
pogo = empty(); pb = empty(pogo)
ball("blue", (0, 0, 1.02), (.88, .78, .92), pb, fn=lambda v: Vector((v.x*(1 - .16*v.z), v.y*(1 - .16*v.z), v.z)), seg=56)
ball("belly", (0, -.3, .66), (.56, .5, .46), pb)
horns = []
for d in (-1, 1):
    h = empty(pb, (d*.42, 0, 1.72)); h.rotation_euler = (0, d*.38, 0); ball("orange", (0, 0, .2), (.15, .15, .34), h, fn=lambda v: Vector((v.x*(1 - .45*v.z), v.y*(1 - .45*v.z), v.z))); horns.append(h)
    ball("cheek", (d*.55, -.52, 1.06), (.13, .07, .09), pb)
eyes, pupils = [], []
for d in (-1, 1):
    e = empty(pb, (d*.27, -.56, 1.4)); ball("white", (0, 0, 0), (.27, .2, .31), e); p = empty(e, (-d*.03, -.13, 0)); ball("pupil", (0, 0, 0), (.15, .09, .18), p); ball("white", (.05, -.08, .07), (.05, .03, .055), p); eyes.append(e); pupils.append(p)
mth = empty(pb, (0, -.76, 1.08)); ball("mouth", (0, 0, 0), (.27, .1, .24), mth, fn=lambda v: Vector((v.x, v.y, v.z*(.35 if v.z > 0 else 1)))); ball("tongue", (0, -.05, -.13), (.14, .07, .08), mth)
arms = []
for d in (-1, 1):
    a = empty(pb, (d*.74, -.05, 1.12)); ball("blue", (d*.24, 0, 0), (.32, .13, .13), a); ball("orange", (d*.54, 0, 0), (.14, .14, .14), a); arms.append(a)
feet = [ball("orange", (d*.36, -.12, .12), (.25, .36, .14), pogo) for d in (-1, 1)]
# ---------- Pip the chick ----------
pip = empty(); ball("yellow", (0, 0, 0), (.34, .32, .33), pip); wings = []
for d in (-1, 1):
    ball("pupil", (d*.12, -.28, .07), (.045, .03, .06), pip); ball("cheek", (d*.2, -.25, -.03), (.05, .03, .035), pip); w = empty(pip, (d*.3, 0, .03)); ball("yellow", (d*.14, 0, 0), (.2, .12, .05), w); wings.append(w)
cone("orange", (0, -.36, 0), .075, .005, .15, pip, (math.pi/2, 0, 0), 0, 20)
for k in (-1, 0, 1): ball("orange", (k*.06, 0, .36), (.03, .03, .09), pip, (0, k*.5, 0), seg=16)
# ---------- world ----------
RX = [0, 2.7, 5.4, 8.1, 10.8, 13.5, 17.0]; rocks = []; R = random.Random(3)
def lump(seed, a):
    q = random.Random(seed); ph = [q.uniform(0, 6.28) for _ in range(4)]
    return lambda v: Vector((v.x, v.y, v.z)) * (1 + a*math.sin(3*v.x + ph[0]) * math.cos(3*v.y + ph[1]) + a*.6*math.sin(5*v.z + ph[2] + 4*v.x))
for i, x in enumerate(RX):
    e = empty(None, (x, 0, 0)); r = 1.12 if i < 6 else 2.3
    ball("rock", (0, 0, -.74), (r*1.06, r*.98, .6), e, fn=lump(i, .07)); cone("grass", (0, 0, -.09), r*.93, r*.9, .2, e, bev=.09); rocks.append(e)
    for k in range(5): an = R.uniform(0, 6.28); ball("grass", (r*.78*math.cos(an), r*.78*math.sin(an), .0), (.06, .06, .16), e, (R.uniform(-.4, .4), R.uniform(-.4, .4), 0), seg=12)
def lava():
    me = bpy.data.meshes.new("lava"); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=60); bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new("lava"); t = m.node_tree; b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED"); setin(b, "Roughness", .35)
    n = t.nodes.new("ShaderNodeTexNoise"); n.noise_dimensions = "4D"; n.inputs["Scale"].default_value = .55; n.inputs["Detail"].default_value = 3; n.inputs["Distortion"].default_value = 1.4
    c = t.nodes.new("ShaderNodeTexCoord"); t.links.new(c.outputs["Object"], n.inputs["Vector"]); r = t.nodes.new("ShaderNodeValToRGB"); fac = n.outputs.get("Fac") or n.outputs[0]; t.links.new(fac, r.inputs["Fac"])
    e = r.color_ramp.elements; e[0].position = .36; e[0].color = lin("D61F0A"); e[1].position = .62; e[1].color = lin("FFC62B"); q = e.new(.5); q.color = lin("FF6A0F")
    t.links.new(r.outputs["Color"], b.inputs["Base Color"]); t.links.new(r.outputs["Color"], b.inputs["Emission Color"]); setin(b, "Emission Strength", 1.15)
    o = obj(me, m); o.location = (8, 0, -.78); return n
LN = lava(); bub = [(ball("glow", (0, 0, 0), 1, seg=20), R.uniform(-4, 22), R.choice([R.uniform(-3.2, -1.7), R.uniform(1.8, 7)]), R.uniform(.12, .3), R.uniform(0, 1)) for _ in range(26)]
for x, y, s in ((-6, 24, .95), (6, 30, 1.5), (17, 25, 1.0), (29, 29, 1.4)):
    cone("volc", (x, y, 1.9*s), 4.4*s, 1.1*s, 5.6*s, bev=.25); cone("glow", (x, y, 4.72*s), 1.0*s, .95*s, .16, bev=0)
for x, y, s in ((-2.2, 5, 1), (3.6, 6.6, 1.35), (9.2, 5.4, .95), (14, 6.8, 1.45), (19.6, 5.6, 1.1), (24, 6.5, 1.4)):
    ball("rock", (x, y, -.7), (1.7*s, 1.4*s, .7), fn=lump(int(x*9), .07)); cone("grass", (x, y, -.02), 1.4*s, 1.35*s, .16, bev=.07)
    cone("stem", (x, y, .85*s), .26*s, .2*s, 1.7*s); ball("cap", (x, y, 1.6*s), (.95*s, .95*s, .72*s), fn=lambda v: Vector((v.x, v.y, max(v.z, -.12))))
    for k in range(6): an = -1.57 + (k - 2.5)*.62; el = .35 + .4*(k % 2); ball("white", (x + .93*s*math.cos(an)*math.cos(el), y + .93*s*math.sin(an)*math.cos(el), 1.6*s + .7*s*math.sin(el)), (.13*s,)*3, seg=16)
clouds = []
for x, y, z, s in ((-4, 24, 10.5, 1.3), (6, 26, 12, 1.6), (15, 24, 10.3, 1.2), (25, 26, 11.5, 1.5)):
    e = empty(None, (x, y, z)); clouds.append((e, x)); [ball("cloud", (a*s, 0, b*s), (r*s, r*s*.7, r*s*.8), e, seg=24) for a, b, r in ((-1.5, -.1, .9), (0, .25, 1.3), (1.5, -.05, 1), (.6, -.35, 1))]
flag = empty(None, (18.2, .5, 0)); cone("stem", (0, 0, 1.3), .06, .06, 2.6, flag, bev=0)
star = ball("star", (0, 0, 2.95), (.42, .16, .42), flag, fn=lambda v: Vector((v.x, v.y, v.z)) * (.62 + .38*abs(math.cos(2.5*math.atan2(v.x, v.z)))**1.5), seg=80)
conf = [(ball(R.choice(["cap", "star", "blue", "grass", "orange"]), (0, 0, -50), (.07, .015, .05), seg=8), R.uniform(-2.6, 2.6), R.uniform(-1.6, .8), R.uniform(0, 1), R.uniform(1, 5)) for _ in range(70)]
w = bpy.data.worlds.new("w"); S.world = w; t = w.node_tree; bg = next(n for n in t.nodes if n.type == "BACKGROUND")
tc = t.nodes.new("ShaderNodeTexCoord"); sp = t.nodes.new("ShaderNodeSeparateXYZ"); cr = t.nodes.new("ShaderNodeValToRGB"); t.links.new(tc.outputs["Generated"], sp.inputs[0]); t.links.new(sp.outputs["Z"], cr.inputs["Fac"]); t.links.new(cr.outputs["Color"], bg.inputs["Color"])
cr.color_ramp.elements[0].color = lin("BFE9FF"); cr.color_ramp.elements[1].position = .5; cr.color_ramp.elements[1].color = lin("2E9BF2"); setin(bg, "Strength", .85)
def light(kind, loc, rot, en, size, colr):
    l = bpy.data.lights.new("l", kind); l.energy = en; l.color = lin(colr)[:3]
    if kind == "SUN": l.angle = size
    else: l.size = size
    o = bpy.data.objects.new("l", l); o.location = loc; o.rotation_euler = rot; S.collection.objects.link(o); return o
light("SUN", (0, 0, 10), (math.radians(48), math.radians(18), math.radians(28)), 3.2, .12, "FFF0D8"); key = light("AREA", (0, -6, 5), (math.radians(52), 0, 0), 260, 4, "FFFFFF")
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam; cam.data.lens = 38

# ---------- animation ----------
HOPS = [(2.5, 0, 1), (3.5, 1, 2), (4.5, 2, 3), (5.5, 3, 4), (8.5, 4, 5), (9.5, 5, 6)]; HD = .62; FREEZE = (6.35, 8.2); WIN = 10.4
sm = lambda x: (lambda u: u*u*(3 - 2*u))(max(0., min(1., x)))
def pose(t):
    x, z, sq, air, land = 0., 0., 0., 0., 9
    for a, i, j in HOPS:
        if t >= a + HD: x = RX[j]; land = t - a - HD
        elif t >= a: u = (t - a)/HD; x = RX[i] + (RX[j] - RX[i])*u; z = 1.3*4*u*(1 - u); air = math.sin(math.pi*u)
        elif a - .2 < t: sq = .2*sm((t - a + .2)/.2)
    if land < .6: sq += .24*math.exp(-land*8)*math.cos(land*20)
    fz = FREEZE[0] < t < FREEZE[1]; win = t > WIN
    if win: u = ((t - WIN) % .62)/.62; z = .75*4*u*(1 - u); air = math.sin(math.pi*u); sq = .1*math.exp(-u*9)
    if not (fz or win or air): sq += .035*math.sin(t*2*math.pi*2)
    pogo.location = (x, 0, z); pogo.rotation_euler = (0, 0, .28*air if not win else math.sin((t - WIN)*5)*.35)
    pb.scale = (1 + sq*.5, 1 + sq*.5, 1 - sq + .1*air); pb.rotation_euler = (0, .05*math.sin(t*22) if fz else .1*air, 0)
    up = -1.05*air; talk = abs(math.sin(t*13)); wave = t < 2.2
    for d, a in zip((-1, 1), arms):
        ang = .75 + .1*math.sin(t*6)
        if air: ang = .75 - 1.7*air
        if wave and d > 0: ang = -.85 + .3*math.sin(t*13)
        if fz: ang = -.9 if d > 0 else .15
        if win: ang = -.95 + .25*math.sin(t*16 + d)
        a.rotation_euler = (0, d*ang, 0)
    for d, f in zip((-1, 1), feet):
        f.location = (d*.36, -.12, .12 - .06*air); f.rotation_euler = (.45*air, 0, 0)
        if fz and d < 0: f.location = (-.5, -.2, .5)
    bl = 1 - .92*max(0, 1 - abs((t % 2.3) - 2.1)/.07)
    for e in eyes: e.scale = (1 + .1*fz, 1, (1.12 if fz or air else 1)*bl)
    for p in pupils: p.location.x = .05*(air > 0) + (.07*math.sin(t*7) if fz else 0)
    mth.scale = ((.55, 1, .45) if fz else (1.1, 1, 1.15) if (win or air) else (1, 1, .55 + .5*talk*(t < 2.4) + .15))
    for d, h in zip((-1, 1), horns): h.rotation_euler = (0, d*(.38 + .22*air + .05*math.sin(t*8)), 0)
    pip.location = (x - 1.05 + .15*math.sin(t*1.7), .1, 2.75 + .14*math.sin(t*5) + z*.75) if VERT else (x*1. - 1.55 + (.5*math.sin(t*1.7)), -.35, 2.0 + .16*math.sin(t*5) + z*.35); pip.rotation_euler = (0, 0, .35)
    for d, wn in zip((-1, 1), wings): wn.rotation_euler = (0, d*.9*math.sin(t*34 if not fz else t*20), 0)
    for i, e in enumerate(rocks):
        dip = .16*math.exp(-land*5)*math.cos(land*13) if abs(x - RX[i]) < .01 and land < 1.2 else 0; e.location.z = -dip + .03*math.sin(t*1.8 + i)
        if abs(x - RX[i]) < .01 and not air: pogo.location.z = z - dip + .03*math.sin(t*1.8 + i)
    LN.inputs["W"].default_value = t*.35
    for o, bx, by, r, ph in bub:
        u = (t*.55 + ph) % 1; o.location = (bx, by, -.95 + .75*u); o.scale = (r*min(1, u*3)*(1 if u < .9 else .01),)*3
    for e, cx in clouds: e.location.x = cx + t*.12
    star.rotation_euler = (0, 0, t*2.5)
    for o, dx, dy, ph, rs in conf:
        v = t - WIN - ph*.5
        if v > 0: o.location = (RX[6] + dx*(1 + .15*v), dy - .3, 4.3 + .4*ph*3 - 1.5*v - .3*math.sin(v*5 + rs)); o.rotation_euler = (v*rs*2, v*rs, rs)
        else: o.location.z = -50
    cx = 0.
    ts = [t - .28 + .07*k for k in range(9)]; cx = sum(px(q) for q in ts)/9; zoom = sm(t/2.2)*sm((2.6 - t)/.5 + 0) if t < 2.6 else 0
    d = 9.3 - 1.9*sm(1 - t/2.2) - 1.7*(sm((t - FREEZE[0])/.4)*sm((FREEZE[1] + .3 - t)/.4)) - .5*sm((t - WIN)/.6)
    if VERT: d = d*.92 + .3
    cam.location = (cx + .25, -d, 2.55 + .1*(d - 7) + .5*VERT); tgt = Vector((cx + .25, 0, 1.62 - .1*VERT)); cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler(); key.location.x = cx - 2
def px(t):
    x = 0.
    for a, i, j in HOPS:
        if t >= a + HD: x = RX[j]
        elif t >= a: x = RX[i] + (RX[j] - RX[i])*(t - a)/HD
    return x
r = S.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = 100; r.use_persistent_data = True; r.image_settings.file_format = "PNG"
c = S.cycles; c.device = "CPU"; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 0; c.caustics_reflective = c.caustics_refractive = False
try: c.denoiser = "OPENIMAGEDENOISE"
except Exception as e: print(e)
S.view_settings.view_transform = "Standard"; S.view_settings.exposure = -.12
def shot(t, p): pose(t); r.filepath = p; bpy.ops.render.render(write_still=True)
if __name__ == "__main__":
    import time; a = sys.argv[1:]
    if a[0] == "still":
        for t in map(float, a[1:]): q = time.time(); shot(t, f"{OUT}/still_{t:05.2f}.png"); print("T", t, round(time.time() - q, 1), "s", flush=True)
    else:
        k, n = int(a[1]), int(a[2]); r.threads_mode = "FIXED"; r.threads = max(1, (os.cpu_count() or 4)//n)
        for f in range(k, int(DUR*FPS), n):
            p = f"{OUT}/f_{f:04d}.png"
            if not os.path.exists(p): shot(f/FPS, p + ".tmp.png"); os.replace(p + ".tmp.png", p)
