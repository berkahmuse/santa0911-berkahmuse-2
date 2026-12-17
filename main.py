from pathlib import Path

TEXT = 'Thanks for the cookies; even the reindeer are jealous of me tonight.'


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
