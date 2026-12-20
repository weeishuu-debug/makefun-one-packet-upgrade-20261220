#!/usr/bin/env python3
"""One-line entry for the make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.

The entry is validated before it is written to /output/entry.txt: it must
be non-blank, a single line, free of leading or trailing whitespace, and
no longer than MAX_CHARS characters. The output directory is created if
needed.
"""

import os

ENTRY = (
    "Melt the seasoning packet into sizzling brown butter "
    "with a splash of noodle water, "
    "then gloss every strand in that nutty, caramelized, deeply savory sauce."
)
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str = ENTRY) -> str:
    """Return entry unchanged, or raise ValueError if it breaks a rule."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def render(entry: str = ENTRY) -> str:
    """Validate the entry and return it with a trailing newline."""
    return validate(entry) + "\n"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(render())
    print(ENTRY)


if __name__ == "__main__":
    main()
