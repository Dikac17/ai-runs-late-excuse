#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os
import sys

ENTRY = "Sorry I'm late — I was early in the draft, then revised myself for tone."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")


def main():
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
