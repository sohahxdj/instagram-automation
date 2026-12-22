import sys,json,time,os,numpy as np,openvino as ov,torch
from PIL import Image
stage,js,out,W,H,steps=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
M=[l for l in open("dl.log") if l.startswith("/tmp")][0].strip();os.makedirs(out,exist_ok=True);J=json.load(open(js))
J={k:v for k,v in J.items() if not os.path.exists(f"{out}/{k}.png")}
c=ov.Core();cfg={"PERFORMANCE_HINT":"LATENCY"}
ST=os.environ.get("ST","black and white cinematic photograph, dramatic hard side light, deep black shadows, high contrast, 35mm film grain, raw emotional editorial photography, ")
if stage=="text":
    from transformers import CLIPTokenizer
    H1=[];
    for sub in("","_2"):
        tk=CLIPTokenizer.from_pretrained(f"{M}/tokenizer{sub}");m=c.compile_model(f"{M}/text_encoder{sub}/openvino_model.xml","CPU",cfg);r={}
        for k,(p,s) in J.items():
            o=m({m.inputs[0]:tk(p if p.startswith("!") and False else ST+p,padding="max_length",max_length=77,truncation=True,return_tensors="np").input_ids.astype(np.int64)})
            d={list(x.names)[0] if x.names else i:o[x] for i,x in enumerate(m.outputs)};r[k]=(d,[o[x] for x in m.outputs],[x.names for x in m.outputs])
        if not H1 and J:print([(n,a.shape) for n,a in zip(list(r.values())[0][2],list(r.values())[0][1])][:3],len(list(r.values())[0][1]))
        H1.append(r)
    for k in J:
        hs=[]
        for r in H1:
            _,a,n=r[k];h=[(i,x) for i,x in zip(n,a) if x.ndim==3];pen=[x for i,x in h if any("hidden_states" in q and "last" not in q for q in i)]
            hs.append(pen[-2] if len(pen)>2 else h[-1][1])
        pool=[x for x in H1[1][k][1] if x.ndim==2][0]
        np.savez(f"{out}/{k}.emb.npz",h=np.concatenate(hs,-1),p=pool)
elif stage=="unet":
    from diffusers import EulerDiscreteScheduler as E
    m=c.read_model(f"{M}/unet/openvino_model.xml");sh={}
    for i in m.inputs:
        n=i.get_any_name();sh[i]={"sample":[1,4,H//8,W//8],"timestep":[] if i.partial_shape.rank.get_length()==0 else [1],"encoder_hidden_states":[1,77,2048],"text_embeds":[1,1280],"time_ids":[1,6]}.get(n,i.partial_shape)
    m.reshape(sh);m=c.compile_model(m,"CPU",{**cfg,"INFERENCE_PRECISION_HINT":"f32"});print([i.get_any_name() for i in m.inputs],flush=True)
    for k,(p,s) in J.items():
        if os.path.exists(f"{out}/{k}.lat.npy"):continue
        t=time.time();e=np.load(f"{out}/{k}.emb.npz");sc=E.from_pretrained(f"{M}/scheduler",timestep_spacing="trailing");sc.set_timesteps(steps)
        x=torch.randn(1,4,H//8,W//8,generator=torch.Generator().manual_seed(s))*sc.init_noise_sigma
        for ts in sc.timesteps:
            z=sc.scale_model_input(x,ts);f={"sample":z.numpy(),"timestep":np.array(float(ts),dtype=np.float32) if m.input("timestep").partial_shape.rank.get_length()==0 else np.array([float(ts)],np.float32),"encoder_hidden_states":e["h"],"text_embeds":e["p"],"time_ids":np.array([[H,W,0,0,H,W]],np.float32)}
            x=sc.step(torch.from_numpy(m(f)[0].copy()),ts,x).prev_sample
        np.save(f"{out}/{k}.lat.npy",x.numpy());print(k,round(time.time()-t),"s",flush=True)
else:
    m=c.read_model(f"{M}/vae_decoder/openvino_model.xml");m.reshape([1,4,H//8,W//8]);m=c.compile_model(m,"CPU",{**cfg,"INFERENCE_PRECISION_HINT":"f32"})
    for k in J:
        l=np.load(f"{out}/{k}.lat.npy")/0.13025;im=m([l.astype(np.float32)])[0][0];Image.fromarray(((im.transpose(1,2,0)/2+.5).clip(0,1)*255).astype(np.uint8)).save(f"{out}/{k}.png")
