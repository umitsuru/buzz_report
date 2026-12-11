# No.157 の文字と写真の重ね直し（元の版のレイアウトに合わせる）
# 使い方: python3 compose157.py 1 9 13   （写真は images/raw/NN.jpg、文字は project.json の lines）
import sys,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/157/'
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',36,index=0)
P=json.load(open(D+'project.json'))['pages']
for n in map(int,sys.argv[1:]):
    im=Image.open(D+f'images/{n:02d}.jpg').convert('RGB')
    raw=Image.open(D+f'images/raw/{n:02d}.jpg').convert('RGB')
    W,H=1020,765; r=raw.width/raw.height
    if r>W/H: h=H;w=round(H*r)
    else: w=W;h=round(W/r)
    raw=raw.resize((w,h),Image.LANCZOS).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
    im.paste(raw,(30,215))
    d=ImageDraw.Draw(im); d.rectangle((0,990,1080,1350),fill='white')
    for i,t in enumerate(P[n-1]['lines']):
        d.text((540,1077+68*i),t,font=F,fill=(40,40,40),anchor='mm')
    im.save(D+f'images/{n:02d}.jpg',quality=93)
    print(n,P[n-1]['lines'])
