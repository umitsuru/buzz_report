import json,sys
from PIL import Image,ImageDraw,ImageFont
no=sys.argv[1];D=f'/home/claude/buzz_report/hikaku15/plans/{no}'
T=json.load(open(D+'/project.json'))['telops'];F='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
for i in range(1,21):
    im=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB')
    if im.size!=(1080,1080): im=im.resize((1080,1080),Image.LANCZOS)
    W=H=1080;t=T[i-1];size=46
    while ImageFont.truetype(F,size,index=0).getlength(t)>W-70: size-=1
    out=Image.new('RGB',(W,H+130),(22,22,26));out.paste(im,(0,0))
    ImageDraw.Draw(out).text((W/2,H+65),t,font=ImageFont.truetype(F,size,index=0),fill=(255,255,255),anchor='mm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
for k in range(5):
    s=Image.new('RGB',(4*720,807),'white')
    for j in range(4): s.paste(Image.open(f'{D}/images/{k*4+j+1:02d}.jpg').resize((720,807)),(j*720,0))
    s.save(f'/tmp/c{no}_{k}.jpg',quality=86)
w,h=432,484;s=Image.new('RGB',(5*w,4*h),'white')
for j in range(20): s.paste(Image.open(f'{D}/images/{j+1:02d}.jpg').resize((w,h),Image.LANCZOS),((j%5)*w,(j//5)*h))
s.save(f'/home/claude/work/No{no}_ichiran.jpg',quality=88)
