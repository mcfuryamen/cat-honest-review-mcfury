#!/usr/bin/env python3
"""Write the cat's honest review to $MAKEFUN_OUTPUT_DIR/entry.txt.

One line, 79 characters, no trailing newline: exactly the review text
and nothing else, so the sealed gate sees 1-120 characters of UTF-8.
"""

import os
import sys

ENTRY = "One star. He locks the door I need, opens the one I don't \u2014 calls it 'privacy'."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
