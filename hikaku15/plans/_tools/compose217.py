# No.217 国別の夫婦：raw（横長3:2）→ 1620×1080 に国旗・国名・ページ番号を重ねる
import sys,json,io,cairosvg
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/217';P=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';F=lambda s:ImageFont.truetype(B,s,index=0)
FL='/home/claude/work/flags/node_modules/flag-icons/flags/4x3/'
W,H=1080,1080
for i in [int(a) for a in sys.argv[1:]] or range(1,21):
    p=P[i-1];im=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB')
    w,h=im.size;t=W/H
    if w/h>t: nw=int(h*t);im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/t);im=im.crop((0,0,w,nh))
    im=im.resize((W,H),Image.LANCZOS).convert('RGBA');d=ImageDraw.Draw(im)
    fl=Image.open(io.BytesIO(cairosvg.svg2png(url=FL+p['cc']+'.svg',output_width=100,output_height=75))).convert('RGBA')
    x,y=40,34;d.rectangle((x-2,y-2,x+101,y+76),outline=(120,120,120,255),width=2);im.alpha_composite(fl,(x,y))
    d.text((x+124,y+38),p['name'],font=F(60),fill=(20,20,20),anchor='lm',stroke_width=6,stroke_fill='white')
    d.text((W-36,40),f'{i}/20',font=F(34),fill=(90,90,90),anchor='rt',stroke_width=4,stroke_fill='white')
    for tx,lab in ((W*0.25,'正面'),(W*0.75,'横')):
        f=F(34);tw=f.getlength(lab);d.rounded_rectangle((tx-tw/2-22,H-70,tx+tw/2+22,H-18),radius=26,fill=(0,0,0,150));d.text((tx,H-44),lab,font=f,fill='white',anchor='mm')
    im.convert('RGB').save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
