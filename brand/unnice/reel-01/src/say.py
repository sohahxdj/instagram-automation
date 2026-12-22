import numpy as np, soundfile as sf, json, sys
from huggingface_hub import hf_hub_download as d
R="onnx-community/Kokoro-82M-v1.0-ONNX"
m=d(R,"onnx/model.onnx"); V=["af_heart","af_bella","af_nicole"]
np.savez("voices.npz",**{v:np.fromfile(d(R,f"voices/{v}.bin"),dtype=np.float32).reshape(-1,1,256) for v in V})
from kokoro_onnx import Kokoro
k=Kokoro(m,"voices.npz")
# text, speed, gap after
L=[("You're not nice.",.92,.28),("You're scared.",.85,.5),
("You say, no worries.",1,.12),("When there are worries.",.95,.38),
("You say sorry.",1,.12),("When they hurt you.",.92,.4),
("You say yes.",1,.15),("Then hate them for asking.",.97,.45),
("That's not kindness.",.95,.2),("That's a smile you learned to wear.",.93,.5),
("So answer this.",.97,.35),("Who would be angry with you, if you stopped being easy?",.88,1.3),
("Comment nice.",.92,.2),("I'll send you day one. Free.",.96,.9)]
for v in V[:2]:
    out=[np.zeros(int(.08*24000))];t=.08;T=[]
    for s,sp,g in L:
        a,sr=k.create(s,voice=v,speed=sp,lang="en-us")
        i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-240):i[-1]+1500]
        T.append([round(t,3),round(t+len(a)/sr,3),s]);out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+g
    sf.write(v+".wav",np.concatenate(out),24000);json.dump(T,open(v+".json","w"))
    print(v,round(t,2));[print(x) for x in T]
