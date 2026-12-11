# 上下比較15枚シリーズ データベース（hikaku15）

Xの「上下で比べる15枚の画像シリーズ」の参考投稿を集める棚です。公開サイトのナビやページからはリンクしません。

サイト（上のメニューで行き来できます）
- 参考投稿：https://umitsuru.github.io/buzz_report/hikaku15/ （`posts/` の中身を自動で読み込んで表示）
- 画風カタログ：https://umitsuru.github.io/buzz_report/hikaku15/studio/ （GAFU-01〜10）
- 投稿案：https://umitsuru.github.io/buzz_report/hikaku15/plans/ （Claudeが作った10枚漫画のプロンプト。説明は `plans/README.md`）

## 役割分担

| 担当 | やること |
|---|---|
| グロッキー（Grok bot） | 投稿を探して、**生データ（本文・数字・画像・返信）をそのまま保存するだけ**。分析・要約・感想は書かない |
| Claude | 画像を見て分析し、`analysis.md`・`catalog.md`・`neta.md` を書く。新ネタを考える |

グロッキーは `index.html`・`analysis.md`・`catalog.md`・`neta.md`・`studio/`・`plans/` に触れないでください。

## フォルダ構成

```
hikaku15/
├─ README.md            この説明（グロッキーは変更しない）
├─ index.html           閲覧ページ（Claudeが管理）
├─ catalog.md           全投稿の一覧と傾向（Claudeが更新）
├─ neta.md              既出ネタ・制作中ネタ・提案済みネタ（Claudeが更新）
├─ studio/              画風カタログ（GAFU-01〜10）
├─ plans/               投稿案（10枚漫画のプロンプト。Claudeが管理）
├─ posts/numbers.json  参考投稿の固定番号（No.）。一度付けた番号は変えない
└─ posts/
   └─ 20261120_1234567890123456789/   ← 収集日（JST）_元投稿のID
      ├─ raw.json       グロッキーが書く生データ
      ├─ img/01.jpg …   グロッキーが保存する画像（スレッド全体の出てくる順）
      └─ analysis.md    Claudeが書く分析
```

## グロッキーが集める投稿

- 1つの投稿＋セルフリプのスレッドで、**画像が合計8枚以上**ある「比較シリーズ」
  - 例：画像の隅に「1/15」「2/15」のような番号がある／上下や左右に2つの人物・家庭を並べて比べている／「〇〇 vs 〇〇」「〇〇な人と〇〇な人」
- 日本語の投稿で、投稿から7日以内
- 表示回数10万以上、またはいいね1,000以上
- 1回の収集で最大5件。数字の大きい順
- すでに `posts/` に同じIDのフォルダがあれば追加しない
- 自分のアカウント（@umitsuru_fire、@yamatsullu）の比較シリーズ投稿は、数字の条件に関係なく全部集める（`own: true`）

## 画像の保存

- X は1投稿に画像が最大4枚なので、15枚シリーズはセルフリプのスレッドに分かれています。**元投稿から最後のセルフリプまでたどり、全部の画像を出てくる順に** `img/01.jpg`、`img/02.jpg` … と保存
- できるだけ元のサイズ（`name=orig`）で保存。形式は jpg / png / webp のどれでもよい
- 動画やGIFは保存しなくてよい（`raw.json` の `note` に「動画あり」と書く）

## raw.json の形式

```json
{
  "id": "元投稿のID",
  "url": "https://x.com/…/status/…",
  "own": false,
  "collected_at": "2026-11-20T19:00:00+09:00",
  "author": { "name": "表示名", "handle": "@id", "followers": 12345 },
  "posted_at": "2026-11-18T21:03:00+09:00",
  "metrics": { "views": 0, "likes": 0, "reposts": 0, "quotes": 0, "replies": 0, "bookmarks": 0 },
  "text": "元投稿の本文を全文そのまま（改行・絵文字・ハッシュタグも）",
  "thread": [
    { "id": "元投稿のID", "text": "本文", "images": ["01.jpg", "02.jpg", "03.jpg", "04.jpg"] },
    { "id": "セルフリプのID", "text": "本文", "images": ["05.jpg", "06.jpg", "07.jpg", "08.jpg"] }
  ],
  "image_count": 15,
  "top_replies": [ { "text": "返信本文そのまま", "likes": 0 } ],
  "top_quotes": [ { "text": "引用投稿の本文そのまま", "likes": 0 } ],
  "note": "取れなかった項目や気づいたこと（なければ空）"
}
```

- 数字が読み取れないときは `null`。推測で埋めない
- `top_replies` はいいねの多い順に最大10件、`top_quotes` は最大5件。アカウント名は入れない

## 参考投稿の整理（毎回の収集のあとに必ずやる。2026/12/10〜）

`posts/` に置く参考投稿は、次の2つだけにします。グロッキーは、新しい投稿を保存したあと、毎回この整理をしてください。

1. **表示回数が800万を超えた投稿は、ずっと残す**（`raw.json` の `metrics` の表示回数で判定。100件の数には入れない）
2. **それ以外の投稿は、最新の100件だけ残す**（`posts/numbers.json` の番号が大きい順に100件）。101件目より古いものは、フォルダごと削除する

- 判定に使うのは、そのときの最新の表示回数。表示回数を更新して800万を超えた投稿は、1.に移る（消さない）
- 番号は詰めない。`numbers.json` の行は消さず、そのまま残す（欠番になる）
- 表示回数が読めない投稿、`numbers.json` にまだ番号がない投稿は消さない
- 自分のアカウント（`own: true`）の投稿も同じルール
- プログラムを動かせるときは `python3 hikaku15/tools/prune_posts.py --apply` で同じ整理ができる（`--apply` なしだと、消す対象を表示するだけ）。そのあと `python3 hikaku15/tools/make_bundle.py` で `posts/bundle.json` を作り直す
- `hikaku15/refkeep/` は、消した投稿のうち、投稿案が画風の参考にしている画像の退避場所。グロッキーは触らない
- 消すのは `hikaku15/posts/` の中の古いフォルダだけ。`plans/`・`studio/`・`refkeep/`・`feedback/` などは消さない

## 消さないもの

`hikaku15/` は**削除しない**でください（上の「参考投稿の整理」で消す `posts/` の古いフォルダだけが例外）。なお、`trends/`（最新トレンド画像投稿）は2026/12/11で終了・削除済みなので、作り直さないでください。

## 投稿の番号（No.）

- 番号は `posts/numbers.json` に記録した固定番号。投稿を整理で消しても、番号は詰めずに欠番にする
- グロッキーは新しい投稿を保存したら、`numbers.json` の `numbers` に「フォルダ名: 今の最大の番号+1」を1行追加する（ほかの行は変えない）
- 書き忘れた投稿も、サイトでは最大の番号の次から仮の番号で表示される。Claudeが気づいたときに numbers.json に追記する
