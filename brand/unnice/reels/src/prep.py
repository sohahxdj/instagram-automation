import sys,os,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter,ImageOps
from story import R
IM="../sd/im/";O="as/";os.makedirs(O,exist_ok=True);need={k:x[4] for L in R.values() for x in L for k in x[3].split('+')}
so=ort.SessionOptions();so.intra_op_num_threads=4;sess=None
W,H=1080,1920
def cov(im):
    s=max(W/im.width,H/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);l=(im.width-W)//2;t=(im.height-H)//2;return im.crop((l,t,l+W,t+H))
for k,fx in need.items():
    src=IM+k+".png"
    if not os.path.exists(src) or (os.path.exists(O+k+".jpg") and os.path.getmtime(O+k+".jpg")>os.path.getmtime(src)):continue
    g=cov(ImageOps.autocontrast(Image.open(src).convert("L"),cutoff=(1,.3))).filter(ImageFilter.UnsharpMask(2,70,2))
    a=np.asarray(g)/255.;a=a**1.12;g=Image.fromarray((a*255).astype(np.uint8));g.convert("RGB").save(O+k+".jpg",quality=93)
    if fx in("red","flash"):
        c0,c1,c2=np.array([8,2,4]),np.array([196,17,31]),np.array([255,214,205]);x=a[...,None];r=np.where(x<.62,c0+(c1-c0)*x/.62,c1+(c2-c1)*(x-.62)/.38);Image.fromarray(r.astype(np.uint8)).save(O+k+"-red.jpg",quality=93)
    if fx=="depth" or fx.startswith("cut"):
        if sess is None:sess=ort.InferenceSession(open("biref").read().strip(),so,providers=["CPUExecutionProvider"])
        i=np.asarray(cov(Image.open(src).convert("RGB")).resize((1024,1024)),np.float32)/255;i=((i-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
        y=sess.run(None,{sess.get_inputs()[0].name:i})[-1].squeeze();y=1/(1+np.exp(-y)) if y.max()>1.01 or y.min()<0 else y
        m=Image.fromarray((y*255).astype(np.uint8)).resize((W,H),Image.LANCZOS);print(k,"mask",round(float(y.mean()),2))
        rgb=g.convert("RGB");f=rgb.copy();f.putalpha(m);f.save(O+k+"-fg.png")
        if fx!="depth":
            P=40;c=Image.new("L",(W+2*P,H+2*P));c.paste(m.point(lambda v:255 if v>120 else 0),(P,P));e=c.filter(ImageFilter.GaussianBlur(7)).point(lambda v:255 if v>14 else 0).filter(ImageFilter.GaussianBlur(1.2))
            out=Image.new("RGBA",e.size,(241,236,226,0));out.putalpha(e);out.alpha_composite(f,(P,P));out.crop(e.getbbox()).save(O+k+"-cut.png")
print("prepped",len([1 for k in need if os.path.exists(O+k+".jpg")]))
