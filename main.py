"""Write Santa's one-line excuse for a late delivery."""

from pathlib import Path

LINE = (
    "Sorry, love — your chimney failed inspection, so I filed a "
    "variance and had to use the door like a mortal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
