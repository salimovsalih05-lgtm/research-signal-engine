from pathlib import Path

from digest.render_markdown import render_digest
from pipeline.run_pipeline import collect_all


def main() -> None:
    items = collect_all()
    digest = render_digest(items)
    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "digest.md"
    output_path.write_text(digest, encoding="utf-8")
    print(digest)
    print(f"\nSaved digest to: {output_path}")


if __name__ == "__main__":
    main()
