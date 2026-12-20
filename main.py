#!/usr/bin/env python3
"""One-line entry for the make.fun bounty u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.

Writes the entry to /output/entry.txt, creating the directory if needed.
"""

import os

ENTRY = (
    "I not sleepy, my eyes are just resting, so one more story to keep them company, please?"
)
MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
