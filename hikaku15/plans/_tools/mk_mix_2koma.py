import json,os,re,shutil
R='/home/claude/buzz_report/hikaku15/plans'
L=json.load(open(R+'/index.json'))
T='2コマ漫画20本（大人のネタ編・厳選版）'
ex=[x['no'] for x in L if x.get('title')==T];no=ex[0] if ex else max(x['no'] for x in L)+1
D=f'{R}/{no}';os.makedirs(D+'/images',exist_ok=True);os.makedirs(D+'/ref',exist_ok=True)
ORDER=[(219,1),(220,1),(219,2),(220,2),(219,5),(221,6),(219,8),(220,8),(219,9),(220,9),(219,11),(221,8),(219,14),(220,11),(219,15),(219,16),(219,17),(219,18),(220,20),(219,20)]
def people(src,p):
    t=open(f'{R}/{src}/{p:02d}.md').read().split('このページの人物')[-1]
    w=re.search(r'^・女性[^：]*：(.+)$',t,re.M);m=re.search(r'^・男性[^：]*：(.+)$',t,re.M)
    return (w.group(1).strip() if w else '（このページに女性の主役は出てこない）',m.group(1).strip() if m else '（このページに男性の主役は出てこない）')
pages=[];src_list=[]
f=lambda ls:'\n'.join(f'・{a}：「{b}」' for a,b in ls)
for i,(s,p) in enumerate(ORDER,1):
    pj=json.load(open(f'{R}/{s}/project.json'))['pages'][p-1]
    t,k1,l1,k2,l2=pj['title'],pj['koma1'],pj['lines1'],pj['koma2'],pj['lines2']
    w,m=people(s,p)
    if i==8:
        l2=[['奥の別の女性',b] for a,b in l2]; k2=k2.rstrip('。')+'（奥の女性は、茶髪のロングに白いTシャツ。彼女とは別人）'
    if i==6: m='黒髪の短いツーブロック、グレーのジャケット'
    if i==12: w='黒髪のツインテール、オレンジのワンピース'
    note='。絵の中の『』の文字は、紙や画面の上の文字として横書きで、1文字も変えずに描く' if ('『' in k1+k2 or '「' in k1+k2) else ''
    open(f'{D}/{i:02d}.md','w').write(f"""# {i}/20：{t}

共通設定（common.md）の画風とレイアウトに従い、投稿案No.{no}の【{i}/20】の2コマ漫画を、縦長3:4で1枚だけ描いてください。

【右上のページ番号】「{i}/20」：タイトルの枠の中の右端（タイトルの文字と重ならない位置）に、小さめの数字で「{i}/20」

① タイトル（いちばん上の枠）：「{t}」
② 1コマ目（上のコマ）の絵：{k1}
③ 1コマ目のセリフ（縦書きの吹き出し。話者の名前は描かない。先に話す人の吹き出しを右に、あとに話す人の吹き出しを左に置く）：
{f(l1)}
④ 2コマ目（下のコマ）の絵：{k2}{note}
⑤ 2コマ目のセリフ（縦書きの吹き出し。話者の名前は描かない）：
{f(l2)}
⑥ 演出：1コマ目はふつうの場面、2コマ目でずれが一目で分かるようにする。2コマ目の人物の表情（汗、固まる、ぽかん）は、点の目と眉と口だけで描く。絵は上手に描きすぎず、素人の2コマ漫画のようにちょっと雑に
⑦ 注意点：縦長3:4。タイトルの枠と2つのコマの枠を描く。署名、ロゴ、指定以外の文字は描かない。性的な描写・裸・下着姿は描かない。服は全員ふつうに着ている。スマホは、画面の文字が指定されているとき以外は背面だけ

※このページの人物（ページごとに別のカップル・夫婦。ほかのページと同じ人に見えないように、髪型と服をこのとおりにする）
・女性：{w}
・男性：{m}
・このページに出てこない人は描かない。全員おとな。手は左右1本ずつ、指は5本

【{i}/20】の画像を1枚だけ生成してください。
""")
    pages.append(dict(page=i,label=f'{i}/20',title=t,koma1=k1,lines1=l1,koma2=k2,lines2=l2,file=f'{i:02d}.md',source=f'No.{s}の{p}枚目',woman=w,man=m))
    src_list.append(f'No.{s}-{p}')
c=open(f'{R}/219/common.md').read().replace('2コマ漫画20本（大人のネタ編・第4弾）',T).replace('plans/219/ref/',f'plans/{no}/ref/')
c=c.replace('小物（見守りカメラ、明細書、おみくじなど）','小物（栄養ドリンク、ラブホ無料券、開封厳禁の箱など）')
c=c.replace('【20枚の連続性】','【20枚の統一感（この投稿案でいちばん大事）】\n・No.219〜221の3本から選んだネタを1本にまとめた厳選版。元の3本は画風が少しずつちがったが、この投稿案では20枚すべてを同じ1つの画風・同じ枠・同じ文字の大きさでそろえる\n\n【20枚の連続性】')
open(D+'/common.md','w').write(c)
for fn in ('01.jpg','06.jpg'): shutil.copy(f'{R}/219/ref/{fn}',f'{D}/ref/{fn}')
o=json.load(open(f'{R}/219/project.json'))
o.update(plan_no=no,folder=str(no),base_url=f'https://buzz-report.pages.dev/hikaku15/plans/{no}/',project=T,created='2026-12-15',made_by='Claude（Fable 5.2）がNo.219〜221から本人の選んだ20本をまとめた',
 history='2026/12/15作成。No.219（Claude）13本・No.220（ChatGPT）5本・No.221（Gemini）2本から本人が厳選。元の3本はボツ。ページの出どころは pages[].source',pages=pages,sources=src_list)
o['style']['reference_image']=f'https://buzz-report.pages.dev/hikaku15/plans/{no}/ref/01.jpg';o['style']['reference_images']=[f'https://buzz-report.pages.dev/hikaku15/plans/{no}/ref/01.jpg',f'https://buzz-report.pages.dev/hikaku15/plans/{no}/ref/06.jpg']
json.dump(o,open(D+'/project.json','w'),ensure_ascii=False,indent=1)
L[:]=[x for x in L if x['no']!=no]
for x in L:
    if x['no'] in (219,220,221): x['botsu']=True; x['botsu_note']=f'2026/12/15 ネタを厳選してNo.{no}にまとめたためボツ'
L.append(dict(no=no,folder=str(no),title=T,created='2026-12-15',gafu_id='No.72',style_name='素人っぽいちょっと下手でゆるい2コマ漫画（No.20・94と同じ）',pages=20,aspect_ratio='3:4',format='2koma',format_name='縦長3:4・タイトル枠＋縦2コマ・1枚1本・20枚',status='指示文のみ（画像はチャッピーかアストラで統一して作り直す予定）',maker='claude',acc='やまつる',similar=[20,94,156,219,220,221],img_gen='未定'))
json.dump(L,open(R+'/index.json','w'),ensure_ascii=False,indent=1);print(no)
for pg in pages: print(pg['page'],pg['source'],pg['title'],'|',pg['woman'],'|',pg['man'])
