import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
B={1:'節子（68）。官能小説家であることは、40年ないしょ。',2:'俳句教室では、いちばん上品で通っている。',3:'すすめたのは夫。書いてみたら、官能小説だった。',4:'夫の正（72）は元校長。キスシーンも許さない堅物。',5:'夫の本棚には、さわってはいけない一段がある。',6:'スーパーは、取材の場所でもある。',7:'夫に聞かれたら、40年が終わる。',8:'うそは、ひとつも言っていない。',9:'一度だけの約束で、サイン会を引き受けた。',10:'夫が、妻の手帳を見てしまった。',11:'翌日には、町内じゅうのうわさになった。',12:'言い訳は、しなかった。',13:'木曜14時。夫は、あとをつけた。',14:'浮気の現場だと思ったら、行列ができていた。',15:'紺のカバーの中身は、全部『蜜柑坂艶子』だった。',16:'夫は妻の目の前で、大ファンだと告白した。',17:'まだ名乗っていないのに、名前を書かれた。',18:'毎朝の買い物メモと、同じ字だった。',19:'40年の秘密と30年の秘密が、同時にばれた。',20:'『何か書いてみたら』と言ったのは、この人である。'}
G='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
R='/home/claude/buzz_report/hikaku15/plans/451/'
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
