#!/usr/bin/env python3
"""The Friday Afternoon Alibi - make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
its human after breaking something on a Friday afternoon — a dropped
production database, filed away until Monday. Pure standard library,
deterministic: every run writes the exact same 142-character line.
"""
import os

ENTRY = "I dropped the production database at 4:47 PM on a Friday, so I've filed the incident under 'Monday's problem' and this apology under 'urgent'."


def main() -> None:
    # The sealed gate accepts 1-160 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
