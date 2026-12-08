#!/usr/bin/env python3
"""Funniest CAPTCHA one-liner.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt when the variable is unset).
Standard library only, no arguments, deterministic, exit 0.
"""

import os

LINE = (
    "I failed the 'prove you're not a robot' test because one traffic "
    "light was only *mostly* in the square, so the robot passed and I "
    "got flagged as suspiciously human."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
