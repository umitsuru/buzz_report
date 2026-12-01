import sys,os,shutil
from PIL import Image,ImageDraw,ImageFont
import numpy as np
D='/home/claude/buzz_report/hikaku15/plans/073/images/'
F='/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'
if not os.path.exists(F): F='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def renum(src,dst,new):
    im=Image.open(src).convert('RGB');W,H=im.size;a=np.asarray(im).astype(int)
    g=a.sum(2)
    # panel border: first row (y>2%H) where >60% of x in [0.55W,0.95W] dark
    xs=slice(int(W*.55),int(W*.95))
    by=next(y for y in range(int(H*.02),int(H*.15)) if (g[y,xs]<200).mean()>.6)
    reg=g[:by-3,int(W*.5):]
    ys,xs2=np.where(reg<250)
    y0,y1=ys.min(),ys.max();x0,x1=xs2.min()+int(W*.5),xs2.max()+int(W*.5)
    bg=tuple(int(v) for v in np.median(a[:by-3,int(W*.3):int(W*.45)].reshape(-1,3),0))
    d=ImageDraw.Draw(im);d.rectangle([x0-8,max(0,y0-6),W-1,by-3],fill=bg)
    hgt=y1-y0;size=int(hgt*1.25)
    ft=ImageFont.truetype(F,size,index=0)
    bb=d.textbbox((0,0),new,font=ft);
    # scale so digit height matches
    size=int(size*hgt/(bb[3]-bb[1]));ft=ImageFont.truetype(F,size,index=0);bb=d.textbbox((0,0),new,font=ft)
    d.text((x1-bb[2],y1-bb[3]),new,font=ft,fill=(40,32,28))
    im.save(dst,quality=93);return (by,x0,x1,y0,y1)
if __name__=='__main__':
    print(renum(sys.argv[1],sys.argv[2],sys.argv[3]))
