"""Type-A reels: hook text over the blooming-rose clip (keeps the clip's own music).
Usage (from studio/): python3 rose_reel.py <out_dir> "line 1" "line 2"
Source clip: ../reels/rose-template/source.mp4"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = "../reels/rose-template/source.mp4"
MUSIC = "../reels/rose-template/music.m4a"   # music taken from the user's ready-made example
W, H = 1080, 1920
Y0 = 560            # top of the text block (≈ 29% of the frame, like the originals)


def overlay(lines, path):
    f = ImageFont.truetype("fonts/Amiri-Bold.ttf", 80, layout_engine=ImageFont.Layout.RAQM)
    lh = 128
    txt = Image.new("L", (W, H), 0); d = ImageDraw.Draw(txt)
    for i, s in enumerate(lines):
        # shrink a line that would overflow the safe width
        ff = f
        while ff.getlength(s, direction="rtl") > 900: ff = ff.font_variant(size=ff.size - 4)
        d.text((W / 2, Y0 + lh * i + lh / 2), s, font=ff, fill=255, anchor="mm", direction="rtl")
    # soft dark halo so the white text reads on orange, yellow and blue alike
    halo = txt.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, int(v * 1.25)))
    out = Image.new("RGBA", (W, H))
    out.paste(Image.new("RGBA", (W, H), (25, 12, 30, 150)), (0, 0), halo)
    edge = txt.filter(ImageFilter.MaxFilter(5))
    out.paste(Image.new("RGBA", (W, H), (40, 18, 40, 255)), (0, 0), edge.point(lambda v: int(v * 0.55)))
    out.paste(Image.new("RGBA", (W, H), (255, 255, 255, 255)), (0, 0), txt)
    out.save(path)


if __name__ == "__main__":
    out_dir, lines = sys.argv[1], sys.argv[2:]
    ov = f"{out_dir}/overlay.png"; overlay(lines, ov)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-loop", "1", "-i", ov, "-i", MUSIC,
                    "-filter_complex",
                    f"[0:v]scale={W}:{H}:flags=lanczos,setsar=1[b];[1:v]format=rgba[t];[b][t]overlay=0:0:shortest=1[v]",
                    "-map", "[v]", "-map", "2:a", "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out_dir}/final.mp4"], check=True)
    print("BUILT", out_dir)
