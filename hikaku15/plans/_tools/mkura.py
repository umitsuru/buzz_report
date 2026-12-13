# 使い方: python3 mkura.py <no> <maker> <made_by>   （plans/<no>/neta.txt を読んで投稿案ファイルを作る）
import sys,json,os,shutil,re
no,maker,madeby=int(sys.argv[1]),sys.argv[2],sys.argv[3]
R='/home/claude/buzz_report/hikaku15/plans/';D=R+f'{no}/'
o={'pages':{}}
for l in open(D+'neta.txt',encoding='utf-8').read().split('\n'):
    l=l.strip()
    if l.startswith('T｜'):o['T']=l[2:]
    elif l.startswith('U｜'):o['U']=l[2:]
    elif l.startswith('C｜'):o['C']=l[2:]
    else:
        m=re.match(r'^@(\d+)｜(.*)$',l)
        if m:
            p=m.group(2).split('｜');q=lambda s:re.sub(r'^「|」$','',s.strip())
            o['pages'][int(m.group(1))]=dict(h=p[0],scene=p[1],who=p[2],line=q(p[3]),inner=q(p[4]),telop=p[5].strip())
assert len(o['pages'])==20,len(o['pages'])
T=o['T'];job=T.split('が、')[0]
os.makedirs(D+'ref',exist_ok=True)
for f in os.listdir(R+'155/ref'): shutil.copy(R+'155/ref/'+f,D+'ref/'+f)
open(D+'common.md','w').write(f'''# 共通設定｜{T}（正方形1:1・20枚・つやっぽい大人向け青年漫画）

## 作品
- タイトル：{T}
- コンセプト：{job}として働く「うみつる」が、仕事中に見てしまう、表に出せない裏側。うみつるは顔色ひとつ変えず、心の声でだけツッコむ
- 投稿案No.155（ナース）・No.146（キャディー）・No.107（高級旅館）の、職場を替えた別バージョン。形式と、主人公うみつるの顔・髪型は同じ
- 参考画像：https://buzz-report.pages.dev/hikaku15/plans/{no}/ref/107_01.jpg、…/ref/107_20.jpg（うみつるの顔・髪型・画風）、…/ref/146_05.jpg、…/ref/146_09.jpg（札・吹き出し・心の声の置き方）。服と場所は今回の指定に替える
- 架空の創作です。登場人物・店・会社はすべて架空の成人で、実在の人物・団体とは関係ない

## 画風：少し色気のある、大人向けのつやっぽいカラー青年漫画（No.107・146・155と同じ）
- 大人の自然な骨格、色っぽい目元、つやのある髪と唇。見栄・欲・気まずさが目線と口角で伝わる
- 下世話さはセリフと状況だけで出す。裸、下着姿、性的な行為、露出の多い服、キス、性的な接触は描かない
- 漫画として明確な線を残し、写真・3DCGにはしない。顔芸や白目はしない

## 画像の仕様（20枚共通）
- 正方形1:1（1080×1080）。コマ割りなしの1枚絵
- 左上に小さな黒い角丸の札で白い文字のページ番号「n/20」、その右に白い札で黒い文字の見出し
- 下のテロップは絵の中に描かない（Claudeがあとでプログラムで付ける）

## 吹き出しの決まり
- ふつうのセリフ：白いなめらかな楕円。しっぽは小さく細い三角で、話している人の口に向ける
- 先に話す人を左上、心の声を右下に置く
- 心の声：ふちが点線の丸い吹き出し。小さな丸を2〜3個つなげて、必ずうみつるの頭に向ける
- 電話・機械の声：整ったギザギザの楕円に、細い稲妻形のしっぽ

## 文字のルール
- 指定のセリフ・心の声・見出し・ページ番号、名札の「うみつる」だけを1文字も変えずに入れる
- それ以外の文字（店名・看板・ロゴ・書類・スマホ画面の読める文字）は描かない。スマホは背面だけ

## 登場人物（20枚で統一）
- うみつる（主人公）：30歳。つやのある真っ黒なストレートの髪を、あごの下までのボブにしている（まん中分け、前髪なし）。色白。落ち着いた二重の目、左目の下に小さなほくろ。いつもおだやかな営業用のほほえみ。胸に「うみつる」の名札
- うみつるの服装と舞台：{o['U']}
- 何度も出る人物：{o['C']}
- そのほかの人物はページごとの指定どおり（全員架空の成人）
- 手は左右1本ずつ、指は5本

画像はまだ作らないでください。

これは全スライドの共通設定を伝えるためのプロンプトです。

これから各スライドの指示を出すので、次の指示を待ってください。

共通設定を理解した段階では画像生成を開始しないでください。
''')
pages=[];tel=[]
for i in range(1,21):
    p=o['pages'][i];tel.append(p['telop'])
    open(D+f'{i:02d}.md','w').write(f'''# {i}/20｜{p['h']}

共通設定（common.md）の画風・人物・仕様どおりに、【{i}/20】を正方形1:1で1枚だけ描いてください。

① ページ番号：「{i}/20」
② 見出しの札：「{p['h']}」
③ 場面・絵：{p['scene']}
④ セリフ（{p['who']}）（左上・先に読む。しっぽは話者に向ける）：「{p['line']}」
⑤ 心の声（うみつる）（右下・あとに読む。点線の丸い吹き出しから小さな丸をうみつるの頭へ）：「{p['inner']}」
⑥ 名札：うみつるの胸にひらがなで「うみつる」
⑦ 注意：指定の文字だけを1文字も変えずに入れる。看板・ロゴ・書類・スマホ画面の読める文字は描かない。露出や性的な接触はなし。手は左右1本ずつ、指は5本
⑧ 下のテロップ（Claudeがあとで付ける。絵の中には描かない）：「{p['telop']}」

【{i}/20】の画像を1枚だけ生成してください。
''')
    pages.append({'page':i,'label':f'{i}/20','title':p['h'],'file':f'{i:02d}.md'})
fn='正方形1:1・1枚絵＋吹き出し・つやっぽい大人向け青年漫画・20枚'
pj={'plan_no':no,'folder':str(no),'base_url':f'https://buzz-report.pages.dev/hikaku15/plans/{no}/','project':T,'created':'2026-12-12','made_by':madeby,'format':'aruaru','format_name':fn,'image_count':20,'aspect_ratio':'1:1','initial_mode':'wait_for_explicit_generate_command','generator':'普通のChatGPT（絵）＋Claude（下のテロップ）','bot_instruction':'common.md を読み、ref で画風とうみつるの顔を確認し、01.md〜20.md を1枚ずつ正方形1:1で生成して images/raw/NN.jpg に保存する（下のテロップはClaudeが付ける）。全20枚。','fiction_notice':'架空の創作。登場人物はすべて架空の成人。実在の店・人物とは無関係。性的な描写・露出なし。','reference_posts':['投稿案No.155・No.146・No.107（職場を替えた別バージョン）'],'style':{'gafu_id':'plan-046','name':'つやっぽい大人向け青年漫画（No.107・146・155と同じ）','reference_image':f'https://buzz-report.pages.dev/hikaku15/plans/{no}/ref/107_01.jpg'},'memo':'3つのAI（ChatGPT・Gemini・Claude）で同じお題を出し合った案の1つ（2026/12/12）','post_text_ideas':[T.replace('20選','')],'telops':tel,'pages':pages}
open(D+'project.json','w').write(json.dumps(pj,ensure_ascii=False,indent=2)+'\n')
q=R+'index.json';raw=[x for x in json.load(open(q)) if x['no']!=no]
raw.append({'no':no,'folder':str(no),'title':T,'created':'2026-12-12','gafu_id':'plan-046','style_name':'つやっぽい大人向け青年漫画','pages':20,'aspect_ratio':'1:1','format':'aruaru','format_name':fn,'status':'指示文完成・画像は普通のChatGPTで作成中','maker':maker,'acc':'うみつる','similar':[n for n in (160,155,146,131,107,173,174,175) if n!=no]})
raw.sort(key=lambda x:x['no']);open(q,'w').write(json.dumps(raw,ensure_ascii=False,indent=2)+'\n');print(no,T)
