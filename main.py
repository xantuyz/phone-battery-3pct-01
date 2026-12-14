#!/usr/bin/env python3
"""Write the phone-battery verdict line to entry.txt in the output dir."""

import os
import sys
from pathlib import Path

LINE = "You built a $386 cart, bought nothing, and at 3% I'm the only one who paid."


def pick_output_dir(argv):
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main(argv):
    words = LINE.split()
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line length {len(LINE)} outside 1..200 characters")
    if len(words) > 25:
        raise SystemExit(f"line has {len(words)} words, limit is 25")
    if "\n" in LINE or LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("line must be exactly one sentence on one line")

    out_dir = pick_output_dir(argv)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit("read-back mismatch: entry.txt does not hold the line")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
