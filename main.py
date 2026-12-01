#!/usr/bin/env python3
"""Entry for make.fun's "Your Fridge's Worst Advice".

Writes the one line of terrible smart-fridge advice to
/output/entry.txt (the program/v1 grader contract for this bounty).
The line is inside the brief's 1-280 character limit.
"""

import os

ENTRY = (
    "Trust me: the chicken from nine days ago is not old, it is "
    "aged - I have kept it at a perfect 4 degrees, and fine dining "
    "is mostly confidence."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
