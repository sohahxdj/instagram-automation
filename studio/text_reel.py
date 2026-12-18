"""Dark text reel: maroon bg, white pill title lines, centered white body. Usage: text_reel.py <script.txt> <out.mp4> [secs]
script.txt: title lines, a line '---', then body (blank lines kept)."""
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
FD = os.path.dirname(os.path.abspath(__file__)) + "/fonts/"
W, H, BG = 1080, 1920, (52, 3, 8)
def F(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
src, out = sys.argv[1], sys.argv[2]; secs = float(sys.argv[3]) if len(sys.argv) > 3 else 5
title, body = open(src, encoding="utf-8").read().split("\n---\n")
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
ft, fb = F("KacstOne.ttf", 56), F("KacstOne.ttf", 40)
def wrap(txt, f, maxw):
    lines = []
    for para in txt.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if cur and f.getlength(t, direction="rtl") > maxw: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
    return lines
y = 330
tl = wrap(title.strip(), ft, 860); h = 96
for i, ln in enumerate(tl):                       # pills first, then text, so pills never cover dots
    w = ft.getlength(ln, direction="rtl"); yy = y + i * (h - 8)
    d.rounded_rectangle([W/2 - w/2 - 34, yy, W/2 + w/2 + 34, yy + h], 30, fill=(255, 255, 255))
for i, ln in enumerate(tl):
    d.text((W/2, y + i * (h - 8) + h/2 + 4), ln, font=ft, fill=(10, 10, 10), anchor="mm", direction="rtl")
y += len(tl) * (h - 8)
y += 70
body_top = y
for bs in (40, 38, 36, 34, 32, 30, 28):           # shrink body until it fits above the watermark
    fb = F("KacstOne.ttf", bs); step, gap = int(bs * 1.45), int(bs * 0.85)
    bl = wrap(body.strip(), fb, 900)
    if body_top + sum(step if l else gap for l in bl) < H - 200: break
y = body_top
for ln in bl:
    if ln: d.text((W/2, y), ln, font=fb, fill=(245, 240, 240), anchor="mm", direction="rtl")
    y += step if ln else gap
d.text((W/2, H - 140), "د. مها أحمد", font=F("NotoNaskhArabic.ttf", 28), fill=(170, 120, 120), anchor="mm", direction="rtl")
png = out.rsplit(".", 1)[0] + ".png"; im.save(png); print("bottom y", y)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
    "-t", str(secs), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "slow", "-crf", "16", "-c:a", "aac", "-shortest", out], check=True)
