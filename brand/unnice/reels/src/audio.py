import numpy as np,soundfile as sf,json,sys
from scipy.signal import fftconvolve,butter,sosfilt
from story import R
sr=48000;rng=np.random.default_rng(7)
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
X=lambda d:np.arange(int(d*sr))/sr
def hit(f=46):x=X(1.1);return np.sin(2*np.pi*(f*x+3.6*(1-np.exp(-x*18))))*np.exp(-x*4.2)+bp(rng.normal(0,1,len(x)),80,900)*np.exp(-x*20)*1.4
def wh(d=.34):x=np.linspace(0,1,int(d*sr));return bp(rng.normal(0,1,len(x)),500,4200)*np.sin(np.pi*x)**3
def note(f,d=3.2,b=1):x=X(d);return sum(np.sin(2*np.pi*f*h*x*(1+.0004*h*h))*a*np.exp(-x*(1.1+.7*h)) for h,a in[(1,1),(2,.45*b),(3,.2*b),(4,.1*b)])*np.minimum(1,x*250)
def buzz():x=X(.32);return np.sign(np.sin(2*np.pi*155*x))*.3*np.sin(np.pi*x/.32)
def knock():x=X(.16);return (np.sin(2*np.pi*130*x)+bp(rng.normal(0,1,len(x)),200,1200)*2)*np.exp(-x*38)
def glass():x=X(1.1);return bp(rng.normal(0,1,len(x)),2800,11000)*np.exp(-x*9)*1.6+sum(np.sin(2*np.pi*f*x)*np.exp(-x*r)*.16 for f,r in[(3120,7),(4410,9),(5230,6),(6870,11)])
def tick():x=X(.05);return bp(rng.normal(0,1,len(x)),1800,5200)*np.exp(-x*120)*3
def rip():x=X(.5);return bp(rng.normal(0,1,len(x)),900,7500)*(.35+.65*(np.sin(2*np.pi*(38*x+10*x*x))>0))*np.exp(-x*4)*1.5
def rain(d):x=X(d);return bp(rng.normal(0,1,len(x)),700,7000)*np.minimum(1,np.minimum(x*4,(d-x)*4))*.35
def heart():x=X(.7);return sum(np.where(x>o,np.sin(2*np.pi*52*(x-o))*np.exp(-(x-o)*16),0)*g for o,g in[(0,1),(.22,.7)])
def breath():x=np.linspace(0,1,int(.9*sr));return bp(rng.normal(0,1,len(x)),500,2600)*np.sin(np.pi*x)**2*.7
ir=rng.normal(0,1,int(1.8*sr))*np.exp(-X(1.8)*3.2);ir/=np.sqrt((ir**2).sum())
FX={"a05":[(buzz,.1,.12)],"a03":[(buzz,.05,.5),(buzz,.45,.4)],"a12":[(knock,0,.8),(knock,.24,.8),(knock,.48,.7)],"b03":[(tick,i*.33,.8) for i in range(5)],"b12":[(rip,.05,.25)],"b07":[(glass,.05,.55)],"a08":[(glass,.1,.25)],"b13":[(heart,0,.9)],"b14":[(breath,.2,.6),(heart,.7,.9)],"b11":[(heart,0,.9),(heart,.8,.9)],"c02":[(glass,.05,.5)],"a13":[(glass,.05,.2)],"c13":[(wh,.3,.9),(wh,.55,.7),(wh,.8,.5)],"b04":[(knock,.35,.9)],"c10":[(tick,.1+i*.09,.7) for i in range(9)],"b15":[(tick,1.9+i*.4,.5) for i in range(6)]}
ST={"02":([(57,60,64),(53,57,60),(48,52,55),(55,59,62)],2.6,1),"03":([(50,53,57),(50,53,56),(46,50,53),(45,49,52)],3.1,.6),"04":([(69,72,76),(65,69,72),(72,76,79),(67,71,74)],2.3,.25)}
for n,L in R.items():
    T=json.load(open(n+".json"));v,s0=sf.read(n+".wav");N=int((T[-1][1]+L[-1][2])*sr);t=np.arange(N)/sr;v=np.interp(t,np.arange(len(v))/s0,v,right=0);dry=np.zeros(N+sr*6);wet=np.zeros(N+sr*6)
    def add(b,a,at,g):i=max(0,int(at*sr));b[i:i+len(a)]+=a*g
    ch,step,br=ST[n[:2]];m=lambda k:440*2**((k-69)/12);q=0
    while q*step<N/sr:
        c=ch[q%4]
        for j,k in enumerate(c):add(wet,note(m(k),3.4,br),q*step+j*step/4,.085)
        add(wet,note(m(c[0]-12),4,br),q*step,.1);q+=1
    root=m(ch[0][0]);root=root/2**np.round(np.log2(root/55));dr=(np.sin(2*np.pi*root*t)+.6*np.sin(2*np.pi*root*1.006*t)+.3*np.sin(2*np.pi*root*1.5*t))*.05*(.4+.6*t/t[-1]);dry[:N]+=dr
    for i,s in enumerate(L):
        a=T[i][0]-.07;add(dry,wh(),a-.2,.32) if i else 0
        big=s[4] in("red","flash","cut-red","tear");add(dry,hit(),a,.5 if big else .2)
        if s[4]=="tear":add(dry,rip(),T[i][0]+.72*(T[i][1]-T[i][0]),.5);add(dry,hit(),T[i][0]+.72*(T[i][1]-T[i][0])+.05,.7)
        if s[3] in("a07","c06","c07"):add(dry,rain((T[i+1][0]-T[i][0])+.1),a,.5)
        for f,o,g in FX.get(s[3].split('+')[0],[]):add(dry,f(),T[i][0]+o,g*.55)
    w=fftconvolve(wet,ir)[:N]*.55+wet[:N]*.6;b=dry[:N]+w;env=np.convolve(np.abs(v),np.ones(4800)/4800,'same');b*=1-.5*np.minimum(1,env/.05)
    o=np.tanh((v*1.05+b*.85)*1.1)*.9;o[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr));sf.write(n+"-mix.wav",o,sr);print(n,round(N/sr,2))
