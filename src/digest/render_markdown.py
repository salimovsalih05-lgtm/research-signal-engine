from schema import SignalItem


def render_digest(items: list[SignalItem]) -> str:
    lines = ["# Research Signal Digest", ""]
    for item in items:
        lines.append(f"## {item.title}")
        lines.append(f"- Source: {item.source}")
        lines.append(f"- Link: {item.url}")
        if item.tags:
            lines.append(f"- Tags: {', '.join(item.tags)}")
        if item.raw_text:
            lines.append(f"- Note: {item.raw_text}")
        lines.append("")
    return "\n".join(lines)
