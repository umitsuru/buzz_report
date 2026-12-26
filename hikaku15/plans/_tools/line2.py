# 写真なしのLINE画面（文字・絵文字・スタンプだけ）を描く。 python3 line2.py
import linemk as K,linephoto,stamp,os,re,json,shutil,sys
from PIL import Image,ImageDraw,ImageFont
S=K.S;W=K.W;T=K.T;EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def isem(c):return ord(c)>=0x1F000 or c in '⛽'
EW=84*S
def width(t):return sum(EW if isem(c) else T.getlength(c) for c in t)
def emo(c):
    i=Image.new('RGBA',(136,128),(0,0,0,0));ImageDraw.Draw(i).text((0,0),c,font=EM,embedded_color=True);b=i.getbbox();i=i.crop(b);s=78*S/max(i.size);return i.resize((int(i.width*s),int(i.height*s)),Image.LANCZOS)
def draw(im,d,x,y,t,fill):
    run=''
    def fl():
        nonlocal x,run
        if run:d.text((x,y),run,font=T,fill=fill,anchor='lm');x+=T.getlength(run);run=''
    for c in t:
        if isem(c):
            fl();e=emo(c);im.paste(e,(int(x+(EW-e.width)/2),int(y-e.height/2)),e);x+=EW
        else:run+=c
    fl()
def page(n,k,L,icon):
    im=Image.new('RGB',(W,4500*S),K.BG);d=ImageDraw.Draw(im);y=30*S
    if k==1:
        # 上の帯は、もとの描き方をそのまま使う
        o=K.parse;K.parse=lambda *_:[];h,_=K.page(n,1,None,icon);K.parse=o
        im.paste(h.resize((W,h.height*S),Image.LANCZOS).crop((0,0,W,125*S)),(0,0));y=130*S
    prev=None
    for who,t,kind,tx in L:
        first=who!=prev
        if prev is not None:y+=(20 if first else 12)*S
        right=who=='R'
        if kind=='t':
            ls=tx.split('\n');mw=max(width(l) for l in ls)
            if mw>14.6*72*S:print('長い',n,k,tx,mw/72/S)
            bw=mw+92*S;bh=(145+(len(ls)-1)*92)*S;x1=(1505*S if right else 170*S+bw);x0=x1-bw;c=K.GR if right else K.DK
            if first:
                if right:d.polygon([(x1-60*S,y+1*S),(x1+9*S,y+1*S),(x1-4*S,y+30*S),(x1-30*S,y+60*S)],fill=c)
                else:d.polygon([(x0+60*S,y+1*S),(x0-9*S,y+1*S),(x0+4*S,y+30*S),(x0+30*S,y+60*S)],fill=c)
            K.rr(im,(x0,y,x1,y+bh),60*S,c)
            for j,l in enumerate(ls):draw(im,d,x0+46*S,y+(72+j*92)*S,l,(10,10,10) if right else 'white')
        else:
            m=stamp.make(tx);s=min(560*S/m.width,520*S/m.height);m=m.resize((int(m.width*s),int(m.height*s)),Image.LANCZOS);bw,bh=m.width,m.height+16*S
            x1=1505*S if right else 178*S+bw;x0=x1-bw;im.paste(m,(int(x0),y+8*S),m)
        if not right and first:
            ic=icon.resize((116*S,116*S),Image.LANCZOS);m=Image.new('L',ic.size,0);ImageDraw.Draw(m).ellipse((0,0,116*S-1,116*S-1),fill=255);im.paste(ic,(22*S,y),m)
        g=(142,142,142)
        if right:
            d.text((x0-18*S,y+bh-20*S),t,font=K.tm,fill=g,anchor='rm');d.text((x0-18*S,y+bh-62*S),'既読',font=K.tm,fill=g,anchor='rm')
        else:d.text((x1+18*S,y+bh-20*S),t,font=K.tm,fill=g,anchor='lm')
        y+=bh;prev=who
    return im.crop((0,0,W,y+30*S)).resize((1536,(y+30*S)//S),Image.LANCZOS)
RAW={397:'''
#ナビが、知らない名前を探しはじめた
W 14:02 車借りるね。買い物
H 14:03 どうぞ。ガソリン入れといて👍
W 14:11 ナビにこれ出たんだけど
W 14:11 『みほのiPhoneを|探しています』
W 14:11 みほって、だれ？
#ディーラーの人
H 14:19 ディーラーの人じゃない？
W 14:20 点検、3月だよね
W 14:20 担当、男の人だったし
H 14:24 …思い出した💡
#後輩を駅まで
H 14:24 後輩を駅まで送った
H 14:25 音楽かけたいって言うから🎵
W 14:26 みほって後輩いたんだ
H 14:26 派遣の子。もう辞めた😅
#登録、見てみたよ
W 14:27 そっか。買い物してくる
H 14:28 @いってらっしゃい
W 15:24 買い物おわった
W 15:24 ナビの登録、見てみたよ
#メインとサブ
W 15:25 『登録した機器|1 みほのiPhone（メイン）|2 たかしのスマホ（サブ）』
W 15:25 みほさんがメインで
W 15:25 あなたがサブ
H 15:31 メインってなに
#自分の車で2番目
W 15:32 いちばん先につながるスマホ
W 15:32 自分の車で2番目なんだね
H 15:34 勝手にそうなったんだろ💦
W 15:35 1回乗せただけの後輩が？
#助手席
W 15:37 あと、助手席
W 15:37 いちばん前まで出てる
W 15:37 後ろの席だけ、すごく広い
H 15:40 荷物のせたから📦
#その荷物
W 15:41 後ろの席に？
H 15:42 そう。大きいやつ
W 15:43 その荷物、はだしだった？
W 15:43 窓に足あとついてる👣
H 15:45 @おつかれさま！
#帰ったら話す
W 15:46 スタンプで逃げないで
H 15:46 帰ったら話す
W 15:46 いま話せば？
H 15:47 仕事中なんだよ💦
W 15:47 わかった。帰るね
#ガソリン入れ忘れた
W 16:01 駐車場ついた🚗
W 16:02 あ、ガソリン入れ忘れた⛽
H 16:03 いいよ今日は
W 16:03 もうエンジンかけちゃった
#つながった
W 16:04 ナビ、文字が変わった
W 16:04 『みほのiPhoneに|接続しました』
W 16:04 つながったよ
H 16:04 は？
#駐車場にいるのは
W 16:05 これ、近くにいないと|つながらないよね
H 16:05 誤作動だろ
W 16:06 いま駐車場、|私のほかに1人だけ
W 16:06 ゴミ出しに来た304の奥さん
#同じマンションの304
H 16:07 偶然だって💦
W 16:07 後輩で、派遣で、|もう辞めた子が
W 16:08 同じマンションの304？
H 16:08 人ちがいだ
#ナビが鳴ってる
W 16:09 あ、ナビが鳴ってる📞
W 16:09 『着信中|たかしくん♡』
W 16:09 あなたからだよ
#駐車場じゅうに
W 16:10 みほさんにかけたんだね
W 16:10 車のスピーカーで鳴ってる
W 16:10 駐車場じゅうに響いてるよ
H 16:10 切った
#仕事中
W 16:11 私には『仕事中』で
W 16:11 みほさんには電話できるんだ
H 16:12 ちがう、説明させて🙏
W 16:12 うん。あとで3人でね😊
#会釈しただけ
W 16:13 304の奥さん、|スマホ見て固まってる
W 16:13 目が合った👀
H 16:13 何もするな。頼む
W 16:14 しないよ。会釈しただけ
#家でもサブ
H 16:15 今すぐ帰る🏃
W 16:15 ゆっくりでいいよ。|ガソリン入れてくる
W 16:16 車は今日から私がメイン
W 16:16 あなたは、家でもサブね
W 16:16 @おつかれさま！
''',398:'''
#お前、浮気してるだろ
H 23:05 お前、浮気してるだろ😡
H 23:05 土曜の昼、駅前のホテル
H 23:06 ラウンジで男といたよな
W 23:09 うん。会ってたよ
#何回だ
H 23:09 認めるんだな
H 23:09 何回だ
W 23:10 3回
H 23:10 最低だな
#慰謝料払えよ
H 23:11 離婚だ。慰謝料払えよ
W 23:12 わかった
W 23:12 その前にひとつだけ
W 23:12 相手の名字、聞かないの？
#早川さん
H 23:13 興味ない
H 23:13 どうせ職場の男だろ
W 23:13 早川さん
W 23:19 6分たったよ⏰
#まゆさんの旦那さん
W 23:19 知ってる名字だった？
H 23:20 だれだよ、それ
W 23:20 まゆさんの旦那さん
H 23:21 まゆってだれ
#テーブルの上
W 23:21 あなたが土曜に会ってる人
H 23:22 知らない
W 23:22 じゃあ、私たちのテーブル
W 23:22 厚いファイル、あったでしょ
#報告書
W 23:23 デートに見えた？
W 23:23 あれ、調査会社の報告書📁
H 23:24 調査？
#62ページ
W 23:24 早川さんが頼んだの
W 23:25 あなたとまゆさんの3か月ぶん
W 23:25 写真つきで62ページ📸
H 23:26 …誤解だ
#相談
H 23:27 相談に乗ってただけ
W 23:27 毎週土曜の13時から16時
W 23:28 相談って、部屋とるんだ🏨
H 23:29 @汗
#だれが見たの
W 23:30 それより、土曜のこと
W 23:30 だれが見てたの？
H 23:31 同僚。たまたま見たって
W 23:32 その同僚、報告書に載ってた
#土曜のぶん
W 23:33 土曜のぶんも、きのう届いた
W 23:33 『13:12 1階ロビー|対象者（夫）、植木の陰から|ラウンジの妻をのぞく』
W 23:34 これ、あなただよね
#見られてたよ
H 23:36 …なんであそこにいた
W 23:36 3回目は、わざとそこにしたの
W 23:37 自分の目で見たかったから
W 23:37 のぞいてるあなたも、|見られてたよ👀
#話し合おう
H 23:38 @ごめんなさい
H 23:38 話し合おう
W 23:39 話し合ったよ
W 23:39 早川さんと3回
#通知が2通
W 23:40 今週、通知が2通出るから📮
W 23:40 あなたには早川さんから
W 23:40 まゆさんには私から
H 23:41 通知って、金か
#払う人
W 23:41 うん。慰謝料
W 23:41 『払えよ』って言ってたよね
W 23:42 払う人、あなただったね💸
H 23:42 待って。離婚はしないよな
#それだけは賛成
W 23:43 23時11分のあなたが言ってた
W 23:43 『離婚だ』って
W 23:43 それだけは
W 23:43 @さんせい！
'''}
def pages(n):
    P=[]
    for l in RAW[n].strip().split('\n'):
        if l[0]=='#':P.append((l[1:],[]));continue
        w,t,x=l.split(' ',2);P[-1][1].append(('R' if w=='W' else 'L',t,'s' if x[0]=='@' else 't',x[1:] if x[0]=='@' else x.replace('|','\n')))
    return P
_i=globals()['isem'];globals()['isem']=lambda c:_i(c) or c in '⏰⛽'
if __name__=='__main__':
    import tate
    for n in RAW:
        o=f'/home/claude/work/x{n}';shutil.rmtree(o,ignore_errors=True);os.makedirs(o);ic=linephoto.icon(str(n));V=[]
        for k,(ti,L) in enumerate(pages(n),1):
            im=page(n,k,L,ic);im.save(f'{o}/{k:02d}.jpg',quality=94,subsampling=0);V.append(im)
        # 2列に、縦の長さをそろえて並べる
        cw=800;half=-(-len(V)//2);H=[0,0];pos=[]
        f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
        for i,v in enumerate(V):
            c=0 if i<half else 1;h=int(v.height*cw/v.width);pos.append((c*(cw+20)+10,H[c],h));H[c]+=h+52
        s=Image.new('RGB',(2*cw+40,max(H)),(70,70,74));d=ImageDraw.Draw(s)
        for i,v in enumerate(V):
            x,y,h=pos[i];s.paste(v.resize((cw,h),Image.LANCZOS),(x,y+42));d.text((x+8,y+21),f'{i+1}枚目',font=f,fill='white',anchor='lm')
        s.save(f'/home/claude/work/tate/No{n}_LINE.jpg',quality=92);print(n,len(V),s.size)
