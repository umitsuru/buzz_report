# 末路漫画（No.187・188）の下の帯を、遊び心のあるレイアウトに描き直す。使い方: python3 band2.py <no> [ページ…]
# 左：話者の丸アイコン＋ふきだし。右：少しかたむけた数字カード（前ページとの差の矢印＋これまでの推移の折れ線つき）
import sys,json,os,shutil,re
from PIL import Image,ImageDraw,ImageFont
no=int(sys.argv[1]);D=f'/home/claude/buzz_report/hikaku15/plans/{no}'
PJ=json.load(open(D+'/project.json'));P=PJ['pages'];CL=PJ['counter_label']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';Bd='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda p,s:ImageFont.truetype(p,s,index=0)
TH={187:dict(bg=(250,236,228),dot=(243,214,205),acc=(190,60,90),card=(255,253,248),tab='封筒',up=(30,130,90),down=(200,40,60),ink=(60,30,40),line=(220,120,140)),
    188:dict(bg=(228,238,246),dot=(205,222,236),acc=(28,92,150),card=(255,255,255),tab='通帳',up=(30,130,90),down=(200,40,60),ink=(24,36,60),line=(90,150,200))}[no]
SRC=D+'/images/'+('old_v1' if no==187 else 'old_v2');os.makedirs(SRC,exist_ok=True)  # 帯を描き直す前の画像
val=lambda c:int(re.sub(r'[^0-9]','',c) or 0)
V=[val(p['counter']) for p in P];Y0=886;W=1080;H=1080
AVC=[(232,120,110),(96,150,220),(120,180,130),(180,120,200),(230,170,80),(110,190,190)]
def fit(t,path,size,mw):
    f=F(path,size)
    while f.getlength(t)>mw and size>18: size-=1;f=F(path,size)
    return f
for i in [int(a) for a in sys.argv[2:]] or range(1,len(P)+1):
    p=P[i-1];src=f'{SRC}/{i:02d}.jpg'
    if not os.path.exists(src): shutil.copy(f'{D}/images/{i:02d}.jpg',src)   # 元の画像（絵の部分）を残す
    im=Image.open(src).convert('RGB');d=ImageDraw.Draw(im)
    d.rectangle((0,Y0,W,H),fill=TH['bg'])
    for yy in range(Y0+14,H,26):
        for xx in range(14+(13 if (yy//26)%2 else 0),W,26): d.ellipse((xx-3,yy-3,xx+3,yy+3),fill=TH['dot'])
    d.rectangle((0,Y0,W,Y0+5),fill=TH['ink'])
    # 左：丸アイコン＋名前＋ふきだし
    who=p['who'];ac=AVC[sum(map(ord,who))%len(AVC)];cx,cy=78,Y0+92
    d.ellipse((cx-52,cy-52,cx+52,cy+52),fill=ac,outline=TH['ink'],width=4)
    d.ellipse((cx-17,cy-30,cx+17,cy+4),fill=(255,255,255));d.pieslice((cx-36,cy+2,cx+36,cy+74),180,360,fill=(255,255,255))
    nf=fit(who,B,26,230);nw=nf.getlength(who)
    d.rounded_rectangle((cx-nw/2-14,cy+40,cx+nw/2+14,cy+82),radius=21,fill=TH['ink']);d.text((cx,cy+60),who,font=nf,fill=(255,255,255),anchor='mm')
    bx0,bx1,by0,by1=162,690,Y0+34,Y0+150
    lf=fit(p['line'],B,40,bx1-bx0-56)
    d.polygon([(bx0+4,cy-16),(bx0-26,cy-2),(bx0+4,cy+14)],fill=(255,255,255),outline=TH['ink'])
    d.rounded_rectangle((bx0,by0,bx1,by1),radius=34,fill=(255,255,255),outline=TH['ink'],width=4)
    d.polygon([(bx0+3,cy-12),(bx0-18,cy-2),(bx0+3,cy+10)],fill=(255,255,255))
    d.text((bx0+30,(by0+by1)//2),p['line'],font=lf,fill=TH['ink'],anchor='lm')
    # 右：かたむけた数字カード
    cw,chh=330,170;card=Image.new('RGBA',(cw+20,chh+20),(0,0,0,0));c=ImageDraw.Draw(card)
    c.rounded_rectangle((14,14,cw+14,chh+14),radius=18,fill=(0,0,0,60))
    c.rounded_rectangle((6,6,cw+6,chh+6),radius=18,fill=TH['card'],outline=TH['ink'],width=4)
    c.rounded_rectangle((6,6,cw+6,48),radius=18,fill=TH['acc']);c.rectangle((6,30,cw+6,48),fill=TH['acc']);c.line((6,48,cw+6,48),fill=TH['ink'],width=3)
    c.text((22,27),CL,font=F(B,24),fill=(255,255,255),anchor='lm')
    v=V[i-1];pv=V[i-2] if i>1 else None
    if pv is None or v==pv: dl,dc='→ 変わらず' if pv is not None else 'スタート',(120,120,120)
    elif v>pv: dl,dc=f'▲{v-pv}万',TH['up']
    else: dl,dc=f'▼{pv-v}万',TH['down']
    c.text((cw-6,27),dl,font=F(B,22),fill=(255,255,255),anchor='rm')
    num=p['counter'];col=TH['down'] if (pv is not None and v<pv) else TH['ink']
    m=re.match(r'(\d+)(.*)',num);a,b=m.group(1),m.group(2)
    af=F(B,66);bf=F(B,34);aw=af.getlength(a);bw=bf.getlength(b);x=6+(cw-aw-bw-4)/2
    c.text((x,94),a,font=af,fill=col,anchor='lm');c.text((x+aw+4,104),b,font=bf,fill=col,anchor='lm')
    # これまでの推移（小さな折れ線）
    gx0,gx1,gy0,gy1=26,cw-14,134,164;mx=max(V) or 1;n=len(V)
    pts=[(gx0+(gx1-gx0)*k/(n-1),gy1-(gy1-gy0)*V[k]/mx) for k in range(n)]
    c.line(pts,fill=(215,215,215),width=3)
    if i>1: c.line(pts[:i],fill=TH['line'],width=5,joint='curve')
    px,py=pts[i-1];c.ellipse((px-8,py-8,px+8,py+8),fill=col,outline=(255,255,255),width=2)
    card=card.rotate(-3 if no==187 else 3,resample=Image.BICUBIC,expand=True)
    im.paste(card,(W-card.width-14,Y0+(194-card.height)//2+4),card)
    im.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done',no)
