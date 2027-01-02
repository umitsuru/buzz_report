"""下の白い帯（明朝の語り）と右上の番号を入れる（No.521。参考投稿971の形）。使い方: python3 _tools/obi521.py 521 20 1,2,3  （images/raw/ → images/、語りは project.json の narration）"""
import sys,json
from PIL import Image,ImageDraw,ImageFont
n,N,ps=sys.argv[1],int(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')]
S='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc';G='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
nar=json.load(open(f'{n}/project.json'))['narration']
for p in ps:
    im=Image.open(f'{n}/images/raw/{p:02d}.jpg').convert('RGB');W,H=im.size;d=ImageDraw.Draw(im)
    L=nar[p-1].split('／');z=50
    while max(ImageFont.truetype(S,z).getlength(x) for x in L)>W-70:z-=1
    F=ImageFont.truetype(S,z);lh=int(z*1.34);h=lh*len(L)+24
    d.rectangle((6,H-h-6,W-7,H-7),fill='white',outline='black',width=4)
    for i,x in enumerate(L):d.text((W/2,H-h-6+12+lh*(i+.5)),x,font=F,fill='black',anchor='mm')
    t=f'{p}/{N}';f=ImageFont.truetype(G,38);w=f.getlength(t)+36
    d.rectangle((W-w-12,12,W-12,70),fill='white',outline='black',width=4);d.text((W-12-w/2,41),t,font=f,fill='black',anchor='mm')
    im.save(f'{n}/images/{p:02d}.jpg',quality=94)
