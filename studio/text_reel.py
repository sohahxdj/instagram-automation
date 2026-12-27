"""Dark text reel: maroon bg, white pill title lines, centered white body. Usage: text_reel.py <script.txt> <out.mp4> [secs]
script.txt: title lines, a line '---', then body (blank lines kept)."""
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
FD = os.path.dirname(os.path.abspath(__file__)) + "/fonts/"
W, H, BG = 1080, 1920, (52, 3, 8)
# TR_THEME env: redesign skin for re-posts (default "maroon" = the original look)
THEMES = {
 "maroon":  dict(bg=(52, 3, 8),    pill=(255, 255, 255), pt=(10, 10, 10),   body=(245, 240, 240), wm=(170, 120, 120), tf="KacstOne.ttf", bf="KacstOne.ttf"),
 "black":   dict(bg=(8, 8, 10),    pill=(200, 22, 40),   pt=(255, 255, 255), body=(240, 240, 240), wm=(150, 150, 150), tf="Tajawal-ExtraBold.ttf", bf="Tajawal-Medium.ttf"),
 "navy":    dict(bg=(10, 20, 48),  pill=(255, 206, 60),  pt=(15, 15, 25),   body=(235, 240, 250), wm=(130, 150, 190), tf="Tajawal-ExtraBold.ttf", bf="Tajawal-Medium.ttf"),
 "plum":    dict(bg=(45, 12, 48),  pill=(255, 255, 255), pt=(70, 10, 60),   body=(245, 235, 245), wm=(170, 130, 170), tf="ElMessiri.ttf", bf="NotoNaskhArabicUI-Medium.ttf"),
 "emerald": dict(bg=(6, 38, 32),   pill=(245, 235, 210), pt=(10, 40, 30),   body=(240, 245, 240), wm=(120, 160, 140), tf="Alexandria.ttf", bf="NotoNaskhArabicUI-Medium.ttf"),
}
TH = THEMES[os.environ.get("TR_THEME", "maroon")]; BG = TH["bg"]
def F(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
src, out = sys.argv[1], sys.argv[2]; secs = float(sys.argv[3]) if len(sys.argv) > 3 else 5
title, body = open(src, encoding="utf-8").read().split("\n---\n")
import re as _re
if TH["bf"].startswith("NotoNaskhArabicUI"): body = _re.sub(r"(?m)^(\s*[0-9٠-٩]+)\s*-", r"\1.", body).replace("-", "،")  # this font has no hyphen glyph (rendered as a box)
_bad = [l for l in (title + "\n" + body).split("\n") if _re.search(r"[\U0001F000-\U0001FAFF\u2600-\u27BF]", l.lstrip("✅❌⚠️💡🚫👈🔥📌 "))]
assert not _bad, f"emoji only allowed at line start (would render as a box): {_bad}"
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
ft, fb = F(TH["tf"], 56 if TH["tf"] == "KacstOne.ttf" else 48), F(TH["bf"], 40)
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
    d.rounded_rectangle([W/2 - w/2 - 34, yy, W/2 + w/2 + 34, yy + h], 30, fill=TH["pill"])
for i, ln in enumerate(tl):
    d.text((W/2, y + i * (h - 8) + h/2 + 4), ln, font=ft, fill=TH["pt"], anchor="mm", direction="rtl")
y += len(tl) * (h - 8)
y += 70
body_top = y
# product names get their own line: calligraphy + hand-drawn red circle
body = _re.sub(r"\s*«(سيكولوجية السيطرة|الهالة المسيطرة|باقة الهالة المسيطرة)»\s*", lambda m: "\n§" + m.group(1) + "\n", body)
def lh(l, step, gap): return int(step * 3.3) if l.startswith("§") else (step if l else gap)
for bs in (40, 38, 36, 34, 32, 30, 28):           # shrink body until it fits above the watermark
    fb = F(TH["bf"], bs); step, gap = int(bs * 1.45), int(bs * 0.85)
    bl = wrap(body.strip(), fb, 900)
    if body_top + sum(lh(l, step, gap) for l in bl) < H - 200: break
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
LEAD = ("✅", "❌", "⚠️", "💡", "🚫", "👈", "🔥", "📌")
def emoji(ch, size):
    e = Image.new("RGBA", (160, 160)); ImageDraw.Draw(e).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
    e = e.crop(e.getbbox()); r = size / max(e.size); return e.resize((max(1, int(e.width * r)), max(1, int(e.height * r))), Image.LANCZOS)
import math, random
def circled(name, cy):
    fr = F("ArefRuqaa-Bold.ttf", int(bs * 2.0)); tw = fr.getlength(name, direction="rtl")
    d.text((W/2, cy), name, font=fr, fill=(255, 206, 60), anchor="mm", direction="rtl")
    R = random.Random(len(name)); rx, ry = tw / 2 + 60, bs * 1.75
    for k in range(2):   # two loose pen strokes, overshooting like a hand-drawn circle
        a0 = math.radians(-30 + R.uniform(-10, 10)); pts = []
        for i in range(91):
            a = a0 + (2 * math.pi + math.radians(40)) * i / 90; j = 1 + 0.06 * math.sin(3 * a + k) + R.uniform(-0.01, 0.01)
            pts.append((W/2 + 6 * k + rx * j * math.cos(a), cy + 10 + 4 * k + ry * j * math.sin(a) * (1 + 0.1 * i / 90)))
        d.line(pts, fill=(235, 38, 44), width=7 - 2 * k, joint="curve")
y = body_top
for ln in bl:
    if ln.startswith("§"):
        st = int(step * 3.3); circled(ln[1:], y + st / 2 - step / 2); y += st; continue
    em = next((e_ for e_ in LEAD if ln.startswith(e_)), None)
    if em:   # leading status emoji: text centred, colour emoji drawn at its RTL start (right side)
        t = ln[len(em):].strip(); tw = fb.getlength(t, direction="rtl"); ei = emoji(em, int(bs * 1.05))
        x0 = W/2 - (tw + ei.width + 14) / 2
        d.text((x0 + tw / 2, y), t, font=fb, fill=TH["body"], anchor="mm", direction="rtl")
        im.paste(ei, (int(x0 + tw + 14), int(y - ei.height / 2)), ei)
    elif ln: d.text((W/2, y), ln, font=fb, fill=TH["body"], anchor="mm", direction="rtl")
    y += step if ln else gap
d.text((W/2, H - 140), "د. مها أحمد", font=F("NotoNaskhArabic.ttf", 28), fill=TH["wm"], anchor="mm", direction="rtl")
png = out.rsplit(".", 1)[0] + ".png"; im.save(png); print("bottom y", y)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
    "-t", str(secs), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "slow", "-crf", "16", "-c:a", "aac", "-shortest", out], check=True)
