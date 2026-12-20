#!/usr/bin/env python3
"""One-line entry for the make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.

Writes the entry to /output/entry.txt, creating the directory if needed.
"""

import os

ENTRY = (
    "Melt the seasoning packet into sizzling brown butter with a splash of noodle water, then gloss every strand in that nutty, caramelized, deeply savory sauce."
)
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
