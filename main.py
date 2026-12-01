#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card (a single sentence) to
/output/entry.txt. Deterministic and offline: no randomness, no network,
no timestamps, no environment input. The text is fixed in this file.
"""

import os

ENTRY = (
    "Television Remote, 2026: a wand of 47 buttons, of which its owner "
    "used four, that commanded a screen the size of a door and was lost, "
    "on average, once a week inside the sofa it faced."
)


def main() -> None:
    # The gate allows 1 to 280 UTF-8 characters; refuse to write an
    # out-of-range text rather than emit a silently invalid entry.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
