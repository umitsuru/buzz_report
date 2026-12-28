import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
B={1: '剛（45）鳶の親方。27年、だれにも言えない秘密がある。', 2: '口ぐせは「俺は頭わりぃからよ」。', 3: 'なのに、暗算だけは異常に速い。', 4: 'お守りの中身は、だれも知らない。', 5: '医療ドラマが流れると、つい口が出る。', 6: '弟の誠は、内科の医者。剛はいつも笑っていた。', 7: '甥の陸は、医者になるのをあきらめかけていた。', 8: 'その夜、陸は剛の現場に来た。', 9: 'ふたりだけの、夜の勉強が始まった。', 10: '27年前。18歳の剛は、ひとりで封筒を開けた。', 11: '陸の帰りが遅いわけを、母は知ってしまった。', 12: '弟は、何も知らずにどなった。', 13: '言い訳は、ひとつもしなかった。', 14: '落ちたお守りの口が、開いた。', 15: '中にあったのは、27年前の合格通知だった。', 16: '父の葬式のあと、兄は進学をあきらめた。', 17: '言わなかったのは、弟と妹のためだった。', 18: '27年分の涙だった。', 19: '春。陸は、医学部に受かった。', 20: '27年前、だれにも言ってもらえなかった言葉だった。'}
G='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
R='/home/claude/buzz_report/hikaku15/plans/452/'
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
