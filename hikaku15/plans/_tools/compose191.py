# No.191 4か国の年齢の変化：raw（正方形の2×2）→ 1080×1080 に国旗・国名・年齢を重ねる
import sys,json,io,cairosvg
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/191';PJ=json.load(open(D+'/project.json'));P=PJ['pages'];C=PJ['countries']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';F=lambda s:ImageFont.truetype(B,s,index=0)
FL='/home/claude/work/flags/node_modules/flag-icons/flags/4x3/'
flag=lambda c:Image.open(io.BytesIO(cairosvg.svg2png(url=FL+c+'.svg',output_width=64,output_height=48))).convert('RGBA')
W=1080
for i in [int(a) for a in sys.argv[1:]] or range(1,21):
    a=P[i-1]['age'];im=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB').resize((W,W),Image.LANCZOS).convert('RGBA')
    ov=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(ov)
    for k,(code,name) in enumerate(C):
        cx,cy=(k%2)*W//2,(k//2)*W//2;f=F(30);tw=f.getlength(name)
        x0,y0=cx+18,cy+W//2-70;d.rounded_rectangle((x0,y0,x0+64+20+tw+26,y0+56),radius=28,fill=(0,0,0,150))
        ov.alpha_composite(flag(code),(x0+12,y0+4));d.text((x0+64+22,y0+28),name,font=f,fill='white',anchor='lm')
    r=78;d.ellipse((W//2-r,W//2-r,W//2+r,W//2+r),fill=(255,255,255,240),outline=(30,30,30,255),width=5)
    d.text((W//2,W//2+4),str(a),font=F(64),fill=(20,20,20),anchor='mm');d.text((W//2,W//2+46),'歳',font=F(24),fill=(20,20,20),anchor='mm')
    Image.alpha_composite(im,ov).convert('RGB').save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
