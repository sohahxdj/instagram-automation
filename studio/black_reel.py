"""Type-B reels: black background, the whole message on screen (Instagram-style text boxes), music from the rose example.
Usage (from studio/): python3 black_reel.py <out_dir>   (needs <out_dir>/spec.py with BLOCKS)
Block kinds: ("box", text) white box / ("h", text) bold white title / ("p", text, align) body / ("pink", text) CTA / ("gap", px)
Use "\\n" inside a text to force a new line."""
import os, sys, subprocess, importlib.util
os.environ.setdefault("VID", "../reels/aara-alkitab")
import reviews_engine as R
from PIL import Image, ImageDraw

W, H = 1080, 1920
MUSIC = "../reels/rose-template/music.m4a"
NASKH = "NotoNaskhArabic.ttf"
MAXW = 900
PINK = (246, 182, 214)


def lines_of(text, size, wt):
    f = R.font(NASKH, size, wt); esz = int(size * 0.9)
    out = []
    for para in text.split("\n"):
        out += R.wrap(para, f, MAXW - 40, esz)
    return f, esz, out


def block_img(kind, text, align, scale):
    if kind == "box":
        size, wt, col, lh = int(50 * scale), 700, R.INK, 1.55
    elif kind == "h":
        size, wt, col, lh = int(58 * scale), 700, (255, 255, 255), 1.6
    elif kind == "pink":
        size, wt, col, lh = int(48 * scale), 700, PINK, 1.6
    else:
        size, wt, col, lh = int(48 * scale), 500, (236, 236, 236), 1.9
    f, esz, lines = lines_of(text, size, wt)
    lhp = int(size * lh)
    widths = [R.line_w(l, f, esz) for l in lines]
    pad = 30 if kind == "box" else 0
    bw = int(max(widths)) + pad * 2 if kind == "box" else MAXW
    bh = lhp * len(lines) + (24 if kind == "box" else 0)
    im = Image.new("RGBA", (bw, bh))
    if kind == "box":
        ImageDraw.Draw(im).rounded_rectangle((0, 0, bw - 1, bh - 1), 26, fill=(255, 255, 255, 255))
    for i, (ln, w) in enumerate(zip(lines, widths)):
        if kind == "box" or align == "center": xr = (bw + w) / 2
        else: xr = bw - pad
        R.draw_rtl(im, ln, f, xr, 12 * (kind == "box") + lhp * (i + 0.5), col, esz)
    return im


def render(blocks, scale=1.0):
    ims = []
    for b in blocks:
        if b[0] == "gap": ims.append(int(b[1] * scale)); continue
        ims.append(block_img(b[0], b[1], b[2] if len(b) > 2 else "center", scale))
    total = sum(x if isinstance(x, int) else x.height + int(40 * scale) for x in ims)
    return ims, total


def compose(blocks):
    scale = 1.0
    ims, total = render(blocks, scale)
    while total > H - 360 and scale > 0.6:
        scale -= 0.04; ims, total = render(blocks, scale)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    y = (H - total) / 2 - 40
    for x in ims:
        if isinstance(x, int): y += x; continue
        img.alpha_composite(x, (int((W - x.width) / 2), int(y))); y += x.height + int(40 * scale)
    return img.convert("RGB")


if __name__ == "__main__":
    out = sys.argv[1]
    sp = importlib.util.spec_from_file_location("s", f"{out}/spec.py"); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
    frame = compose(S.BLOCKS); frame.save(f"{out}/frame.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", f"{out}/frame.png", "-i", MUSIC,
                    "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-tune", "stillimage",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out}/final.mp4"], check=True)
    print("BUILT", out)
