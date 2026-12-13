# 末路漫画（普通のChatGPT版）：絵の上に見出しの帯、右下に水平の数字カードを重ねる。使い方: python3 band3.py <no> [ページ…]
# 入力 images/raw/NN.jpg（正方形の絵）→ 出力 images/NN.jpg（1080×1080）
import sys,json,re
from PIL import Image,ImageDraw,ImageFont
no=int(sys.argv[1]);D=f'/home/claude/buzz_report/hikaku15/plans/{no}'
PJ=json.load(open(D+'/project.json'));P=PJ['pages'];CL=PJ['counter_label']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';F=lambda s:ImageFont.truetype(B,s,index=0)
val=lambda c:int(re.sub(r'[^0-9]','',c) or 0);V=[val(p['counter']) for p in P]
W=1080;TOP=112;NAVY=(22,40,72);RED=(196,36,56);INK=(30,30,36)
for i in [int(a) for a in sys.argv[2:]] or range(1,len(P)+1):
    p=P[i-1];raw=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB').resize((W,W),Image.LANCZOS)
    im=Image.new('RGB',(W,W),'white');im.paste(raw.crop((0,TOP//2,W,TOP//2+W-TOP)),(0,TOP));d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,TOP),fill=(253,252,250));d.line((0,TOP,W,TOP),fill=NAVY,width=4)
    cx,cy=60,TOP//2;d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=NAVY);d.text((cx,cy),str(i),font=F(36 if i<10 else 32),fill='white',anchor='mm')
    af=F(42);d.text((112,cy),p['age'],font=af,fill=RED,anchor='lm');x=112+af.getlength(p['age'])+22
    d.line((x,cy-26,x,cy+26),fill=(200,200,200),width=3);x+=24
    hs=46;hf=F(hs)
    while hf.getlength(p['title'])>W-x-30: hs-=1;hf=F(hs)
    d.text((x,cy),p['title'],font=hf,fill=INK,anchor='lm')
    v=V[i-1];pv=V[i-2] if i>1 else None;col=RED if (pv is not None and v<pv) else INK
    cw,ch=300,132;x1,y1=W-26,W-26;x0,y0=x1-cw,y1-ch
    d.rounded_rectangle((x0+6,y0+8,x1+6,y1+8),radius=18,fill=(0,0,0))
    sh=Image.new('RGBA',(W,W),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((x0+6,y0+8,x1+6,y1+8),radius=18,fill=(0,0,0,70))
    im2=im.copy();im2.paste(raw.crop((0,TOP//2,W,TOP//2+W-TOP)),(0,TOP));ImageDraw.Draw(im2).rectangle((0,0,W,TOP),fill=(253,252,250))
    im=Image.alpha_composite(im2.convert('RGBA'),sh).convert('RGB');d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,TOP),fill=(253,252,250));d.line((0,TOP,W,TOP),fill=NAVY,width=4)
    d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=NAVY);d.text((cx,cy),str(i),font=F(36 if i<10 else 32),fill='white',anchor='mm')
    d.text((112,cy),p['age'],font=af,fill=RED,anchor='lm');xx=112+af.getlength(p['age'])+22;d.line((xx,cy-26,xx,cy+26),fill=(200,200,200),width=3)
    d.text((x,cy),p['title'],font=hf,fill=INK,anchor='lm')
    d.rounded_rectangle((x0,y0,x1,y1),radius=18,fill='white',outline=NAVY,width=4)
    d.rounded_rectangle((x0,y0,x1,y0+40),radius=18,fill=NAVY);d.rectangle((x0,y0+22,x1,y0+40),fill=NAVY)
    d.text(((x0+x1)/2,y0+21),CL,font=F(24),fill='white',anchor='mm')
    m=re.match(r'(\d+)(.*)',p['counter']);a,b=m.group(1),m.group(2);fa,fb=F(64),F(32);aw,bw=fa.getlength(a),fb.getlength(b);sx=(x0+x1-aw-bw-4)/2;yy=(y0+40+y1)/2+2
    d.text((sx,yy),a,font=fa,fill=col,anchor='lm');d.text((sx+aw+4,yy+10),b,font=fb,fill=col,anchor='lm')
    im.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done',no)
