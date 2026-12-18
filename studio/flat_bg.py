import numpy as np, random
from PIL import Image, ImageFilter
W,H=1080,1920
def make_bg(seed=1):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    d=np.sqrt(((xx-W/2)/(W*0.62))**2+((yy-H*0.44)/(H*0.55))**2)
    v=np.clip(1-d,0,1)**1.3
    base=np.array([22,4,1],np.float32)+v[...,None]*np.array([24,6,2],np.float32)
    # blotchy texture (old wall / brick)
    r=np.random.default_rng(seed); tex=r.normal(0,1,(H//60,W//60)).astype(np.float32)
    t=np.array(Image.fromarray(((tex*30)+128).clip(0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(25))).astype(np.float32)/128-1
    rows=(np.sin(yy/34.0)*0.5+0.5)*0.0
    base=base*(1+0.18*t[...,None])
    n=r.normal(0,1.4,(H,W,1)); base=base+n
    return base.clip(0,255).astype(np.uint8)

def make_bg_book(seed=1, base_rgb=(250,248,247)):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    d=np.sqrt(((xx-W/2)/(W*0.75))**2+((yy-H*0.42)/(H*0.62))**2)
    v=np.clip(d,0,1.4)**1.8
    base=np.array(base_rgb,np.float32)-v[...,None]*np.array([40,40,40],np.float32)
    r=np.random.default_rng(seed); base=base+r.normal(0,1.2,(H,W,1))
    return base.clip(0,255).astype(np.uint8)
