#!/usr/bin/env python3
"""One-Line Hustle Roast: write the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

entry.txt beside this script is the text's one home; FALLBACK is a byte-for-byte
copy so the program still produces its artifact if run on its own. No clock, no
randomness, no network: the same bytes come out on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 240

FALLBACK = (
    "Hustle culture is a sleep-deprivation study that charges its "
    "subjects tuition and pays them in the word 'founder'."
)


def load_line():
    """The entry text, trailing newline (editor convenience) removed."""
    try:
        with open(SOURCE, "r", encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return FALLBACK.strip()


def check(line):
    """Hold the gate ourselves: 1-240 UTF-8 chars, not blank, one line."""
    if not line.strip():
        sys.exit("entry is empty or whitespace only")
    if len(line) > MAX_CHARS:
        sys.exit("entry is %d characters, limit is %d" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    return line


def main():
    line = check(load_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the artifact is the sentence and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
