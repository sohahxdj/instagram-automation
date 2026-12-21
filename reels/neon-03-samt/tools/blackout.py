# insert 1.0s silence after hook word index N (default 11), shift timings, write tpl/w1.js
import json,subprocess,os,sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 11
j=json.load(open('voice/t1.json'));w=j['words']
e=w[N]['t']+w[N]['d'];cut=round(e+.12,3);P=1.0
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','voice/v1.wav','-filter_complex',
 f"[0]atrim=0:{cut},asetpts=N/SR/TB[a];[0]atrim={cut},asetpts=N/SR/TB[b];aevalsrc=0:d={P}:s=44100[z];[a][z][b]concat=n=3:v=0:a=1",'-ar','44100','voice/v1p.wav'],check=True)
for x in w[N+1:]: x['t']=round(x['t']+P,3)
j['duration']=round(j['duration']+P,3);j['blackout']=[cut,P];j['hook_last']=N
json.dump(j,open('voice/t1.json','w'),ensure_ascii=False);os.replace('voice/v1p.wav','voice/v1.wav')
open('tpl/w1.js','w').write('const W='+json.dumps([x['t'] for x in w])+';const WT='+json.dumps([x['w'] for x in w],ensure_ascii=False)+';const VDUR='+str(j['duration'])+';const BO='+json.dumps(j['blackout'])+';\n')
print('blackout at',cut,'total',j['duration'])
for i,x in enumerate(w): print(i,x['t'],x['w'])
