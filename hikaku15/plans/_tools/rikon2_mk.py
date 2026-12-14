# 離婚の偏見（やり直し版）：｜区切りテキスト → 投稿案。使い方: mk.py <no> <txt> <maker> <made_by>
import sys,json,os
no=int(sys.argv[1]);maker=sys.argv[3];made=sys.argv[4]
R='/home/claude/buzz_report/hikaku15/plans';D=f'{R}/{no}';os.makedirs(D,exist_ok=True)
T=DS=AS=None;rows=[]
for l in open(sys.argv[2]).read().split('\n'):
    a=l.strip().split('｜')
    if a[0]=='TITLE':T=a[1]
    elif a[0]=='DESIGN':DS='｜'.join(a[1:])
    elif a[0]=='ASPECT':AS=a[1]
    elif a[0].isdigit() and len(a)>=6:rows.append(a[1:6])
assert len(rows)==20,len(rows)
open(D+'/common.md','w').write(f'''# 共通設定｜{T}（全20枚）

文章とデザインの案：**{made}**。「離婚した原因に対する偏見」のやり直し版（2026/12/14）。画像がメインで、夫婦2人の関係性がひと目で分かる象徴的な1シーンを、1枚に1つの離婚理由で見せる。
架空の創作。登場人物は全員成人。実在の人物・企業・商品・ロゴは出さない。

## デザイン（{made}の指定）
{DS}

## 画像の規格：{AS}、全20枚
・1枚に、夫婦2人（成人の男女）の1シーンだけ。部屋や家具で説明せず、2人の配置・向き・距離・ポーズ・表情・たとえで見せる。
・夫と妻は、全20枚で同じ顔・髪型・服（同じ2人だと分かるように）。服は普通の大人の服。**裸・下着・露出、性的な接触や行為は描かない。**
・画像に入れる文字は、NN.md で指定した「見出し」と「3行」だけ。1文字も変えない。3行目（オチ）は強調する（色はデザインの指定どおり）。全20枚で文字の位置・大きさ・色をそろえる。
・それ以外の文字（説明・看板・スマホ画面の字）は入れない。スマホは背面だけ。手は左右1本ずつ、指は5本。

## 制作開始
「投稿案No.{no}の1〜20枚目を作って」と言われたら、この common.md と 01.md〜20.md を順に読み、1ページ1枚ずつ作って hikaku15/plans/{no}/images/NN.jpg に保存する。

画像はまだ作らないでください。

これは全スライドの共通設定を伝えるためのプロンプトです。

これから各スライドの指示を出すので、次の指示を待ってください。

共通設定を理解した段階では画像生成を開始しないでください。
''')
pages=[]
for i,(h,pic,a,b,c) in enumerate(rows,1):
    open(f'{D}/{i:02d}.md','w').write(f'''# {i}/20｜{h}

共通設定（common.md）のデザイン・規格どおりに、【{i}/20】を{AS}で1枚だけ描いてください。

① 見出し：{h}
② 絵（夫婦2人の1シーン）：{pic}
③ 3行（1文字も変えない。3行目がオチで強調）：
　「{a}」
　「{b}」
　「{c}」
④ 注意：指定以外の文字は入れない。露出・性的な接触は描かない。夫と妻の顔・服は前のページとそろえる。手は左右1本ずつ、指は5本。

【{i}/20】の画像を1枚だけ生成してください。
''')
    pages.append(dict(page=i,head=h,picture=pic,lines=[a,b,c],file=f'{i:02d}.md'))
fmt=f'{AS}・1枚に離婚理由1つ・夫婦2人の象徴的な1シーン＋3行・20枚'
json.dump(dict(plan_no=no,folder=str(no),project=T,created='2026-12-14',made_by=made,format='rikon_symbol',format_name=fmt,image_count=20,aspect_ratio=AS,generator='チャッピー',design=DS,bot_instruction='common.md を読み（この段階では生成しない）、01.md〜20.md を順に読んで1ページ1枚ずつ生成し、images/NN.jpg に保存する。全20枚を作り終えるまで止まらない。',fiction_notice='登場人物はすべて架空の成人。露出・性的描写なし。',pages=pages),open(D+'/project.json','w'),ensure_ascii=False,indent=1)
f=R+'/index.json';d=json.load(open(f));L=d['plans'] if isinstance(d,dict) else d
L[:]=[x for x in L if x['no']!=no]
L.append(dict(no=no,folder=str(no),title=T+('' if '偏見' in T else '（離婚の偏見）'),created='2026-12-14',gafu_id='',style_name=DS[:40]+'…',pages=20,aspect_ratio=AS,format='rikon_symbol',format_name=fmt,status=f'指示文作成済み（{made}案）・画像はチャッピーに依頼',maker=maker,acc='うみつる',similar=[n for n in (196,197,198,207,208,209) if n!=no]))
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print('ok',no,T,AS)
