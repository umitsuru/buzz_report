# デザインB（Gemini案）：スマホ風の大きな写真カードに、配信コメント風の半透明ふきだしを重ねる。下に「あり／なし」ゲージ。使い方: python3 compose_b.py <no> [ページ…]
import sys,json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
no=int(sys.argv[1]);D=f'/home/claude/buzz_report/hikaku15/plans/{no}'
pg=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc';Rg='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
if not os.path.exists(M): M=Rg
F=lambda p,s:ImageFont.truetype(p,s,index=0)
W,H=1080,1350
def cover(im,w,h,top=0.0):
    r=w/h;iw,ih=im.size
    if iw/ih>r: nw=int(ih*r);im=im.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r);t=int((ih-nh)*top);im=im.crop((0,t,iw,t+nh))
    return im.resize((w,h),Image.LANCZOS)
def fit(t,path,size,mw):
    f=F(path,size)
    while f.getlength(t)>mw and size>20: size-=1;f=F(path,size)
    return f
AV=[(255,138,101),(100,181,246),(129,199,132),(186,104,200)]
for i in [int(a) for a in sys.argv[2:]] or range(1,21):
    p=pg[i-1];male=p['sex']=='男'
    out=Image.new('RGB',(W,H),(16,18,26))
    cx,cy,cw,ch=40,34,1000,1060
    photo=cover(Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB'),cw,ch)
    # 下を暗くする（名前を読ませる）
    g=Image.new('L',(1,ch),0)
    for y in range(ch):
        t=max(0,(y-ch*0.60)/(ch*0.40));g.putpixel((0,y),int(215*min(1,t)**1.1))
    photo=Image.composite(Image.new('RGB',(cw,ch),(0,0,0)),photo,g.resize((cw,ch)))
    mask=Image.new('L',(cw,ch),0);ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,ch),radius=44,fill=255)
    out.paste(photo,(cx,cy),mask)
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    # 左上：身長バッジ
    hs=f"{p['height']}";hf=F(B,104);hw=hf.getlength(hs);uw=F(B,50).getlength('cm')
    d.rounded_rectangle((cx+26,cy+26,cx+26+hw+uw+64,cy+26+128),radius=30,fill=(255,222,60,245))
    d.text((cx+26+28,cy+26+62),hs,font=hf,fill=(20,20,20),anchor='lm');d.text((cx+26+28+hw+6,cy+26+78),'cm',font=F(B,50),fill=(20,20,20),anchor='lm')
    d.text((cx+26+hw+uw+64+18,cy+26+34),'男' if male else '女',font=F(B,40),fill=(255,255,255),anchor='lm',stroke_width=4,stroke_fill=(0,0,0,200))
    d.text((cx+cw-30,cy+50),f'{i}/20',font=F(M,30),fill=(255,255,255),anchor='rm',stroke_width=3,stroke_fill=(0,0,0,200))
    # 惜しいポイントの札
    tf=fit(p['type'],B,40,cw-80);tw=tf.getlength(p['type'])
    d.rounded_rectangle((cx+26,cy+170,cx+26+tw+44,cy+170+62),radius=14,fill=(230,40,70,240))
    d.text((cx+26+22,cy+170+31),p['type'],font=tf,fill=(255,255,255),anchor='lm')
    # 下：プロフィール
    by=cy+ch-196
    d.text((cx+36,by),p['name'],font=F(B,58),fill=(255,255,255));nw=F(B,58).getlength(p['name'])
    d.text((cx+36+nw+16,by+18),f"{p['age']}歳",font=F(M,38),fill=(235,235,235))
    info=f"{p['job']}　年収 {p['income']}";d.text((cx+36,by+78),info,font=fit(info,B,36,cw-72),fill=(255,236,150))
    bio=p['bio'];d.text((cx+36,by+130),bio,font=fit(bio,Rg,30,cw-72),fill=(235,235,235))
    # コメント（配信風・半透明）。写真の下半分の右側に、少しずつずらして並べる
    vf=F(B,38);y=cy+ch-196-4*92-30
    for k,v in enumerate(p['voices']):
        f=fit(v,B,38,cw-200);tw=f.getlength(v);bw=tw+112
        x=cx+cw-26-bw-(0 if k%2==0 else 46)
        d.rounded_rectangle((x,y,x+bw,y+76),radius=38,fill=(18,20,28,178),outline=(255,255,255,70),width=2)
        d.ellipse((x+10,y+10,x+66,y+66),fill=AV[k]+(255,))
        d.ellipse((x+28,y+20,x+48,y+40),fill=(255,255,255,235));d.pieslice((x+18,y+40,x+58,y+86),180,360,fill=(255,255,255,235))
        d.text((x+82,y+38),v,font=f,fill=(255,255,255),anchor='lm')
        y+=92
    out=Image.alpha_composite(out.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(out)
    # いちばん下：あり／なしゲージと判定
    gy=cy+ch+26;r=p.get('rate',50);gx,gw=40,1000
    d.rounded_rectangle((gx,gy,gx+gw,gy+62),radius=31,fill=(92,98,116))
    aw=int(gw*r/100);d.rounded_rectangle((gx,gy,gx+aw,gy+62),radius=31,fill=(46,196,120))
    d.text((gx+26,gy+31),f'あり {r}%',font=F(B,34),fill=(255,255,255),anchor='lm')
    d.text((gx+gw-26,gy+31),f'なし {100-r}%',font=F(B,34),fill=(255,255,255),anchor='rm')
    vt=p['verdict'];d.text((W/2,gy+62+78),vt,font=fit(vt,B,52,W-90),fill=(255,255,255),anchor='mm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
