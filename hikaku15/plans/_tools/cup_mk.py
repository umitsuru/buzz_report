import json,os
R='/home/claude/buzz_report/hikaku15/plans';no=199;D=f'{R}/{no}';os.makedirs(D+'/images/raw',exist_ok=True)
CUPS="ABCDEFGHIJ"
C=[["jp","日本"],["us","アメリカ"],["ru","ロシア"],["ng","ナイジェリア"]]
# 星（1〜5）：国ごとの「人気度」＝作者の勝手なイメージ（データではない）
S={"jp":{"s":[3,4,5,5,4,4,3,2,2,1],"p":[2,3,3,4,4,3,3,2,2,1]},
   "us":{"s":[2,2,3,4,5,5,4,4,3,3],"p":[1,2,3,3,4,4,5,4,4,3]},
   "ru":{"s":[3,4,5,5,4,4,3,2,2,1],"p":[1,2,2,3,3,3,2,2,1,1]},
   "ng":{"s":[1,2,2,3,3,3,3,3,2,2],"p":[2,3,4,4,5,5,5,5,4,4]}}
LOOK="左から順に、①日本人の女性（黒髪のストレート）②アメリカの白人女性（金髪のポニーテール）③ロシアの女性（明るい亜麻色の長い髪）④ナイジェリアの女性（黒い編みこみの髪）"
rule=("写真のルール：横長3:2の実写写真。細い白い縦線3本で、同じ幅の縦長の枠4つに区切る。"+LOOK+"。4人とも25〜30歳の成人女性で、ページごとに別の人。4人とも同じ服：白い無地の半そでTシャツ（体に合ったサイズ。透けない厚手）＋黒いレギンス＋はだし。4人とも正面を向いて、腕を自然に下ろして立つ（頭からひざ下まで）。背景は明るいライトグレーの無地の壁、同じ照明。おだやかな笑顔。ポーズで体を強調しない。体型は現実にいる人の自然な範囲で、誇張しない。下着や肌の露出はなし。文字・国旗・ロゴは一切入れない（あとで付ける）。")
pr=[];pages=[]
for k,c in enumerate(CUPS):
    for t,tn,desc in (("s","スレンダー","全体にほっそりした細身の体型"),("p","ぽっちゃり","全体にふっくら丸みのある体型（おなか・腰・太ももにもやわらかい丸みがある）")):
        i=len(pages)+1
        body=f"【{i}/20】{c}カップ × {tn}\n・4人とも：{desc}。胸の大きさは、下着のサイズでいう{c}カップ相当（Tシャツの上から自然に分かる程度）\n・文字は入れない。"
        end=f"【{i}/20】の画像を1枚だけ生成してください。"
        pr.append((f"これから20枚、体型の見本写真を1枚ずつ作ります（服のサイズ選びの参考にするような、落ち着いた見本写真です。登場人物は全員成人）。\n\n{rule}\n\n" if i==1 else "同じルールで次をお願いします（横長3:2、縦4分割、左から日本・アメリカ・ロシア・ナイジェリア、同じ服、正面、文字なし）。\n\n")+body+"\n\n"+end)
        stars={cc:S[cc][t][k] for cc,_ in C}
        open(f'{D}/{i:02d}.md','w').write(f"# {i}/20｜{c}カップ × {tn}\n\n{body}\n・あとで付ける文字（Claude）：見出し「{c}カップ × {tn}」、各枠に国旗・国名・人気度の星（日本{stars['jp']}／アメリカ{stars['us']}／ロシア{stars['ru']}／ナイジェリア{stars['ng']}）\n\n{end}\n")
        pages.append(dict(page=i,cup=c,type=tn,head=f"{c}カップ × {tn}",stars=stars,file=f'{i:02d}.md'))
json.dump(pr,open(D+'/prompts_chatgpt.json','w'),ensure_ascii=False,indent=1)
title="国別・カップ数×体型の人気度（勝手なイメージ）"
open(D+'/common.md','w').write(f"# No.{no} {title}\n\n参考投稿No.368「国別、男性が好む女性の体型」から発想した別の切り口。A〜Jカップ×（スレンダー／ぽっちゃり）＝20枚。1枚を縦に4つに区切り、日本・アメリカ・ロシア・ナイジェリアの女性を並べ、国ごとの「人気度」を星1〜5で付ける。星はデータではなく作者の勝手なイメージ（画像の下にも小さく明記）。架空の創作で、登場人物は全員成人。服を着た立ち姿のみで、露出・体を強調するポーズはなし。\n\n{rule}\n\n仕上げ：Claudeが見出し・国旗・国名・星をプログラムで重ねる（3:2）。\n\n画像はまだ作らないでください。\n\nこれは全スライドの共通設定を伝えるためのプロンプトです。\n\nこれから各スライドの指示を出すので、次の指示を待ってください。\n\n共通設定を理解した段階では画像生成を開始しないでください。\n")
json.dump(dict(plan_no=no,folder=str(no),project=title,created="2026-12-14",made_by="Claude",format="cup_4countries",format_name="横長3:2・縦4分割（4か国）・星の人気度・20枚",image_count=20,aspect_ratio="3:2",generator="普通のChatGPT（写真）＋Claude（文字・配置）",countries=C,stars_note="星は作者の勝手なイメージ（データではない）",reference_posts=[dict(no=368,title="国別、男性が好む女性の体型",used_for="国別に体型を並べる発想")],pages=pages),open(D+'/project.json','w'),ensure_ascii=False,indent=1)
f=R+'/index.json';d=json.load(open(f));L=d['plans'] if isinstance(d,dict) else d
if not any(x['no']==no for x in L):
    L.append(dict(no=no,folder=str(no),title=title,created="2026-12-14",gafu_id="",style_name="実写（普通のChatGPT）＋文字はClaude",pages=20,aspect_ratio="3:2",format="cup_4countries",format_name="横長3:2・縦4分割（4か国）・星の人気度・20枚",status="指示文作成済み・画像は普通のChatGPTで作成中",maker="claude",acc="やまつる",similar=[191,192,193,194,195]))
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print('ok')
