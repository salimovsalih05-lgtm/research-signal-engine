from collectors.arxiv import fetch_arxiv
from collectors.blog_source import fetch_blog_source
from collectors.github_trending import fetch_github_trending
from schema import SignalItem


def collect_all() -> list[SignalItem]:
    items: list[SignalItem] = []
    items.extend(fetch_arxiv())
    items.extend(fetch_github_trending())
    items.extend(fetch_blog_source())
    return items
