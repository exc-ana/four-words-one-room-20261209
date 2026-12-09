#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters) to /output/entry.txt:
one sentence of context, then the line of direct speech as it was said.

Deterministic by construction: fixed string, no randomness, no clock,
no network, no input files.
"""

import os

ENTRY = (
    "The bride's mother was right beside me. "
    "'Well, at least the food's better than the last wedding \u2014 I mean \u2014'"
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
