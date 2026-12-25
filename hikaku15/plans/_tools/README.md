# 投稿案づくりの道具（Claude用）

新しいチャットでは、このフォルダを /home/claude/work にコピーして使う（パスは /home/claude/buzz_report 前提）。

- sheet.py N 列数：投稿案No.Nの画像を並べた確認用シート（/home/claude/work/sheet_NNN.jpg）。環境変数Wで1枚の幅
- band_photo.py N：実写形式（No.83・92）の上の黒い帯を大きく描き直す。images/raw の元画像から。BIG={2,14,20}のページは大きな時期バッジ
- mosaic082.py：LINE形式の1枚目の名前にモザイク（No.82用。images/raw/01.jpg から）
- renum073.py：画像右上のページ番号を描き直す（ページを増やしたとき）
- make086_087.py の write()：エッセイ漫画・比較漫画の投稿案を書き出す共通関数（make088〜092は exec で読み込んで使う）
- manga3lib.py：3コマ縦長（No.51系）の page() と save()
- make089.py（上下比較）、make090.py（LINEグループ）、make092.py（実写・頭の上の数字）、make084_085.py（3コマ）：形式ごとの見本
- send_chappy.js：チャッピーにメッセージを送るJS

- linemk.py / linephoto.py：LINE形式のトーク画面を原稿（NN.md）から描く。写真とアイコンは plans/NNN/assets/ のものをはめこむ。使い方：python3 linemk.py 397
- `tate.py N [開始-終了]`：チャットで見せる用のまとめ画像（2列の縦長。長いときは2枚以上に分ける）。2026/12/25からこの形で見せる
