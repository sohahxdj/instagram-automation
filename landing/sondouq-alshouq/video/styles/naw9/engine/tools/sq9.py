from PIL import Image,ImageEnhance,ImageDraw,ImageFilter
im=Image.open('last.png').convert('RGB');W,H=im.size
for k in range(10):
    t=k/30;c=Image.new('RGB',(W,H),(0,0,0))
    if t<.1:
        p=t/.1;h=max(8,int(H*(1-p)**2*0.55+8));c.paste(ImageEnhance.Brightness(im.resize((W,h))).enhance(1.4+2.5*p),(0,(H-h)//2))
    elif t<.24:
        p=(t-.1)/.14;w=max(6,int(W*(1-p)**1.5));y=H//2
        g=Image.new('RGB',(W,H),(0,0,0));ImageDraw.Draw(g).rectangle(((W-w)//2,y-10,(W+w)//2,y+10),fill=(255,200,160));c=g.filter(ImageFilter.GaussianBlur(14))
        ImageDraw.Draw(c).rectangle(((W-w)//2,y-3,(W+w)//2,y+3),fill=(255,255,255))
    else:
        p=(t-.24)/.09;r=max(1,int(5*(1-p)));v=int(255*(1-p));ImageDraw.Draw(c).ellipse((W//2-r,H//2-r,W//2+r,H//2+r),fill=(v,v,v))
    c.save(f'sq/{k:03d}.png')
