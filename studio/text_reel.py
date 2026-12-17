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
ft, fb = F("NotoNaskhArabicUI-SemiBold.ttf", 54), F("NotoNaskhArabicUI-Medium.ttf", 38)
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
for ln in wrap(title.strip(), ft, 860):           # pill per line, like IG text background
    w = ft.getlength(ln, direction="rtl"); h = 96
    d.rounded_rectangle([W/2 - w/2 - 34, y, W/2 + w/2 + 34, y + h], 30, fill=(255, 255, 255))
    d.text((W/2, y + h/2 + 4), ln, font=ft, fill=(10, 10, 10), anchor="mm", direction="rtl"); y += h - 8
y += 70
for ln in wrap(body.strip(), fb, 900):
    if ln: d.text((W/2, y), ln, font=fb, fill=(245, 240, 240), anchor="mm", direction="rtl")
    y += 58 if ln else 34
d.text((W/2, H - 140), "د. مها أحمد", font=F("NotoNaskhArabic.ttf", 28), fill=(170, 120, 120), anchor="mm", direction="rtl")
png = out.rsplit(".", 1)[0] + ".png"; im.save(png); print("bottom y", y)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
    "-t", str(secs), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "slow", "-crf", "16", "-c:a", "aac", "-shortest", out], check=True)
