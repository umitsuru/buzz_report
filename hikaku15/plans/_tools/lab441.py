# No.441 札の右に「どこで何をしているか」の小さな文字を入れる。 元は images/raw（文字なし）
import os,sys,shutil,glob
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/buzz_report/hikaku15/plans/441/images/'
T={1:('夜行列車のホーム','新幹線のホーム'),2:('列車のチケット争奪戦','新幹線のチケット争奪戦'),3:('長距離列車の車内','新幹線の車内'),4:('夜行列車の座席','新幹線の座席'),5:('実家に泊まる夜','帰省した日の夜'),6:('夜行列車の通路','新幹線の車内'),7:('在来線の車内','在来線の車内'),8:('満員列車の通路','高速道路のサービスエリア'),9:('帰省の車で大渋滞','帰省の車で大渋滞'),10:('雪の峠道','電気自動車の充電スタンド'),11:('ふるさとの駅に到着','新幹線のホーム'),12:('ふるさとの駅の改札','駅のおみやげ売り場'),13:('地元の駅でお迎え','地元の駅でお迎え'),14:('実家のこたつ','実家のこたつ'),15:('彼女を連れて実家へ','彼女を連れて実家へ'),16:('親せきの集まり','親せきの集まり'),17:('地元の飲み屋','実家のふとんの中'),18:('お正月の実家','お正月の実家'),19:('帰りの駅のホーム','帰りの駅のホーム'),20:('帰る日の玄関先','自宅に帰ってきたら')}
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def put(im,k):
    w=im.width/1080;h=im.height;d=ImageDraw.Draw(im);f=ImageFont.truetype(F,int(36*w))
    for i,t in enumerate(T[k]):
        y=(14 if i==0 else h/w/2+14+2)+31+OFF.get((k,i),(0,0))[1];x=178+OFF.get((k,i),(0,0))[0]
        d.text((x*w,y*w),t,font=f,fill='white',stroke_width=int(5*w),stroke_fill=(10,10,10),anchor='lm')
    return im
OFF={}
if __name__=='__main__':
    os.makedirs(P+'raw',exist_ok=True)
    for k in ([int(a) for a in sys.argv[1:]] or range(1,21)):
        r=P+f'raw/{k:02d}.jpg'
        if not os.path.exists(r):shutil.copy(P+f'{k:02d}.jpg',r)
        put(Image.open(r).convert('RGB'),k).save(P+f'{k:02d}.jpg',quality=95,subsampling=0)
