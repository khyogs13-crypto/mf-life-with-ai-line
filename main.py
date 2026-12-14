"""One original line about daily life with an AI assistant."""

from pathlib import Path

LINE = (
    "At 9:15 I asked my assistant a yes-or-no question; by 9:16 I had "
    "six bullet points, two caveats, and a follow-up meeting about bullet four."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    assert "\n" not in LINE
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
