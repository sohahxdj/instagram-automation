import urllib.request,re,html,json,sys,os,io
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
def get(u):
    try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"curl/8"}),timeout=60).read()
    except Exception as e:return b""
def tag(q):
    h=get(f"https://mixkit.co/free-stock-video/{q}/").decode();ids=[]
    for i,s in re.findall(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"',h):
        if s not in [x[0] for x in ids]:ids.append((s,i))
    return q,ids
