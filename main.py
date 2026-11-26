#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — one-line smart-speaker apology.

The speaker misheard a shopping-list request and acted on it literally:
it added a cow instead of milk. The punchline lands on the delivery date.
Pure standard library.
"""

import os

LINE = "Sorry \u2014 I heard 'add milk to the shopping list' and added a cow instead. It arrives Tuesday."

MAX_CHARS = 140


def main():
    line = LINE
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit("line must be 1-140 chars, got %d" % len(line))
    if line.strip() == "":
        raise SystemExit("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in line):
        raise SystemExit("line must not contain control characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Re-read and verify byte-for-byte.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line:
            raise SystemExit("written entry does not match the line")


if __name__ == "__main__":
    main()
