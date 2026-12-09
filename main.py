#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence proving its writer is definitely a human
(a specific, timestamped, self-inflicted kitchen failure) to
/output/entry.txt.
"""

ENTRY = (
    "Last Tuesday at 3:14 a.m. I burned my tongue on Indomie, "
    "apologized to the microwave, and paid for a second bowl I never even opened."
)

assert 1 <= len(ENTRY) <= 250, f"entry length {len(ENTRY)} out of range"
assert len(ENTRY.split()) <= 25, f"entry word count {len(ENTRY.split())} over 25"
_norm = ENTRY.replace("a.m.", "am")
assert _norm.count(". ") == 0 and ENTRY.endswith("."), "entry must be a single sentence"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
