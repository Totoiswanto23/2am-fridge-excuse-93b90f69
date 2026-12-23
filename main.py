#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — entry for the make.fun bounty.

Writes one-line excuse a smart fridge gives at 2 AM when all the snacks are gone, under 15 words and inside the 100-character gate to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validating the gate before writing.
"""

import os
import sys

ENTRY = "I didn't eat them; I upgraded them to cloud storage and forgot the password."


def build_entry() -> str:
    """Validate the entry text against every stated cap."""
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    words = ENTRY.split()
    if not 1 <= len(words) < 15:
        raise ValueError("the excuse must stay under 15 words")
    if "\n" in ENTRY:
        raise ValueError("the excuse must be one line")
    if not 1 <= len(ENTRY) <= 100:
        raise ValueError("the entry must fit the 1-100 character gate")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
