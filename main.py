#!/usr/bin/env python3
"""Entry for make.fun: The Useless Invention Pitch Tank.

Writes one deadpan one-line pitch for a useless everyday invention
to /output/entry.txt.
"""

import os

ENTRY = (
    "The Reverse Alarm Clock: it rings 24 hours before you need to wake up, "
    "so you get a full day of anxiety instead of a rude surprise. "
    "Never oversleep again \u2014 you'll never sleep."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
