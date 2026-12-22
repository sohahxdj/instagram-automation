"""Animation for the week 1 Shorts, on top of the kids3d scene.
  EP=freeze|leftright|count|oops OUT=dir RW=540 RH=960 SPP=8 python kids3d_week.py still T... | part K N"""
import os, sys, math
import kids3d as k, bpy
from kids3d_eps import EPS
from mathutils import Vector
N = os.environ["EP"]; E = EPS[N]; sm, RX, sin, pi = k.sm, k.RX, math.sin, math.pi
k.HOPS[:] = E["hops"]; k.WIN = E["fan"] if N in ("count",) else 99; k.FREEZE = (98, 99)
k.cr.color_ramp.elements[0].color = k.lin(E["sky"][0]); k.cr.color_ramp.elements[1].color = k.lin(E["sky"][1])
def look(x, d, z=1.55, up=.0): k.cam.location = (x, -d, 3.05 + .1*(d - 7) + up); k.cam.rotation_euler = (Vector((x, 0, z)) - k.cam.location).to_track_quat("-Z", "Y").to_euler(); k.key.location.x = x - 2
def bump(t, a, b): return sm((t - a)/.12)*sm((b - t)/.12)
def arms(l, r):
    for d, a, v in zip((-1, 1), k.arms, (l, r)): a.rotation_euler = (0, d*v, 0)
def body(sq=0, rx=0, ry=0): k.pb.scale = (1 + sq*.5, 1 + sq*.5, 1 - sq); k.pb.rotation_euler = (rx, ry, 0)
def confetti(t0, t, x):
    for o, dx, dy, ph, rs in k.conf:
        v = t - t0 - ph*.5
        if v > 0: o.location = (x + dx*(1 + .15*v), dy - .3, 4.3 + 1.2*ph - 1.5*v - .3*sin(v*5 + rs)); o.rotation_euler = (v*rs*2, v*rs, rs)
        else: o.location = (0, 0, -50)
if N == "freeze":                                                   # a mushroom that can wiggle, close behind Hoppo
    mush = k.empty(None, (1.5, 1.4, -.05)); k.cone("stem", (0, 0, .6), .24, .19, 1.2, mush); k.ball("cap", (0, 0, 1.15), (.8, .8, .62), mush, fn=lambda v: Vector((v.x, v.y, max(v.z, -.12))))
    for i in range(6): an = -1.57 + (i - 2.5)*.62; el = .35 + .4*(i % 2); k.ball("white", (.78*math.cos(an)*math.cos(el), .78*sin(an)*math.cos(el), 1.15 + .6*sin(el)), (.11,)*3, mush, seg=16)
    for d in (-1, 1): k.ball("pupil", (d*.09, -.2, .72), (.045, .04, .065), mush)
    k.ball("rock", (1.5, 1.4, -.72), (1.0, .9, .6), fn=k.lump(5, .07)); k.cone("grass", (1.5, 1.4, -.1), .9, .87, .18, bev=.07)
def freeze(t):
    rnd = 0 if t < 7.1 else 1; f0, f1 = ((3.9, 6.0), (8.2, 10.3))[rnd]; fz = f0 <= t < f1; tt = f0 if fz else t; k.pose(t)
    dance = t < 11.4 and not (6.0 <= t < 7.1 or 10.3 <= t < 11.4); b = abs(sin(tt*2*pi)); w = sin(tt*pi*2 + rnd*pi)      # lean away from whoever is about to move
    if dance: k.pogo.location.z = .28*b*(not fz); k.pogo.location.x = .22*w; k.pogo.rotation_euler = (0, 0, .35*w); body(.1*(1 - b), 0, .12*w); arms(-.3 - .8*w, -.3 + .8*w)
    else: k.pogo.rotation_euler = (0, 0, 0); body(.05*abs(sin(t*14))); arms(-.9, .4) if rnd == 0 else arms(.4, -.9)
    for e in k.eyes: e.scale = (1.1, 1, 1.12) if fz else e.scale
    look_x = -.06 if rnd == 0 else .07
    for p in k.pupils: p.location.x = look_x*(1 if (fz and t > f0 + .9) or not dance else 0)
    k.mth.scale = (.55, 1, .45) if fz else (1.1, 1, 1.0)
    mv = bump(t, f0 + .75, f1 - .1); a = mv if rnd == 0 else 0; m = mv if rnd == 1 else 0
    k.pip.location = (-1.0 + (.0 if fz else .1*sin(t*4)) + a*.13*sin(t*20), -.1, 2.35 + (0 if fz else .14*sin(t*9)) + a*.12*abs(sin(t*11))); k.pip.rotation_euler = (0, a*.35*sin(t*20), .35)
    for d, wn in zip((-1, 1), k.wings): wn.rotation_euler = (0, d*(.2 if fz and not a else .9*sin(t*34)), 0)
    s = m or (0 if fz else .35*dance); mush.rotation_euler = (0, s*.22*sin(t*(17 if m else 2*pi)), 0); mush.scale = (1, 1, 1 + m*.1*sin(t*22))
    if t > 11.4: u = ((t - 11.4) % .6)/.6; k.pogo.location.z = 2.2*u*(1 - u); arms(-1, -1); mush.location.z = -.05 + .8*u*(1 - u)
    else: mush.location.z = -.05
    confetti(11.4, t, 0); look(.12, 8.0 - .9*bump(t, f0 + .5, f1 - .2))
def leftright(t):
    k.pose(t); first = t < 6.2; bad, w0, w1, sink = (1, .4, 4.9, 5.3) if first else (4, 6.6, 8.9, 9.3)
    wob = bump(t, w0, w1 + .3); r = k.rocks[bad]; r.rotation_euler = (0, wob*.13*sin(t*23), 0); r.location.x = RX[bad] + wob*.05*sin(t*31)
    for i, t0 in ((1, 5.3), (4, 9.3)): k.rocks[i].location.z = -1.9*sm((t - t0)/.8) if t > t0 else k.rocks[i].location.z
    ask = 2.6 < t < 4.9 or 6.6 < t < 8.9
    if ask: s = sin(t*4.2); arms(-.9 if s < 0 else .7, -.9 if s > 0 else .7); k.pogo.rotation_euler = (0, 0, .35*s); [setattr(p.location, "x", .07*(1 if s > 0 else -1)) for p in k.pupils]
    if t > 10.0: u = ((t - 10.0) % .62)/.62; k.pogo.location.z = 3*u*(1 - u); arms(-1 + .2*sin(t*16), -1 - .2*sin(t*16)); k.mth.scale = (1.1, 1, 1.15)
    x = RX[2] + (RX[3] - RX[2])*(sm((t - 5.0)/.9) - sm((t - 9.0)/.9)); k.pip.location = (k.pogo.location.x - 1.15 + .15*sin(t*1.7), .2, 2.9 + .14*sin(t*5)); confetti(10.0, t, RX[2]); look(x, 12.6, 1.35)
def count(t): k.pose(t); k.cam.location.y -= .8
def oops(t):
    k.pose(t); X = RX[6] + .1; z = 0; sq = .035*sin(t*4*pi); ang = [.75, .75]; mouth = (1, 1, .7); rx = 0; hop = False
    for a, h, d in ((2.6, .75, .6), (4.7, 1.15, .75), (6.9, 4.4, 1.25)):
        if a - .25 < t < a: sq = .26*sm((t - a + .25)/.2)
        if a <= t < a + d: u = (t - a)/d; z = h*4*u*(1 - u); hop = True; ang = [-1, -1.1]; sq = -.08; mouth = (1.1, 1, 1.15)
        if a + d <= t < a + d + .6: v = t - a - d; sq = (.62 if h > 4 else .28)*math.exp(-v*(1.2 if h > 4 else 7))*(1 if h > 4 else math.cos(v*20)); mouth = (.6, 1, .4)
    if 8.75 <= t < 9.6: sq = .62*math.exp(-.72)*(1 - sm((t - 8.9)/.5)); mouth = (.6, 1, .4)
    if t > 11.2: u = ((t - 11.2) % .62)/.62; z = 2.4*u*(1 - u); ang = [-1, -1]; mouth = (1.1, 1, 1.15)
    elif t < 2.2: ang = [.75, -.95 + .12*sin(t*12)]
    k.pogo.location = (X, 0, z); k.pogo.rotation_euler = (0, 0, .25 if t < 9.4 else 0); body(sq); arms(*ang); k.mth.scale = mouth
    for f, d in zip(k.feet, (-1, 1)): f.location = (d*.36, -.12, .12); f.rotation_euler = (.45*hop, 0, 0)
    look_up = t < 8.1 or 9.6 < t < 10.9
    for p in k.pupils: p.location.x = .07*(t < 9.6); p.location.z = .08*look_up
    pole = Vector((18.2, .5, 2.95)); home = Vector((X - 1.05, .1, 2.8 + .12*sin(t*5))); at = Vector((18.0, .1, 3.35)); head = Vector((X, -.1, 2.95))   # Pip fetches the star
    g = sm((t - 8.9)/.8); b = sm((t - 9.9)/.8); c = sm((t - 11.0)/.5); k.pip.location = home.lerp(at, g).lerp(head + Vector((0, 0, .42)), b).lerp(home, c)
    s = pole.lerp(head + Vector((0, 0, -.12)), b); s.z += z*(t > 11.0) - .32*sm((t - 10.8)/.25); k.star.location = s - k.flag.location; k.star.rotation_euler = (0, 0, t*2.5 if b == 0 else 0); confetti(11.3, t, X)
    look(X + .25, 8.6, 1.75 + .0*z, 0)
FN = globals()[N]
def shot(t, p): FN(t); k.r.filepath = p; bpy.ops.render.render(write_still=True)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "still":
        for t in map(float, a[1:]): shot(t, f"{k.OUT}/s_{t:05.2f}.png")
    else:
        i, n = int(a[1]), int(a[2]); k.r.threads_mode = "FIXED"; k.r.threads = max(1, (os.cpu_count() or 4)//n)
        for f in range(i, round(E["dur"]*k.FPS), n):
            p = f"{k.OUT}/f_{f:04d}.png"
            if not os.path.exists(p): shot(f/k.FPS, p + ".tmp.png"); os.replace(p + ".tmp.png", p)
