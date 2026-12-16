import re,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/114';FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
pages=sys.argv[1:] or [f'{i:02d}' for i in range(1,21)]
for n in pages:
    t=open(f'{D}/{n}.md').read()
    m=re.search(r'解説(?:を1行。)?「([^「」]*)」',t) if n=='01' else re.search(r'下の解説「([^」]*)」',t)
    txt=m.group(1)
    im=Image.open(f'{D}/images/old_v2/{n}.jpg').convert('RGB');W,H=im.size;a=np.array(im.convert('L'))
    edge=np.concatenate([a[:,:25],a[:,-25:]],1)
    y=H-1
    while y>H*0.7 and edge[y].mean()<55: y-=1
    top=y+1
    d=ImageDraw.Draw(im);d.rectangle((0,top,W,H),fill=(20,20,20))
    s=46
    while ImageFont.truetype(FB,s).getlength(txt)>W*0.92: s-=1
    d.text((W/2,(top+H)/2),txt,font=ImageFont.truetype(FB,s),fill='white',anchor='mm')
    im.save(f'{D}/images/{n}.jpg',quality=94);print(n,top,s,txt)
