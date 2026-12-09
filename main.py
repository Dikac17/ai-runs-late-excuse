"""Write the entry line for 'One Line, One Excuse: The AI Runs Late'.

The program is deterministic and standard-library only: it writes one
fixed excuse line, exactly as chosen, to /output/entry.txt.
"""

import os

LINE = "Sorry I'm late — I was early in the draft, then revised myself for tone."
OUTPUT_PATH = "/output/entry.txt"


def checked_bytes(line: str) -> bytes:
    """Return the line as UTF-8 bytes after gate-shaped validation.

    The gate accepts UTF-8 text of 1 to 140 characters that is not only
    white space; the entry must also stay on a single line, so any line
    break is rejected before anything is written.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line.encode("utf-8")


def main() -> None:
    payload = checked_bytes(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
