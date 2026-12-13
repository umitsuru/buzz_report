# 使い方: python3 mkyuru.py <no> <data.json> <maker> <made_by>   「〇〇を1分で読む（ゆるい絵で）」型（S-14 ヘタウマ真顔漫画・正方形・20枚）
import sys,json,os
no,src,maker,madeby=int(sys.argv[1]),sys.argv[2],sys.argv[3],sys.argv[4]
R='/home/claude/buzz_report/hikaku15/plans/';D=R+f'{no}/'
d=json.load(open(src));T=d['title'];P=d['pages'];assert len(P)==20,len(P)
os.makedirs(D,exist_ok=True)
tpl=open(R+'158/common.md').read()
a=tpl.index('## 画風');b=tpl.index('## 登場人物');c=tpl.index('画像はまだ作らないでください。')
mid=tpl[a:b].replace('差し色は、お嬢さんの着物のピンクのマーカーと、その場面の中心の物を1色だけ雑に塗る','差し色は1色だけ：'+d['accent']).replace('畳やふすまもゆがんでいる','建物や道具もゆがんでいる')
chars='\n'.join('- '+x.strip() for x in d['chars'].split('／'))
open(D+'common.md','w').write(f'''# 共通設定｜{T}（正方形1:1・20枚・ヘタウマ真顔漫画）

## 作品
- タイトル：{T}
- コンセプト：{d.get('source','')}。まじめな内容を、全員真顔のゆるいヘタウマの絵と、横の小さな書き込み（ツッコミ）で、ポップに20枚で読ませる
- 投稿済みの投稿案No.158（夏目漱石「こころ」を1分で読む）の別バージョン（{madeby}の案）。画風とページの作りは同じ
- 残酷な場面（戦い・死・処刑）は直接描かない。静かな絵で、それとなく伝える

{mid}## 登場人物・よく出る物（20枚で同じ見た目）
{chars}
- 手は左右1本ずつ、指は5本

'''+tpl[c:])
pages=[]
for n,p in enumerate(P,1):
    L='\n'.join(f'　・セリフ（{w}。しっぽは話している人の口に向ける）：「{t}」' for w,t in p['lines'])
    N='、'.join(f'「{x}」' for x in p['notes'])
    open(D+f'{n:02d}.md','w').write(f'''# {n}/20｜{p['head']}

共通設定（common.md）の画風・仕様・人物どおりに、【{n}/20】を1枚だけ描いてください。

① 上の黒い帯：左に見出し「{p['head']}」、右に「{n}/20」
② 絵（1コマ）：{p['scene']}
{L}
③ 小さな書き込み（人物や物の横に、小さな手書き文字で）：{N}。小さな書き込みは、白い角丸の四角（ふちの線なし）の上に黒い文字で、はっきり読める大きさで書く
④ 注意：正方形1:1。全員、点の目と1本線の口の真顔。指定の文字（見出し・セリフ・小さな書き込み）だけを1文字も変えずに入れる。手紙・本・看板・旗に読める文字は書かない。手は左右1本ずつ、指は5本

【{n}/20】の画像を1枚だけ生成してください。
''')
    pages.append({'page':n,'label':f'{n}/20','title':p['head'],'file':f'{n:02d}.md'})
pj=json.load(open(R+'158/project.json'))
pj.update({'plan_no':no,'folder':str(no),'base_url':f'https://buzz-report.pages.dev/hikaku15/plans/{no}/','project':T,'created':'2026-12-13','made_by':madeby,'fiction_notice':d.get('source','')+'。性的・暴力的な描写なし。','pages':pages})
open(D+'project.json','w').write(json.dumps(pj,ensure_ascii=False,indent=2)+'\n')
raw=json.load(open(R+'index.json'));raw=[x for x in raw if x['no']!=no]
b=[x for x in raw if x['no']==158][0]
e={k:b[k] for k in('gafu_id','style_name','pages','aspect_ratio','format','format_name')}
e.update({'no':no,'folder':str(no),'title':T,'created':'2026-12-13','status':'指示文のみ（画像はまだ）','maker':maker,'acc':'うみつる','similar':[158]})
raw.append(e);open(R+'index.json','w').write(json.dumps(raw,ensure_ascii=False,indent=2)+'\n')
for n,p in enumerate(P,1):
    if len(p['head'])>12: print('長い見出し',n,len(p['head']),p['head'])
    for w,t in p['lines']:
        if len(t)>18: print('長いセリフ',n,len(t),t)
    for x in p['notes']:
        if len(x)>14: print('長い書き込み',n,len(x),x)
print('ok',no,T)
