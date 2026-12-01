"""One-line entry for make.fun: Fortune in One Breath."""

import os

LINE = "Your feed will scroll on without you — heal first, and let it wait."

# Gate: 1 to 80 characters, single sentence, one breath of fortune.
assert 1 <= len(LINE) <= 80, f"line is {len(LINE)} chars, gate allows 1-80"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
