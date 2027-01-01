# 文字だけLINEの1枚目（4:5）。絵文字の図・灰色の知らせ（グループ名の変更）にも対応。 （使い方は下）
import sys,re
from PIL import Image,ImageDraw,ImageFont
S=2;W,H=1536*S,1920*S
def F(z,w='Regular'):return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',int(z*S))
BG=(148,172,214);GR=(141,226,120);WH=(255,255,255);SUB=(74,92,128);DK=(112,134,178)
T=F(60);TM=F(30);DF=F(33);NF=F(54,'Medium')
EF=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
EM=re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]')
SQ={'🟦':(66,133,244),'🟥':(229,57,53),'🟨':(251,200,40),'🟩':(67,160,71),'⬜':(240,240,240)}
def emo(c,s):
    s=int(s)
    if c in SQ:
        i=Image.new('RGBA',(s,s),(0,0,0,0));ImageDraw.Draw(i).rounded_rectangle((s*.04,s*.04,s*.96,s*.96),s*.14,fill=SQ[c]);return i
    g=Image.new('RGBA',(136,128),(0,0,0,0));ImageDraw.Draw(g).text((0,0),c,font=EF,embedded_color=True);g=g.crop(g.getbbox());q=s/max(g.size);return g.resize((int(g.width*q),int(g.height*q)),Image.LANCZOS)
def grid(l):return len(l)>=4 and all(c in SQ for c in l)
def es(l):return (112 if grid(l) else 66)*S
def lw(l):return sum(es(l) if EM.match(c) else T.getlength(c) for c in l)
def lh(l):return (112 if grid(l) else 78)*S
def put(im,d,x,cy,l):
    for c in l:
        if EM.match(c):
            e=emo(c,es(l)*.98 if grid(l) else 60*S);im.paste(e,(int(x+(es(l)-e.width)/2),int(cy-e.height/2)),e);x+=es(l)
        else:d.text((x,cy),c,font=T,fill=(17,17,17),anchor='lm');x+=T.getlength(c)
def icon(ic,z):
    # アイコンは、絵文字か、画像ファイル（.jpg .png。まん中を正方形に切って丸くする）
    if ic.lower().endswith(('.jpg','.png')):
        p=Image.open(ic).convert('RGB');w=min(p.size);l,t=(p.width-w)//2,(p.height-w)//2
        return p.crop((l,t,l+w,t+w)).resize((z,z),Image.LANCZOS)
    q=Image.new('RGB',(z,z),(255,244,222));e=emo(ic,z*.62);q.paste(e,((z-e.width)//2,(z-e.height)//2),e);return q
def main(ic,lines,out,full):
    L=[]
    for l in lines:
        k,r=l.split(' ',1)
        if k in 'DN':L.append((k,'',r))
        else:t,x=r.split(' ',1);L.append((k,t,x))
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    def run(y,go,sp):
        prev=None
        for j,(k,t,x) in enumerate(L):
            ls=x.split('|')
            if k in 'DN':
                f=DF if k=='D' else NF;h=(56 if k=='D' else 32+72*len(ls))*S
                if j:y+=(20+sp)*S
                w=max(f.getlength(l) for l in ls)+(56 if k=='D' else 88)*S
                if go:
                    d.rounded_rectangle((W/2-w/2,y,W/2+w/2,y+h),(28 if k=='D' else 44)*S,fill=DK)
                    for i,l in enumerate(ls):d.text((W/2,y+h/2+(i-(len(ls)-1)/2)*72*S),l,font=f,fill='white',anchor='mm')
                y+=h;prev=None;continue
            side='L' if k=='H' else 'R';first=side!=prev
            if j:y+=((28 if first else 12)+sp)*S
            bw=max(map(lw,ls))+80*S;bh=sum(map(lh,ls))+34*S
            x1=1494*S if side=='R' else 190*S+bw;x0=x1-bw;c=GR if side=='R' else WH
            if go:
                if first:
                    if side=='R':d.polygon([(x1-56*S,y+1*S),(x1+16*S,y-6*S),(x1-2*S,y+34*S),(x1-30*S,y+54*S)],fill=c)
                    else:d.polygon([(x0+56*S,y+1*S),(x0-16*S,y-6*S),(x0+2*S,y+34*S),(x0+30*S,y+54*S)],fill=c)
                    if side=='L':
                        z=120*S;q=icon(ic,z)
                        m=Image.new('L',(z,z),0);ImageDraw.Draw(m).ellipse((0,0,z-1,z-1),fill=255);im.paste(q,(36*S,int(y-6*S)),m)
                d.rounded_rectangle((x0,y,x1,y+bh),min(52*S,bh/2),fill=c);cy=y+17*S
                for l in ls:put(im,d,x0+40*S,cy+lh(l)/2,l);cy+=lh(l)
                if side=='R':
                    d.text((x0-16*S,y+bh-18*S),t,font=TM,fill=SUB,anchor='rm')
                    if k=='W':d.text((x0-16*S,y+bh-54*S),'既読',font=TM,fill=SUB,anchor='rm')
                else:d.text((x1+16*S,y+bh-18*S),t,font=TM,fill=SUB,anchor='lm')
            y+=bh;prev=side
        return y
    h=run(0,False,0)
    if full:
        sp=max(-6,min(26,((H-150*S-h)/S)/max(1,len(L)-1)));h=run(0,False,sp);hh=H
    else:
        sp=14;h=run(0,False,sp);hh=int(h+150*S)
        im=Image.new('RGB',(W,hh),BG);d=ImageDraw.Draw(im)
    run((hh-h)/2,True,sp);im.resize((1536,hh//S),Image.LANCZOS).save(out,quality=95);print(out,hh//S)
# python3 line_hook.py 原稿.txt アイコン絵文字 出力フォルダ [4:5にするページ 例 1,20]  ほかのページは高さを中身に合わせる
import os
src,ic,od=sys.argv[1:4];fl=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '1').split(',')];P=[]
for l in open(src).read().strip().split('\n'):
    if l.startswith('#'):P.append([])
    elif l.strip():P[-1].append(l.rstrip())
os.makedirs(od,exist_ok=True)
for i,x in enumerate(P,1):main(ic,x,f'{od}/{i:02d}.jpg',i in fl)
