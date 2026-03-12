import xml.etree.ElementTree as ET
from urllib.parse import quote_plus
from urllib.request import urlopen

from schema import SignalItem

ARXIV_API = "https://export.arxiv.org/api/query"


def fetch_arxiv(query: str = "ai OR data engineering OR agents", max_results: int = 5) -> list[SignalItem]:
    url = (
        f"{ARXIV_API}?search_query=all:{quote_plus(query)}"
        f"&start=0&max_results={max_results}"
        f"&sortBy=submittedDate&sortOrder=descending"
    )
    with urlopen(url, timeout=20) as response:
        xml_data = response.read()

    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    items: list[SignalItem] = []

    for entry in root.findall("atom:entry", ns):
        title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip().replace("\n", " ")
        summary = (entry.findtext("atom:summary", default="", namespaces=ns) or "").strip().replace("\n", " ")
        published = entry.findtext("atom:published", default="", namespaces=ns) or None
        link = entry.findtext("atom:id", default="", namespaces=ns) or "https://arxiv.org/"
        items.append(
            SignalItem(
                source="arxiv",
                title=title,
                url=link,
                published_at=published,
                raw_text=summary,
                tags=["research", "arxiv"],
            )
        )

    return items
