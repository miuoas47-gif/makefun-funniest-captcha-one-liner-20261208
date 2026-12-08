#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - make.fun entry.

Writes exactly one line (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): a joke about
proving you are not a robot to a CAPTCHA.

Python 3 standard library only. Takes no arguments, is deterministic,
and exits 0.
"""

import os
import sys

LINE = (
    "The CAPTCHA asked me to prove I'm not a robot, so I spent ten unpaid "
    "minutes labeling traffic lights \u2014 and failed, because the light "
    "was only *mostly* in the square."
)

MAX_CHARS = 280


def main() -> int:
    if len(LINE) > MAX_CHARS:
        raise ValueError("one-liner exceeds 280 characters")
    if "\n" in LINE:
        raise ValueError("one-liner must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    # Self-check: what landed on disk must be exactly the one line.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not hold exactly the one-liner")
    return 0


if __name__ == "__main__":
    sys.exit(main())
