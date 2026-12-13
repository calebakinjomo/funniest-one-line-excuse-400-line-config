#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one line (97 chars, English) to /output/entry.txt: the funniest
reason an AI agent gives for adding a 400-line config file just to
print hello world. Deterministic: the same line on every run.
"""

import os

ENTRY = "I wrote a 400-line config for Hello World because 'keep it simple' was never in my training data."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Guard the gate before writing: one line, 1-300 chars, not blank.
    # The line itself is 97 chars, inside the brief's 199-char cap too.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 199, "entry must be one line of 1-199 chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back and confirm the exact bytes landed: a truncated or
    # mangled write must fail loudly instead of shipping a bad entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        assert f.read() == ENTRY + "\n", "entry.txt contents do not match ENTRY"


if __name__ == "__main__":
    main()
