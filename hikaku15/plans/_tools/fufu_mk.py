import json,os
R='/home/claude/buzz_report/hikaku15/plans'
d=json.load(open(R+'/index.json'));L=d['plans'] if isinstance(d,dict) else d
no=max(x['no'] for x in L)+1 if not any(x.get('title','').startswith('国別、いちばんよく見る夫婦の体型') for x in L) else [x['no'] for x in L if x.get('title','').startswith('国別、いちばんよく見る夫婦の体型')][0]
D=f'{R}/{no}';os.makedirs(D+'/images/raw',exist_ok=True)
C=[("jp","日本","夫は身長171cmくらいの中肉。妻は158cmくらいで細身"),
("kr","韓国","夫は174cmくらいで、やや引きしまった中肉。妻は161cmくらいで細め"),
("cn","中国","夫は172cmくらいの中肉で、おなかが少しだけ出ている。妻は160cmくらいの標準体型"),
("in","インド","夫は165cmくらいで手足は細く、おなかだけ少し出ている。妻は153cmくらいの小柄で標準体型"),
("vn","ベトナム","夫は168cmくらいで細身。妻は156cmくらいで細身"),
("th","タイ","夫は170cmくらいの中肉。妻は158cmくらいで、ややふっくら"),
("us","アメリカ","夫は177cmくらいの大柄で、おなかがしっかり出ている。妻は163cmくらいで、ふっくら"),
("mx","メキシコ","夫は170cmくらいで、がっしりしておなかが出ている。妻は157cmくらいで、ふっくら"),
("br","ブラジル","夫は174cmくらいで、少しがっしり。妻は161cmくらいで、ややふっくら"),
("gb","イギリス","夫は178cmくらいで、おなかが少し出ている。妻は164cmくらいで、ややふっくら"),
("fr","フランス","夫は178cmくらいの中肉。妻は164cmくらいで細め"),
("de","ドイツ","夫は180cmくらいの大柄で、おなかが少し出ている。妻は166cmくらいの標準〜ややしっかりした体型"),
("it","イタリア","夫は176cmくらいの中肉で、おなかが少しだけ出ている。妻は163cmくらいの標準体型"),
("nl","オランダ","夫は183cmくらいの高身長で、すらっとした中肉。妻は170cmくらいの高身長で標準体型"),
("se","スウェーデン","夫は180cmくらいで、しっかりした中肉。妻は167cmくらいの標準体型"),
("ru","ロシア","夫は176cmくらいで、がっしり。妻は165cmくらいで、ややふっくら"),
("eg","エジプト","夫は172cmくらいで、おなかが出ている。妻は160cmくらいで、ふっくら"),
("ng","ナイジェリア","夫は170cmくらいで細めの引きしまった体。妻は160cmくらいで標準〜ややふっくら"),
("au","オーストラリア","夫は179cmくらいの大柄で、おなかが出ている。妻は165cmくらいで、ややふっくら"),
("to","トンガ","夫は177cmくらいで、とても大柄で体に厚みがある。妻は167cmくらいで、大柄でふっくら")]
T='国別、いちばんよく見る夫婦の体型'
rule="横長3:2の実写の写真。明るいライトグレーの無地のスタジオ背景、やわらかい光。40代の夫婦を1組。同じ夫婦を2回並べる：画面の左半分に「正面を向いて並んで立つ2人」、右半分に「同じ2人が横向き（左向き）で並んで立つ姿」。頭からくつまで全身が入る。服は2人とも、白い無地の半そでTシャツ（透けない厚手）と黒い長ズボン、白いスニーカー。腕は自然に下ろし、おだやかな笑顔。体型は誇張せず、現実にいる人の自然な範囲で。ばかにした見せ方にしない。画面の上のほう（全体の上15%）は、あとで文字を入れるので何も置かずに空けておく。文字・国旗・ロゴは入れない。"
pr=[];pages=[]
for i,(cc,name,body) in enumerate(C,1):
    p=f"{rule}\n\n夫婦：{name}でよく見かける雰囲気の、{name}の40代の夫婦。{body}。\n\nこの画像を1枚だけ生成してください。"
    pr.append(p)
    open(f'{D}/{i:02d}.md','w').write(f"# {i}/20｜{name}\n\n{p}\n\n（あとでClaudeが入れる文字：国旗と「{name}」）\n\n【{i}/20】の画像を1枚だけ生成してください。\n")
    pages.append(dict(page=i,cc=cc,name=name,body=body,file=f'{i:02d}.md'))
json.dump(pr,open(D+'/prompts_chatgpt.json','w'),ensure_ascii=False,indent=1)
open(D+'/common.md','w').write(f"# No.{no} {T}\n\n参考投稿No.368「国別、男性が好む女性の体型。」と同じ見せ方（1枚に1か国、国旗と国名、同じ服・同じ背景の全身写真）で、切り口を「その国でいちばんよく見る夫婦の体型」に変えたもの。案：Claude。架空の夫婦で、全員成人。\n\n体型は、各国の成人の平均身長と平均BMIのおおよその傾向をもとにしたイメージ（数字は画像に入れない。投稿前に統計で確かめる）。特定の国をばかにする見せ方はしない。\n\n{rule}\n\n作り方：普通のChatGPTで、1枚ごとに新しいチャットで作る（続けて作ると質が落ちるため）。国旗と国名はClaudeがあとで重ねる。\n\n画像はまだ作らないでください。\n\nこれは全スライドの共通設定を伝えるためのプロンプトです。\n\nこれから各スライドの指示を出すので、次の指示を待ってください。\n\n共通設定を理解した段階では画像生成を開始しないでください。\n")
json.dump(dict(plan_no=no,folder=str(no),project=T,created='2026-12-15',made_by='Claude',format='country_couple',format_name='横長3:2・1枚に1か国・夫婦の正面と横向き・20枚',image_count=20,aspect_ratio='3:2',generator='普通のChatGPT（写真）＋Claude（国旗・国名）',reference_posts=[dict(no=368,title='国別、男性が好む女性の体型。',used_for='1枚1か国・国旗と国名・同じ服と背景の全身写真という見せ方')],pages=pages),open(D+'/project.json','w'),ensure_ascii=False,indent=1)
L[:]=[x for x in L if x['no']!=no]
L.append(dict(no=no,folder=str(no),title=T,created='2026-12-15',gafu_id='',style_name='実写（普通のChatGPT・1枚ごとに新しいチャット）',pages=20,aspect_ratio='3:2',format='country_couple',format_name='横長3:2・1枚に1か国・夫婦の正面と横向き・20枚',status='指示文作成済み・画像は普通のChatGPTで作成中',maker='claude',acc='やまつる',similar=[191,216]))
json.dump(d,open(R+'/index.json','w'),ensure_ascii=False,indent=1);print(no)
