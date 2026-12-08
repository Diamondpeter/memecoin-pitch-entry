#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes the chosen memecoin name + one-sentence pitch to /output/entry.txt.
The entry is a single invented coin, pitched with a completely straight face.
"""

import os

ENTRY = "ExCoin: it dumped you for a richer wallet, and you'll still take it back."

# The bounty gate: /output/entry.txt must be UTF-8 text of 1-160
# characters, not only whitespace. Check before writing so a bad
# entry can never be produced silently.
assert 1 <= len(ENTRY) <= 160, "entry outside the 1-160 character gate"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    # Deterministic: the same fixed string is written on every run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
