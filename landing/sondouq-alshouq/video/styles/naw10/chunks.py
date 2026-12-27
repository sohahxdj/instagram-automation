# python3 chunks.py display.txt aligned.json out.json
# display.txt = نفس النص المنطوق، مع «» حول الكلام الأصفر. سطر يبدأ بواحد/اثنين... يصير رقم بدائرة.
import sys,json,re
disp=open(sys.argv[1]).read().split('\n'); al=json.load(open(sys.argv[2])); W=al['words']
NUM={'واحد':1,'اثنين':2,'ثلاثة':3,'أربعة':4,'خمسة':5,'ستة':6,'سبعة':7}
toks=[];
for line in disp:
  ws=line.split()
  if not ws: continue
  n=NUM.get(ws[0].strip(':،'),0); y=False
  for k,w in enumerate(ws):
    o=w.count('«')>0
    if o: y=True
    s=w.replace('«','').replace('»','')
    toks.append(dict(s=s,y=y,n=n if k==0 else 0,hide=(k==0 and n>0),start=(k==0)))
    if '»' in w: y=False
assert len(toks)==len(W),(len(toks),len(W))
for t,w in zip(toks,W): t['t']=w['t']
chunks=[];cur=None
for i,t in enumerate(toks):
  if cur is None or t['start'] or len(cur['w'])>=14 or (cur['w'] and re.search(r'[.؟?!]»?$',cur['w'][-1]['s']) and len(cur['w'])>=4):
    cur=dict(t0=t['t'],n=t['n'] or (cur['n'] if cur and not t['start'] else 0),w=[]); chunks.append(cur)
  if not t['hide']: cur['w'].append(dict(s=t['s'],y=t['y'],t=t['t']))
json.dump(dict(duration=al['duration'],chunks=chunks),open(sys.argv[3],'w'),ensure_ascii=False)
print(len(chunks),'chunks')
