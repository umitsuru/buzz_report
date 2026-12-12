# buzz_report

トップページ（`/`）は、スライド投稿ラボの投稿案ページ（`hikaku15/plans/`）へ転送します。

**サイトの公開先（2026/12/11〜）**：Cloudflare Pages（https://buzz-report.pages.dev/ ）。main に保存されるたびに `.github/workflows/cloudflare-pages.yml` が自動で公開します（変わったファイルだけ送る）。`old_v*`（古い版）・`raw/`（文字なしの写真）・25MB超のファイルは公開しません（GitHubには残ります）。GitHub Pages（umitsuru.github.io/buzz_report/）は2026/12/12に停止しました。古いURLはすべて buzz-report.pages.dev に書き換え済みです。

## 最新トレンド画像投稿（終了）

`trends/`（Xの画像トレンドを毎日6時・19時にまとめるページ）は、2026/12/11で終了し、フォルダを削除しました。**`trends/` を作ったり更新したりしないでください。** 過去の中身はGitHubの履歴に残っています。

## 上下比較15枚データベース（スライド投稿ラボ）

`hikaku15/` は「上下で比べる15枚の画像シリーズ」の参考投稿と投稿案の置き場です。集め方と保存形式は [hikaku15/README.md](hikaku15/README.md) です。

## 検索エンジンに載せない（2026/12/11〜）

このサイトは検索エンジンに載せません。**新しくHTMLのページを作るときは、`<head>` の中に必ず次の1行を入れてください。**

```html
<meta name="robots" content="noindex,nofollow,noarchive,noimageindex">
```

`robots.txt`（全部の見回りを断る設定）と `_headers`（Cloudflareで全ファイルに「検索に載せない」を付ける設定）も置いてあります。消さないでください。
