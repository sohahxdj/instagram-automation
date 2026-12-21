# average sub-frames (linear light) -> frames piped to ffmpeg: python3 blend.py shotdir audio.wav out.mp4
import sys, glob, collections, subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
D, A, O = sys.argv[1:4]; g = collections.defaultdict(list)
for f in sorted(glob.glob(D + '/*.jpg')): g[f.split('/')[-1][:5]].append(f)
lut = ((np.arange(256) / 255) ** 2.2).astype(np.float32); inv = (np.power(np.arange(4097) / 4096, 1 / 2.2) * 255 + .5).astype(np.uint8)
def one(k):
    fs = g[k]
    if len(fs) == 1: return cv2.imread(fs[0]).tobytes()
    a = sum(lut[cv2.imread(f)] for f in fs) / len(fs); return inv[(a * 4096).astype(np.int32)].tobytes()
ks = sorted(g); assert len(ks) == int(ks[-1]) + 1, 'missing frames'
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', A, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '16M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-2,alimiter=limit=0.75:level=false', '-ar', '44100', '-movflags', '+faststart', '-shortest', O], stdin=subprocess.PIPE)
with ThreadPoolExecutor(3) as ex:
    for i in range(0, len(ks), 24):
        for b in ex.map(one, ks[i:i + 24]): p.stdin.write(b)
p.stdin.close(); print('rc', p.wait(), len(ks), 'frames')
