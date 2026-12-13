# デザインC（ChatGPT案）：「脳内選考会」。上段＝左に写真・右にプロフィール（身長を特大）。下段＝審査メモ2×2（アリは緑の丸印、他は保留印）。いちばん下に判定のレシート。使い方: python3 compose_c.py <no> [ページ…]
import sys,json,os,re,glob
from PIL import Image,ImageDraw,ImageFont
no=int(sys.argv[1]);D=f'/home/claude/buzz_report/hikaku15/plans/{no}'
pg=json.load(open(D+'/project.json'))['pages']
BR=json.load(open(D+'/breaks.json')) if os.path.exists(D+'/breaks.json') else {}
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc';Rg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
SB=[p for p in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'SerifCJK-Bold' in p][0]
if not os.path.exists(M): M=Rg
F=lambda p,s:ImageFont.truetype(p,s,index=0)
W,H=1080,1350
def cover(im,w,h,top=0.05):
    r=w/h;iw,ih=im.size
    if iw/ih>r: nw=int(ih*r);im=im.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r);t=int((ih-nh)*top);im=im.crop((0,t,iw,t+nh))
    return im.resize((w,h),Image.LANCZOS)
def _k(c):
    if re.match(r'[一-鿿々]',c): return 'K'
    if re.match(r'[゠-ヿー]',c): return 'T'
    if re.match(r'[0-9A-Za-z０-９]',c): return 'N'
    return 'H'
def wrap(t,f,mw):
    if f.getlength(t)<=mw: return [t]
    best=None
    for k in range(2,len(t)-1):
        a,b=t[:k],t[k:]
        if f.getlength(a)>mw or f.getlength(b)>mw or b[0] in '。、！？…）」ーっゃゅょんぁぃぅぇぉ': continue
        sc=abs(f.getlength(a)-f.getlength(b));x,y=_k(a[-1]),_k(b[0])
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
def fit(t,path,size,mw):
    f=F(path,size)
    while f.getlength(t)>mw and size>18: size-=1;f=F(path,size)
    return f
INK=(34,30,26);PAPER=(246,240,228)
for i in [int(a) for a in sys.argv[2:]] or range(1,21):
    p=pg[i-1];male=p['sex']=='男';ari=p.get('ari',3)
    out=Image.new('RGB',(W,H),PAPER);d=ImageDraw.Draw(out)
    # 見出し
    d.text((40,44),'脳内選考会',font=F(SB,38),fill=INK,anchor='lm')
    d.text((40+F(SB,38).getlength('脳内選考会')+18,46),('女性4人が審査中' if male else '男性4人が審査中'),font=F(M,24),fill=(120,110,98),anchor='lm')
    d.text((W-40,44),f'No.{i:02d} / 20',font=F(M,26),fill=(120,110,98),anchor='rm')
    d.line((40,78,W-40,78),fill=INK,width=3)
    # 上段：写真
    px,py,pw,ph=40,100,430,574
    photo=cover(Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB'),pw,ph)
    mask=Image.new('L',(pw,ph),0);ImageDraw.Draw(mask).rounded_rectangle((0,0,pw,ph),radius=20,fill=255)
    d.rounded_rectangle((px+8,py+8,px+pw+8,py+ph+8),radius=20,fill=(214,204,186))
    out.paste(photo,(px,py),mask)
    # 上段：プロフィール
    rx=px+pw+40;rw=W-40-rx
    d.text((rx,py+6),'身長',font=F(M,28),fill=(120,110,98))
    d.text((rx+rw,py+8),'男性' if male else '女性',font=F(B,30),fill=(46,110,220) if male else (226,72,120),anchor='ra')
    hf=F(B,196);hs=str(p['height']);hw=hf.getlength(hs)
    d.text((rx-8,py+24),hs,font=hf,fill=(214,40,48));d.text((rx-8+hw+8,py+150),'cm',font=F(B,64),fill=(214,40,48))
    y=py+262
    tf=fit(p['type'],B,36,rw-36);tw=tf.getlength(p['type'])
    d.rounded_rectangle((rx,y,rx+tw+36,y+58),radius=8,fill=INK);d.text((rx+18,y+29),p['type'],font=tf,fill=(255,224,90),anchor='lm')
    y+=82
    d.text((rx,y),p['name'],font=F(B,50),fill=INK);nw=F(B,50).getlength(p['name']);d.text((rx+nw+14,y+16),f"{p['age']}歳",font=F(M,32),fill=(90,82,72))
    y+=74
    for lab,val in (('職業',p['job']),('年収',p['income'])):
        d.text((rx,y+6),lab,font=F(M,24),fill=(120,110,98));d.text((rx+68,y),val,font=fit(val,B,34,rw-70),fill=INK);y+=52
    d.line((rx,y+4,rx+rw,y+4),fill=(190,180,164),width=2);y+=18
    bf=F(Rg,27)
    for k,l in enumerate(wrap(p['bio'],bf,rw-4)[:2]): d.text((rx,y+k*36),l,font=bf,fill=(70,64,56))
    # 下段：審査メモ 2×2
    my=py+ph+38;d.text((40,my),'審査メモ（送信されません）',font=F(B,28),fill=INK);my+=46
    mw_,mh,gap=(W-80-24)//2,170,22
    for k,v in enumerate(p['voices']):
        x=40+(k%2)*(mw_+24);y=my+(k//2)*(mh+gap);ok=(k==ari)
        col=(226,244,214) if ok else (255,243,176)
        d.rectangle((x+6,y+6,x+mw_+6,y+mh+6),fill=(214,204,186));d.rectangle((x,y,x+mw_,y+mh),fill=col)
        d.rectangle((x,y,x+mw_,y+10),fill=(120,190,110) if ok else (240,206,80))
        vf=F(B,35);tw_=mw_-36-96
        if v in BR:
            lines=BR[v]
            while max(vf.getlength(l) for l in lines)>tw_: vf=F(B,vf.size-1)
        else:
            lines=wrap(v,vf,tw_)
            while len(lines)>2: vf=F(B,vf.size-1);lines=wrap(v,vf,tw_)
        ty=y+10+(mh-10-len(lines)*48)//2
        for j,l in enumerate(lines): d.text((x+22,ty+j*48),l,font=vf,fill=INK)
        # 印
        cx,cy,r=x+mw_-56,y+mh//2+4,42;sc=(40,150,70) if ok else (214,150,20)
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=sc,width=5)
        d.text((cx,cy-2),'アリ' if ok else '保留',font=F(B,30 if ok else 28),fill=sc,anchor='mm')
    # いちばん下：判定のレシート
    ry=my+2*mh+gap+26;rh=H-22-ry
    pts=[(60,ry)];x=60
    while x<W-60: pts+=[(x+12,ry+12),(x+24,ry)];x+=24
    pts+=[(W-60,ry+rh),(60,ry+rh)]
    d.polygon([(q[0]+6,q[1]+6) for q in pts],fill=(214,204,186));d.polygon(pts,fill=(255,255,255))
    d.text((92,ry+rh//2+6),'判定',font=F(SB,30),fill=(120,110,98),anchor='lm')
    d.line((176,ry+30,176,ry+rh-16),fill=(190,180,164),width=2)
    vt=p['verdict'];d.text((200,ry+rh//2+6),vt,font=fit(vt,SB,48,W-60-200-30),fill=INK,anchor='lm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
