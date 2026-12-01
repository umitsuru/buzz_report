import json,sys
from PIL import Image,ImageDraw,ImageFont
NO=int(sys.argv[1]) if len(sys.argv)>1 else 83
D=f'/home/claude/buzz_report/hikaku15/plans/{NO:03d}/'
pages=json.load(open(D+'project.json'))['pages']
import re
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BIG={2,14,20}
FM='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
for p in pages:
    i=p['page'];md=open(D+f'{i:02d}.md').read()
    m=re.search(r'左に「(.*?)」、中央に「(.*?)」',md);when,title=m.group(1),m.group(2)
    if i==1: when=''
    im=Image.open(D+f'images/raw/{i:02d}.jpg').convert('RGB');W,H=im.size
    bh=int(H*0.125)
    d=ImageDraw.Draw(im);d.rectangle([0,0,W,bh],fill=(0,0,0))
    fs=ImageFont.truetype(FM,int(H*0.05),index=0)
    num=f'{i}/20'
    nw=d.textlength(num,font=fs); ww=d.textlength(when,font=fs) if when else 0
    side=max(nw,ww)+int(W*0.03)*2
    size=int(H*0.08)
    while True:
        ft=ImageFont.truetype(FB,size,index=0)
        if d.textlength(title,font=ft)<=W-2*side or size<30: break
        size-=2
    cy=bh//2
    if when and i not in BIG:
        tw=d.textlength(when,font=fs);px=int(W*0.012)
        x0=int(W*0.018);d.rounded_rectangle([x0,cy-int(H*0.04),x0+tw+2*px,cy+int(H*0.04)],radius=int(H*0.015),fill=(255,214,0))
        d.text((x0+px,cy),when,font=fs,fill=(0,0,0),anchor='lm')
    d.text((W-int(W*0.025),cy),num,font=fs,fill='white',anchor='rm')
    if i in BIG:
        fb0=ImageFont.truetype(FB,int(H*0.09),index=0);bx1=int(W*0.02)+int(d.textlength(when,font=fb0)+W*0.12)
        left=bx1+int(W*0.02);right=W-int(nw)-int(W*0.05)
        size=int(H*0.08)
        while True:
            ft=ImageFont.truetype(FB,size,index=0)
            if d.textlength(title,font=ft)<=right-left or size<30: break
            size-=2
        d.text(((left+right)//2,cy),title,font=ft,fill='white',anchor='mm')
    else:
        d.text((W//2,cy),title,font=ft,fill='white',anchor='mm')
    if i in BIG:
        fb=ImageFont.truetype(FB,int(H*0.09),index=0)
        tw=d.textlength(when,font=fb)
        x0,y0=int(W*0.02),int(H*0.015);x1,y1=x0+int(tw+W*0.12),y0+int(H*0.19)
        d.ellipse([x0+6,y0+8,x1+6,y1+8],fill=(0,0,0))
        d.ellipse([x0,y0,x1,y1],fill=(255,214,0),outline=(220,30,30),width=int(H*0.012))
        d.text(((x0+x1)//2,(y0+y1)//2),when,font=fb,fill=(0,0,0),anchor='mm')
    im.save(D+f'images/{i:02d}.jpg',quality=93)
    print(i,when,title,size)
