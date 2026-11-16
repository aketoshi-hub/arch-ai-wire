# 毎朝の記事追加の手順（定期実行用）

毎朝の定期実行で Claude が行う作業の手順書です。1回で **3本** 追加します。

## サイトのスタンス（いちばん大事）
- AIで建築のつくり方と見せ方は変わった。**古い常識（従来のモデリング・レンダリングの手順や小技）の情報は載せない**
- これからの未来を読むサイト。読む人が「置いていかれない」ための情報を選ぶ
- 読者：建築設計事務所、建築CG・ビジュアライゼーションの制作者、BIM担当者。プログラミングは知らない人も多い

## 1. 記事を選ぶ
- ジャンル（`genre`）は次の7つ（`data/genres.json`）
  - `viz` AIビジュアライゼーション（画像・動画生成AI、AIレンダリング、ビジュアライゼーションの未来）
  - `cg` CG×AI（画像や言葉から3Dモデルを生成、AIモデラー、AIアセット生成、AI映像・アニメーション、Gaussian Splatting など、CG制作そのものを変えるAI）
  - `bim` 設計・BIM×AI（Revit、Archicad、Rhino/Grasshopper、Forma、生成設計、BIMと制度）
  - `tools` AIツール・アドオン（AIを積んだ新サービス・プラグイン。AIと関係ないプラグインは扱わない）
  - `agent` AIエージェント・自動化（見積・図面チェック・議事録・日報など、事務所や現場の雑務をAIに任せる）
  - `diy` 素人でもAIで作れる（Claude Code、MCP、ノーコードなど、プログラミングを知らなくてもAIに頼んで作れること）
  - `future` 未来予測・業界動向（業界の予測、大手の方針、市場、制度の先行き、イベント）
- 3本のうち、少なくとも2本は海外、1本は日本の情報にする（海外を多めに）
- なるべく直近（できれば1〜2週間以内）のニュースを選ぶ。古くても未来を読むのに外せないものは可
- `data/articles.json` と `data/videos.json` の `src` / `id` と重複しないこと
- 信頼できる発信元を優先（開発元の公式発表、AEC Magazine、Architosh、ArchDaily、Dezeen、ENR、日経クロステック、建設通信新聞、MONOist、PR TIMES、国交省など）。広告だけのページ、アフィリエイトのまとめ記事は避ける
- リンクカード画像（og:image）のある記事を優先する
- 元のページを実際に開いて読む（クラウド環境から curl はできないので web-fetch エージェントで読む）。検索結果の抜粋だけで書かない
- 動画（YouTube）もなるべく入れる（2日に1本くらい。3本とは別に足してよい）。`data/videos.json` の先頭に追加。項目：id（YouTubeの動画ID）、region、date、ch、genre、orig（元のタイトル）、t、note、impact
- 動画IDは必ず確かめる：web-fetch エージェントで https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=<ID>&format=json を読み、タイトルとチャンネル名が合っていることを確認。説明文を読めなかった動画は、タイトルから分かることだけを書く

## 2. 記事を書く（`data/articles.json` の先頭に追加）
- 項目：`id`（英小文字・数字・ハイフン。公開URLになるので後から変えない）、`region`（`jp` / `intl`）、`genre`、`kind`（`data/kinds.json` のキー）、`date`（今日）、`t`（見出し）、`lead`、`sections`（`h` と `p` の配列、または `list`）、`impact`、`src`、`srcName`、`lang`、`srcDate`、`sourceOgImage`（元ページの og:image。不明なら null）
- `impact` は「WHAT CHANGES」欄。そのニュースで仕事の何が変わるのか、何を捨てて何を始めるべきかを、編集部として言い切る（2〜4文）
- 海外の記事は日本語でまとめ直す。数字や機能、価格、日付は元のページに書いてあることだけ。ベータ・プレビュー・価格未発表などの限界も書く
- 文章の決まり：太字（**）は使わない。「つまり」「だからこそ」「重要なのは」などの決まった接続語、三つ並べ、「まず／次に／そして」、「実は」は使わない。文の長さをそろえない。言い切る
- 見出し（`t`）は、何が変わるのかが一目で分かる言い方にする

## 3. 画像
- main に push すると、GitHub Actions の「画像を集める」（`fetch-images.yml`）が自動で動き、元記事のリンクカード画像（og:image、加工なし）と YouTube 公式サムネを取ってくる。手動で dispatch はしない（二重に動いて失敗する）
- リンクカード画像がない記事は、サイトがジャンル別のイメージ画像を描く
- 10分ほど待って pull し、新しく入った画像（`images/src/<id>.jpg`）を開いて見る。サイト共通のロゴやストック写真など記事と関係ない画像なら、`data/source-images.json` のその記事を `"ok": false`、`"manualBlock": true`、`reason` 付きにして画像ファイルを消し、push する。`data/source-images.json` は indent=1 で書く

## 4. 公開
- 一般公開サイトは Cloudflare Pages。main への push で自動的に作り直される（ビルドコマンド `python3 scripts/build.py --public`、出力 `public`）。記事ページ `/articles/<id>/`、ジャンル `/genre/<key>/`、sitemap.xml も自動で増える

## 5. 報告
- 追加した3本のタイトル、写真が入ったかどうか、外した画像があればその件数を短く報告する
- 失敗した手順があれば、何が失敗したかをそのまま書く
