#!/usr/bin/env python3
"""make.fun entry: Empty Mug, 3 PM: The Refill Text.

Writes one witty text message from an empty desk coffee mug at 3 PM,
begging its owner for an afternoon refill, to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY_TEXT = "It's 3 PM and I'm so empty I can hear my own echo. Refill me \u2014 or I tell everyone about the 2 PM nap."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
