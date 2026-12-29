import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
B={1: '圭介（38）。半年前、自宅の階段から落ちた。', 2: '結婚してからの5年が、まるごと消えていた。', 3: '妻だと言われても、顔も知らなかった。', 4: '毎朝かならず、甘い卵焼きが出た。', 5: '記憶が戻ったのは、3か月前の朝だった。', 6: '記憶が戻ったことは、誰にも言わなかった。', 7: '会社でも、記憶がないふりを続けた。', 8: 'なじみの店でも、初めての客になった。', 9: '姉だけは、あの事故を疑っていた。', 10: '妻は、言い訳をひとつもしなかった。', 11: '夫は、疑われた妻をかばった。', 12: 'あの日、階段の上には、ふたりがいた。', 13: '押されるだけのことを、自分はしていた。', 14: '言えないまま、妻のごはんを食べつづけた。', 15: '口座も部屋も、こっそり用意した。あと3日。', 16: '妻は、いつもどおりやさしかった。', 17: '明日には、この家を出るはずだった。', 18: '妻は、いつもの笑顔で言った。', 19: '眉は、うそをつけなかった。', 20: 'この家では、ふたりとも、誰にも言わなかった。'}
G='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
R='/home/claude/buzz_report/hikaku15/plans/453/'
def go(n):
    m=Image.open(f'{R}photo/{n:02d}.jpg').convert('RGB').resize((1080,1080));d=ImageDraw.Draw(m)
    d.rectangle((0,976,1080,1080),fill='white');d.line((0,976,1080,976),fill=(30,26,30),width=3)
    s=44
    while ImageFont.truetype(G,s).getlength(B[n])>1030:s-=1
    d.text((540,1028),B[n],font=ImageFont.truetype(G,s),fill=(18,15,18),anchor='mm')
    d.rounded_rectangle((950,14,1064,62),12,fill='white',outline=(30,26,30),width=3)
    d.text((1007,38),f'{n}/20',font=ImageFont.truetype(G,30),fill=(18,15,18),anchor='mm')
    m.save(f'{R}images/{n:02d}.jpg',quality=94,subsampling=0);return s
if __name__=='__main__':
    for a in sys.argv[1:] or [int(os.path.basename(f)[:2]) for f in glob.glob(R+'photo/*.jpg')]:print(a,go(int(a)))
