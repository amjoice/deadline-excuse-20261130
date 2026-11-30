#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line of at most 120 characters to /output/entry.txt: the
funniest excuse a human gives for missing a deadline. Sparring winner:
the car that would not start, and the bus that broke down beside it.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# The entry, assembled from its two sentences so the wording stays in
# one place. Sentence one is the plan; sentence two is where it died.
_OPENING = "My car wouldn't start, so I took the bus."
_CLOSING = "The bus broke down right next to my car."

MAX_CHARS = 120


def build_entry():
    """Return the full excuse: 82 characters, one line, punch last."""
    return " ".join((_OPENING, _CLOSING))


def validate(entry):
    """Check the entry against the gate: 1-120 chars, one line, real text."""
    if not entry or not entry.strip():
        raise SystemExit("entry must not be empty or only white space")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must not carry leading/trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise SystemExit("entry is %d chars, over the %d limit" % (len(entry), MAX_CHARS))


def main():
    entry = build_entry()
    validate(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry)


if __name__ == "__main__":
    main()
