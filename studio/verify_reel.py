"""QA a finished reel before upload. usage: verify_reel.py <final.mp4> [sheet.png]
Fails (exit 1) on: missing audio/video, wrong size, too short, black/frozen stretch, silent audio, clipped audio.
Writes a 7-frame contact sheet (to look at) when a sheet path is given."""
import sys, subprocess, json, re
f = sys.argv[1]; sheet = sys.argv[2] if len(sys.argv) > 2 else None
def run(*a): return subprocess.run(a, capture_output=True, text=True)
p = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f).stdout)
v = [s for s in p["streams"] if s["codec_type"] == "video"]; a = [s for s in p["streams"] if s["codec_type"] == "audio"]
dur = float(p["format"]["duration"]); errs = []
if not v: errs.append("no video")
elif (int(v[0]["width"]), int(v[0]["height"])) != (1080, 1920): errs.append(f"size {v[0]['width']}x{v[0]['height']}")
if not a: errs.append("no audio")
if dur < 4.5: errs.append(f"too short {dur:.1f}s")
lg = run("ffmpeg", "-v", "info", "-i", f, "-vf", "blackdetect=d=0.4:pix_th=0.08,freezedetect=n=0.001:d=3", "-af", "volumedetect", "-f", "null", "-").stderr
if "black_start" in lg: errs.append("black frames: " + ";".join(re.findall(r"black_start:\S+ black_end:\S+", lg))[:200])
if "freeze_start" in lg and dur > 6: errs.append("frozen video: " + ";".join(re.findall(r"freeze_start: \S+", lg))[:200])
mv = re.search(r"mean_volume: (-?[\d.]+)", lg); mx = re.search(r"max_volume: (-?[\d.]+)", lg)
if a and mv and float(mv.group(1)) < -40: errs.append(f"audio near silent ({mv.group(1)} dB)")
if a and mx and float(mx.group(1)) > -0.1: errs.append(f"audio clipping ({mx.group(1)} dB)")
if sheet:
    n = int(float(v[0].get("nb_frames", 0)) or dur * 30)
    picks = [0, 10] + [int(n * k / 5) for k in (1, 2, 3, 4)] + [n - 5]
    sel = "+".join(f"eq(n\\,{x})" for x in picks)
    run("ffmpeg", "-v", "error", "-y", "-i", f, "-vf", f"select='{sel}',scale=270:480,tile=7x1", "-frames:v", "1", "-vsync", "0", sheet)
print(("OK " if not errs else "FAIL ") + f"{f} {dur:.1f}s " + "; ".join(errs))
sys.exit(1 if errs else 0)
