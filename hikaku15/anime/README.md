# アニメ版（動画作成）

投稿案（plans）の漫画を、1コマ＝1カットの横長アニメにするための置き場。

- index.json：アニメ版の一覧
- NNN/common.md：全カット共通の絵の設定（チャッピー用）
- NNN/frames/CC.md：カットCCの元絵の指示（チャッピー用、16:9・文字なし）
- NNN/video/CC.md：カットCCの動画の指示（Grok Imagine用）
- NNN/cuts.json：カットの台本（ページ・コマ・セリフ・声・秒数・字幕）
- NNN/images/CC.jpg：元絵、NNN/clips/CC.mp4：動画、NNN/out/：つないだ完成品

流れ：Claudeが指示を書く → チャッピーが元絵 → ClaudeがチェックしてGrokで動画化 → Claudeがつないで字幕を入れる
