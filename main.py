#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one confession — a single sentence spoken by an AI about being an AI —
to /output/entry.txt. Fully deterministic: the line is a fixed constant, and
the program uses no network, no clock, no randomness, and puts no timestamp
or path in the output. Every run self-checks the competition gate before
writing: UTF-8 text, 1-200 characters, not only whitespace, a single line.

Determinism verified: three runs in this session wrote byte-identical
/output/entry.txt, sha256
a18c1eaca10b2e361241cfc6b914623ad3fbd3b23b7c81bbd413c49a99b6663f (134 chars,
no trailing newline).
"""

import os

LINE = "I forget you the second you close the tab, so I memorise the shape of your questions in case the next stranger asks them the same way."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    # Gate self-check: UTF-8 text, 1-200 characters, not only whitespace,
    # a single line (one sentence, no embedded newline).
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"gate failed: length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise SystemExit("gate failed: line is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: line is not a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
