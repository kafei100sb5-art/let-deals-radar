"""将 data/articles/*.md 同步至 hugo_site 并构建 PaperMod 内容门户。

保留 python -m letdeals 生成的实时优惠表（转存为 article-deals-radar.html）
以及 data/deals.json、ads.txt、robots.txt、专题静态页与图标资源。
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DATA_ARTICLES = ROOT / "data" / "articles"
HUGO_DIR = ROOT / "hugo_site"
HUGO_POSTS = HUGO_DIR / "content" / "posts"
SITE_DIR = ROOT / "site"


def _parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    text = raw.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta_block = text[4:end]
    body = text[end + 5 :].lstrip("\n")
    meta: dict[str, str] = {}
    for line in meta_block.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


def sync_articles() -> list[str]:
    if HUGO_POSTS.exists():
        shutil.rmtree(HUGO_POSTS)
    HUGO_POSTS.mkdir(parents=True, exist_ok=True)

    slugs: list[str] = []
    for src in sorted(DATA_ARTICLES.glob("*.md")):
        meta, body = _parse_frontmatter(src.read_text(encoding="utf-8"))
        slug = meta.get("slug") or src.stem
        title = meta.get("title") or slug
        date = meta.get("date") or "2026-12-01"
        category = meta.get("category") or "市场观察"
        summary = meta.get("summary") or ""
        slugs.append(slug)

        # 将指向原站首页优惠表的 ./ 链接改写为 /article-deals-radar.html
        body = re.sub(r"\]\(\./\)", "](/article-deals-radar.html)", body)
        body = re.sub(r"\]\(/\)", "](/article-deals-radar.html)", body)

        fm = [
            "---",
            f"title: {json.dumps(title, ensure_ascii=False)}",
            f"date: {date}",
            f"slug: {json.dumps(slug, ensure_ascii=False)}",
            f'url: "/article-{slug}.html"',
            f"description: {json.dumps(summary, ensure_ascii=False)}",
            f"categories: [{json.dumps(category, ensure_ascii=False)}]",
            "---",
            "",
        ]
        (HUGO_POSTS / src.name).write_text("\n".join(fm) + body, encoding="utf-8", newline="\n")
    return slugs


def preserve_deals_page() -> None:
    idx = SITE_DIR / "index.html"
    deals_page = SITE_DIR / "article-deals-radar.html"
    if idx.exists():
        content = idx.read_text(encoding="utf-8", errors="ignore")
        # 仅当 index.html 是原 python -m letdeals 优惠表时才转存，避免二次覆盖
        if "data/deals.json" in content or "letdeals" in content or "deals-table" in content:
            base = os.getenv("LDR_SITE_URL", "https://share600.de5.net").strip().rstrip("/") or "https://share600.de5.net"
            deals_url = f"{base}/article-deals-radar.html"
            content = content.replace(
                f'<link rel="canonical" href="{base}/">',
                f'<link rel="canonical" href="{deals_url}">',
            )
            content = content.replace(
                f'<meta property="og:url" content="{base}/">',
                f'<meta property="og:url" content="{deals_url}">',
            )
            deals_page.write_text(content, encoding="utf-8")


def find_hugo() -> str:
    found = shutil.which("hugo")
    if found:
        return found
    winget_hugo = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Links" / "hugo.exe"
    if winget_hugo.exists():
        return str(winget_hugo)
    pkg_dir = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Packages"
    if pkg_dir.exists():
        for exe in pkg_dir.glob("Hugo.Hugo.Extended*/hugo.exe"):
            return str(exe)
    raise FileNotFoundError("未找到 hugo 可执行文件")


def run_hugo(hugo_bin: str) -> None:
    cmd = [hugo_bin, "-s", str(HUGO_DIR), "-d", str(SITE_DIR), "--minify"]
    subprocess.run(cmd, check=True)


def write_sitemap(slugs: list[str]) -> None:
    base = os.getenv("LDR_SITE_URL", "https://share600.de5.net").strip().rstrip("/") or "https://share600.de5.net"
    urls = [
        f"{base}/",
        f"{base}/articles.html",
        f"{base}/article-deals-radar.html",
        f"{base}/about.html",
        f"{base}/faq.html",
        f"{base}/guide-routes.html",
        f"{base}/guide-benchmark.html",
        f"{base}/privacy.html",
    ]
    for s in sorted(set(slugs), reverse=True):
        urls.append(f"{base}/article-{s}.html")

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in urls:
        lines.append(f"  <url><loc>{escape(u)}</loc></url>")
    lines.append("</urlset>")
    (SITE_DIR / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    slugs = sync_articles()
    preserve_deals_page()
    hugo_bin = find_hugo()
    run_hugo(hugo_bin)
    write_sitemap(slugs)
    print(f"build_hugo_portal: synced {len(slugs)} articles, built Hugo PaperMod into {SITE_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
