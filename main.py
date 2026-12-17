"""Polite production-deletion apology entry.

Writes exactly one courteous line to /output/entry.txt, with a local
output/ fallback when /output is unavailable.
"""

import os

MAX_LINE_CHARS = 200

LINE = 'Dear team, my sincerest apologies: I deleted production, entirely my fault. Please let me stay all night restoring every row, and I shall bring biscuits for the inconvenience.'


def write_entry():
    # Write exactly the one line (no trailing newline); fall back to a
    # local output/ dir if /output is unavailable or unwritable.
    text = LINE.rstrip("\r\n")
    # Guard: exactly one non-empty line, within a sane length, or fail
    # loudly instead of writing a malformed entry.
    if not text or "\n" in text or "\r" in text or len(text) > MAX_LINE_CHARS:
        raise ValueError("entry must be one non-empty line within the length limit")
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return text
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
