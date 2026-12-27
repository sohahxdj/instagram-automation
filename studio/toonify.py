# Turn a realistic video into a drawn / anime-like look (cel shading + ink lines).
# python3 studio/toonify.py in.mp4 out.mp4 [still.png]   (if still.png given: process 1 frame at 5s only)
import subprocess, sys, json
import numpy as np, cv2

src, dst = sys.argv[1], sys.argv[2]
still = sys.argv[3] if len(sys.argv) > 3 else None
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                'stream=width,height,r_frame_rate', '-of', 'json', src],
                               capture_output=True, text=True).stdout)['streams'][0]
W, H = pr['width'], pr['height']
w, h = W // 2, H // 2


def toon(f):
    s = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA)
    # lift the dark grade a bit and boost colour, anime palettes are vivid
    hsv = cv2.cvtColor(s, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.3 + 6, 0, 255)
    hsv[..., 2] = np.clip(hsv[..., 2] * 1.08 + 6, 0, 255)
    s = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    # flatten into cel-shaded regions
    for _ in range(2):
        s = cv2.bilateralFilter(s, 9, 60, 9)
    s = cv2.edgePreservingFilter(s, flags=1, sigma_s=50, sigma_r=0.35)
    q = 28
    s = (np.floor(s / q) * q + q / 2).clip(0, 255).astype(np.uint8)
    s = cv2.medianBlur(s, 5)
    # ink outlines
    g = cv2.cvtColor(cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    g = cv2.medianBlur(g, 7)
    e = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 13, 7)
    e = cv2.bitwise_not(e)
    n_, lab, st, _ = cv2.connectedComponentsWithStats(e, 8)
    keep = (st[:, cv2.CC_STAT_AREA] >= 40); keep[0] = False
    e = np.where(keep[lab], 255, 0).astype(np.uint8)
    e = cv2.GaussianBlur(e, (3, 3), 0).astype(np.float32) / 255.0
    s = (s.astype(np.float32) * (1 - 0.75 * e[..., None])).astype(np.uint8)
    return cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)


if still:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '5', '-i', src, '-frames:v', '1', '-f', 'rawvideo',
                          '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    cv2.imwrite(still, toon(np.frombuffer(raw, np.uint8).reshape(H, W, 3)))
    sys.exit()

rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                      stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                       '-r', pr['r_frame_rate'], '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                       '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)
n = 0
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    wr.stdin.write(toon(np.frombuffer(b, np.uint8).reshape(H, W, 3)).tobytes())
    n += 1
wr.stdin.close(); wr.wait(); print('frames', n)
