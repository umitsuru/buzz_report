# No.342 男女別の帯： python3 band342.py [ページ,..]  （data.json＝[国名,男,女,前の版の番号]）
import sys,os,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/342/';M=json.load(open(D+'data.json'))
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z)
B=(28,92,176);R=(190,24,40);G=(217,217,217);K=(15,15,15)
def person(d,x,y,c,s):
    d.ellipse((x+s*.27,y,x+s*.73,y+s*.46),fill=c);d.rounded_rectangle((x+s*.12,y+s*.54,x+s*.88,y+s*1.12),int(s*.24),fill=c);d.rectangle((x+s*.12,y+s*.84,x+s*.88,y+s*1.12),fill=c)
def flag(c):
    w,h=456,304;f=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(f)
    if c=='ロシア':d.rectangle((0,h/3,w,h*2/3),fill=(0,57,166));d.rectangle((0,h*2/3,w,h),fill=(213,43,30))
    if c=='オーストリア':d.rectangle((0,0,w,h/3),fill=(200,16,46));d.rectangle((0,h*2/3,w,h),fill=(200,16,46))
    if c=='ギリシャ':
        u=h/9;b=(13,94,175)
        for i in range(0,9,2):d.rectangle((0,i*u,w,(i+1)*u),fill=b)
        d.rectangle((0,0,5*u,5*u),fill=b);d.rectangle((2*u,0,3*u,5*u),fill='white');d.rectangle((0,2*u,5*u,3*u),fill='white')
    if c=='ブラジル':
        d.rectangle((0,0,w,h),fill=(0,151,57));d.polygon([(w/2,26),(w-36,h/2),(w/2,h-26),(36,h/2)],fill=(254,221,0))
        r=76;m=Image.new('L',(w,h),0);ImageDraw.Draw(m).ellipse((w/2-r,h/2-r,w/2+r,h/2+r),fill=255);g=Image.new('RGB',(w,h),(1,33,105));e=ImageDraw.Draw(g);e.arc((w/2-190,h/2-22,w/2+130,h/2+290),200,340,fill='white',width=16)
        for x,y in((-20,30),(10,45),(35,30),(-45,15),(20,20),(-5,60),(45,50)):e.ellipse((w/2+x-3,h/2+y-3,w/2+x+3,h/2+y+3),fill='white')
        f.paste(g,(0,0),m)
    f=f.resize((114,76),Image.LANCZOS);ImageDraw.Draw(f).rectangle((0,0,113,75),outline=(200,200,200));return f
def make(k):
    c,m,w,o=M[k-1];im=Image.new('RGB',(1200,1940),'white');d=ImageDraw.Draw(im)
    im.paste(Image.open(f'{D}images/photo/{k:02d}.jpg').convert('RGB').resize((1200,1600),Image.LANCZOS),(0,340))
    f=F(72);L=114+26+f.getlength(c);x=600-L/2
    if o:fl=None;src=Image.open(f'{D}images/old_v7/{o:02d}.jpg').convert('RGB');q=src.crop((390,0,1200,92)) if o in(1,11,16) else src.crop((0,0,1200,92));im.paste(q,(390 if o in(1,11,16) else 0,0))
    else:im.paste(flag(c),(int(x),12));d.text((x+140,50),c,font=f,fill=K,anchor='lm')
    for cx,lab,n,col in((300,'男性',m,B),(900,'女性',w,R)):
        a=F(50);b=F(128);g=14;W=a.getlength(lab+' 平均')+g+b.getlength(str(n))+g+a.getlength('人');x=cx-W/2
        d.text((x,208),lab+' 平均',font=a,fill=K,anchor='ls');x+=a.getlength(lab+' 平均')+g
        d.text((x,208),str(n),font=b,fill=col,anchor='ls');x+=b.getlength(str(n))+g
        d.text((x,208),'人',font=a,fill=K,anchor='ls')
        for i in range(30):
            r,j=divmod(i,15);person(d,cx-15*17.5+j*35+(j//5)*8-8,232+r*50,col if i<n else G,33)
    d.line((600,112,600,322),fill=(200,200,200),width=3);im.save(f'{D}images/{k:02d}.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    for k in ([int(v) for v in sys.argv[1].split(',')] if len(sys.argv)>1 else range(1,17)):
        if os.path.exists(f'{D}images/photo/{k:02d}.jpg'):make(k);print(k,M[k-1])
