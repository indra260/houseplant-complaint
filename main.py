#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the houseplant's one-line text message to /output/entry.txt.

The line: after a week without water, the plant texts its owner — not
begging, not cute, but filing for divorce. Dry soil, papery leaves, and
a deadpan accusation, with the strongest word saved for the end.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 93 characters, 18 words, one line. The plant does not beg
# for water — it treats a week of neglect as grounds for divorce, and
# saves the punchline ("divorce") for the very last word.
ENTRY = (
    "Seven days without water. My soil is dust, my leaves are paper, "
    "and I have filed for divorce."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > 20:
        raise ValueError("entry must be at most 20 words, got %d"
                         % len(text.split()))
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
