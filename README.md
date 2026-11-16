# ARCH AI WIRE

未来エージェンシー株式会社 CG/AI部門の、建築CG・設計・BIM×AIの未来情報サイト。海外と日本の情報を毎朝3本、日本語で追加します。

| 場所 | 中身 |
| --- | --- |
| `data/articles.json` | 記事 |
| `data/videos.json` | 動画 |
| `data/genres.json` / `data/kinds.json` | ジャンルと記事の種類 |
| `data/site.json` | サイト名・運営者・問い合わせ先 |
| `data/source-images.json` | 元記事のリンクカード画像・YouTubeサムネの取得記録 |
| `site/template.html` | ページの見た目と表示の仕組み |
| `site/og/` | 画像がない記事のシェア用画像 |
| `site/static/` | サイトのルートにそのまま置くファイル（Search Console の確認ファイルなど） |
| `scripts/build.py` | `--public` で一般公開用の `public/` を作る。なしで確認用の `dist/index.html` |
| `scripts/fetch_source_images.py` | リンクカード画像・サムネを取ってくる（GitHub Actions で自動） |
| `docs/daily-update.md` | 毎朝の記事追加の手順 |

公開：Cloudflare Pages（ビルドコマンド `python3 scripts/build.py --public`、出力ディレクトリ `public`）
