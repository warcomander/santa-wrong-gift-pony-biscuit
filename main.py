#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift.

Writes one funny line in English to /output/entry.txt: Santa's excuse
for delivering the wrong gift. The pony went next door, acquired the
name Biscuit before Santa could knock, and now has legal
representation, so Santa cannot simply take him back.
"""

import os

ENTRY = (
    "Ho ho, sorry, love \u2014 next door got your pony, and by the time "
    "I knocked he was called Biscuit and had legal representation."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY) == 123, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY and "\r" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
