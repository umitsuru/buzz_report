"""左上の語りの札（白い四角・明朝・1〜2行）と右上の番号を入れる（No.525・524。文は project.json の tags、「／」で改行）。
使い方: python3 _tools/fuda525.py 525 20 1,2,3  （images/raw/ → images/。rawがなければ今のimagesを原画としてコピー）"""
import sys,json,os,shutil
from PIL import Image,ImageDraw,ImageFont
n,N,ps=sys.argv[1],int(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')]
S='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
tags=json.load(open(f'{n}/project.json'))['tags'];os.makedirs(f'{n}/images/raw',exist_ok=True)
for p in ps:
    r=f'{n}/images/raw/{p:02d}.jpg';o=f'{n}/images/{p:02d}.jpg'
    if not os.path.exists(r):shutil.copy(o,r)
    im=Image.open(r).convert('RGB');W,H=im.size;d=ImageDraw.Draw(im);k=W/1200
    L=tags[p-1].split('／') if tags[p-1] else []
    if L:
        F=ImageFont.truetype(S,int((50 if p==1 else 38)*k));lh=int(F.size*1.3);w=max(F.getlength(x) for x in L)+36*k;h=lh*len(L)+18*k
        d.rectangle((10,10,10+w,10+h),fill='white',outline='black',width=3)
        for i,x in enumerate(L):d.text((10+18*k,10+9*k+lh*(i+.5)),x,font=F,fill='black',anchor='lm')
    f=ImageFont.truetype(S,int(28*k));t=f'{p}/{N}';w=f.getlength(t)+24*k
    d.rectangle((W-10-w,10,W-10,10+42*k),fill='white',outline='black',width=3);d.text((W-10-w/2,10+21*k),t,font=f,fill='black',anchor='mm')
    im.save(o,quality=94)
