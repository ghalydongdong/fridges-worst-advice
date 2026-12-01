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


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
