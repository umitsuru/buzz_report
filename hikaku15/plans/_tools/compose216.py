# No.216：横長3:2の写真 → 1080×1080（上 見出し／写真1080×720／私服・オフィス・ジム のラベル／下 3行・3行目だけ青）
import sys,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/216';P=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';BO='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda s,f=B:ImageFont.truetype(f,s,index=0)
W=1080;TOP=110;PH=720;LAB=0;BOT=W-TOP-PH
def fit(t,size,maxw,font=B):
    while F(size,font).getlength(t)>maxw: size-=2
    return F(size,font)
for i in [int(a) for a in sys.argv[1:]] or range(1,21):
    p=P[i-1];ph=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB')
    w,h=ph.size;t=W/PH
    if w/h>t: nw=int(h*t);ph=ph.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/t);ph=ph.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
    ph=ph.resize((W,PH),Image.LANCZOS)
    im=Image.new('RGB',(W,W),'white');im.paste(ph,(0,TOP));d=ImageDraw.Draw(im,'RGBA')
    r=26;cx,cy=34+r,TOP/2;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(20,32,70));d.text((cx,cy),str(i),font=F(30),fill='white',anchor='mm')
    d.text((W/2,TOP/2+2),p['head'],font=fit(p['head'],64,W-2*(cx+r+20)),fill=(15,15,15),anchor='mm')
    for k,lab in enumerate(['私服','オフィス','ジム']):
        tx=W*(k*2+1)/6;f=F(28);tw=f.getlength(lab);y=TOP+PH-46
        d.rounded_rectangle((tx-tw/2-18,y,tx+tw/2+18,y+40),radius=20,fill=(0,0,0,150));d.text((tx,y+20),lab,font=f,fill='white',anchor='mm')
    lh=BOT/3
    for k,tx in enumerate(p['lines']):
        f=fit(tx,int(lh*0.56),W-80,B if k==2 else BO);d.text((W/2,TOP+PH+lh*(k+0.5)),tx,font=f,fill=(21,101,192) if k==2 else (20,20,20),anchor='mm')
    im.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
