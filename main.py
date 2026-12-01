"""Fortune in One Breath — one-line make.fun entry.

Judge brief (fortune, one line, for a life in 2026):
- One sentence about life in 2026 — screens, speed, uncertainty.
- Wise, memorable, and generous advice: cheap counsel, not a boast.
- Gate: 1 to 80 characters, a single line, one breath.

The chosen line leans into the brief's tension between the feed's
endless scroll and the reader's own pace: the feed will go on without
you, so healing first is not falling behind — it is the advice itself.
"""

import os

LINE = "Your feed will scroll on without you — heal first, and let it wait."

# Gate: 1 to 80 characters, single line, one breath of fortune.
MIN_LEN = 1
MAX_LEN = 80


def validate(line):
    """Check the entry against the judge's length gate (1-80 chars)."""
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(
            f"line is {len(line)} chars, gate allows {MIN_LEN}-{MAX_LEN}"
        )
    if "\n" in line:
        raise ValueError("line must be a single line, no newlines")


def main():
    # This line was chosen because it answers the brief's uncertainty
    # with permission instead of pressure: the feed does not need you,
    # so resting is not missing out — it is the fortune itself.
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
