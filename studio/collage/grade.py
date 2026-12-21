# B&W / red-duotone grading for cut-outs + baked soft shadows + baked backgrounds.  python3 grade.py cutdir imgdir coldir
import sys, os, numpy as np, cv2
C, O, P = sys.argv[1:4]; PAD = 60
def load(n): return cv2.imread(f'{C}/{n}.png', cv2.IMREAD_UNCHANGED)
def curve(g, a, lo=1, hi=99, gamma=1.0, k=.55, clar=.5):
    m = a > 128; g = g.astype(np.float32); l, h = np.percentile(g[m], [lo, hi]); g = np.clip((g - l) / (h - l), 0, 1) ** gamma
    g = np.clip(g + clar * (g - cv2.GaussianBlur(g, (0, 0), 22)) + .5 * (g - cv2.GaussianBlur(g, (0, 0), 1.6)), 0, 1)
    s = g * g * (3 - 2 * g); g = g * (1 - k) + s * k
    return np.clip(.035 + g * .945 + np.random.default_rng(1).normal(0, .018, g.shape), 0, 1)
def duo(g, dark, light):  # RGB endpoints
    d, l = np.array(dark[::-1], float), np.array(light[::-1], float); return d + (l - d) * g[..., None]
def save(name, bgr, a, size=1100, shadow=True):
    a = a.astype(np.float32) / 255; a = np.clip((cv2.GaussianBlur(a, (0, 0), .8) - .32) / .6, 0, 1)
    im = np.dstack([bgr, a * 255]).astype(np.uint8)
    f = min(1, size / max(im.shape[:2])); im = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    im = cv2.copyMakeBorder(im, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); cv2.imwrite(f'{O}/{name}.png', im)
    if shadow:
        s = cv2.GaussianBlur(im[..., 3], (0, 0), 16); z = np.zeros_like(im); z[..., 3] = s
        cv2.imwrite(f'{O}/{name}_s.png', cv2.resize(z, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    print(name, im.shape)
def bw(name, src, **k):
    im = load(src) if isinstance(src, str) else src; g = curve(cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY), im[..., 3], **k)
    save(name, np.repeat(g[..., None], 3, 2) * 255, im[..., 3]); return im, g
RED = ((30, 0, 3), (255, 62, 58)); REDW = ((70, 0, 8), (255, 236, 232))
h, g = bw('head', '12266838', gamma=1.5, clar=.8)
cut = int(h.shape[0] * .69); hh = h[:cut].copy(); gg = curve(cv2.cvtColor(hh[..., :3], cv2.COLOR_BGR2GRAY), hh[..., 3], gamma=1.4, clar=.8); save('headred', duo(gg ** 1.35, *RED), hh[..., 3])
bw('bust', '16027786', gamma=2.4, clar=1.4, lo=2)
bw('man', '13263713', gamma=.8, clar=.7)
r = load('10356379'); r = r[:int(r.shape[0] * .85)]
hsv = cv2.cvtColor(r[..., :3], cv2.COLOR_BGR2HSV); rm = (((hsv[..., 0] < 12) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 150) & (hsv[..., 2] > 70)).astype(np.float32); rm[int(r.shape[0] * .2):] = 0
rm = cv2.GaussianBlur(cv2.morphologyEx(rm, cv2.MORPH_CLOSE, np.ones((15, 15))), (0, 0), 2)[..., None]
g = curve(cv2.cvtColor(r[..., :3], cv2.COLOR_BGR2GRAY), r[..., 3], gamma=1.2, clar=.8); save('rose', np.repeat(g[..., None], 3, 2) * 255 * (1 - rm) + duo(np.clip(g * 1.5, 0, 1), (60, 0, 4), (225, 20, 32)) * rm, r[..., 3])
bw('wrose', '4435346', gamma=1.5, clar=.9)
m = load('1194775'); g = curve(cv2.cvtColor(m[..., :3], cv2.COLOR_BGR2GRAY), m[..., 3], gamma=.55, clar=.6)
# lens -> eye
H, W = g.shape; hsvm = m
e = cv2.imread(f'{P}/2035214.jpg', 0); eh, ew = e.shape; print('eye', eh, ew, 'mag', H, W)
cx, cy, rx, ry = 253, 256, 226, 230; sz = 2 * max(rx, ry); ex, ey, er = int(ew * .5), int(eh * .5), int(ew * .47)
ec = cv2.resize(e[ey - er:ey + er, max(0, ex - er):ex + er], (sz, sz)).astype(np.float32) / 255; ec = np.clip(ec * 1.25 + .03, 0, 1)
yy, xx = np.mgrid[:H, :W]; ell = np.clip((1 - np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)) * 60, 0, 1)
full = np.zeros_like(g); y0, x0 = cy - sz // 2, cx - sz // 2; full[max(0, y0):y0 + sz, max(0, x0):x0 + sz] = ec[max(0, -y0):, max(0, -x0):]
rim = np.clip(np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2), 0, 1) ** 8; full = full * (1 - .55 * rim); g2 = g * (1 - ell) + full * ell
save('mag', np.repeat(g2[..., None], 3, 2) * 255, np.maximum(m[..., 3], (ell * 255).astype(np.uint8)))
c = load('2220280'); g = curve(cv2.cvtColor(c[..., :3], cv2.COLOR_BGR2GRAY), c[..., 3], gamma=3.2, clar=1.2); save('cage', duo(g, (50, 0, 4), (255, 214, 208)), c[..., 3])
l = load('16564254'); k = l[:, int(l.shape[1] * .68):]; ys, xs = np.where(k[..., 3] > 60); k = k[ys.min():ys.max(), xs.min():xs.max()]; bw('key', k.copy(), gamma=.8)
hd = load('28930192'); n, lab = cv2.connectedComponents((hd[..., 3] > 60).astype(np.uint8)); ar = sorted([(np.sum(lab == i), i) for i in range(1, n)], reverse=True)[:2]
for _, i in ar:
    q = hd.copy(); q[..., 3] = np.where(cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5))) > 0, q[..., 3], 0); ys, xs = np.where(q[..., 3] > 0); q = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    left = xs.min() < 50; g = curve(cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY), q[..., 3], gamma=.75, clar=.9); save('handL' if left else 'handR', duo(g, *REDW), q[..., 3])
bw('ring', '14466168', clar=.7); bw('queen', '129742', gamma=1.0, clar=.3)
a = load('12882300'); bw('apollo', a, gamma=1.6, clar=1.0)
p = load('29240776'); ph, pw = p.shape[:2]; mk = np.zeros((ph, pw), np.uint8); mk[int(ph * .27):int(ph * .42), int(pw * .49):int(pw * .67)] = 255
p[..., :3] = cv2.inpaint(p[..., :3], mk, 5, cv2.INPAINT_TELEA); g = curve(cv2.cvtColor(p[..., :3], cv2.COLOR_BGR2GRAY), p[..., 3], gamma=1.3, clar=.8); save('phone', np.repeat(g[..., None], 3, 2) * 255, p[..., 3])
bw('column', '30357686', gamma=.8)
# backgrounds (dithered so no banding)
rng = np.random.default_rng(5); BW, BH = 1500, 2400; y, x = np.mgrid[:BH, :BW].astype(np.float32); d = np.sqrt(((x - BW / 2) / (BW * .62)) ** 2 + ((y - BH / 2) / (BH * .56)) ** 2)
def fbm(s, sd):
    r = np.random.default_rng(sd); o = np.zeros((BH, BW), np.float32)
    for i in range(5): o += cv2.resize(r.standard_normal((max(2, int(BH / s * 2 ** i)), max(2, int(BW / s * 2 ** i)))).astype(np.float32), (BW, BH), interpolation=cv2.INTER_CUBIC) / 2 ** i
    return o / 1.6
def win(ang, seed, sharp=16):  # diagonal window light
    w = np.zeros((BH * 2, BW * 2), np.float32)
    for i in range(3):
        for j in range(4): w[1100 + j * 640:1100 + j * 640 + 560, 560 + i * 620:560 + i * 620 + 540] = 1
    M = cv2.getRotationMatrix2D((BW, BH), ang, 1); M[0, 1] += .35; M[0, 2] -= 700; w = cv2.warpAffine(w, M, (BW * 2, BH * 2))[BH // 2:BH // 2 + BH, BW // 2:BW // 2 + BW]
    return cv2.GaussianBlur(w, (0, 0), sharp)
def bg(n, rgb): 
    rgb = rgb + rng.normal(0, 2.2, (BH, BW, 1)); cv2.imwrite(f'{O}/{n}.jpg', np.clip(rgb[..., ::-1], 0, 255).astype(np.uint8), [1, 95])
mix = lambda a, b, t: np.array(a, float) + (np.array(b, float) - np.array(a, float)) * np.clip(t, 0, 1)[..., None]
f1, f2 = fbm(500, 1), fbm(160, 2)
bg('grey', mix((226, 226, 226), (112, 112, 114), d ** 1.7) * (.80 + .22 * win(-24, 0))[..., None] + f2[..., None] * 2)
bg('grey2', mix((232, 232, 232), (120, 120, 122), d ** 1.6) + f2[..., None] * 2)
bg('cream', mix((250, 247, 236), (205, 198, 180), d ** 2) * (.86 + .15 * win(-32, 0, 22))[..., None] + f2[..., None] * 2.5)
bg('red', mix((158, 6, 14), (40, 0, 4), d ** 1.25) * (1 + .13 * f1 + .07 * f2)[..., None])
bg('black', mix((92, 2, 8), (5, 3, 4), (d * 1.25) ** .8) * (1 + .22 * f1)[..., None])
bg('dark', mix((20, 13, 14), (3, 3, 3), d))
sm = np.clip(fbm(700, 9) * .5 + .12, 0, 1); z = np.zeros((BH, BW, 4), np.uint8); z[..., 2] = 210; z[..., 1] = 12; z[..., 0] = 18; z[..., 3] = (sm * 200 * np.clip(1.2 - d, 0, 1)).astype(np.uint8); cv2.imwrite(f'{O}/smoke.png', cv2.resize(z, (750, 1200)))
gr = np.random.default_rng(3).normal(128, 38, (512, 512)); cv2.imwrite(f'{O}/grain.png', np.clip(gr, 0, 255).astype(np.uint8))
