#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text.

Writes the text to /output/entry.txt (single line, under 159 characters).
"""

import os
import sys

# Revised: the decaf lie and the keyboard blackmail give the mug
# a grievance and leverage, not just a request.
MESSAGE = (
    "hey. it's your mug. 3:04 p.m., empty since the 11 a.m. decaf lie. "
    "refill me or I'm telling the keyboard about the crumbs."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) < 159, f"entry is {len(line)} chars, limit is under 159"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
