# 新しい写真なしLINE案の登録： python3 regline.py 443 （中身は META に書く。先に line2.py N で画像を作る）
import sys,os,json,shutil,line2
R='/home/claude/buzz_report/hikaku15/plans/'
META={443:dict(title='義母から「妊娠おめでとう」とLINEが来た。私は妊娠していない。',other='義母',src='A2.md',similar=[402,425,367],date='1/16(土)の10:02〜10:45（2027年）',
 memo='何も知らない義母のお祝いが、1つずつ夫の不倫の証言になる（口止め→30万→産婦人科→腰までの髪→うその出張→「2人で行くからいい」→電話の後ろの声）。夫は一度も出ない。最後は「離婚おめでとう」と、夫の言葉「2人で行くからいい」を義母が嫁に言って終わる。12/26に本人が選んだ案。',
 people='妻（右・緑・既読つき）：30代、結婚5年、子どもなし。敬語で短く返す。絵文字なし。\n・義母（左・濃い灰色）：60代。上の帯の表示名は「お義母さん」。🎉👶を使う。7枚目で絵文字が消え、15・16枚目で1つずつ戻る。アイコンは花。\n・夫「大輔」38歳と不倫相手は画面に出ない。不倫相手とおなかの子を責める言葉は入れない。')}
try:
    from meta_line import M;META.update(M)
except ImportError:pass
n=int(sys.argv[1]);m=META[n];d=f'{R}{n}';P=line2.pages(n);N=len(P);o=m['other']
os.makedirs(d+'/images',exist_ok=True)
for k,(t,L) in enumerate(P,1):
    s=[f'# {k}/{N}｜{t}','','共通設定（common.md）のトーク画面のデザインで描く。写真は使わない。','','① 画面に並べるもの（上から順に。この文字だけを正確に描く）：','']
    for w,tm,kind,x in L:
        if kind=='d':s.append(f'・日付の表示（まん中に小さな帯）：「{x}」');continue
        who='妻（右の緑の吹き出し・既読つき）' if w=='R' else f'{o}（左の濃い灰色の吹き出し）'
        s.append(f"・{'妻' if w=='R' else o}が送ったスタンプ（{'右側・既読つき' if w=='R' else '左側'}）{tm}：犬のスタンプ「{x}」" if kind=='s' else f'・{who}{tm}：「'+x.replace('\n','／')+'」')
    s+=['','② 「／」は改行の位置（「／」の文字は描かない）。',f'③ 保存先：images/{k:02d}.jpg','']
    open(f'{d}/{k:02d}.md','w').write('\n'.join(s));shutil.copy(f'/home/claude/work/x{n}/{k:02d}.jpg',d+'/images/')
tail=open('/home/claude/work/newline/'+m['src']).read();tail=tail[tail.index('## 狙い'):]
open(d+'/common.md','w').write(f'''# 共通設定：{m['title']}

・本物のLINEに近いダークモードのトーク画面。No.398・No.403（写真なし版）と同じ縮尺・色・書体。
・写真・スクリーンショットは1枚も使わない。使うのは、文字・絵文字・自作の犬スタンプだけ。
・画像はClaudeが原稿から描く（plans/_tools/line2.py）。画像AIは使わない。
・これは架空の創作。登場人物は全員大人で、実在の人・会社・店とは関係ない。

## 登場人物
・{m['people']}

## 日時
{m['date']}。日付の帯は区切りのページだけに出す。

{tail}''')
F=f'LINEのトーク画面（ダークモード）・文字と絵文字とスタンプだけ・{N}枚'
q=R+'index.json';I=json.load(open(q));LL=I['plans'] if isinstance(I,dict) else I
LL[:]=[x for x in LL if x['no']!=n]
b=dict(title=m['title'],gafu_id='オリジナル',style_name='本物のLINEに近いダークモードのトーク画面（No.398・No.403の写真なし版と同じ縮尺・色）',pages=N,status=f'全{N}枚作成済み',memo=m['memo'],page_labels=[t for t,_ in P],created=m.get('created','2026-12-31'),maker='claude',acc='うみつる',similar=m['similar'],aspect_ratio='可変（上下をトリミング）',format='LINE',format_name=F,cover=f'{n}/images/01.jpg',img_gen='claude',img_gen_src='記録',img_gen_note='トーク画面・文字はClaudeが描画。',generated_pages=list(range(1,N+1)),img_by=[{'ai':'Claude','role':'LINE画面'}])
LL.append({'no':n,'folder':str(n),**b})
json.dump(I,open(q,'w'),indent=2,ensure_ascii=False);open(q,'a').write('\n')
p={'plan_no':n,'folder':str(n),'project':m['title'],**{k:v for k,v in b.items() if k not in('title','pages','page_labels')},'image_count':N,'bot_instruction':'画像はClaudeが描画済み。画像AIで作り直さない。','fiction_notice':'架空の創作。登場人物は全員成人。','pages':[{'page':k,'label':f'{k}/{N}','title':t,'file':f'{k:02d}.md','image':f'images/{k:02d}.jpg','generated':True} for k,(t,_) in enumerate(P,1)]}
json.dump(p,open(d+'/project.json','w'),indent=2,ensure_ascii=False);open(d+'/project.json','a').write('\n');print(n,N)
