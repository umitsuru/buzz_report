import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/236'
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';FM='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
P=json.load(open(D+'/project.json'))['pages'];rep=[]
for pg in P:
    i=pg['page'];im=Image.open(f'{D}/images/old_v1/{i:02d}.jpg').convert('RGB')
    a=np.array(im.convert('L'))
    body=a[135:]<235;xs=np.where(body.sum(0)>0)[0]
    top=np.where((a[:, 400:1040]<235).sum(1)>0)[0]
    # 写真の上端：見出しの下で最初に中央が白でなくなる行
    nz=(a<235).sum(1)>0;y=0
    while not nz[y]: y+=1
    while nz[y]: y+=1
    pt=y+3
    if i==5: pt=121
    x0=180
    if xs.min()<x0+12 or xs.max()>x0+1080-12: x0=int(min(max((xs.min()+xs.max())//2-540,0),360))
    out=im.crop((x0,0,x0+1080,1080));d=ImageDraw.Draw(out)
    bg=tuple(int(v) for v in np.array(im)[2:10,2:10].reshape(-1,3).mean(0))
    d.rectangle((0,0,1080,min(pt-2,136)),fill=bg)
    t=pg['title'];size=60
    while ImageFont.truetype(FB,size).getlength(t)>1040: size-=1
    d.text((540,78),t,font=ImageFont.truetype(FB,size),fill=(10,10,10),anchor='mm')
    d.text((1064,8),f'{i}/20',font=ImageFont.truetype(FM,28),fill=(10,10,10),anchor='ra')
    out.save(f'{D}/images/{i:02d}.jpg',quality=94);rep.append((i,x0,int(xs.min()),int(xs.max()),pt,size))
print(rep)
