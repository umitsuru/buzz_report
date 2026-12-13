# No.192 顔の系統の偏見：raw（横長3:2、左＝女性、右＝動物）→ 1440×1080（写真16:9＋下に偏見の帯）
import sys,json
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/buzz_report/hikaku15/plans/192';P=json.load(open(D+'/project.json'))['pages']
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';M='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc';F=lambda p,s:ImageFont.truetype(p,s,index=0)
W,H,PH=1440,1080,810
for i in [int(a) for a in sys.argv[1:]] or range(1,21):
    p=P[i-1];raw=Image.open(f'{D}/images/raw/{i:02d}.jpg').convert('RGB');rw,rh=raw.size
    raw=raw.resize((W,int(rh*W/rw)),Image.LANCZOS);t=(raw.height-PH)//2;ph=raw.crop((0,t,W,t+PH))
    out=Image.new('RGB',(W,H),'white');out.paste(ph,(0,0));d=ImageDraw.Draw(out)
    for x,lab in ((24,p['name']),(W//2+24,p['name'].replace('顔',''))):
        f=F(B,34);tw=f.getlength(lab);d.rounded_rectangle((x,24,x+tw+40,24+58),radius=29,fill=(20,20,20));d.text((x+20,53),lab,font=f,fill='white',anchor='lm')
    d.line((0,PH,W,PH),fill=(20,20,20),width=4)
    d.text((W//2,PH+78),p['head'],font=F(B,58),fill=(20,20,20),anchor='mm')
    s='　'.join('・'+b for b in p['b']);sz=36
    while F(M,sz).getlength(s)>W-80: sz-=1
    d.text((W//2,PH+178),s,font=F(M,sz),fill=(50,50,50),anchor='mm')
    out.save(f'{D}/images/{i:02d}.jpg',quality=93)
print('done')
