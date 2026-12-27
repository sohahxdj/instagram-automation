# يحول ملف السكربت المعلّم sN.mk (مع {أيقونة:لون}) إلى vN.txt للتسجيل و tpl/sNv.js للمونتاج
# الاستخدام: python3 gen.py N [voice/tN.json]
import sys,re,json
n=sys.argv[1];src=open(f'scripts/s{n}.mk').read().strip().split('\n')
hook=[x.strip() for x in src[0].split('|')];body=' '.join(src[1:])
toks=re.findall(r'\{[^}]*\}|\S+',body)
words=[];beats=[]
for tk in toks:
  if tk.startswith('{'):
    a=tk[1:-1].split(':');b={'w':len(words)}
    if a[0].startswith('big='):b['big']=a[0][4:]
    else:b['i']=a[0]
    b['c']=a[1] if len(a)>1 else 'white'
    if len(a)>2:b['e']=a[2]
    beats.append(b)
  else: words.append(tk)
open(f'voice/v{n}.txt','w').write(re.sub(r'\s*\{[^}]*\}\s*',' ','\n'.join(src[1:])).strip()+'\n')
if len(sys.argv)>2:
  T=[w['t'] for w in json.load(open(sys.argv[2]))['words']];assert len(T)==len(words),(len(T),len(words))
else:
  T=[];t=0
  for w in words:T.append(round(t,2));t+=0.28+0.05*len(w)+(0.35 if re.search(r'[.؟?!:]$',w) else 0)
B=[];
for b in beats:
  x=dict(b);x['a']=round(max(0,T[b['w']]-0.05) if b['w']<len(T) else T[-1],2);del x['w'];B.append(x)
B[0]['a']=0
end=T[-1]+2.6
open(f'tpl/s{n}v.js','w').write(f"// نوع 5 — سكربت {n} (مولّد من scripts/s{n}.mk)\nconst HOOK={json.dumps(hook,ensure_ascii=False)};\nconst W={json.dumps(words,ensure_ascii=False)};\nconst T={json.dumps([round(x,2) for x in T])};\nconst B={json.dumps(B,ensure_ascii=False)};\nconst END={end:.2f};\n")
print(len(words),'words',len(B),'beats',f'{end:.1f}s')
