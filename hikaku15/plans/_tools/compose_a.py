# デザインA（Claude案）：左にプロフィールカード、右に心の声4つ、下に判定の帯。使い方: python3 compose_a.py <no> [ページ…]
import sys,json,os
from PIL import Image,ImageDraw,ImageFont
no=int(sys.argv[1]);D=f'/home/claude/buzz_report/hikaku15/plans/{no}'
pg=json.load(open(D+'/project.json'))['pages']
BR=json.load(open(D+'/breaks.json')) if os.path.exists(D+'/breaks.json') else {}
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc';Rg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
if not os.path.exists(M): M=Rg
F=lambda p,s:ImageFont.truetype(p,s,index=0)
W,H=1080,1350
def cover(im,w,h,top=0.12):
    r=w/h;iw,ih=im.size
    if iw/ih>r: nw=int(ih*r);im=im.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r);t=int((ih-nh)*top);im=im.crop((0,t,iw,t+nh))
    return im.resize((w,h),Image.LANCZOS)
import re
def _k(c):
    if re.match(r'[\u4e00-\u9fff々]',c): return 'K'
    if re.match(r'[\u30a0-\u30ffー]',c): return 'T'
    if re.match(r'[0-9A-Za-z０-９]',c): return 'N'
    return 'H'
def wrap(t,f,mw):
    if f.getlength(t)<=mw: return [t]
    best=None
    for k in range(2,len(t)-1):
        a,b=t[:k],t[k:]
        if f.getlength(a)>mw or f.getlength(b)>mw or b[0] in '。、！？…）」ーっゃゅょんぁぃぅぇぉ': continue
        sc=abs(f.getlength(a)-f.getlength(b))
        x,y=_k(a[-1]),_k(b[0])
        if a[-1] in '、。！？…': sc-=mw*0.6
        elif a[-1] in 'はがをにでともへ' and y!='H': sc-=mw*0.3
        elif x==y and x in 'KTN': sc+=mw*0.8
        elif x=='N' and y=='K': sc+=mw*0.5
        elif x=='K' and y=='H': sc+=mw*0.35
        elif x=='H' and y=='H': sc+=mw*0.2
        if best is None or sc<best[0]: best=(sc,[a,b])
    if best: return best[1]
    out=[];cur=''
    for ch in t:
        if f.getlength(cur+ch)>mw and cur: out.append(cur);cur=ch
        else: cur+=ch
    return out+[cur]
def rr(d,box,r,**k): d.rounded_rectangle(box,radius=r,**k)
for i in [int(a) for a in sys.argv[2:]] or range(1,21):
    p=pg[i-1];male=p['sex']=='男'
    acc=(46,110,220) if male else (226,72,120)      # 主役の色
    vc=(226,72,120) if male else (46,110,220)       # 声を出す側の色
    bg=(244,246,250) if male else (252,244,246)
    out=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(out)
    # 上の見出し
    d.rectangle((0,0,W,86),fill=(24,26,32))
    d.text((36,43),f"{'男' if male else '女'} {p['height']}cm",font=F(B,46),fill=(255,255,255),anchor='lm')
    tw=F(B,46).getlength(f"{'男' if male else '女'} {p['height']}cm")
    d.text((36+tw+22,45),p['type'],font=F(B,34),fill=(255,214,70),anchor='lm')
    d.text((W-36,43),f'{i}/20',font=F(M,28),fill=(190,195,205),anchor='rm')
    # 左：プロフィールカード
    cx,cy,cw=30,112,560;ph=700
    rr(d,(cx,cy,cx+cw,cy+ph+262),26,fill=(255,255,255),outline=(215,220,228),width=2)
    photo=cover(Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB'),cw-24,ph)
    mask=Image.new('L',photo.size,0);ImageDraw.Draw(mask).rounded_rectangle((0,0,photo.width,photo.height),radius=18,fill=255)
    out.paste(photo,(cx+12,cy+12),mask)
    y=cy+ph+30
    d.text((cx+28,y),f"{p['name']}",font=F(B,44),fill=(25,27,33));nw=F(B,44).getlength(p['name'])
    d.text((cx+28+nw+12,y+12),f"{p['age']}歳",font=F(M,30),fill=(90,96,108))
    # 身長（赤い丸）
    hs=f"{p['height']}cm";hf=F(B,48);hw=hf.getlength(hs);hx=cx+cw-34-hw
    d.ellipse((hx-22,y-12,hx+hw+22,y+66),outline=(230,40,50),width=5)
    d.text((hx,y-2),hs,font=hf,fill=(230,40,50))
    y+=78
    d.text((cx+28,y),p['job'],font=F(M,30),fill=(60,64,74))
    y+=46
    d.text((cx+28,y),'年収',font=F(M,26),fill=(120,126,138));d.text((cx+28+62,y-6),p['income'],font=F(B,36),fill=(25,27,33))
    y+=52
    bf=F(Rg,25)
    for k,l in enumerate(wrap('「'+p['bio']+'」',bf,cw-56)[:2]): d.text((cx+28,y+k*32),l,font=bf,fill=(90,96,108))
    # 右：心の声
    vx=cx+cw+24;vw=W-vx-30
    d.text((vx+4,cy+6),('女性たち' if male else '男性たち')+'の心の声',font=F(B,32),fill=vc)
    vf=F(B,39);y=cy+66
    for k,v in enumerate(p['voices']):
        vf=F(B,39)
        if v in BR:
            lines=BR[v]
            while max(vf.getlength(l) for l in lines)>vw-44: vf=F(B,vf.size-1)
        else: lines=wrap(v,vf,vw-44)
        bh=64+len(lines)*54
        rr(d,(vx,y,vx+vw,y+bh),22,fill=(255,255,255),outline=vc,width=3)
        # しっぽ（左のカードへ）
        d.polygon([(vx+2,y+34),(vx-20,y+48),(vx+2,y+60)],fill=(255,255,255));d.line([(vx+2,y+34),(vx-20,y+48),(vx+2,y+60)],fill=vc,width=3)
        for j,l in enumerate(lines): d.text((vx+22,y+28+j*54),l,font=vf,fill=(25,27,33))
        y+=bh+30
    # 下：判定の帯
    by=cy+ph+262+24
    rr(d,(30,by,W-30,H-28),24,fill=(24,26,32))
    d.text((60,by+34),'判定',font=F(B,28),fill=(255,214,70))
    jf=F(B,50)
    while jf.getlength(p['verdict'])>W-120: jf=F(B,jf.size-2)
    d.text((60,by+70),p['verdict'],font=jf,fill=(255,255,255))
    if p.get('rate'):
        mx,my,mw=60,H-28-58,W-120-210
        d.text((mx,my-2),'いいね率',font=F(M,24),fill=(190,195,205))
        rr(d,(mx+112,my+4,mx+112+mw-112,my+26),11,fill=(70,74,86))
        rr(d,(mx+112,my+4,mx+112+int((mw-112)*p['rate']/100),my+26),11,fill=vc)
        d.text((W-60,my+14),f"{p['rate']}%",font=F(B,40),fill=(255,255,255),anchor='rm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
