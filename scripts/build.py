"""data/ から、サイトを作る。

- python3 scripts/build.py          → dist/index.html（確認用の1枚のHTML。画像は埋め込み）
- python3 scripts/build.py --public → public/（一般公開用。記事・動画・ジャンルごとのページ、robots.txt、sitemap.xml、404）
- 画像は元記事のリンクカード画像（og:image）・YouTube 公式サムネイル（data/source-images.json）。
  なければテンプレートがジャンル別のイメージ画像を描く
"""
from __future__ import annotations

import base64
import io
import json
import mimetypes
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def encode_image(path: Path, max_width: int = 1000) -> str:
    try:
        from PIL import Image
    except ImportError:
        mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"
        return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()
    im = Image.open(path).convert("RGB")
    if im.width > max_width:
        im = im.resize((max_width, round(im.height * max_width / im.width)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=78, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def load(name):
    return json.loads((ROOT / "data" / name).read_text())


def fill_site(html_text: str, site: dict) -> str:
    c = site.get("contact") or ""
    if c:
        href = c if c.startswith(("http://", "https://", "mailto:")) else "mailto:" + c
        contact = f'<a href="{escape(href)}">掲載内容・画像についてのご連絡はこちら</a>'
    else:
        contact = "お問い合わせ先：準備中"
    return (html_text.replace("__SITE_NAME__", escape(site["name"]))
            .replace("__OPERATOR__", escape(site["operator"]))
            .replace("__PUBLISHER__", escape(site.get("publisher", "")))
            .replace("__CONTACT_HTML__", contact))


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", action="store_true")
    public = ap.parse_args().public
    articles = load("articles.json")
    videos = load("videos.json")
    kinds = load("kinds.json")
    src_path = ROOT / "data" / "source-images.json"
    src_images = json.loads(src_path.read_text()) if src_path.exists() else {}

    for item in articles + videos:
        item.pop("sourceOgImage", None)
        s = src_images.get(item["id"])
        if s and s.get("ok") and (public or (ROOT / s["file"]).exists()):
            item["img"] = s["imageUrl"] if public else encode_image(ROOT / s["file"])
            if s["kind"] == "video":
                item["imgCredit"] = f"サムネイル：YouTube（{item.get('ch', '')}）"
            else:
                item["imgCredit"] = f"画像：{item.get('srcName', '元記事')} のリンクカード画像"
            item["imgCaption"] = None
            item["imgNd"] = s["kind"] != "video"  # 記事の画像は切り取らずに全体を表示
            item["imgSource"] = s.get("sourcePageUrl")
        else:
            item["img"] = None

    site = load("site.json")
    data = (
        ("const SITE_STATIC = true;\n" if public else "")
        + f"const SITE = {json.dumps(site, ensure_ascii=False)};\n"
        f"const KIND = {json.dumps(kinds, ensure_ascii=False)};\n"
        f"const ARTICLES = {json.dumps(articles, ensure_ascii=False)};\n"
        f"const VIDEOS = {json.dumps(videos, ensure_ascii=False)};\n"
        f"const TOOLS = {json.dumps(json.loads((ROOT / 'data' / 'tools.json').read_text()), ensure_ascii=False)};\n"
    )
    out = (ROOT / "site" / "template.html").read_text().replace("/*__DATA__*/", data)
    out = fill_site(out, site)
    n_img = sum(1 for x in articles + videos if x.get("img"))
    if public:
        from build_public import build_public
        build_public(out, articles, videos, site, ROOT)
        print(f"public/ を作成（記事 {len(articles)}、動画 {len(videos)}、画像つき {n_img}）")
        return
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist" / "index.html").write_text(out)
    print(f"dist/index.html を作成（記事 {len(articles)}、動画 {len(videos)}、画像つき {n_img}）")


if __name__ == "__main__":
    main()
