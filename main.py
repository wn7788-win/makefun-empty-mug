"""Entry for make.fun: Empty Mug, 3 PM: The Refill Text."""

from pathlib import Path

TEXT = (
    "hi, it's your mug. empty since the 2 p.m. standup, i'm one meeting "
    "from becoming a pencil holder — refill me before i unionize with "
    "the stapler."
)


MAX_CHARS = 159  # this bounty's /output/entry.txt character gate


def main() -> None:
    # Guard the one-line contract before writing the entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 0 < len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
