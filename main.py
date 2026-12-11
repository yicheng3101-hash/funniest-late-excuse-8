#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late.

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being Late".

Writes exactly one line of text (99 characters, under the 120-character cap)
to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os
import sys

LINE = "Sorry I'm late — the man ahead of me at the bakery paid in exact change, coin by coin, from a sock."
# One line, 99 characters, well under the 120-character cap; deterministic output.

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
