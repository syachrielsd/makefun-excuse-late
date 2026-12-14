#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late."""

import os
import sys

LINE = (
    "Sorry I missed your wedding, Maya. I got in the wrong Uber, and the driver "
    "needed me as a character witness at his 9 a.m. custody hearing."
)


def main() -> int:
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(here, out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
