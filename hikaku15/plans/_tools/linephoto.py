import os
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/buzz_report/hikaku15/plans/'
def F(s,w='Bold'):return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',s,index=0)
def icon(n):
    f=f'{P}{n}/assets/icon.jpg'
    if os.path.exists(f):
        i=Image.open(f).convert('RGB');s=min(i.size);x,y=(i.width-s)//2,(i.height-s)//2;return i.crop((x,y,x+s,y+s))
    return Image.new('RGB',(300,300),(120,120,120))
def notice():
    s=2;im=Image.new('RGB',(1860,520),(44,44,46));d=ImageDraw.Draw(im)
    d.rounded_rectangle((60,130,320,390),62,fill=(255,140,30));d.ellipse((120,190,260,330),outline='white',width=26)
    d.text((370,190),'ゆうすけさんが運動を記録しました',font=F(84),fill='white',anchor='lm')
    d.text((370,345),'有酸素運動　14分・41kcal',font=F(100),fill='white',anchor='lm')
    d.text((1800,64),'21:47',font=F(58,'Regular'),fill=(160,160,165),anchor='rm');return im
def get(n,k):
    if str(n)=='399':return notice()
    return Image.new('RGB',(1536,1024),(70,80,90))
from PIL import ImageFilter,ImageChops
def asset(n,f):return Image.open(f'{P}{n}/assets/{f}.jpg').convert('RGB')
def navi(k):
    im=asset(397,'navi');w,h=1320,624
    g=Image.new('L',(1,h));[g.putpixel((0,y),int(255*y/h)) for y in range(h)]
    sc=Image.composite(Image.new('RGB',(w,h),(8,18,48)),Image.new('RGB',(w,h),(20,42,92)),g.resize((w,h)));d=ImageDraw.Draw(sc);W='white'
    if k in(1,11):
        d.text((44,54),'機器の接続',font=F(44,'Regular'),fill=(190,205,235),anchor='lm');d.line((0,104,w,104),fill=(70,95,150),width=3)
        d.text((w//2,262),'みほのiPhone',font=F(150),fill=W,anchor='mm')
        t='を探しています' if k==1 else 'に接続しました'
        if k==1:
            d.text((w//2,424),t,font=F(96),fill=W,anchor='mm')
            for j,c in enumerate((255,190,120)):d.ellipse((w//2-90+j*76,530,w//2-62+j*76,558),fill=(c,c,c))
        else:
            tw=F(96).getlength(t);x=(w-tw-120)/2;d.ellipse((x,376,x+92,468),fill=W);d.line([(x+22,424),(x+40,444),(x+70,402)],fill=(14,30,70),width=13,joint='curve')
            d.text((x+120,424),t,font=F(96),fill=W,anchor='lm')
    elif k==5:
        d.text((44,62),'登録した機器',font=F(56),fill=W,anchor='lm');d.line((0,122,w,122),fill=(70,95,150),width=3)
        for j,(a,b,c,tc) in enumerate((('みほのiPhone','メイン',(255,255,255),(14,30,70)),('たかしのスマホ','サブ',(120,130,150),W))):
            y=218+j*170;d.text((54,y),str(j+1),font=F(80),fill=(170,190,230),anchor='lm');d.text((140,y),a,font=F(98),fill=W,anchor='lm')
            d.rounded_rectangle((1010,y-52,1280,y+52),26,fill=c);d.text((1145,y),b,font=F(66),fill=tc,anchor='mm');d.line((40,y+86,w-40,y+86),fill=(60,82,132),width=3)
    else:
        d.text((w//2,72),'着信中',font=F(64,'Regular'),fill=(200,215,240),anchor='mm')
        f=F(165);t='たかしくん';tw=f.getlength(t)+170;x=(w-tw)/2;d.text((x,250),t,font=f,fill=W,anchor='lm')
        import math
        cx,cy,s=x+tw-65,254,7.0;pts=[(cx+s/1.55*(16*math.sin(a)**3)*.95,cy-s/1.55*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*.95) for a in [i*math.pi/60 for i in range(121)]]
        d.line(pts,fill=W,width=12,joint='curve')
        for cx,c,r in ((430,(40,185,85),0),(890,(225,50,50),135)):
            d.ellipse((cx-82,418,cx+82,582),fill=c);b=Image.new('L',(480,480),0);q=ImageDraw.Draw(b);q.arc((60,-250,520,210),95,175,fill=255,width=74);q.ellipse((56,-8,140,80),fill=255);q.ellipse((236,146,330,236),fill=255)
            b=b.crop((30,-20,350,260)).resize((92,80),Image.LANCZOS).rotate(-r,expand=True,resample=Image.BICUBIC);sc.paste(Image.new('RGB',b.size,W),(cx-b.width//2,500-b.height//2),b)
    sc=sc.filter(ImageFilter.GaussianBlur(.8))
    gl=Image.new('L',(w,h),0);ImageDraw.Draw(gl).polygon([(w*.62,0),(w*.86,0),(w*.55,h),(w*.31,h)],fill=16);sc=Image.composite(Image.new('RGB',(w,h),W),sc,gl.filter(ImageFilter.GaussianBlur(30)))
    im.paste(sc,(107,198));return im.crop((0,40,1536,1024)) 
def report():
    wood=asset(398,'icon').crop((0,0,330,220)).resize((1536,1024),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
    p=Image.new('RGB',(1400,1300),(246,245,241));d=ImageDraw.Draw(p)
    c=asset(398,'coat').crop((130,0,1330,1024));c=c.resize((760,int(760*c.height/c.width)),Image.LANCZOS);p.paste(c,(320,60));y=60+c.height
    d.text((130,y+76),'13:12　1階ロビー',font=F(70,'Medium'),fill=(25,25,25),anchor='lm');d.text((130,y+176),'対象者（男性）がラウンジを撮影',font=F(70,'Medium'),fill=(25,25,25),anchor='lm')
    a=Image.new('L',p.size,255);r=p.rotate(1.6,expand=True,resample=Image.BICUBIC);a=a.rotate(1.6,expand=True,resample=Image.BICUBIC)
    sh=Image.new('L',(1536,1024),0);sh.paste(a,(68,20));sh=sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5));wood=Image.composite(Image.new('RGB',wood.size,(20,10,5)),wood,sh)
    wood.paste(r,(56,6),a);return wood.filter(ImageFilter.GaussianBlur(.7))
def icon(n):
    if str(n)>='400':
        try:i=asset(n,'icon')
        except FileNotFoundError:return Image.new('RGB',(300,300),(120,120,120))
        r=int(min(i.size)*.44);cx,cy=i.width//2,i.height//2;return i.crop((cx-r,cy-r,cx+r,cy+r))
    i=asset(n,'icon');b={'397':(420,420,834,834),'398':(290,150,1090,1110),'399':(270,170,990,1050)}[str(n)]
    cx,cy=(b[0]+b[2])//2,(b[1]+b[3])//2;r=max(b[2]-b[0],b[3]-b[1])//2+(30 if str(n)!='397' else 0)
    r=min(r,cx,cy,i.width-cx,i.height-cy);return i.crop((cx-r,cy-r,cx+r,cy+r))
G397={1:(225,170,1005,690),5:(170,115,1100,735),11:(200,175,1070,755),14:(200,175,1070,755),7:(0,0,1217,811)}
def get(n,k):
    n=str(n)
    f=f'{P}{n}/assets/g{k:02d}.jpg'
    if os.path.exists(f):return Image.open(f).convert('RGB')
    if n in('400','401','402','403'):
        try:return get4(n,k)
        except FileNotFoundError:return Image.new('RGB',(1536,1024),(70,80,90))
    if n=='399':return notice()
    if n=='397':return asset(397,'seat') if k==7 else navi(k)
    return report() if k==11 else asset(398,'lounge').crop((270,150,1536,994)) if k==1 else asset(398,'file')

def get4(n,k):
    return asset(n,{'400':'onsen','401':'ema3' if k==15 else 'ema1','402':'trash' if k==1 else 'box','403':'tray'}[n])
