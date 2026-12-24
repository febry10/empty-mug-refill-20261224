#!/usr/bin/env python3
"""make.fun entry: Empty Mug, 3 PM: The Refill Text.

Writes one witty text message from an empty desk coffee mug at 3 PM,
begging its owner for an afternoon refill, to /output/entry.txt.
Python 3.13, standard library only.

Entry contract (enforced by the bounty kit):
  - Output: exactly one file, /output/entry.txt, containing the text.
  - The text must be a single line with no trailing newline.
  - The text must be under 159 characters (ours is 101).
  - The text is fixed: it is the submitted entry, so do not reword it.
    Any change to the wording changes the entry itself.
"""

import os

ENTRY_TEXT = "It's 3 PM and I'm so empty I can hear my own echo. Refill me \u2014 or I tell everyone about the 2 PM nap."

# The kit's hard ceiling for a text entry; the entry must stay under it.
MAX_ENTRY_CHARS = 159

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the entry text, guarded by the kit's contract.

    Refuses to write anything that is not a single line under
    MAX_ENTRY_CHARS characters, so a bad edit fails loudly here
    instead of producing an invalid entry file.
    """
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("entry text must be a single line")
    if len(ENTRY_TEXT) >= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry text is {len(ENTRY_TEXT)} chars, "
            f"must be under {MAX_ENTRY_CHARS}"
        )
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
