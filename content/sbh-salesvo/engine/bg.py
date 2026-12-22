# Background montage: one clip per line, cut on the voice, B&W high-contrast with a crimson tint (color returns for the last lines), slow push-in.
import json, subprocess, os, sys
D = sys.argv[1]; C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../sbh-reels/clips")
T = json.load(open(f"{D}/timing.json")); SC = json.load(open(f"{D}/video.json"))["scenes"]; TAIL = 1.0
segs = T["segs"]; total = T["total"] + TAIL
inp, flt = [], []
for k, s in enumerate(segs):
    a = 0 if k == 0 else s["t0"]; b = segs[k+1]["t0"] if k+1 < len(segs) else total; d = b - a; sc = SC[k]
    inp += ["-ss", str(sc.get("ss",1)), "-t", f"{d+0.1:.3f}", "-i", f"{C}/{sc['clip']}.mp4"]
    grade = ("eq=saturation=0.85:contrast=1.08:brightness=-0.02,colorbalance=rs=0.06:bs=-0.02" if sc.get("color")
             else "hue=s=0,eq=contrast=1.38:brightness=-0.07:gamma=0.95,colorbalance=rs=0.10:bs=0.03:rm=0.04")
    z = 0.10 if k % 2 == 0 else 0.07
    flt.append(f"[{k}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,"
               f"scale=w='trunc(1080*(1+{z}*t/{d:.3f})/2)*2':h='trunc(1920*(1+{z}*t/{d:.3f})/2)*2':eval=frame,crop=1080:1920,"
               f"trim=duration={d:.3f},setpts=PTS-STARTPTS,{grade},vignette=PI/3.6[v{k}]")
flt.append("".join(f"[v{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0,format=yuv420p[out]")
cmd = ["ffmpeg", "-y", "-loglevel", "warning", *inp, "-filter_complex", ";".join(flt), "-map", "[out]", "-c:v", "libx264", "-crf", "18", "-preset", "fast", f"{D}/bg.mp4"]
subprocess.run(cmd, check=True); print("bg ok", round(total, 2))
