# phone-in-hand with any picture on the screen, mirror-in-hand with a face inside, scales, book, second statue. CUT=cutdir COL=photodir python3 assets_phone_mirror.py
import os; from gradelib import *
P = os.environ['COL']; K = 1.0204
im = cv2.imread(f'{P}/6373129.jpg'); H, W = im.shape[:2]; k = W / 1568
q = np.float32([(401, 846), (936, 692), (1272, 1821), (748, 1980)]) * k
scr = cv2.inRange(im, (225, 225, 225), (255, 255, 255)); n, lab, st, _ = cv2.connectedComponentsWithStats(scr); scr = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8) * 255
gm = np.full((H, W), cv2.GC_BGD, np.uint8); sk = (im[..., 2].astype(int) - im[..., 0] > 22) & (im[..., 2] > 60); sk[:int(1080 * k)] = False
gm[int(1080 * k):] = cv2.GC_PR_BGD; gm[sk] = cv2.GC_PR_FGD; gm[cv2.erode(sk.astype(np.uint8), np.ones((15, 15))) > 0] = cv2.GC_FGD
c = q.mean(0); body = (q - c) * [1.115, 1.052] + c; pm = np.zeros((H, W), np.uint8)
u, v = q[1] - q[0], q[3] - q[0]; uu, vv = u / np.linalg.norm(u), v / np.linalg.norm(v); e = 24 * k; R = 105 * k  # rounded body
Q = [q[0] - (uu + vv) * e, q[1] + (uu - vv) * e, q[2] + (uu + vv) * e, q[3] + (vv - uu) * e]; pts = []
for i in range(4):
    a, b, d = Q[i - 1], Q[i], Q[(i + 1) % 4]; p0 = b + (a - b) / np.linalg.norm(a - b) * R; p2 = b + (d - b) / np.linalg.norm(d - b) * R
    pts += [(1 - t) ** 2 * p0 + 2 * t * (1 - t) * b + t * t * p2 for t in np.linspace(0, 1, 14)]
cv2.fillPoly(pm, [np.int32(pts)], 255, cv2.LINE_AA); gm[pm > 128] = cv2.GC_FGD
cv2.grabCut(im, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); a = np.where((gm == 1) | (gm == 3), 255, 0).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(np.isin(lab, [i for i in range(1, n) if st[i, 4] > 9000]), 255, 0).astype(np.uint8); a = np.maximum(cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5))), pm)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); hand = (a > 0) & (pm < 128); gg = curve(g, np.where(hand, 255, 0).astype(np.uint8), gamma=.75, clar=.8); gp = g / 255. * 1.5; base = np.where(pm > 128, np.clip(gp, 0, 1), gg); base = np.repeat(base[..., None], 3, 2) * 255
sm = (cv2.GaussianBlur(scr, (0, 0), 1) / 255.)[..., None]; ys, xs = np.where(a > 0); bb = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def phone(name, pic):
    h, w = pic.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), q); s = cv2.warpPerspective(pic, M, (W, H), flags=cv2.INTER_AREA).astype(float)
    o = base * (1 - sm) + s * sm; save(name, np.clip(o, 0, 255)[bb], a[bb], size=1500)
SW, SH = 760, 1640
eye = cv2.imread(f'{P}/2035214.jpg', 0); eh, ew = eye.shape; f = SH / (eh * .82); e2 = cv2.resize(eye, None, fx=f, fy=f); cy, cx = int(e2.shape[0] * .5), int(e2.shape[1] * .47); e2 = e2[cy - SH // 2:cy + SH // 2, max(0, cx - SW // 2):][:, :SW]
eg = np.clip((e2 / 255. - .06) * 1.35, 0, 1); eg = eg * eg * (3 - 2 * eg); phone('phone_eye', duo(eg, (24, 0, 3), (255, 226, 222)))
hr = load('38951479'); g1 = curve(cv2.cvtColor(hr[..., :3], cv2.COLOR_BGR2GRAY), hr[..., 3], gamma=1.25, clar=.9); g1[:, :] = g1; save('her', np.repeat(g1[..., None], 3, 2) * 255, hr[..., 3], size=1300)
pg = np.zeros((SH, SW, 3)); yy, xx = np.mgrid[:SH, :SW]; d = np.hypot((xx - SW / 2) / 520, (yy - 700) / 900); pg[:] = duo(np.clip(1 - d, 0, 1), (60, 0, 8), (215, 20, 34))
hs = cv2.resize(np.dstack([g1 * 255, hr[..., 3]]).astype(np.uint8), (980, int(980 * hr.shape[0] / hr.shape[1]))); y0 = SH - hs.shape[0] - 60; x0 = -110; sub = hs[:SH - y0, -x0:-x0 + SW]; al = sub[..., 1:] / 255.; pg[y0:y0 + sub.shape[0]] = pg[y0:y0 + sub.shape[0]] * (1 - al) + sub[..., :1] * al
pc = pg.astype(np.uint8).copy(); cv2.circle(pc, (SW // 2, SH - 95), 46, (255, 255, 255), 6, cv2.LINE_AA)
for i in range(3): cv2.rectangle(pc, (40 + i * 232, 110), (40 + i * 232 + 212, 118), (255, 255, 255), -1)
phone('phone_her', pc); phone('phone_off', np.repeat(np.clip(14 + 26 * ((xx + yy * .5) % 900 < 260), 0, 255)[..., None], 3, 2).astype(np.uint8))
m = load('20208211'); mg = curve(cv2.cvtColor(m[..., :3], cv2.COLOR_BGR2GRAY), m[..., 3], gamma=.65, clar=.7); mh, mw = mg.shape; ell = (558, 342, 158, 300); yy, xx = np.mgrid[:mh, :mw]
er = np.sqrt(((xx - ell[0]) / ell[2]) ** 2 + ((yy - ell[1]) / ell[3]) ** 2); em = np.clip((1 - er) * 70, 0, 1)
hd = load('12266838'); hg = curve(cv2.cvtColor(hd[..., :3], cv2.COLOR_BGR2GRAY), hd[..., 3], gamma=1.5, clar=.8); hh = cv2.resize(np.dstack([hg * 255, hd[..., 3]]).astype(np.uint8), (460, int(460 * hd.shape[0] / hd.shape[1])))
ref = 205. - 90 * np.clip(er, 0, 1); x0, y0 = ell[0] - 225, ell[1] - 232; al = hh[..., 1] / 255.; Y1 = min(mh, y0 + hh.shape[0]); X1 = min(mw, x0 + 460); v = np.s_[y0:Y1, x0:X1]; al = al[:Y1 - y0, :X1 - x0]; ref[v] = ref[v] * (1 - al) + hh[:Y1 - y0, :X1 - x0, 0] * al
ref = ref * (1 - .5 * np.clip(er, 0, 1) ** 8); o = mg * 255 * (1 - em) + ref * em; save('mirror', np.repeat(o[..., None], 3, 2), m[..., 3], size=1500)
bw('scale', cv2.resize(load('6077961'), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), gamma=.9, clar=.7)
b = load('256424'); n, lab, st, _ = cv2.connectedComponentsWithStats((b[..., 3] > 100).astype(np.uint8)); b[..., 3] = np.where(lab == 1 + np.argmax(st[1:, 4]), b[..., 3], 0); ys, xs = np.where(b[..., 3] > 50); bw('book', b[ys.min():ys.max(), xs.min():xs.max()].copy(), gamma=1.0, clar=.7)
