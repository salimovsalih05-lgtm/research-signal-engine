import re
from html import unescape
from urllib.request import Request, urlopen

from schema import SignalItem

ANTHROPIC_NEWS_URL = "https://www.anthropic.com/news"


def _strip_tags(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = unescape(text)
    return " ".join(text.split())


def fetch_blog_source(max_results: int = 5) -> list[SignalItem]:
    req = Request(ANTHROPIC_NEWS_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=20) as response:
        html = response.read().decode("utf-8", errors="ignore")

    link_pattern = re.compile(r'<a[^>]+href="(/news/[^"]+)"[^>]*>(.*?)</a>', re.DOTALL)
    seen: set[str] = set()
    items: list[SignalItem] = []

    for href, raw_text in link_pattern.findall(html):
        url = "https://www.anthropic.com" + href
        if url in seen:
            continue
        seen.add(url)
        title = _strip_tags(raw_text)
        if not title or len(title) < 8:
            continue
        items.append(
            SignalItem(
                source="anthropic-news",
                title=title,
                url=url,
                raw_text="Anthropic news signal",
                tags=["blog", "anthropic", "ai"],
            )
        )
        if len(items) >= max_results:
            break

    return items
