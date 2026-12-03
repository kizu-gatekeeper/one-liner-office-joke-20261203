"""One-Line Office Joke Laugh-Off entry.

Writes a single original office joke to entry.txt.
The joke turns on the double meaning of "standing up for myself":
asking for a raise, and literally standing at a standing desk.
The punchline lands because "standing up for yourself" means both
demanding fair treatment and physically standing — the manager grants
the literal reading and dodges the figurative one.
"""

import os
import sys

JOKE = (
    "I asked for a raise and my manager gave me a standing desk "
    "\u2014 turns out standing up for myself was the only raise I was getting."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Gate: one line, UTF-8, 1-200 characters, not only whitespace.
    # Fail loudly with a specific reason so a bad entry never slips
    # through silently and wastes a grading slot.
    if not JOKE or not JOKE.strip():
        sys.exit("error: joke is empty or only whitespace; entry.txt would fail the gate")
    if "\n" in JOKE or "\r" in JOKE:
        sys.exit("error: joke contains a line break; it must be exactly one line")
    if not 1 <= len(JOKE) <= 200:
        sys.exit(
            f"error: joke is {len(JOKE)} characters, outside the 1-200 "
            "character gate; shorten it before submitting"
        )

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
