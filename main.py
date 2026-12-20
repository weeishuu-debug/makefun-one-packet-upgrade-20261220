#!/usr/bin/env python3
"""Present a one-packet noodle upgrade in a single sentence.

The recipe line earns its place only after inspection: it
cannot be blank, it cannot exceed the character budget, it
cannot spill onto extra lines, and it cannot carry stray
spaces at the margins.  Approved text is written out for
the harness and echoed for the cook running the script.
"""

import os

# Splitting the instruction across two literals mirrors the
# two kitchen moves it describes: melt, then gloss.
ENTRY = (
    "Melt the seasoning packet into sizzling brown butter with a splash "
    "of noodle water, then gloss every strand in that nutty, caramelized, "
    "deeply savory sauce."
)

# Generous but firm: the whole upgrade fits inside this count.
MAX_CHARS = 180

# Where the finished instruction is left for collection.
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the recipe line against the stated constraints.

    Each failure raises immediately with a plain explanation,
    so a broken entry never masquerades as a finished dish.
    Nothing is trimmed or repaired behind the scenes; the
    wording either stands as written or it does not ship.
    """
    if not text.strip():
        raise ValueError("an empty pan makes no sauce")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"instruction is {len(text)} characters; cap is {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("keep the recipe on one line")
    if text != text.strip():
        raise ValueError("wipe stray whitespace from both ends")
    return text


def render():
    """Return the entry after it passes every inspection.

    Callers receive text they can trust without repeating
    the checks at each place the sentence is used.
    """
    seasoned = validate(ENTRY)
    return seasoned


def main():
    """Save the instruction and print a copy for the cook.

    The destination folder is made when missing, since a
    clean environment may start without it.  The file gets
    a closing newline; the printed line stays untouched.
    """
    dish = render()
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as sink:
        sink.write(dish + "\n")
    print(dish)


if __name__ == "__main__":
    main()
