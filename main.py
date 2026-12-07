#!/usr/bin/env python3
"""Indonesia in One Line: one line promoting Indonesia to the world.

Writes the line to /output/entry.txt for the sealed gate (1-280
characters, one line, not only whitespace). Pure Python stdlib, no
network, deterministic.
"""

import os
import unicodedata

ENTRY = "Watch sunrise spill gold over Bromo's crater, then eat sizzling nasi goreng in a Yogyakarta alley as gamelan drifts from the temple \u2014 Indonesia doesn't invite you, it just makes staying home feel like the mistake."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 280:
        raise SystemExit("entry line must be 1-280 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise SystemExit("entry line must not contain control characters")
    # Invisible characters the gate would count as content but a reader
    # (and the judge) cannot see: Unicode format characters (category Cf,
    # e.g. zero-width space U+200B, BOM U+FEFF) and the non-breaking space
    # U+00A0, which is not ordinary whitespace yet looks identical to it.
    # The gate reads raw UTF-8 bytes, so these must be caught here.
    if any(unicodedata.category(ch) == "Cf" or ch == "\u00a0" for ch in line):
        raise SystemExit("entry line must not contain invisible format characters")
    if line != line.strip():
        raise SystemExit("entry line must not start or end with whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()
