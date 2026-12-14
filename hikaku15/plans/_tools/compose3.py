# 写真（正方形）＋上の見出し＋下の3行（3行目だけ色）→ 縦長。使い方: compose3.py <no> <H> <色hex> [写真の高さ(>100)] [ページ...]
import sys,json
from PIL import Image,ImageDraw,ImageFont
no=int(sys.argv[1]);H=int(sys.argv[2]);C='#'+sys.argv[3].lstrip('#')
D=f'/home/claude/buzz_report/hikaku15/plans/{no}';P=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';BO='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda s,f=B:ImageFont.truetype(f,s,index=0)
W=1080;PH=int(sys.argv[4]) if len(sys.argv)>4 and int(sys.argv[4])>100 else W;extra=H-PH;top=round(extra*0.42);bot=extra-top
def fit(t,size,maxw,font=B):
    while F(size,font).getlength(t)>maxw: size-=2
    return F(size,font)
for i in [int(a) for a in sys.argv[4:] if int(a)<=100] or range(1,21):
    p=P[i-1];ph=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB')
    w,h=ph.size;s=min(w,h);ph=ph.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((W,W),Image.LANCZOS);c=(W-PH)//3;ph=ph.crop((0,c,W,c+PH))
    im=Image.new('RGB',(W,H),'white');im.paste(ph,(0,top));d=ImageDraw.Draw(im)
    r=top*0.26;cx,cy=34+r,top/2;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(20,32,70));d.text((cx,cy),str(i),font=F(int(r*1.1)),fill='white',anchor='mm')
    f=fit(p['head'],int(top*0.56),W-2*(cx+r+20));d.text((W/2,top/2+2),p['head'],font=f,fill=(15,15,15),anchor='mm')
    lh=bot/3
    for k,t in enumerate(p['lines']):
        f=fit(t,int(lh*0.56),W-80,B if k==2 else BO);d.text((W/2,top+PH+lh*(k+0.5)),t,font=f,fill=C if k==2 else (20,20,20),anchor='mm')
    im.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
