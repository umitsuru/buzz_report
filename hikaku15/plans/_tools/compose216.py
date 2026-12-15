# No.216 v3：縦長2:3の写真 → 1080×1440（上 細い見出し帯／写真／下 細い3行帯）。体型が目立つように写真を大きく
import sys,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/216';P=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';BO='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda s,f=B:ImageFont.truetype(f,s,index=0)
W,H=1080,1440;TOP=84;BOT=150;PH=H-TOP-BOT
def fit(t,size,maxw,font=B):
    while F(size,font).getlength(t)>maxw: size-=2
    return F(size,font)
for i in [int(a) for a in sys.argv[1:]] or range(1,21):
    p=P[i-1];ph=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB')
    w,h=ph.size;t=W/PH
    if w/h>t: nw=int(h*t);ph=ph.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/t);y0=int((h-nh)*0.45);ph=ph.crop((0,y0,w,y0+nh))
    ph=ph.resize((W,PH),Image.LANCZOS)
    im=Image.new('RGB',(W,H),'white');im.paste(ph,(0,TOP));d=ImageDraw.Draw(im,'RGBA')
    r=22;cx,cy=30+r,TOP/2;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(20,32,70));d.text((cx,cy),str(i),font=F(26),fill='white',anchor='mm')
    d.text((W/2,TOP/2+2),p['head'],font=fit(p['head'],54,W-2*(cx+r+16)),fill=(15,15,15),anchor='mm')
    for k,lab in enumerate(['私服','オフィス','ジム']):
        tx=W*(k*2+1)/6;f=F(24);tw=f.getlength(lab);y=TOP+PH-42
        d.rounded_rectangle((tx-tw/2-14,y,tx+tw/2+14,y+34),radius=17,fill=(0,0,0,140));d.text((tx,y+17),lab,font=f,fill='white',anchor='mm')
    lh=BOT/3
    for k,tx in enumerate(p['lines']):
        f=fit(tx,int(lh*0.62),W-60,B if k==2 else BO);d.text((W/2,TOP+PH+lh*(k+0.5)),tx,font=f,fill=(21,101,192) if k==2 else (20,20,20),anchor='mm')
    im.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
