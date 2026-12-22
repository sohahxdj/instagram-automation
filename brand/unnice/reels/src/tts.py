import numpy as np,soundfile as sf,json,os
os.environ["HF_HUB_DISABLE_XET"]="1"
from huggingface_hub import hf_hub_download as d
from kokoro_onnx import Kokoro
from story import R
k=Kokoro(d("onnx-community/Kokoro-82M-v1.0-ONNX","onnx/model.onnx"),"../tts/voices.npz")
for n,L in R.items():
    out=[np.zeros(2400)];t=.1;T=[]
    for s,sp,g,*_ in L:
        a,sr=k.create(s,voice="af_heart",speed=sp,lang="en-us");i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-240):i[-1]+1800]
        T.append([round(t,3),round(t+len(a)/sr,3)]);out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+g
    sf.write(n+".wav",np.concatenate(out),24000);json.dump(T,open(n+".json","w"));print(n,round(t,1),"s",[x[0] for x in T],flush=True)
