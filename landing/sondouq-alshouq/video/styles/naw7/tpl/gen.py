# python3 gen.py k  -> c/k.json  (word times from /tmp/neonwork/n10/t{k}.json ÷1.07)
import json,sys,re,os
k=sys.argv[1];H=json.load(open(os.path.dirname(__file__)+'/../c/hooks.json'))
t=json.load(open(f'/tmp/neonwork/n10/t{k}.json'));ws=t['words']
W=[round(x['t']/1.07,3) for x in ws];WT=[x['w'] for x in ws];VDUR=round((ws[-1]['t']+ws[-1]['d'])/1.07,3)
cta=next(i for i,w in enumerate(WT) if w.startswith('والحل'));box=next(i for i,w in enumerate(WT) if i>cta and 'صندوق' in w)
NUM=r'^(و?(ال)?(أول|ثان|ثالث|رابع|خامس|سادس|سابع|ثلاث|أربع|سبع|مية|ستين|ثلاثين))'
POW='الأخطر الأقوى أخطر يمل الملل حب يحبك قلبه قلبك يشتاق الشوق صندوق زعلانة جرحتني فخورة بالأمان تذوّبه أبداً السر سر الحل متعلق ينساها يتغير تطفي شوقه البرود الصمت تقتل غالي تكتشف'.split()
cl=lambda w:re.sub(r'[،.!؟:,؛]','',w)
key=[i for i,w in enumerate(WT) if re.match(NUM,cl(w)) or cl(w) in POW]
hits=[i for i in key if re.match(NUM,cl(WT[i]))][:10]
PAIN=['img2/stress','cut/x42237','img2/suit_phone','img/anx','img2/w_phone','cut/x3193','img2/think_w','cut/x42975','img2/man_glasses','img/phone','img/eye']
POS=['img2/smile_w','cut/x42264','cut/x42508','cut/x42251','cut/x42516','cut/x3199']
LS=['A','B','C','D','F','E'];off=int(k)*3
st=[0];last=0
for i in range(1,cta):
  if re.search(r'[.؟!:،]$',WT[i-1]) and W[i]-W[last]>=2.0 and W[cta]-W[i]>1.5: st.append(i);last=i
sc=[];n=0
for j,w in enumerate(st):
  if j%4==3: sc.append({'w':w,'l':'T1' if j%8==3 else 'T2'});continue
  pool=PAIN if W[w]<0.65*W[cta] else POS
  sc.append({'w':w,'l':LS[(n+off)%len(LS)],'i':pool[(n+off)%len(pool)]});n+=1
sc[0]['tp']=H[k]
sc+= [{'w':cta,'l':'TA'},{'w':box,'l':'TB'}]
json.dump({'W':W,'WT':WT,'VDUR':VDUR,'sc':sc,'key':key,'hits':hits,'cta':cta,'box':box},open(os.path.dirname(__file__)+f'/../c/{k}.json','w'),ensure_ascii=False)
print(k,len(sc),'scenes',VDUR)
