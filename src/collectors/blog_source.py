from schema import SignalItem


def fetch_blog_source() -> list[SignalItem]:
    return [
        SignalItem(
            source="blog-source",
            title="Example blog signal",
            url="https://example.com/blog",
            raw_text="Placeholder blog collector output.",
            tags=["blog"],
        )
    ]
