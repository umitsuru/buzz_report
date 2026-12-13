# 使い方: python3 mkhgt.py <no> <data.json> <maker> <made_by>   マッチングアプリ×身長の本音（写真20枚＋文字はClaudeが重ねる）
import sys,json,os
no,src,maker,madeby=int(sys.argv[1]),sys.argv[2],sys.argv[3],sys.argv[4]
R='/home/claude/buzz_report/hikaku15/plans/';D=R+f'{no}/'
d=json.load(open(src));T=d['title'];P=d['pages'];assert len(P)==20,len(P)
os.makedirs(D+'images/raw',exist_ok=True)
open(D+'common.md','w').write(f'''# 共通設定｜{T}（縦長4:5・20枚・実写ふうの写真＋文字）

## 作品
- タイトル：{T}
- コンセプト：架空のマッチングアプリのプロフィール（実写ふうの写真・ニックネーム・年齢・身長・職業・年収）と、それを見た異性たちの本音（心の声）を1枚に並べる。男性は160〜185cmの6つ×2タイプ（12枚）、女性は155〜170cmの4つ×2タイプ（8枚）。全員「惜しい人」
- {madeby}の案。参考投稿No.349（男と女の身長に対する偏見）の別バージョン。デザインと切り口は新しくする
- デザイン：{d['design']}
- 架空の創作です。登場人物・アプリはすべて架空で、全員25歳以上の成人。実在の人物・アプリ・ブランドとは関係ない

## 作り方（大事）
- チャッピーが作るのは「写真だけ」。文字・枠・アイコン・帯は、あとでClaudeがプログラムで重ねる
- 写真には、文字・数字・字幕・ロゴ・透かし・吹き出し・アプリの画面の枠を一切入れない

## 写真の仕様（20枚共通）
- 縦長3:4（1080×1440）。実写ふうの自然なスナップ写真。日本のマッチングアプリに本人がのせそうな、少し素人っぽい写真
- 主役は1人。日本人の成人。ページごとに別の人（顔・髪型・服を変える）
- 指定の身長が伝わるように撮る：低い人は、まわりの物（ドア・カウンター・冷蔵庫・となりの人の肩など）と比べて小柄に見える。高い人は、ドアのわくや天井に近く、足が長く見える
- 顔は画面の上半分に入れる（あとで下に文字を重ねることがある）
- スマホやパソコンの画面の中身は描かない。看板や服の文字、ブランドのロゴは描かない
- 露出の多い服は描かない（タンクトップの場面も、ふつうのスポーツウェアとして健全に）
- 手は左右1本ずつ、指は5本

画像はまだ作らないでください。

これは全スライドの共通設定を伝えるためのプロンプトです。

これから各スライドの指示を出すので、次の指示を待ってください。

共通設定を理解した段階では画像生成を開始しないでください。
''')
pages=[]
for n,p in enumerate(P,1):
    V='\n'.join(f'　・「{v}」' for v in p['voices'])
    other='女性' if p['sex']=='男' else '男性'
    open(D+f'{n:02d}.md','w').write(f'''# {n}/20｜{p['sex']} {p['height']}cm（{p['type']}）

共通設定（common.md）のルールどおりに、【{n}/20】の写真を1枚だけ作ってください。文字は入れません。

① 写真（縦長3:4・実写ふう・文字なし）
　主役：{p['age']}歳の{'男性' if p['sex']=='男' else '女性'}。身長{p['height']}cm。{p['job']}
　内容：{p['photo']}
　身長{p['height']}cmに見えるように、まわりの物や人との大きさの比で伝える
② あとでClaudeが重ねる文字（写真には入れない）
　プロフィール：{p['name']}（{p['age']}）／{p['height']}cm／{p['job']}／年収{p['income']}／「{p['bio']}」
　惜しいポイント：{p['type']}
　{other}たちの本音：
{V}
　判定：「{p['verdict']}」
③ 注意：文字・数字・字幕・ロゴ・透かし・吹き出し・アプリの枠は一切入れない。他のページとはちがう顔・髪型。手は左右1本ずつ、指は5本
④ 保存先：hikaku15/plans/{no}/images/raw/{n:02d}.jpg

【{n}/20】の写真を1枚だけ生成してください。
''')
    q=dict(p);q.update({'page':n,'label':f'{n}/20','title':f"{p['sex']}{p['height']}cm・{p['type']}",'file':f'{n:02d}.md'});pages.append(q)
pj={'plan_no':no,'folder':str(no),'base_url':f'https://buzz-report.pages.dev/hikaku15/plans/{no}/','project':T,'created':'2026-12-13','made_by':madeby,'image_count':20,'aspect_ratio':'4:5','format':'app_height','format_name':'縦長4:5・マッチングアプリのプロフィール写真＋異性の本音・20枚','initial_mode':'wait_for_explicit_generate_command','generator':'チャッピー（写真）＋Claude（文字）','design':d['design'],'bot_instruction':f'common.md を読み（生成しない）、01.md〜20.md を1つずつ読んで、文字なしの写真を1ページ1枚ずつ縦長3:4で生成し、images/raw/NN.jpg に保存する。全20枚を作る。文字はClaudeがあとで重ねる。','fiction_notice':'架空の創作。登場人物・アプリはすべて架空、全員25歳以上の成人。','reference_posts':['参考投稿No.349'],'pages':pages}
open(D+'project.json','w').write(json.dumps(pj,ensure_ascii=False,indent=2)+'\n')
raw=json.load(open(R+'index.json'));raw=[x for x in raw if x['no']!=no]
raw.append({'no':no,'folder':str(no),'title':T+f'（{madeby}案）','created':'2026-12-13','gafu_id':'実写','style_name':'実写ふうの写真＋文字','pages':20,'aspect_ratio':'4:5','format':'app_height','format_name':pj['format_name'],'status':'指示文のみ（画像はまだ）','maker':maker,'acc':'やまつる','similar':[]})
open(R+'index.json','w').write(json.dumps(raw,ensure_ascii=False,indent=2)+'\n')
print('ok',no,T)
