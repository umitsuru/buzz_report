# No.183：写真（images/raw/NN.jpg＝横長3:2・縦に3等分）の写真の下に帯を足して、各わくの下に国旗と国名を入れる。使い方: python3 compose183.py [ページ…]
import sys,json,io
import cairosvg
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/183'
FL='/home/claude/work/flags/node_modules/flag-icons/flags/4x3/'
pg=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
def flag(code,w):
    png=cairosvg.svg2png(url=FL+code+'.svg',output_width=w,output_height=int(w*3/4))
    return Image.open(io.BytesIO(png)).convert('RGB')
for i in [int(a) for a in sys.argv[1:]] or range(1,len(pg)+1):
    p=pg[i-1];src=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB')
    W,H0=src.size;s=W/1536;strip=int(104*s);H=H0+strip;cw=W/3
    im=Image.new('RGB',(W,H),(255,255,255));im.paste(src,(0,0));d=ImageDraw.Draw(im)
    d.rectangle((0,H0,W,H),fill=(34,36,42))
    for k,c in enumerate(p['countries']):
        x0=int(k*cw);fh=int(64*s);fw=int(fh*4/3)
        ft=ImageFont.truetype(B,int(46*s),index=0)
        while ft.getlength(c['name'])>cw-fw-int(60*s): ft=ImageFont.truetype(B,ft.size-2,index=0)
        tw=ft.getlength(c['name']);gap=int(18*s);tot=fw+gap+tw
        fx=int(x0+(cw-tot)/2);fy=H0+(strip-fh)//2
        f=flag(c['code'],fw)
        d.rectangle((fx-2,fy-2,fx+fw+1,fy+fh+1),fill=(255,255,255))
        im.paste(f,(fx,fy))
        d.text((fx+fw+gap,H0+strip/2),c['name'],font=ft,fill=(255,255,255),anchor='lm')
        if k: d.line((x0,H0+int(18*s),x0,H-int(18*s)),fill=(90,94,104),width=2)
    im.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
