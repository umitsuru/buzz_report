import json,os,sys;sys.path.insert(0,'/home/claude/work/body');from data import *
R='/home/claude/buzz_report/hikaku15/plans'
for no,c in PLANS.items():
    for i,p in enumerate(c['P']):
        for s in p[1:]:
            assert len(s)<=21,(no,i+1,s,len(s))
    D=f'{R}/{no}';os.makedirs(D+'/images/raw',exist_ok=True)
    rule=(f"写真のルール：正方形1:1の実写写真。日本人の成人女性（25〜35歳）が1人、正面を向いて自然に立つ全身写真（頭のてっぺんから足先まで入れる。上下に少し余白）。服は全員同じ：{c['wear']}。{c['bg']}、やわらかい自然光。うすく自然なメイク、おだやかな表情。ページごとに別の女性（顔・髪型を変える）。体型の特徴は誇張せず、現実にいる人の範囲で自然に。体のラインを強調するポーズや露出はしない。文字・ロゴ・枠は一切入れない（あとで付ける）。ばかにした描き方はしない。")
    pr=[]
    pages=[]
    for i,p in enumerate(c['P'],1):
        body=f"【{i}/20】{p[0]}\n・体型：{hint(p[0])}\n・文字は入れない。"
        end=f"【{i}/20】の画像を1枚だけ生成してください。"
        pr.append((f"これから20枚、女性の体型タイプごとの全身写真を1枚ずつ作ります。\n\n{rule}\n\n" if i==1 else "同じルールで次をお願いします（正方形1:1、全身、同じ服、同じ背景、文字なし、前のページとは別の女性）。\n\n")+body+"\n\n"+end)
        open(f'{D}/{i:02d}.md','w').write(f"# {i}/20｜{p[0]}\n\n{body}\n・下の3行（Claudeが入れる）：{p[1]}／{p[2]}／{p[3]}\n\n{end}\n")
        pages.append(dict(page=i,name=p[0],lines=list(p[1:]),file=f'{i:02d}.md'))
    json.dump(pr,open(D+'/prompts_chatgpt.json','w'),ensure_ascii=False,indent=1)
    open(D+'/common.md','w').write(f"# No.{no} {c['title']}\n\n参考投稿No.364「女の顔に対する偏見」の型（1枚に1タイプ＋3行）を、女性の体型に置きかえたアレンジ。文章の案：{c['ai']}。架空の創作で、登場人物は全員成人。\n\n切り口：{c['twist']}\n\n{rule}\n\n仕上げ：Claudeが正方形の写真の上にタイプ名、下に3行（偏見2つ＋オチ）の帯を付けて、縦長3:4（1080×1440）にする。\n\n画像はまだ作らないでください。\n\nこれは全スライドの共通設定を伝えるためのプロンプトです。\n\nこれから各スライドの指示を出すので、次の指示を待ってください。\n\n共通設定を理解した段階では画像生成を開始しないでください。\n")
    json.dump(dict(plan_no=no,folder=str(no),project=c['title'],created="2026-12-14",made_by=c['ai']+"（文章）＋Claude",format="type_3lines",format_name="縦長3:4・1枚に1タイプ・全身写真＋3行・20枚",image_count=20,aspect_ratio="3:4",generator="普通のChatGPT（写真）＋Claude（文字・配置）",reference_posts=[dict(no=364,title="女の顔に対する偏見",used_for="1枚1タイプ＋偏見2つ→ギャップのオチの型")],twist=c['twist'],pages=pages),open(D+'/project.json','w'),ensure_ascii=False,indent=1)
f=R+'/index.json';d=json.load(open(f));L=d['plans'] if isinstance(d,dict) else d
for no,c in PLANS.items():
    if any(x['no']==no for x in L): continue
    L.append(dict(no=no,folder=str(no),title=c['title'],created="2026-12-14",gafu_id="",style_name="実写（普通のChatGPT）＋文字はClaude",pages=20,aspect_ratio="3:4",format="type_3lines",format_name="縦長3:4・1枚に1タイプ・全身写真＋3行・20枚",status=f"指示文作成済み（{c['ai']}案）・画像は普通のChatGPTで作成中",maker="claude",acc="やまつる",similar=[364,192,357]+[n for n in PLANS if n!=no]))
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print('ok')
