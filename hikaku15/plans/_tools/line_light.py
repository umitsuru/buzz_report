# 明るい水色のLINE画面（4:5・文字だけ）を描く。 python3 line_light.py N   原稿は new/N/raw.txt
import sys,os
from PIL import Image,ImageDraw,ImageFont
S=2;W,H=1536*S,1920*S
def F(z,w='Regular'):return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',int(z*S))
BG=(148,172,214);GR=(141,226,120);WH=(255,255,255);SUB=(74,92,128);T=F(60);TM=F(30);DF=F(33)
LH=78;PAD=26
def pages(n):
    P=[]
    for l in open(f'/home/claude/buzz_report/hikaku15/plans/{n}/raw.txt').read().strip().split('\n'):
        l=l.rstrip()
        if not l:continue
        if l[0]=='#':P.append((l[1:].strip(),[]));continue
        k,r=l.split(' ',1)
        if k in 'DN':P[-1][1].append((k,'',r));continue
        t,x=r.split(' ',1);P[-1][1].append((k,t,x))
    return P
def icon():
    s=130*S;i=Image.new('RGB',(s*2,s*2),(60,48,44));e=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
    g=Image.new('RGBA',(136,128),(0,0,0,0));ImageDraw.Draw(g).text((0,0),'🍺',font=e,embedded_color=True);g=g.crop(g.getbbox());q=s*2*.56/max(g.size);g=g.resize((int(g.width*q),int(g.height*q)),Image.LANCZOS)
    i.paste(g,(s-g.width//2,s-g.height//2),g);return i
def phone(sz,col):
    q=Image.new('L',(320,320),0);d=ImageDraw.Draw(q);d.arc((32,-224,544,288),95,175,fill=255,width=68);d.ellipse((24,16,120,120),fill=255);d.ellipse((200,200,304,296),fill=255)
    q=q.resize((sz,sz),Image.LANCZOS);c=Image.new('RGBA',(sz,sz),col+(255,));c.putalpha(q);return c
IC=icon()
def draw(L,trim=False):
    H=1920*S;im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    def run(y,go):
        prev=None
        for j,(k,t,x) in enumerate(L):
            if k in 'DN':
                if j:y+=24*S
                w=DF.getlength(x)+56*S
                if go:d.rounded_rectangle((W/2-w/2,y,W/2+w/2,y+56*S),28*S,fill=(112,134,178));d.text((W/2,y+28*S),x,font=DF,fill='white',anchor='mm')
                y+=56*S+24*S;prev=None;continue
            side='L' if k=='H' else 'R';first=side!=prev
            if prev is not None:y+=(28 if first else 12)*S
            call=x[0]=='☎';ls=x.split('|')
            if call:
                miss='不在' in x;a=x[1:].replace('音声通話','').strip();bw=(T.getlength('不在着信')+150*S);bh=(112 if miss else 150)*S
            else:bw=max(T.getlength(l) for l in ls)+80*S;bh=(PAD*2+LH*len(ls)-LH+60)*S
            x1=1494*S if side=='R' else 190*S+bw;x0=x1-bw;c=GR if side=='R' else WH
            if go:
                if first:
                    if side=='R':d.polygon([(x1-56*S,y+1*S),(x1+16*S,y-6*S),(x1-2*S,y+34*S),(x1-30*S,y+54*S)],fill=c)
                    else:d.polygon([(x0+56*S,y+1*S),(x0-16*S,y-6*S),(x0+2*S,y+34*S),(x0+30*S,y+54*S)],fill=c)
                d.rounded_rectangle((x0,y,x1,y+bh),min(52*S,bh/2),fill=c)
                if call:
                    p=phone(56*S,(214,58,58) if miss else (60,60,60));im.paste(p,(int(x0+38*S),int(y+bh/2-28*S)),p)
                    if miss:d.text((x0+112*S,y+bh/2),'不在着信',font=T,fill=(17,17,17),anchor='lm')
                    else:d.text((x0+112*S,y+52*S),'音声通話',font=T,fill=(17,17,17),anchor='lm');d.text((x0+112*S,y+112*S),a,font=F(38),fill=(80,100,80) if side=='R' else (110,110,110),anchor='lm')
                else:
                    for i,l in enumerate(ls):d.text((x0+40*S,y+(PAD+30+i*LH)*S),l,font=T,fill=(17,17,17),anchor='lm')
                if side=='R':
                    d.text((x0-16*S,y+bh-18*S),t,font=TM,fill=SUB,anchor='rm')
                    if k=='W':d.text((x0-16*S,y+bh-54*S),'既読',font=TM,fill=SUB,anchor='rm')
                else:
                    d.text((x1+16*S,y+bh-18*S),t,font=TM,fill=SUB,anchor='lm')
                    if first:
                        z=120*S;m=Image.new('L',(z,z),0);ImageDraw.Draw(m).ellipse((0,0,z-1,z-1),fill=255);im.paste(IC.resize((z,z),Image.LANCZOS),(36*S,int(y-6*S)),m)
            if bw>1050*S:print('幅',x,bw/S)
            y+=bh;prev=side
        return y
    h=run(0,False)
    if h>H-60*S:print('高さ',L[0],h/S)
    if trim:  # 上下の余白を切って、メッセージのすぐ外まで
        H=h+2*36*S;im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    run((H-h)//2,True);return im.resize((1536,H//S),Image.LANCZOS)
if __name__=='__main__':
    n=sys.argv[1];o=f'/home/claude/work/x{n}';os.makedirs(o,exist_ok=True)
    for k,(t,L) in enumerate(pages(n),1):draw(L,k>1).save(f'{o}/{k:02d}.jpg',quality=93,subsampling=0)
    print(k)
