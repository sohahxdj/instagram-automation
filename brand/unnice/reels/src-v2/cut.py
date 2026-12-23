import json,numpy as np,soundfile as sf,sys
from scipy.signal import resample_poly
def W(f):return json.load(open(f+".json"))
def load(f):
    a,sr=sf.read(f);a=a if a.ndim==1 else a.mean(1);assert sr==24000;return a
def seg(a,w,i,j):
    # boundaries at the quietest point between neighbouring words
    e=np.convolve(a**2,np.ones(480)/480,'same')
    def q(t0,t1):
        x,y=int(max(0,t0)*24000),int(min(len(a)/24000,t1)*24000);return x+int(np.argmin(e[x:y])) if y>x else x
    s=q(w[i-1][2]-.12,w[i][1]+.12) if i else 0
    t=q(w[j][2]-.1,(w[j+1][1] if j+1<len(w) else len(a)/24000)+.12) if j+1<len(w) else len(a)
    b=a[s:t];k=np.where(np.abs(b)>.012*max(1,np.abs(a).max()/.6))[0];b=b[max(0,k[0]-700):k[-1]+2600].copy()
    f=min(240,len(b)//4);b[:f]*=np.linspace(0,1,f);b[-f*4:]*=np.linspace(1,0,f*4);return b*(.09/np.sqrt(np.mean(b**2)))**.6
def tight(b,mx=.3):
    e=np.sqrt(np.convolve(b**2,np.ones(480)/480,'same'));q=e<.012;out=[];n=0
    for k in range(0,len(b),240):
        n=n+240 if q[k:k+240].all() else 0
        if n<=mx*24000:out.append(b[k:k+240])
    return np.concatenate(out)
P={"02":([(0,3),(4,5),(6,11),(12,15),(16,20),(21,24),(25,31),(32,34),(35,38),(39,41),(42,46),(49,53),(54,56),(57,65)],[.28,.5,.18,.18,.25,.55,.18,.18,.45,.2,.45,.18,.35,.55,1.2]),
"03":([(0,5),(6,8),(9,11),(12,14),(15,19),(20,22),(23,25),(26,31),(32,33),(34,35),(36,38),(42,42),(43,45),(48,50),(53,63)],[.3,.55,.25,.12,.25,.25,.12,.4,.2,.2,.45,.65,.25,.6,1.4]),
"04":([(0,1),(2,5),(6,8),(9,10),(11,20),(21,22),(23,27),(28,31),(32,40),(41,44),(45,49),(50,57),(58,61),(62,71)],[.3,.25,.55,.2,.35,.2,.45,.2,.5,.55,.5,.5,.55,1.2])}
N={"02":"02-shes-not-fine","03":"03-what-killed-her","04":"04-shes-six"}
for r,(S,G) in P.items():
    a=load(f"r{r}.wav");w=W(f"r{r}.wav");B=[seg(a,w,i,j) for i,j in S]
    if r=='04':B=[tight(b) for b in B]
    if r=="02":
        b=load("send.wav");k=np.where(np.abs(b)>.012)[0];b=b[max(0,k[0]-700):k[-1]+2600];B.append(b*(.09/np.sqrt(np.mean(b**2)))**.6)
    print(r,[" ".join(x[0] for x in w[i:j+1]) for i,j in S])
    out=[np.zeros(2400)];t=.1;T=[]
    for b,g in zip(B,G):T.append([round(t,3),round(t+len(b)/24000,3)]);out+=[b,np.zeros(int(g*24000))];t+=len(b)/24000+g
    sf.write(f"../r/{N[r]}.wav",np.concatenate(out),24000);json.dump(T,open(f"../r/{N[r]}.json","w"));print(round(t,1),"s",[round(y-x,2) for x,y in T])
