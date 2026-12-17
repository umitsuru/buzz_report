# No.242：縦書きをやめ、絵を大きく・横書き2行に組み直す（4:5）。元画像は images/old_v1
import re,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
B='/home/claude/buzz_report/hikaku15/plans/242/';FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';FD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
W,H=1080,1350
for n in range(1,21):
    md=open(B+f'{n:02d}.md').read()
    head=re.search(r'見出し札：「(.+?)」',md).group(1)
    cols=re.findall(r'\d列目 `(.+?)`',md.split('列の分け方')[1].split('\n')[0])
    src=cv2.imread(B+f'images/old_v1/{n:02d}.jpg');hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV)
    reg=np.zeros(src.shape[:2],bool);reg[150:1330,:]=True
    sat=(hsv[...,1]>70)&(hsv[...,2]>60)&reg
    colsum=sat.sum(0);xs=np.where(colsum>3)[0]
    g=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY);nw=(g<235)&reg
    cs=nw.sum(0);x=int(xs.max());gap=0
    while x<1079 and gap<8:
        x+=1;gap=gap+1 if cs[x]==0 else 0
    nw[:,x-gap+1:]=False
    ys,xx=np.where(nw);x0,x1,y0,y1=xx.min(),xx.max(),ys.min(),ys.max()
    crop=Image.fromarray(cv2.cvtColor(src[max(y0-6,0):y1+7,max(x0-6,0):x1+7],cv2.COLOR_BGR2RGB))
    out=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(out)
    d.rounded_rectangle((40,30,W-40,122),22,fill=(24,24,24))
    d.text((W/2,74),head,font=ImageFont.truetype(FB,52,index=0),fill='white',anchor='mm')
    size=104
    while max(ImageFont.truetype(FB,size,index=0).getlength(t) for t in cols)>W-90: size-=2
    F=ImageFont.truetype(FB,size,index=0);lh=int(size*1.28);th=lh*len(cols)
    ty=H-56-th
    ax0,ay0,ax1,ay1=40,150,W-40,ty-26
    s=min((ax1-ax0)/crop.width,(ay1-ay0)/crop.height,1.75)
    c2=crop.resize((int(crop.width*s),int(crop.height*s)),Image.LANCZOS)
    out.paste(c2,(int((W-c2.width)/2),int(ay0+(ay1-ay0-c2.height)/2)))
    for i,t in enumerate(cols): d.text((W/2,ty+lh*i+lh/2),t,font=F,fill=(15,15,15),anchor='mm')
    d.text((W-30,H-22),f'{n}/20',font=ImageFont.truetype(FD,24,index=0),fill=(150,150,150),anchor='rm')
    out.save(B+f'images/{n:02d}.jpg',quality=94);print(n,cols,round(s,2),size)
