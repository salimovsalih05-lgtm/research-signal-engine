from schema import SignalItem


def fetch_github_trending() -> list[SignalItem]:
    return [
        SignalItem(
            source="github-trending",
            title="Example GitHub trending signal",
            url="https://github.com/trending",
            raw_text="Placeholder GitHub Trending collector output.",
            tags=["repo", "devtools"],
        )
    ]
