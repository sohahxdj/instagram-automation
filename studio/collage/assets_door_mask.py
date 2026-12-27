# door frame+leaf, bell, walking man, masks, hourglass, umbrella.  CUT= COL= python3 assets_door_mask.py
import os; from gradelib import *; import gradelib as G; P = os.environ['COL']
raw = lambda n: cv2.imread(f'{P}/{n}.jpg'); gr = lambda b: cv2.cvtColor(b, 6)
d = raw('31193534'); a = np.full(d.shape[:2], 255, np.uint8); fr = d[208:2196, 470:1182]; g = curve(gr(fr), np.full(fr.shape[:2], 255, np.uint8), gamma=.8)
lx0, lx1, ly0, ly1 = 540 - 470, 1104 - 470, 284 - 208, 2116 - 208; al = np.full(fr.shape[:2], 255, np.uint8); al[ly0:ly1, lx0:lx1] = 0
B3 = lambda g: np.repeat(g[..., None], 3, 2) * 255
save('doorframe', B3(g), al, 1500); lf = g[ly0:ly1, lx0:lx1]; f = 1500 / fr.shape[0]; cv2.imwrite(f'{G.O}/doorleaf.png', cv2.resize(duo(np.clip(lf * .95, 0, 1), (30, 0, 3), (225, 40, 44)).astype(np.uint8), None, fx=f, fy=f, interpolation=cv2.INTER_AREA)); print('leaf', (lx1 - lx0) * f, (ly1 - ly0) * f, 'off', lx0 * f, ly0 * f)
bw('bell', '20069741', gamma=.9); bw('walker', '8250202', gamma=.85); bw('mask', '2375034', gamma=.8)
m = raw('3470618'); g = curve(gr(m), np.full(m.shape[:2], 255, np.uint8), gamma=1.25, clar=.35); cv2.imwrite(f'{G.O}/masks.jpg', B3(g).astype(np.uint8), [1, 92])
for n, nm, box in [('33795954', 'hourglass', (200, 1980, 330, 1330)), ('790104', 'umbrella', (180, 1067, 120, 1220)), ('4107748', 'lightdoor', (120, 1067, 620, 1600))]:
    b = raw(n)[box[0]:box[1], box[2]:box[3]]; g = gr(b).astype(np.float32) / 255; g = np.clip((g - .03) / .8, 0, 1) ** .8; h, w = g.shape; yy, xx = np.mgrid[:h, :w]; e = np.minimum(np.minimum(xx, w - 1 - xx) / (.09 * w), np.minimum(yy, h - 1 - yy) / (.09 * h)).clip(0, 1)
    if nm != 'lightdoor': g = np.clip(g + .4 * (g - cv2.GaussianBlur(g, (0, 0), 18)), 0, 1)
    al = np.clip(g * 2.4, 0, 1) * e; im = np.dstack([B3(g), al * 255]).astype(np.uint8); f = 1500 / max(h, w); im = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'{G.O}/{nm}.png', im); print(nm, im.shape)
