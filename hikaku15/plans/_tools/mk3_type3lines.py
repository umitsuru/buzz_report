# 1枚1タイプ＋3行の投稿案を作る汎用ビルダー。使い方: mk3.py <no> <txt> <maker> <made_by>
# txt: TITLE｜ / DESIGN｜ / ASPECT｜ / SUBJECT｜(絵に描くものの共通ルール) / ACC｜ / SIMILAR｜1,2 / REF｜no｜title｜used_for / HEADLABEL｜見出しの呼び名 / rows: 番号｜見出し｜絵｜文1｜文2｜オチ
import sys,json,os
no=int(sys.argv[1]);maker=sys.argv[3];made=sys.argv[4]
R='/home/claude/buzz_report/hikaku15/plans';D=f'{R}/{no}';os.makedirs(D,exist_ok=True)
M={};rows=[]
for l in open(sys.argv[2]).read().split('\n'):
    a=l.strip().split('｜')
    if a[0].isdigit() and len(a)>=6:rows.append(a[1:6])
    elif len(a)>=2:M[a[0]]='｜'.join(a[1:])
N=len(rows);assert N==20,N
for r in rows:
    for s in r[2:]:assert len(s)<=22,(s,len(s))
T,DS,AS,SUB=M['TITLE'],M['DESIGN'],M['ASPECT'],M['SUBJECT']
open(D+'/common.md','w').write(f'''# 共通設定｜{T}（全{N}枚）

文章とデザインの案：**{made}**（2026/12/15）。
架空の創作。{M.get('FICTION','登場人物は全員、架空の成人。')}実在の人物・学校・企業・商品・ロゴは出さない。

## デザイン
{DS}

## 絵に描くもの（全{N}枚共通）
{SUB}

## 画像の規格：{AS}、全{N}枚
・画像に入れる文字は、NN.md で指定した「見出し」と「3行」だけ。1文字も変えない（プログラムで重ねてよい）。3行目（オチ）を強調する。全{N}枚で文字の位置・大きさ・色をそろえる。
・それ以外の文字（説明・看板・スマホ画面の字・ロゴ）は入れない。スマホは背面だけ。手は左右1本ずつ、指は5本。
・**裸・下着・水着、露出の多い服、体を強調するポーズ、性的な接触は描かない。**

## 制作開始
「投稿案No.{no}の1〜{N}枚目を作って」と言われたら、この common.md と 01.md〜{N:02d}.md を順に読み、1ページ1枚ずつ作って hikaku15/plans/{no}/images/NN.jpg に保存する。

画像はまだ作らないでください。

これは全スライドの共通設定を伝えるためのプロンプトです。

これから各スライドの指示を出すので、次の指示を待ってください。

共通設定を理解した段階では画像生成を開始しないでください。
''')
pages=[]
for i,(h,pic,a,b,c) in enumerate(rows,1):
    open(f'{D}/{i:02d}.md','w').write(f'''# {i}/{N}｜{h}

共通設定（common.md）のデザイン・規格どおりに、【{i}/{N}】を{AS}で1枚だけ描いてください。

① 見出し：{h}
② 絵：{pic}
③ 3行（1文字も変えない。3行目がオチで強調）：
　「{a}」
　「{b}」
　「{c}」
④ 注意：指定以外の文字は入れない。露出・体を強調するポーズは描かない。手は左右1本ずつ、指は5本。

【{i}/{N}】の画像を1枚だけ生成してください。
''')
    pages.append(dict(page=i,head=h,picture=pic,lines=[a,b,c],file=f'{i:02d}.md'))
fmt=f'{AS}・1枚に1タイプ・絵＋3行・{N}枚'
refs=[]
if 'REF' in M:
    r=M['REF'].split('｜');refs=[dict(no=int(r[0]),title=r[1],used_for=r[2])]
json.dump(dict(plan_no=no,folder=str(no),project=T,created='2026-12-15',made_by=made,format='type_3lines',format_name=fmt,image_count=N,aspect_ratio=AS,generator='チャッピー',design=DS,bot_instruction=f'common.md を読み（この段階では生成しない）、01.md〜{N:02d}.md を順に読んで1ページ1枚ずつ生成し、images/NN.jpg に保存する。全{N}枚を作り終えるまで止まらない。',fiction_notice='登場人物はすべて架空。露出・性的描写なし。',reference_posts=refs,pages=pages),open(D+'/project.json','w'),ensure_ascii=False,indent=1)
f=R+'/index.json';d=json.load(open(f));L=d['plans'] if isinstance(d,dict) else d
L[:]=[x for x in L if x['no']!=no]
L.append(dict(no=no,folder=str(no),title=T,created='2026-12-15',gafu_id='',style_name=DS[:40]+'…',pages=N,aspect_ratio=AS,format='type_3lines',format_name=fmt,status=f'指示文作成済み（{made}案）・画像はチャッピーに依頼',maker=maker,acc=M.get('ACC','やまつる'),similar=[int(x) for x in M.get('SIMILAR','').split(',') if x]))
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print('ok',no,T)
