import json,os,sys;sys.path.insert(0,'/home/claude/work/rikon');from data import *
R='/home/claude/buzz_report/hikaku15/plans'
for no,c in PLANS.items():
    for i,p in enumerate(c['P']):
        for s in p[1:4]:
            assert len(s)<=21,(no,i+1,s,len(s))
    D=f'{R}/{no}';os.makedirs(D+'/images/raw',exist_ok=True)
    rule=(f"写真のルール：横長3:2の実写写真。{c['look']}。登場するのは30〜50代の日本人の大人の男女（ページごとに別の人）。全員きちんと服を着ている（長袖など。露出なし、下着や裸は描かない）。場面は気まずさや色気を表情・距離・小道具で伝えるだけで、抱き合う・キスなどの接触は描かない。スマホは背面だけ（画面は描かない）。文字・ロゴ・ブランドの柄・看板の文字は一切入れない（あとで付ける）。実在の人物に似せない。")
    pr=[];pages=[]
    for i,p in enumerate(c['P'],1):
        body=f"【{i}/20】{p[0]}\n・場面：{p[4]}\n・文字は入れない。"
        end=f"【{i}/20】の画像を1枚だけ生成してください。"
        pr.append((f"これから20枚、夫婦のドラマのワンシーンのような写真を1枚ずつ作ります（架空の創作。登場人物は全員成人）。\n\n{rule}\n\n" if i==1 else "同じルールで次をお願いします（横長3:2、実写、服を着た大人、文字なし、前のページとは別の人）。\n\n")+body+"\n\n"+end)
        open(f'{D}/{i:02d}.md','w').write(f"# {i}/20｜{p[0]}\n\n{body}\n・下の3行（Claudeが入れる）：{p[1]}／{p[2]}／{p[3]}\n\n{end}\n")
        pages.append(dict(page=i,head=p[0],lines=list(p[1:4]),photo=p[4],file=f'{i:02d}.md'))
    json.dump(pr,open(D+'/prompts_chatgpt.json','w'),ensure_ascii=False,indent=1)
    open(D+'/common.md','w').write(f"# No.{no} {c['title']}\n\n「〇〇に対する偏見」シリーズの新作。1枚＝離婚の原因1つ。文章の案：{c['ai']}。架空の創作で、登場人物は全員成人。俗っぽい裏読みで笑わせるが、露骨な性描写・裸は入れない。DVなど深刻な被害は題材にしない。\n\n切り口：{c['twist']}\n\n{rule}\n\n仕上げ：Claudeが写真の下に見出しと3行を付けて、縦長3:4（1080×1440）にする。\n\n画像はまだ作らないでください。\n\nこれは全スライドの共通設定を伝えるためのプロンプトです。\n\nこれから各スライドの指示を出すので、次の指示を待ってください。\n\n共通設定を理解した段階では画像生成を開始しないでください。\n")
    json.dump(dict(plan_no=no,folder=str(no),project=c['title'],created="2026-12-14",made_by=c['ai']+"（文章）＋Claude",format="cause_3lines",format_name="縦長3:4・1枚に離婚の原因1つ・写真＋3行・20枚",image_count=20,aspect_ratio="3:4",generator="普通のChatGPT（写真）＋Claude（文字・配置）",style=c['style'],twist=c['twist'],pages=pages),open(D+'/project.json','w'),ensure_ascii=False,indent=1)
f=R+'/index.json';d=json.load(open(f));L=d['plans'] if isinstance(d,dict) else d
for no,c in PLANS.items():
    if any(x['no']==no for x in L): continue
    L.append(dict(no=no,folder=str(no),title=c['title'],created="2026-12-14",gafu_id="",style_name="実写（普通のChatGPT）＋文字はClaude",pages=20,aspect_ratio="3:4",format="cause_3lines",format_name="縦長3:4・1枚に離婚の原因1つ・写真＋3行・20枚",status=f"指示文作成済み（{c['ai']}案）・画像は普通のChatGPTで順番待ち",maker="claude",acc="うみつる",similar=[n for n in PLANS if n!=no]))
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print('ok')
