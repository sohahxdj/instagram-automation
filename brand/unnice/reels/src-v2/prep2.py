
import json,os,subprocess,sys,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from story import R
from PIL import Image,ImageFilter
os.makedirs("fr",exist_ok=True);jobs={}
N={}
for n,L in R.items():
    t=json.load(open(n+".json"))
    for i,x in enumerate(L):
        end=(t[i+1][0] if i+1<len(L) else t[i][1]+x[2]);D=end-t[i][0]+.2
        for q,k in enumerate(x[3].split("+")):
            if not k.startswith("CUT"):jobs[k]=max(jobs.get(k,0),D)
def go(a):
    k,D=a;s,st,fx,*sp=k.split("@");sp=float(sp[0]) if sp else 1.;o="fr/"+k;f=f"../mx/v/{s}.mp4";m=o+"/n"
    if os.path.exists(m) and float(open(m).read())>=D-.01:return k,"cached"
    os.makedirs(o,exist_ok=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(float(st)),"-t",f"{D*sp:.2f}","-i",f,"-vf",f"setpts=PTS/{sp},fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*min(1\\,max(0\\,({fx}*iw-540)/max(1\\,iw-1080))):0,format=gray,normalize=smoothing=40:strength=.95,eq=contrast=1.16:brightness=.0:gamma=1.38,unsharp=5:5:.7","-q:v","3",o+"/%04d.jpg"],check=True)
    c=len(glob.glob(o+"/*.jpg"));open(m,"w").write(str(D));open(o+"/c","w").write(str(c));return k,c,round(D,2),"SHORT" if c<D*30-8 else ""
with T(3) as e:
    for r in e.map(go,jobs.items()):
        if r[-1]!="cached":print(*r)
json.dump({k:int(open(f"fr/{k}/c").read()) for k in jobs},open("counts.json","w"))
