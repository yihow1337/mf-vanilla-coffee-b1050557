#!/usr/bin/env python3
"""Write the VELVET CREMA room-scent recipe to the output directory.

The recipe lives in entry.txt beside this script; it is the single source of
truth. Every run reads those exact bytes and writes them to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), so two runs always
produce an identical file. Standard library only, no clock, no randomness.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 800  # the gate: UTF-8 text of 1 to 800 characters, not only space


def main() -> int:
    with open(SOURCE, "rb") as fh:
        raw = fh.read()

    text = raw.decode("utf-8")  # raises if the source is not valid UTF-8
    if not text.strip():
        raise ValueError("recipe is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("recipe is %d characters, gate allows %d"
                         % (len(text), MAX_CHARS))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as fh:
        fh.write(raw)  # byte-for-byte copy, LF endings on any platform

    print("wrote %s (%d chars, %d bytes)" % (out_path, len(text), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
