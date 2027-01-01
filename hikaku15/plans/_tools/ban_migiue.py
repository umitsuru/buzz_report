"""右上に白い札で「n/N」を入れる（No.496と同じ形）。使い方: python3 _tools/ban_migiue.py 番号 N ページ,ページ  元の絵は images/raw/ に残す"""
import sys,os,shutil
from PIL import Image,ImageDraw,ImageFont
n,N,ps=sys.argv[1],int(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')]
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',27)
os.makedirs(f'{n}/images/raw',exist_ok=True)
for p in ps:
    f=f'{n}/images/{p:02d}.jpg';r=f'{n}/images/raw/{p:02d}.jpg'
    if not os.path.exists(r): shutil.copy(f,r)
    im=Image.open(r).convert('RGB');d=ImageDraw.Draw(im);t=f'{p}/{N}'
    w=d.textlength(t,font=F)+26;x1=1192
    d.rectangle((x1-w,8,x1,52),fill='white',outline='black',width=3)
    d.text((x1-w/2,30),t,font=F,fill='black',anchor='mm')
    im.save(f,quality=94)
