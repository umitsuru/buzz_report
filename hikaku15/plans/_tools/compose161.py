# No.161 写真（images/raw/NN.jpg＝正方形の中に上下2枚）に見出しと文を重ねる。使い方: python3 compose161.py [ページ番号…]
import sys,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/161'
pg=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
W,H=1080,1350;PW,PH=1010,470
def fit(im):
    w,h=im.size;r=PW/PH
    if w/h>r: nw=int(h*r);im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/r);t=(h-nh)//2;im=im.crop((0,t,w,t+nh))
    return im.resize((PW,PH),Image.LANCZOS)
for i in [int(a) for a in sys.argv[1:]] or range(1,len(pg)+1):
    p=pg[i-1];raw=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB');w,h=raw.size
    top=fit(raw.crop((0,0,w,h//2-2)));bot=fit(raw.crop((0,h//2+2,w,h)))
    out=Image.new('RGB',(W,H),(250,247,242));d=ImageDraw.Draw(out)
    fs=58
    while ImageFont.truetype(B,fs,index=0).getlength(p['title'])>620: fs-=2
    f=ImageFont.truetype(B,fs,index=0);tw=f.getlength(p['title'])
    d.text((W/2,62),p['title'],font=f,fill=(20,20,20),anchor='mm')
    d.line((35,62,W/2-tw/2-30,62),fill=(40,40,40),width=2);d.line((W/2+tw/2+30,62,W-35,62),fill=(40,40,40),width=2)
    fl=ImageFont.truetype(B,38,index=0);fsb=ImageFont.truetype(M,28,index=0)
    y=115;out.paste(top,(35,y));d.text((W/2,y+PH+38),'本人が思ってる自分',font=fl,fill=(20,20,20),anchor='mm');d.text((W/2,y+PH+84),p['self'],font=fsb,fill=(50,50,50),anchor='mm')
    d.line((35,y+PH+115,W-35,y+PH+115),fill=(60,60,60),width=2)
    y2=y+PH+130;out.paste(bot,(35,y2));d.text((W/2,y2+PH+38),'周りから見たあなた',font=fl,fill=(20,20,20),anchor='mm');d.text((W/2,y2+PH+84),p['others'],font=fsb,fill=(50,50,50),anchor='mm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
