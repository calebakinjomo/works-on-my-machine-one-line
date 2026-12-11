#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single-line excuse to /output/entry.txt. The excuse is the
sentence that comes right after "it works on my machine" when the thing
very clearly does not work anywhere else.

Deterministic: no network, no randomness, no clock reads. Every run
writes the exact same 138 characters, with no trailing newline.
"""

import os

ENTRY = "because the intern clicked the deploy button twice at 4:58 p.m. and the second click overwrote the first one while the whole team watched."

OUTPUT_PATH = "/output/entry.txt"


def _validate(entry: str) -> None:
    """Enforce the bounty contract: 1-200 chars, exactly one line, UTF-8."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(entry))
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    entry.encode("utf-8")


def main() -> None:
    _validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
