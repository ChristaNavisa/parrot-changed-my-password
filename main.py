#!/usr/bin/env python3
"""The Parrot Changed My Password.

Entry for make.fun competition
u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9
("The Funniest Deadline Excuse").

Writes one line of text -- the funniest excuse a human gives for
missing a deadline -- to /output/entry.txt. The line is at most
120 characters of UTF-8 text.
"""

import os

ENTRY = "My neighbour's parrot learned my password and changed it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, same rule the sealed scorer applies: 1-120 UTF-8
    # characters, not only white space.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
