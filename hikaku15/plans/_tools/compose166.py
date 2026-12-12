# No.166 写真（images/raw/NN.jpg＝正方形の中に上下2枚）に見出しと文を重ねる。使い方: python3 compose166.py [ページ番号…]
import sys,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/166'
pg=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
W,H=1080,1350;PW,PH=1010,470
def fit(im,b=0.5):
    w,h=im.size;r=PW/PH
    if w/h>r: nw=int(h*r);im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/r);t=int((h-nh)*b);im=im.crop((0,t,w,t+nh))
    return im.resize((PW,PH),Image.LANCZOS)
for i in [int(a) for a in sys.argv[1:]] or range(1,len(pg)+1):
    p=pg[i-1];raw=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB');w,h=raw.size
    a=np.asarray(raw.convert('L').resize((200,h)),float);dy=np.abs(a[1:]-a[:-1]).mean(1)
    lo,hi=int(h*.38),int(h*.72);cut=lo+int(dy[lo:hi].argmax())+1   # 上下の写真の境目をさがす
    top=fit(raw.crop((0,0,w,cut-3)),0.04);bot=fit(raw.crop((0,cut+3,w,h)));print(i,round(cut/h,3))
    out=Image.new('RGB',(W,H),(250,247,242));d=ImageDraw.Draw(out)
    fs=58
    while ImageFont.truetype(B,fs,index=0).getlength(p['title'])>620: fs-=2
    f=ImageFont.truetype(B,fs,index=0);tw=f.getlength(p['title'])
    d.text((W/2,62),p['title'],font=f,fill=(20,20,20),anchor='mm')
    d.line((35,62,W/2-tw/2-30,62),fill=(40,40,40),width=2);d.line((W/2+tw/2+30,62,W-35,62),fill=(40,40,40),width=2)
    fl=ImageFont.truetype(B,38,index=0)
    def sf(t):
        z=28
        while ImageFont.truetype(M,z,index=0).getlength(t)>990: z-=1
        return ImageFont.truetype(M,z,index=0)
    y=115;out.paste(top,(35,y));d.text((W/2,y+PH+38),'本人が思ってる自分',font=fl,fill=(20,20,20),anchor='mm');d.text((W/2,y+PH+84),p['self'],font=sf(p['self']),fill=(50,50,50),anchor='mm')
    d.line((35,y+PH+115,W-35,y+PH+115),fill=(60,60,60),width=2)
    y2=y+PH+130;out.paste(bot,(35,y2));d.text((W/2,y2+PH+38),'周りから見たあなた',font=fl,fill=(20,20,20),anchor='mm');d.text((W/2,y2+PH+84),p['others'],font=sf(p['others']),fill=(50,50,50),anchor='mm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
