# python3 mix.py voice.wav music.wav out.wav total_seconds
import sys,numpy as np,subprocess
def rd(f):
  r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout
  return np.frombuffer(r,np.float32).reshape(-1,2)
v=rd(sys.argv[1]); m=rd(sys.argv[2]); T=float(sys.argv[4]); N=int(T*44100)
out=np.zeros((N,2),np.float32); out[:min(N,len(v))]+=v[:N]
mm=np.tile(m,(N//len(m)+1,1))[:N].copy()
env=np.convolve(np.abs(out[:,0]),np.ones(4410)/4410,'same'); duck=1-.35*np.clip(env*10,0,1)
g=10**(-15/20)*0.55
fi=np.clip(np.arange(N)/44100/1.5,0,1); fo=np.clip((T-np.arange(N)/44100)/2.0,0,1)
out+=mm*(g*duck*fi*fo)[:,None]
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ac','2','-ar','44100','-i','-',sys.argv[3]],input=out.astype(np.float32).tobytes())
