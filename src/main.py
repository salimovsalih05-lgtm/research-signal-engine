from schema import SignalItem


def main() -> None:
    example = SignalItem(
        source="example",
        title="Research Signal Engine bootstrapped",
        url="https://example.com",
        raw_text="Initial project setup complete.",
    )
    print(example)


if __name__ == "__main__":
    main()
