# No.190 スマホの偏見：raw（横長3:2、左＝上段の写真、右＝下段の写真）→ 1080×1080 上下2段
import sys,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/190';P=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc';F=lambda p,s:ImageFont.truetype(p,s,index=0)
W=1080;H=540;PW=440
def fit(t,p,s,mw):
    while F(p,s).getlength(t)>mw and s>18: s-=1
    return F(p,s)
def cover(im,w,h):
    iw,ih=im.size;r=w/h
    if iw/ih>r: nw=int(ih*r);im=im.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r);im=im.crop((0,(ih-nh)//2,iw,(ih-nh)//2+nh))
    return im.resize((w,h),Image.LANCZOS)
for i in [int(a) for a in sys.argv[1:]] or range(1,21):
    p=P[i-1];raw=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB');rw,rh=raw.size
    out=Image.new('RGB',(W,W),'white');d=ImageDraw.Draw(out)
    for k,(part,box) in enumerate(((p['top'],(0,0,rw//2-6,rh)),(p['bottom'],(rw//2+6,0,rw,rh)))):
        y=k*H;out.paste(cover(raw.crop(box),PW,H),(0,y))
        x=PW+44;hf=fit(part['head'],B,40,W-x-30);d.text((x,y+H//2-92),part['head'],font=hf,fill=(20,20,20),anchor='lm')
        for j,b in enumerate(part['b']): d.text((x+4,y+H//2-20+j*52),'・'+b,font=fit('・'+b,M,30,W-x-34),fill=(40,40,40),anchor='lm')
    d.line((0,H,W,H),fill=(30,30,30),width=3)
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
