#!/bin/bash
# study.sh <video> <outdir>: cut timeline, per-second frames, frames around each cut, contact sheets, audio profile
set -e
V="$1"; O="$2"; mkdir -p "$O"/{sec,cuts,sheets}
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of default=nw=1 "$V" > "$O/info.txt"
# scene cuts (threshold 0.25)
ffmpeg -hide_banner -i "$V" -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 > "$O/cuts.txt" || true
# one frame every 0.5s
ffmpeg -hide_banner -loglevel error -i "$V" -vf "fps=2,scale=360:-2" -q:v 3 "$O/sec/%04d.jpg"
# 3 frames around each cut
i=0; while read t; do i=$((i+1)); for d in -0.07 0.03 0.2; do tt=$(python3 -c "print(max(0,$t+$d))"); ffmpeg -hide_banner -loglevel error -ss $tt -i "$V" -frames:v 1 -vf scale=360:-2 "$O/cuts/c$(printf %03d $i)_$d.jpg"; done; done < "$O/cuts.txt"
# audio: loudness over time + silences
ffmpeg -hide_banner -i "$V" -af silencedetect=n=-35dB:d=0.25 -f null - 2>&1 | grep -o 'silence_[a-z]*: [0-9.]*' > "$O/silences.txt" || true
python3 - "$O" <<'PY'
import sys,glob
from PIL import Image,ImageDraw
O=sys.argv[1];fs=sorted(glob.glob(O+'/sec/*.jpg'))
if fs:
  w,h=Image.open(fs[0]).size;cols=8;per=32
  for k in range(0,len(fs),per):
    ch=fs[k:k+per];rows=(len(ch)+cols-1)//cols;s=Image.new('RGB',(w*cols,h*rows))
    for i,f in enumerate(ch):
      im=Image.open(f);ImageDraw.Draw(im).text((6,6),f"{(k+i)/2:.1f}s",fill=(255,255,0));s.paste(im,((i%cols)*w,(i//cols)*h))
    s.save(f"{O}/sheets/sheet_{k//per:02d}.jpg",quality=80)
print(open(O+'/info.txt').read()); print('cuts:',len(open(O+'/cuts.txt').read().split()))
PY
