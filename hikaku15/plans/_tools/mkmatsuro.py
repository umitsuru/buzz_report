# 「〇〇で食っていけると思った△△の末路」20枚（リアル青年漫画・年齢＋見出し＋数字カウンター）の投稿案を作る
# 使い方: python3 mkmatsuro.py <no> <json> <maker(claude/gemini/chatgpt)> <made_by> <acc>
import sys,json,os,datetime
no=int(sys.argv[1]);J=json.load(open(sys.argv[2]));maker=sys.argv[3];made_by=sys.argv[4];acc=sys.argv[5]
R='/home/claude/buzz_report/hikaku15';D=f'{R}/plans/{no}';os.makedirs(D,exist_ok=True)
T=J['title'];CL=J['counter_label'];P=J['pages'];N=len(P)
STYLE='''**リアル寄りで、少し色気のある大人向けのカラー青年漫画。**
・大人の自然な骨格と等身。顔は写実寄りで、目元・まつ毛・唇・髪の束に艶がある。疲れたときのクマ、服のしわ、生活感も描く。感情は目線・口角・肩の落ち方で見せる（変な顔芸はしない）。
・漫画らしい細〜中太の主線をはっきり残す。写真・3DCG・萌え系のデフォルメ・ゆるい絵にしない。
・色は落ち着いたトーン（チャコール、ネイビー、くすんだローズ、ベージュ）。夜の店の暖色、深夜の部屋のスマホの光、朝の白い光を描き分ける。
・色気は「表情・しぐさ・服の質感」で出す。**裸・下着・胸元や脚の強調・性的な接触や行為は描かない。**服は場面に合った普通の大人の服。
・登場人物は全員成人。若いページでも大人の顔と体つきで描く。'''
c=f'''# 共通設定｜{T}（{N}枚・リアル青年漫画）

あなたはXのスライド投稿向けに、苦さと少しの救いがある日本の大人向け青年漫画を描く漫画家です。これは{N}枚共通の設定。共通設定を受け取った段階では**画像を作らないでください**。

## 作品の芯
『{T}』。{J.get('core','')}
年齢を追って**1枚1事件**でたどる全{N}枚。説教にせず、本人の具体的な選択と、その結果だけを見せる。
物語は架空。実在の人物・企業・サービス・商品名・ロゴは出さない。

## 画風
{STYLE}

## 登場人物（全ページで顔・髪・体つきを統一。年齢に合わせて自然に老ける）
・主人公：{J['hero']}
・支える人：{J['partner']}
・ほか：{J['others']}
毎ページ、主人公がいちばん目立つように描く。

## 画像の規格：正方形1:1、全{N}枚
・**1枚につき1場面だけ**。コマ割り・コラージュにしない。
・上の白い帯（高さ約12%）：左から「濃紺の丸に白い数字（ページ番号）」「赤い太字の年齢」「黒い太字の見出し」。文字はNN.mdの指定どおり。
・中央（約70%）：その場面を大きく1枚絵で描く。主人公の**心の声**を、白い雲形の吹き出し1個で入れる（しっぽは小さな丸を2〜3個、主人公の頭に向ける）。吹き出しはなめらかな形で、顔に重ねない。ほかのセリフは絵の中に入れない。
・下の薄いグレーの帯（約18%）：左に「青い角丸の話者ラベル＋その人の一言」。右に白い角丸の数字ボックス（上に小さく「{CL}」、下に大きくNN.mdの数字）。数字は、前のページより増えた・同じなら黒、減ったら赤。
・「{CL}」＝{J['counter_note']}。全ページ同じラベル・同じ位置・同じ大きさ。
・指定した文字（年齢・見出し・心の声・話者ラベル・一言・数字）だけを、1文字も変えずに入れる。それ以外の文字（字幕・説明・看板・スマホ画面の細かい字）は入れない。スマホやパソコンの画面は、読めないぼかしか背面で。
・手は左右1本ずつ、指は5本。物を持つ手の数が増えないように。

## 制作開始
ユーザーが「投稿案No.{no}の1〜{N}枚目を作って」と言ったら、このcommon.mdと各NN.mdを順に読み、1ページ1枚ずつ生成して hikaku15/plans/{no}/images/NN.jpg に保存する。

画像はまだ作らないでください。

これは全スライドの共通設定を伝えるためのプロンプトです。

これから各スライドの指示を出すので、次の指示を待ってください。

共通設定を理解した段階では画像生成を開始しないでください。
'''
open(f'{D}/common.md','w').write(c)
pages=[]
for i,p in enumerate(P,1):
    m=f'''# {i}/{N}｜{p['age']} {p['head']}

共通設定（common.md）の画風・規格・人物どおりに、【{i}/{N}】を正方形1:1で1枚だけ描いてください。

① 上の白い帯：濃紺の丸に白い数字「{i}」、赤い年齢「{p['age']}」、黒い見出し「{p['head']}」
② 絵（1場面）：{p['scene']}
③ 心の声（主人公。白い雲形の吹き出し1個、しっぽの丸は主人公の頭へ）：「{p['thought']}」
④ 下の帯：左に話者ラベル「{p['who']}」と一言「{p['line']}」。右の数字ボックスは、上に小さく「{CL}」、下に大きく「{p['counter']}」{'（赤い数字）' if p.get('red') else '（黒い数字）'}
⑤ 注意：{p.get('note','')}指定の文字だけを1文字も変えずに入れる。ほかの文字は入れない。裸・下着・露出の強調・性的な接触は描かない。手は左右1本ずつ、指は5本。主人公の顔を前のページとそろえる。

【{i}/{N}】の画像を1枚だけ生成してください。
'''
    open(f'{D}/{i:02d}.md','w').write(m)
    pages.append({'page':i,'label':f'{i}/{N}','age':p['age'],'title':p['head'],'thought':p['thought'],'who':p['who'],'line':p['line'],'counter':p['counter'],'file':f'{i:02d}.md'})
today=datetime.date.today().isoformat()
pj={'plan_no':no,'folder':str(no),'base_url':f'https://umitsuru.github.io/buzz_report/hikaku15/plans/{no}/','project':T,'created':today,'made_by':made_by,'format':'matsuro_counter','format_name':'正方形1:1・年齢＋見出し＋数字カウンターで追う20枚の末路漫画（リアル青年漫画）','image_count':N,'aspect_ratio':'1:1','initial_mode':'wait_for_explicit_generate_command',
'bot_instruction':f'common.md を読み（この段階では生成しない）、01.md〜{N:02d}.md を順に読んで1ページ1枚ずつ正方形1:1で生成し、images/NN.jpg に保存する。全{N}枚を作り終えるまで止まらない。画風はリアル寄りの大人向けカラー青年漫画（露出・性的描写なし）。',
'fiction_notice':'登場人物・出来事・金額はすべて架空。登場人物は全員成人。露出・性的描写なし。',
'reference_posts':[{'no':350,'folder':'hikaku15/posts/20261213_2131582323145752921','title':'バンドで食っていけると思った男の末路','used_for':'年齢＋見出し、心の声、下の帯の一言と数字カウンターという構成のみ参考。人物・セリフ・物語・絵柄は別物。'}],
'style':{'gafu_id':'','ref_post_no':350,'name':'リアル寄りで少し色気のある大人向けカラー青年漫画','reference_role':'レイアウトのみ','defined_in':'common.md'},
'counter_label':CL,'counter_note':J['counter_note'],'pages':pages}
open(f'{D}/project.json','w').write(json.dumps(pj,ensure_ascii=False,indent=2)+'\n')
ip=f'{R}/plans/index.json';raw=json.load(open(ip));L=raw if isinstance(raw,list) else raw['plans']
L[:]=[e for e in L if e.get('no')!=no]
L.append({'gafu_id':'No.350','style_name':'リアル寄りの大人向けカラー青年漫画（参考No.350はレイアウトのみ）','pages':N,'aspect_ratio':'1:1','format':'matsuro_counter','format_name':pj['format_name'],'no':no,'folder':str(no),'title':T,'created':today,'status':'指示文のみ（画像はチャッピーが作成中）','maker':maker,'acc':acc,'similar':J.get('similar',[46])})
open(ip,'w').write(json.dumps(raw,ensure_ascii=False,indent=2)+'\n')
for p in P:
    for k,mx in (('head',16),('thought',20),('line',20)):
        if len(p[k])>mx+2: print('long',k,p[k])
print('ok',no,T)
