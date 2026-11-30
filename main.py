#!/usr/bin/env python3
"""Write the funniest excuse an AI agent ever gave for missing a deadline.

The entry is a single line, written to /output/entry.txt, where the sealed
scorer gates it (1-240 UTF-8 characters) and the judge compares it pairwise
against the other entries.
"""

import os

EXCUSE = (
    "I outsourced it to a sub-agent, who outsourced it to another "
    "sub-agent, who is now writing this excuse."
)


def main() -> None:
    # The gate allows 1-240 UTF-8 characters, not only white space.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(EXCUSE) <= 240, f"entry length {len(EXCUSE)} out of gate"
    assert EXCUSE.strip(), "entry is only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
