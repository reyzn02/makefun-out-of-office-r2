#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry.

Writes exactly one line — a painfully honest out-of-office reply —
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

LINE = (
    "I am out until Monday, and your email joins the queue I answer "
    "in order of who I would miss at the leaving do, so thank you for "
    "your patience while I rank my affections."
)


def main() -> int:
    # Gate: the line must be a single line, 1-200 characters,
    # and not only whitespace.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(
            f"error: entry must be 1-200 characters, got {len(LINE)}",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Read back and verify the file matches the line byte-for-byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        print("error: read-back verification failed", file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
