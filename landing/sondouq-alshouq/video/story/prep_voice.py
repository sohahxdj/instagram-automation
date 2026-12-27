# python3 prep_voice.py N aligned.json voice.wav  -> voiceN.wav + timingN.json/js (0.6s pause after first sentence, punctuation stripped)
import json,wave,re,sys,numpy as np
n,tj,vw=sys.argv[1:4]
d=json.load(open(tj));W=d['words']
w=wave.open(vw);sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16)
k=int(sys.argv[4]) if len(sys.argv)>4 else next(i for i,x in enumerate(W) if i>=3 and x['w'][-1] in '.؟?!')
at=(W[k]['t']+W[k]['d']+W[k+1]['t'])/2;ex=0.6;i=int(at*sr)
a=np.concatenate([a[:i],np.zeros(int(ex*sr),np.int16),a[i:]])
o=wave.open(f'voice{n}.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes(a.tobytes());o.close()
for x in W[k+1:]:x['t']=round(x['t']+ex,3)
for x in W:x['w']=re.sub(r'[.,،:!]+$','',x['w'])
d['duration']=round(d['duration']+ex,3)
json.dump(d,open(f'timing{n}.json','w'),ensure_ascii=False)
open(f'timing{n}.js','w').write('window.TIMING='+json.dumps(d,ensure_ascii=False)+';')
print(n,d['duration']);print(' '.join(f"{i}:{x['w']}@{x['t']}" for i,x in enumerate(W)))
