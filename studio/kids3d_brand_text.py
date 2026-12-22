"""Finish the channel art: IN=dir python kids3d_brand_text.py OUTDIR  ->  avatar.png 800x800, banner.png 2560x1440
Words and characters stay inside the 1235x338 centre box that YouTube shows on every screen."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
I, O = os.environ["IN"], sys.argv[1]; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/BalooBhaijaan2.ttf")
def line(txt, size, c, st):
    f = ImageFont.truetype(F, size); f.set_variation_by_axes([800]); b = f.getbbox(txt, stroke_width=st); im = Image.new("RGBA", (int(b[2] - b[0]) + 40, int(b[3] - b[1]) + 40)); at = (20 - b[0], 20 - b[1]); sh = im.copy()
    ImageDraw.Draw(sh).text((at[0], at[1] + st*.6), txt, font=f, fill=(50, 10, 60, 190), stroke_width=st, stroke_fill=(50, 10, 60, 190)); sh = sh.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(im)
    d.text(at, txt, font=f, fill="#5A186E", stroke_width=st, stroke_fill="#5A186E"); d.text(at, txt, font=f, fill=c); sh.alpha_composite(im); return sh
y, x = np.mgrid[0:800, 0:800]; r = np.clip(np.hypot(x - 400, y - 380)/520, 0, 1)[..., None]; bg = np.array([255, 120, 150])*(1 - r) + np.array([190, 45, 125])*r
a = Image.fromarray(bg.astype(np.uint8)).convert("RGBA"); q = Image.open(f"{I}/avatar.png").convert("RGBA").resize((716, 716), Image.LANCZOS); c = Image.new("RGBA", (800, 800)); c.paste(q, (62, 84)); al = c.getchannel("A").filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.2)); a.paste((255, 255, 255), (0, 0), al); a.alpha_composite(c); a.convert("RGB").save(f"{O}/avatar.png")
b = Image.open(f"{I}/banner.png").convert("RGBA").resize((2560, 1440), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); L, T, R, B = 662, 551, 1898, 889
t, g = line("Hoppo & Pip", 134, "#FFD02E", 15), line("Jump! Freeze! Play along!", 62, "#FFFFFF", 9); cx = (1100 + R)//2
for im, cy in ((t, 672), (g, 812)):
    p = (cx - im.width//2, cy - im.height//2); assert p[0] + 20 >= L and p[0] + im.width - 20 <= R and p[1] + 20 >= T and p[1] + im.height - 20 <= B, (p, im.size); b.alpha_composite(im, p)
b.convert("RGB").save(f"{O}/banner.png", optimize=True)
