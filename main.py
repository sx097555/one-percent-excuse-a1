#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

A laptop's one-line excuse, spoken in the first person at 1% battery,
right before it dies. Writes the line to /output/entry.txt (UTF-8).

The joke's turn: the laptop is still alive, but its owner has already
started Googling its obituary on their phone.
"""

import os

ENTRY = (
    "I gave you 1,842 charges, survived three drops and one coffee "
    "\u2014 and my severance package is watching you Google "
    "'laptop won't turn on' on your phone."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text and not text.isspace(), "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars, "
          f"{len(text.split())} words): {text}")


if __name__ == "__main__":
    main()
