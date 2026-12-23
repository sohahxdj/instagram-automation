import numpy as np,soundfile as sf,json,subprocess
from story import R
sr=48000
def ld(f,ss=0,d=60):
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(d),"-i",f"../mx/a/{f}.mp3","-ac","2","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy();return a
def nz(a,p=.7):
    k=np.where(np.abs(a).max(1)>.02*np.abs(a).max())[0];a=a[k[0]:]
    return a*p/np.abs(a).max()
S={k:nz(ld("s"+str(k))) for k in(1492,1490,1143,788,494,498,1059,759,1248,2936,2623)};pk={k:np.abs(v).max(1).argmax()/sr for k,v in S.items()}
M={"02":(614,47),"03":(671,0),"04":(22,0)}
FX={"25589":[(1248,-.6,.35,3)],"5110":[(2623,0,.2,2)],"40552":[],"2846":[(1248,0,.45,1.8)],"28889":[(1059,0,.7,1.5)],"52304":[(1143,0,.35,2)],"370@36":[(498,0,.7,2)],"924@11":[(494,0,.9,2)],"42734":[(494,.2,.9,1.6)],"50673":[(759,.35,.35,1.4)],"32775":[(788,0,.45,4)],"41241":[(2936,.1,.4,1)],"25595":[(1059,.2,.35,3.6)]}
for n,L in R.items():
    T=json.load(open(n+".json"));v,s0=sf.read(n+".wav");N=int((T[-1][1]+L[-1][2])*sr);t=np.arange(N)/sr;v=np.interp(t,np.arange(len(v))/s0,v,right=0)
    fx=np.zeros((N+sr*12,2))
    def add(k,at,g,d=9):
        a=S[k][:int(d*sr)].copy();f=min(len(a),int(.3*sr));a[-f:]*=np.linspace(1,0,f)[:,None];i=int(at*sr)
        if i<0:a=a[-i:];i=0
        fx[i:i+len(a)]+=a*g
    for i,s in enumerate(L):
        a=T[i][0]-.07;big=s[4] in("red","flash","cut-red","tear")
        if i:add(1492 if i%2 else 1490,a-pk[1492 if i%2 else 1490],.17)
        if big:add(1143 if i%3 else 788,a-min(.1,pk[1143 if i%3 else 788]),.32,2.5)
        if s[4]=="tear":add(788,T[i][0]+.72*(T[i][1]-T[i][0]),.6,3)
        for q in s[3].split("+"):
            for K,E in FX.items():
                if q.startswith(K):
                    for k,o,g,d in E:add(k,max(0,T[i][0]+o),g*.6,d)
    m,o=M[n[:2]];mu=ld(f"m{m}",o,N/sr+1)[:N];mu=mu/np.sqrt((mu**2).mean())*.05;mu[:int(.15*sr)]*=np.linspace(0,1,int(.15*sr))[:,None]
    env=np.convolve((np.abs(v)>.01).astype(float),np.hanning(14400)/np.hanning(14400).sum(),'same');mu*=(1.25-.6*env)[:,None]
    v=v/np.sqrt((v[np.abs(v)>.01]**2).mean())*.15
    x=v[:,None]+mu+fx[:N]*(1-.35*env)[:,None];x=np.tanh(x*1.05)*.92;x[-int(.7*sr):]*=np.linspace(1,0,int(.7*sr))[:,None]
    sf.write(n+"-mix.wav",x,sr);print(n,round(N/sr,2))
