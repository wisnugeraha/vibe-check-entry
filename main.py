#!/usr/bin/env python3
"""Vibe Check: emit one line about the vibe of this very codebase.

The entry is a single sentence, a single line, under 200 characters.
This script validates it, writes it to /output/entry.txt, then reads
the file back and confirms it matches byte for byte.
"""

import os
import sys

ENTRY_LINE = "My codebase gives off the vibe of a pawn shop run by forty tiny Python scripts, each convinced it is the main character and none of them on speaking terms with the others."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def check_entry(line):
    """Refuse anything that breaks the competition gate."""
    if not line.strip():
        raise SystemExit("entry is blank")
    if len(line) > MAX_CHARS:
        raise SystemExit("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be one line")
    if line != line.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if line.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")


def main():
    check_entry(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_LINE:
        raise SystemExit("re-read does not match the entry")
    print("wrote and confirmed %d characters to %s" % (len(written), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
