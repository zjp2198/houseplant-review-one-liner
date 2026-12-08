#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes the one-line performance review a houseplant would give its
caretaker, in the plant's own voice, to /output/entry.txt.
One line, at most 199 characters, no dependencies, Python 3 only.
"""

import os

ENTRY = (
    "Two stars: excellent window, inconsistent management. I have filed "
    "three formal complaints via yellowing leaves and received no response."
)

MAX_CHARS = 199


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
