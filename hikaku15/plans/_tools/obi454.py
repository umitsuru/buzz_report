import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
B={1: '真由（34）。残業を断らない、地味な事務員。', 2: '定時は18時。押してから、みんな残る。', 3: '課長は、毎日いちばん先に帰る。', 4: '帰る前に、かならず時計を見る。', 5: '夕飯は、いつも会社で98円。', 6: '机の下で、手だけが動いていた。', 7: '聞こえていたけど、何も言わなかった。', 8: '後輩の遥にも、言い訳はしなかった。', 9: '6年前。先輩が、時計と手帳をくれた。', 10: 'その先輩は、ひとりで会社を去った。', 11: '残業は月100時間ごえ。タイムカードでは、ゼロ。', 12: '課長は、腕時計ばかり気にしていた。', 13: 'はじめて、真由の笑顔が消えた。', 14: '朝いちばんに、6冊を持って行った。', 15: 'だれも、真由だとは思わなかった。', 16: '読み上げられたのは、手帳の1行だった。', 17: '6年分の記録が、課長の前にそろった。', 18: '会社に是正勧告。6年つけたけど、戻ったのは3年分。', 19: 'ひとりで戦っていたことを、遥は知った。', 20: '18時01分。会社に、だれもいない。'}
G='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
R='/home/claude/buzz_report/hikaku15/plans/454/'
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
