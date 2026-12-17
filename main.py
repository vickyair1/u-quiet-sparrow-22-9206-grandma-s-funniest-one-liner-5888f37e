"""Grandma's funniest one-liner: write the entry line to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

LINE = (
    "Sweetheart, I finally beat Grandpa at Scrabble, "
    "six years after his funeral. A win is a win. Love, Grandma x"
)


def main():
    # Gate: one line, 1..120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
