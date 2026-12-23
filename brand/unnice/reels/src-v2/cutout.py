import subprocess,os,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter,ImageOps
os.makedirs("as",exist_ok=True);s=ort.InferenceSession(open("biref").read().strip(),providers=["CPUExecutionProvider"])
for k,t,v in(("4898","3.8","crop=900:1080:660:0"),("49736","3","null")):
    f=f"as/{k}.png";subprocess.run(["ffmpeg","-v","error","-y","-ss",t,"-i",f"../mx/v/{k}.mp4","-frames:v","1","-vf",v,f],check=True)
    im=Image.open(f).convert("RGB");x=np.asarray(im.resize((1024,1024)),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=s.run(None,{s.get_inputs()[0].name:x})[-1].squeeze();y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1.01 else y
    z=1370/im.height;W=round(im.width*z);H=1370;m=Image.fromarray((y*255).astype(np.uint8)).resize((W,H));g=ImageOps.autocontrast(im.convert("L").resize((W,H),Image.LANCZOS),cutoff=(2,1))
    P=40;c=Image.new("L",(W+80,H+80));c.paste(m.point(lambda v:255 if v>120 else 0),(P,P));e=c.filter(ImageFilter.GaussianBlur(7)).point(lambda v:255 if v>14 else 0).filter(ImageFilter.GaussianBlur(1.2))
    fg=g.convert("RGB");fg.putalpha(m);o=Image.new("RGBA",e.size,(241,236,226,0));o.putalpha(e);o.alpha_composite(fg,(P,P));o=o.crop(e.getbbox());o=o.crop((0,0,o.width,o.height-(P if k=="4898" else 0)));o.save(f"as/CUT{k}-cut.png");print(k,o.size)
