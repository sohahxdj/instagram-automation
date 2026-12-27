# B&W / red-duotone grading for cut-outs + baked soft shadows + baked backgrounds.  python3 grade.py cutdir imgdir coldir
import sys, os, numpy as np, cv2
import os; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib/img"); C = os.environ.get("CUT", "."); PAD = 60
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
