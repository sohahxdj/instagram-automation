# Noir cast (batch 13-18): lace woman, raven, dial phone, veiled/listening statues, faceless man, tux + full-bleed mood plates.  CUT= (cutouts) COL= (raw photos) python3 assets_noir.py
import os; from gradelib import *; import gradelib as G; P = os.environ['COL']
raw = lambda n: cv2.imread(f'{P}/{n}.jpg'); gr = lambda b: cv2.cvtColor(b, 6); B3 = lambda g: np.repeat(g[..., None], 3, 2) * 255
bw('lace', 'lace', gamma=.8, clar=.7); bw('raven', 'raven', gamma=.8, clar=.6); bw('dial', 'dial', gamma=.85, clar=.5); bw('veilst', 'veilst', gamma=1.1, clar=.8); bw('noface', 'noface', gamma=.8, clar=.5); bw('tux', 'tux', gamma=.8, clar=.5)
im = load('listen'); h = im.shape[0]; im = im[:int(h * .66)]; h = im.shape[0]; im[..., 3] = (im[..., 3] * np.clip((h - np.arange(h)) / (h * .16), 0, 1)[:, None]).astype(np.uint8); save('listen', B3(curve(gr(im[..., :3]), im[..., 3], gamma=1, clar=.6)), im[..., 3], shadow=False)
bw('cake', 'cake', gamma=1.1); bw('money', 'money', gamma=1.1, clar=.6); bw('wallet', 'wallet', gamma=.85, clar=.5); bw('handgift', 'handgift', gamma=1.1)
im = load('gift'); g = curve(gr(im[..., :3]), im[..., 3], gamma=.9, clar=.6); save('gift', duo(g, *RED), im[..., 3])
def plate(n, src, box=None, col=None, gamma=1., lo=1, hi=99.3, top=.35, W=1500, H=2400):
    b = raw(src); h, w = b.shape[:2]
    if box: x0, y0, x1, y1 = box; b = b[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    f = max(W / b.shape[1], H / b.shape[0]); b = cv2.resize(b, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC); y, x = (b.shape[0] - H) // 2, (b.shape[1] - W) // 2; g = gr(b[y:y + H, x:x + W]).astype(np.float32); a, z = np.percentile(g, [lo, hi]); g = np.clip((g - a) / (z - a), 0, 1) ** gamma
    g *= 1 - top * np.clip(1 - np.arange(H) / (H * .42), 0, 1)[:, None]; g += np.random.default_rng(1).normal(0, .018, g.shape); g = np.clip(g, 0, 1); cv2.imwrite(f'{G.O}/{n}.jpg', (duo(g, *col) if col else B3(g)).clip(0, 255).astype(np.uint8), [1, 88])
R = ((10, 0, 2), (232, 26, 42)); C = ((8, 0, 2), (255, 236, 232))
plate('p_hands', '12660640', (0, .3, 1, 1), None, .8); plate('p_mist', '5135113', None, None, .95); plate('p_mistred', '5135113', None, R, 1.0); plate('p_blind', '18788962', (.05, .2, .95, 1), None, .7); plate('p_lips', '8092988', None, R, 1.2, top=.6); plate('p_eyes', '33393800', None, None, 1.0, top=.55)
plate('p_hat', '32069109', None, None, .75); plate('p_shard', '2282000', (.12, 0, .8, 1), None, 1.2, top=.6); plate('p_hood', '10853215', (.3, 0, .8, 1), None, .8); plate('p_mirror', '6764111', (0, 0, .75, 1), None, .75, top=.15)
