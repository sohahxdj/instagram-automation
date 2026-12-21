# plate+hands, feast table, bread + crumbs, embrace, mountain, silence mask.  CUT=cutdir COL=photodir python3 assets_table_mountain.py
import os; from gradelib import *; import gradelib as G; P = os.environ['COL']
def raw(n): return cv2.imread(f'{P}/{n}.jpg')
def full(n):  # cut-out png is cropped: find crop offset by matching against the photo
    c = load(n); return c
c = load('11242727'); h, w = c.shape[:2]; a = c[..., 3].copy(); print('plate', w, h)
cx, cy, r = int(w * .497), int(h * .447), int(h * .452); e = np.zeros((h, w), np.uint8); cv2.circle(e, (cx, cy), r, 255, -1)
hand = a.copy(); hand[:, int(w * .222):int(w * .742)] = 0; a = np.maximum(e, hand)
ph = raw('11242727'); t = cv2.matchTemplate(cv2.cvtColor(ph, 6), cv2.cvtColor(c[:h // 3, w // 4:w // 2, :3], 6), cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(t); x0, y0 = p[0] - w // 4, p[1]; print(v, x0, y0)
c[..., :3] = ph[y0:y0 + h, x0:x0 + w]; c[..., 3] = a
g = curve(cv2.cvtColor(c[..., :3], 6), a, gamma=1.0, k=.5); in_ = np.zeros((h, w), np.float32); cv2.circle(in_, (cx, cy), int(r * .64), 1, -1); in_ = cv2.GaussianBlur(in_, (0, 0), 2)
flat = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 14); g = g * (1 - in_) + (np.clip(flat * .35 + .62, 0, .97)) * in_
yy, xx = np.mgrid[:h, :w]; d = np.hypot(xx - cx, yy - cy); g = np.clip(g - .28 * np.exp(-((d - r * .40) / 5) ** 2) - .2 * np.exp(-((d - r * .635) / 5) ** 2), 0, 1)
save('plate', np.repeat(g[..., None], 3, 2) * 255, a, 1500)
t = raw('11710928'); h, w = t.shape[:2]; print('table', w, h); R = int(w * .47); cx, cy = int(w * .53), int(h * .455); cx = min(cx, w - R); a = np.zeros((h, w), np.uint8); cv2.circle(a, (cx, cy), R, 255, -1); s = slice(max(0, cy - R), cy + R), slice(cx - R, cx + R)
b, a = t[s], a[s]; g = curve(cv2.cvtColor(b, 6), a, gamma=.85); hs = cv2.cvtColor(b, 40); red = (((hs[..., 0] < 9) | (hs[..., 0] > 168)) & (hs[..., 1] > 110)).astype(np.float32); red = cv2.GaussianBlur(red, (0, 0), 2)[..., None]
save('feast', np.repeat(g[..., None], 3, 2) * 255 * (1 - red) + duo(g, *RED) * red, a, 1300)
im, g = bw('bread', '8599593', gamma=1.3, k=.6); rng = np.random.default_rng(4); H, W = g.shape
for i in range(6):
    y, x = rng.integers(H // 4, H * 3 // 4), rng.integers(W // 3, W * 2 // 3); m = np.zeros((150, 150), np.uint8); an = np.sort(rng.uniform(0, 6.28, 11)); cv2.fillPoly(m, [np.stack([75 + np.cos(an) * rng.uniform(34, 66, 11), 75 + np.sin(an) * rng.uniform(34, 66, 11)], 1).astype(int)], 255)
    q = np.clip(g[y - 75:y + 75, x - 75:x + 75] * 1.0 - .35 * np.clip((np.mgrid[:150, :150][0] - 70) / 60, 0, 1), 0, 1); save(f'crumb{i}', np.repeat(q[..., None], 3, 2) * 255, m, 150)
bw('hug', '6639825', gamma=1.05)
bw('mountain', '28308257', gamma=.7, k=.45, clar=.6)
t = raw('6605437'); h, w = t.shape[:2]; print('mask', w, h); x0, x1 = int(w * .3), int(w * .72); b = t[:, x0:x1]; a = np.full(b.shape[:2], 255, np.uint8); g = curve(cv2.cvtColor(b, 6), a, gamma=.8, clar=.3); yy, xx = np.mgrid[:b.shape[0], :b.shape[1]]; f = np.clip(1.25 - np.hypot((xx - b.shape[1] * .5) / (b.shape[1] * .5), (yy - h * .5) / (h * .52)) * 1.0, 0, 1) ; f = np.clip(f * 2.2, 0, 1)
im = np.dstack([np.repeat(g[..., None], 3, 2) * 255, a * f * np.clip(g * 3.2, 0, 1)]).astype(np.uint8); im = cv2.resize(im, None, fx=1300 / h, fy=1300 / h, interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'{G.O}/shush.png', im); print(im.shape)
