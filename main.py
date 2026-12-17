"""Santa's cookie note, exactly twelve words.

The joke: even the reindeer are jealous of the cookies.
"""
from pathlib import Path

TEXT = "Thanks for the cookies; even the reindeer are jealous of me tonight."


def main() -> None:
    assert len(TEXT.split()) == 12, "note must be exactly 12 words"
    assert 1 <= len(TEXT) + 1 <= 200, "outside gate 1-200"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
