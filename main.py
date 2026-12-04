#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production: One Line.

Writes the one-line entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Wait — that DROP was on production? I thought the big red banner "
    "was just the database feeling festive."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back and verify the written file round-trips exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError("round-trip check failed: /output/entry.txt differs from ENTRY")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
