# male bust, pointing finger, gavel, chair, bin, ice, stairs, embers.  CUT= COL= python3 assets_couple.py
import os; from gradelib import *; import gradelib as G; P = os.environ['COL']
raw = lambda n: cv2.imread(f'{P}/{n}.jpg'); gr = lambda b: cv2.cvtColor(b, 6); B3 = lambda g: np.repeat(g[..., None], 3, 2) * 255
im, g = bw('man2', 'man2', gamma=1.15, clar=.7); save('man2red', duo(g, *RED), im[..., 3], shadow=False)
bw('gavel', 'gavel', gamma=.8, clar=.7); bw('chair', 'chair', gamma=.9); bw('bin', 'bin', gamma=.75, clar=.6)
im = load('finger'); g = curve(gr(im[..., :3]), im[..., 3], gamma=1.1, clar=.6); save('finger', duo(g, (52, 0, 6), (255, 226, 220)), im[..., 3]); save('fingerbw', B3(g), im[..., 3], shadow=False)
b = raw('434259'); g = np.clip((gr(b).astype(np.float32) / 255 - .03) / .72, 0, 1); h, w = g.shape; g[int(h * .56):] *= np.linspace(1, 0, h - int(h * .56))[:, None] ** 1.5; al = np.clip(g * 1.9, 0, 1); cv2.imwrite(f'{G.O}/ice.png', np.dstack([B3(g ** .8), al * 255]).astype(np.uint8))
def cover(b, W=1500, H=2400): f = max(W / b.shape[1], H / b.shape[0]); b = cv2.resize(b, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC); y, x = (b.shape[0] - H) // 2, (b.shape[1] - W) // 2; return b[y:y + H, x:x + W]
s = raw('27976847'); g = curve(gr(s), np.full(s.shape[:2], 255, np.uint8), gamma=1.5); g = duo(g, (14, 0, 2), (225, 24, 40)); cv2.imwrite(f'{G.O}/stairs.jpg', g.astype(np.uint8), [1, 92]); print(s.shape)
e = raw('41553329').astype(np.float32); hsv = cv2.cvtColor((e / 255), cv2.COLOR_BGR2HSV); hsv[..., 0] = np.where(hsv[..., 0] < 70, hsv[..., 0] * .35, hsv[..., 0]); e2 = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR); gg = gr(e2)[..., None]; r = e2[..., 2:3] - e2[..., :1]; m = np.clip(r * 2.2 - .2, 0, 1); cv2.imwrite(f'{G.O}/embers.jpg', cover(np.clip((gg * .6 * (1 - m) + e2 * m) * 255, 0, 255).astype(np.uint8)), [1, 90])
