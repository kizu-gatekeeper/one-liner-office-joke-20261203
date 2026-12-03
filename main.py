#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the
directory if needed. Standard library only.
"""

import os
import sys

JOKE = (
    "I asked for a raise and my manager gave me a standing desk "
    "\u2014 turns out standing up for myself was the only raise "
    "I was getting."
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(JOKE) <= MAX_CHARS:
        print(
            f"ERROR: joke is {len(JOKE)} characters, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        sys.exit(1)
    if JOKE.strip() != JOKE or "\n" in JOKE or "\r" in JOKE:
        print(
            "ERROR: joke must be a single line with no "
            "surrounding whitespace",
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
