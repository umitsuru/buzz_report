from PIL import Image,ImageDraw,ImageFont
import json,os,sys
P='/home/claude/buzz_report/hikaku15/plans/392/';O='/home/claude/work/o392/';os.makedirs(O,exist_ok=True)
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s,index=0)
B=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',19,index=0)
T={1:('子どもが真ん中　夫は落ちかけ','寝室は　ふたりだけ'),2:('ドアは　朝まで開けっぱなし','ドアを閉めて　かぎもかける'),3:('ふとんは　ひとり1枚','ふたりで1枚　毎晩が綱引き'),4:('おやすみは　スタンプ1個','おやすみは　ほおにキス'),5:('夜9時　夫はまだ会社','夜9時　ふたりでワイン')}
H=607
def ph(n,s):
    i=Image.open(f'{P}assets/{n:02d}_{s}.jpg').convert('RGB');h=int(i.width*H/1080)
    if h<=i.height:y=(i.height-h)//2;i=i.crop((0,y,i.width,y+h))
    else:
        w=int(i.height*1080/H);x=(i.width-w)//2;i=i.crop((x,0,x+w,i.height))
    return i.resize((1080,H),Image.LANCZOS)
for n in T:
    if not os.path.exists(f'{P}assets/{n:02d}_top.jpg') or not os.path.exists(f'{P}assets/{n:02d}_bottom.jpg'):continue
    im=Image.new('RGB',(1080,H*2+4),'white');d=ImageDraw.Draw(im)
    for s,y0,lab,c,t in(('top',0,'日本',(190,30,45),T[n][0]),('bottom',H+4,'フランス',(30,60,140),T[n][1])):
        im.paste(ph(n,s),(0,y0));w=F(38).getlength(lab)+36
        d.rectangle((0,y0,w,y0+58),fill=c);d.text((w/2,y0+28),lab,font=F(38),fill='white',anchor='mm')
        t=t.replace('　',' ');z=70
        while F(z).getlength(t)>1000:z-=1
        d.text((540,y0+H-78),t,font=F(z),fill='white',anchor='mm',stroke_width=8,stroke_fill=(10,10,10))
    d.text((1068,24),f'{n}/20',font=F(24),fill='white',anchor='rm',stroke_width=4,stroke_fill=(10,10,10))
    d.text((1070,H*2-10),'※よく聞く話です。みんなではありません。',font=B,fill='white',anchor='rm',stroke_width=3,stroke_fill=(10,10,10))
    im.save(f'{O}{n:02d}.jpg',quality=95,subsampling=0)
