import urllib.request,re,html,json,sys,os,io
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
def get(u):
    try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"curl/8"}),timeout=25).read()
    except Exception as e:return b""
def tag(q):
    h=get(f"https://mixkit.co/free-stock-video/{q}/").decode();ids=[]
    for i,s in re.findall(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"',h):
        if s not in [x[0] for x in ids]:ids.append((s,i))
    return q,ids
Q=sys.argv[2:];N=int(os.environ.get("N",12))
with T(4) as e:R=dict(e.map(tag,Q))
os.makedirs("th",exist_ok=True)
def th(s):
    f=f"th/{s}.jpg"
    if not os.path.exists(f):
        b=get(f"https://assets.mixkit.co/videos/{s}/{s}-thumb-360-0.jpg")
        if b:open(f,"wb").write(b)
with T(6) as e:list(e.map(th,{s for v in R.values() for s,_ in v[:N]}))
S=Image.new("RGB",(150*N//1,len(Q)*100),"#222");d=ImageDraw.Draw(S)
for y,q in enumerate(Q):
    for x,(s,n) in enumerate(R[q][:N]):
        try:
            im=Image.open(f"th/{s}.jpg").convert("RGB");im.thumbnail((148,98));S.paste(im,(x*150,y*100))
        except Exception:pass
        d.rectangle((x*150,y*100,x*150+44,y*100+12),fill="#000");d.text((x*150+1,y*100),s,fill="#ff0")
    d.text((2,y*100+86),q,fill="#0f0")
    print(q,len(R[q]))
S.save(sys.argv[1]);j=json.load(open("names.json")) if os.path.exists("names.json") else {}
j.update({s:n for v in R.values() for s,n in v});json.dump(j,open("names.json","w"))
