import numpy as np,soundfile as sf,sys
sr=48000;D=23.6;n=int(D*sr);t=np.arange(n)/sr;rng=np.random.default_rng(4)
v,s0=sf.read(sys.argv[1]);v=np.interp(t,np.arange(len(v))/s0,v,right=0)
m=np.zeros(n)
def add(a,at,g=1):
    i=int(at*sr);j=min(n,i+len(a));m[i:j]+=a[:j-i]*g
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
drone=sum(np.sin(2*np.pi*f*t+p)*a for f,p,a in[(55,0,.5),(55.4,1,.5),(82.4,2,.22),(110.3,.5,.2),(130.8,1.2,.12)])
drone*=.10*(.75+.25*np.sin(2*np.pi*.25*t));drone[int(17.95*sr):int(19.15*sr)]*=.25;m+=drone
def hit(f=48,d=.9):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*x+60*(1-np.exp(-x*18))/18))*np.exp(-x*5)+lp(rng.normal(0,1,len(x)),12)*np.exp(-x*22)*.8
def rip(d=.38):
    x=np.arange(int(d*sr))/sr;a=rng.normal(0,1,len(x));a=a-lp(a,20);return a*(.4+.6*(np.sin(2*np.pi*46*x+8*x*x)>0))*np.minimum(1,x*30)*np.exp(-x*5)
def tick():
    x=np.arange(int(.05*sr))/sr;return np.sin(2*np.pi*1900*x)*np.exp(-x*140)
def pop():
    x=np.arange(int(.09*sr))/sr;return np.sin(2*np.pi*(500*x+2500*x*x))*np.exp(-x*45)
def whoosh(d=.35):
    x=np.linspace(0,1,int(d*sr));return lp(rng.normal(0,1,len(x)),9)*np.sin(np.pi*x)**2
for a,g in[(.08,.3),(1.25,.6),(3.84,.4),(6.25,.5),(8.64,.4),(11.0,.28),(15.27,.42),(19.17,.55)]:add(hit(),a,g)
for a in(1.5,12.35):add(rip(),a,.3)
for a in(2.52,5.12,7.52,10.38,13.8):add(whoosh(),a-.17,.5)
for a in(2.55,2.95,3.2):add(pop(),a,.22)
for i in range(4):add(tick(),18.0+i*.3,.22)
add(pop(),20.35,.25)
env=lp(np.abs(v),4000);m*=1-.45*np.minimum(1,env/.05)
o=v*1.0+m*.8;o[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr));sf.write(sys.argv[2],np.tanh(o*1.1)*.9,sr)
