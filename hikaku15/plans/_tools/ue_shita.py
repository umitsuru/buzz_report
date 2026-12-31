# 実写の上下2枚を正方形に組んで、札と字幕を入れる： python3 ue_shita.py 502 1,2,3   （<no>/pages.json と images/photo/NNa.jpg・NNb.jpg）
import sys,os,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
n=sys.argv[1];D=f'/home/claude/buzz_report/hikaku15/plans/{n}/';P={p['page']:p for p in json.load(open(D+'pages.json'))}
TAG={'502':('壊した家','壊された家')}[n];S=2
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z)
def fit(f,w,h):
    i=Image.open(f).convert('RGB');s=max(w/i.width,h/i.height)
    if i.width<1080:print('小さい写真',f,i.size)
    i=i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS);x=(i.width-w)//2;y=int((i.height-h)*.35);return i.crop((x,y,x+w,y+h))
for k in ([int(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 else sorted(P)):
    a,b=(f'{D}images/photo/{k:02d}{c}.jpg' for c in'ab')
    if not(os.path.exists(a) and os.path.exists(b)):print('なし',k);continue
    W=1080*S;h=538*S;im=Image.new('RGB',(W,W),'white')
    for j,(f,tag,col,t) in enumerate(((a,TAG[0],(24,95,170),P[k]['top_text']),(b,TAG[1],(200,38,70),P[k]['bottom_text']))):
        y=j*(h+4*S);im.paste(fit(f,W,h),(0,y));d=ImageDraw.Draw(im)
        f1=F(36*S);w=f1.getlength(tag)+36*S;d.rectangle((0,y,w,y+58*S),fill=col);d.text((w/2,y+29*S),tag,font=f1,fill='white',anchor='mm')
        z=62*S
        while F(z).getlength(t.replace(' ','\u2005'))>W*.93:z-=2
        m=Image.new('L',(W,130*S),0);ImageDraw.Draw(m).text((W/2,65*S),t.replace(' ','\u2005'),font=F(z),fill=255,stroke_width=8*S,anchor='mm')
        m=m.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.MinFilter(17))   # ふちの中の小さな穴をうめる
        im.paste(Image.new('RGB',m.size,(0,0,0)),(0,y+h-127*S),m)
        d.text((W/2,y+h-62*S),t.replace(' ','\u2005'),font=F(z),fill='white',anchor='mm')
    im.resize((1080,1080),Image.LANCZOS).save(f'{D}images/{k:02d}.jpg',quality=95,subsampling=0);print(k,P[k]['title'])
