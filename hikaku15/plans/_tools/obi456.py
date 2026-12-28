import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
B={1:'居酒屋の店員が、うみつるだった。',2:'元・カジノディーラー。勝てる気がしない。',3:'歯医者でも、バイトしていたらしい。',4:'政治家の秘書も、していたらしい。',5:'高級すし屋じこみの、カップ麺。',6:'元・看護師に、うそは通じない。',7:'うちの親は、もう契約していた。',8:'元・質屋の、プロポーズの返事。',9:'元・式場スタッフは、自分の式も仕切る。',10:'こんなに安心できる初夜は、ない。',11:'ラブホのフロントも、長かったらしい。',12:'元・バーテンダーは、静かに怒る。',13:'火葬場で働いていた人の、仲直り。',14:'熱は下がらない。でも、幸せだった。',15:'元・中古車屋のほめ言葉は、わかりにくい。',16:'打ち上げは、成功した。',17:'この顔は、僕しか知らない。',18:'そういえば、一度も。',19:'部屋には、僕しかいない。',20:'いいねを押すと、うみつるが少し喜びます。'}
G='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
R='/home/claude/buzz_report/hikaku15/plans/456/'
def go(n):
    m=Image.open(f'{R}photo/{n:02d}.jpg').convert('RGB').resize((1080,1440));d=ImageDraw.Draw(m)
    d.rectangle((0,1332,1080,1440),fill='white');d.line((0,1332,1080,1332),fill=(30,26,30),width=3)
    s=46
    while ImageFont.truetype(G,s).getlength(B[n])>1020:s-=1
    d.text((540,1386),B[n],font=ImageFont.truetype(G,s),fill=(18,15,18),anchor='mm')
    d.rounded_rectangle((950,14,1064,62),12,fill='white',outline=(30,26,30),width=3)
    d.text((1007,38),f'{n}/20',font=ImageFont.truetype(G,30),fill=(18,15,18),anchor='mm')
    os.makedirs(R+'images',exist_ok=True);m.save(f'{R}images/{n:02d}.jpg',quality=94,subsampling=0)
if __name__=='__main__':
    for a in sys.argv[1:] or [int(os.path.basename(f)[:2]) for f in glob.glob(R+'photo/*.jpg')]:go(int(a));print(a)
