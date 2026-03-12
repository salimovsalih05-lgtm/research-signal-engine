from schema import SignalItem


def fetch_arxiv() -> list[SignalItem]:
    return [
        SignalItem(
            source="arxiv",
            title="Example arXiv paper signal",
            url="https://arxiv.org/",
            raw_text="Placeholder arXiv collector output.",
            tags=["research"],
        )
    ]
