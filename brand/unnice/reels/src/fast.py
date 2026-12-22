import torch,glob,os,numpy as np,time
from PIL import Image
from diffusers import AutoencoderTiny
v=AutoencoderTiny.from_pretrained("madebyollin/taesdxl").eval();torch.set_num_threads(3)
for f in sorted(glob.glob("im/*.lat.npy")):
    o=f.replace(".lat.npy",".png")
    if os.path.exists(o):continue
    with torch.no_grad():x=v.decode(torch.from_numpy(np.load(f)).float()).sample[0]
    Image.fromarray(((x.permute(1,2,0).numpy()/2+.5).clip(0,1)*255).astype(np.uint8)).save(o)
