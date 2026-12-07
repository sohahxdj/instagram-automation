# موسيقى هادية بسيطة (بيانو ناعم + خلفية) — مولدة بالكامل، بدون حقوق
import numpy as np, wave, sys
sr=44100; dur=float(sys.argv[2]); out=sys.argv[1]
t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
f=lambda n:440*2**((n-69)/12)
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
bar=4.0
for b in range(int(dur/bar)+1):
    ch=prog[b%4]; t0=b*bar
    for n in ch:  # خلفية ناعمة
        m=(t>=t0)&(t<t0+bar+1); tt=t[m]-t0; env=np.minimum(tt/1.2,1)*np.exp(-np.maximum(tt-bar,0)*3)
        y[m]+=.05*env*(np.sin(2*np.pi*f(n-12)*tt)+.3*np.sin(2*np.pi*f(n)*tt))
    for k,n in enumerate([ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[2]+12,ch[0]+24,ch[2]+12,ch[1]+12]):  # أربيجيو بيانو
        s=t0+k*.5; m=(t>=s)&(t<s+3); tt=t[m]-s; env=np.exp(-tt*1.8)*np.minimum(tt/.005,1)
        y[m]+=.07*env*(np.sin(2*np.pi*f(n)*tt)+.4*np.sin(4*np.pi*f(n)*tt)+.1*np.sin(6*np.pi*f(n)*tt))
d=int(.33*sr); r=y.copy()
for k in range(1,5): r[d*k:]+=y[:-d*k]*(.35**k)
r*=np.minimum(t/2,1)*np.minimum((dur-t)/2.5,1); r=r/np.max(np.abs(r))*.6
w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((r*32767).astype(np.int16).tobytes()); w.close()
