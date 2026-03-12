import re
from html import unescape
from urllib.request import Request, urlopen

from schema import SignalItem

TRENDING_URL = "https://github.com/trending"


def _strip_tags(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = unescape(text)
    return " ".join(text.split())


def fetch_github_trending(max_results: int = 5) -> list[SignalItem]:
    req = Request(TRENDING_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=20) as response:
        html = response.read().decode("utf-8", errors="ignore")

    article_pattern = re.compile(r"<article[^>]*class=\"Box-row\"[^>]*>(.*?)</article>", re.DOTALL)
    href_pattern = re.compile(r'<h2[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.DOTALL)
    desc_pattern = re.compile(r"<p[^>]*>(.*?)</p>", re.DOTALL)
    lang_pattern = re.compile(r'itemprop="programmingLanguage"[^>]*>(.*?)</span>', re.DOTALL)

    items: list[SignalItem] = []
    for article_html in article_pattern.findall(html)[:max_results]:
        href_match = href_pattern.search(article_html)
        if not href_match:
            continue

        href, raw_title = href_match.groups()
        title = _strip_tags(raw_title).replace(" / ", "/")
        url = "https://github.com" + href

        desc_match = desc_pattern.search(article_html)
        description = _strip_tags(desc_match.group(1)) if desc_match else ""

        lang_match = lang_pattern.search(article_html)
        lang = _strip_tags(lang_match.group(1)) if lang_match else ""

        tags = ["repo", "github-trending"]
        if lang:
            tags.append(lang.lower())

        items.append(
            SignalItem(
                source="github-trending",
                title=title,
                url=url,
                raw_text=description,
                tags=tags,
            )
        )

    return items
