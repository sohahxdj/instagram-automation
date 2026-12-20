# builds cinematic base: python3 base.py clipsdir out.mp4
import json,sys,subprocess
cd,out=sys.argv[1],sys.argv[2]
W=json.load(open('../voice/t1.json'));T=[w['t'] for w in W['words']];TOT=W['duration']+1.6
S=json.load(open('scenes.json'));X=.25
G0={'w':'eq=contrast=1.08:saturation=0.9:brightness=-0.02,colorbalance=rs=-.04:bs=.05:rh=.06:bh=-.04',
   'c':'eq=contrast=1.1:saturation=0.75:brightness=-0.05,colorbalance=rs=-.06:bs=.08',
   'm':'eq=contrast=1.15:saturation=0.6:brightness=-0.06,colorbalance=bs=.1',
   'n':'eq=contrast=1.05:saturation=0.85:brightness=-0.03',
   'p':'eq=contrast=1.12:saturation=0.45:brightness=-0.05,colorbalance=rs=-.03:bs=.06',
   'g':'eq=contrast=1.06:saturation=0.95:brightness=0.0,colorbalance=rh=.08:gh=.03:bh=-.06'}
G={k:'eq=contrast=1.12:saturation=0.55:brightness=-0.08:gamma=0.9,colorbalance=rs=-.03:bs=.04' for k in G0}
G['f']='eq=contrast=1.18:saturation=1.25:brightness=0.0,colorbalance=rh=.06:bh=-.05'
G['g']='eq=contrast=1.1:saturation=0.65:brightness=-0.06:gamma=0.92,colorbalance=rh=.06:bh=-.04'
st=[0 if k==0 else T[s[0]]-.2 for k,s in enumerate(S)]
en=st[1:]+[TOT]
inp=[];fl=[]
for k,(wi,cid,off,g) in enumerate(S):
    d=en[k]-st[k]+X
    inp+=['-stream_loop','-1','-ss',str(off),'-t',f'{d:.3f}','-i',f'{cd}/{cid}.mp4']
    dx=['1','-1'][k%2]
    fl.append(f"[{k}:v]fps=30,scale=1240:2204:force_original_aspect_ratio=increase,crop=1240:2204,"
              f"crop=1080:1920:x='80+{dx}*70*sin(t/{d:.2f}*1.4)':y='142+40*sin(t/{d:.2f})',setsar=1,{G[g]},format=yuv420p[v{k}]")
cur='v0';acc=en[0]-st[0]
for k in range(1,len(S)):
    tr='fade'
    fl.append(f'[{cur}][v{k}]xfade=transition={tr}:duration={X}:offset={acc-X/2:.3f}[x{k}]');cur=f'x{k}'
    acc+=en[k]-st[k]
fl.append(f'[{cur}]gblur=sigma=1.1,rgbashift=rh=3:bh=-3:rv=1,noise=alls=16:allf=t,trim=0:{TOT:.3f}[out]')
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[out]','-c:v','libx264','-crf','18','-preset','veryfast','-r','30',out]
subprocess.run(cmd,check=True);print('ok',TOT)
