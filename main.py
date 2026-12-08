#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes one original one-line joke about office life to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``),
and prints exactly that line to stdout — nothing else.

The program is deterministic and stdlib-only. On every run it
self-checks the line before writing: 1-280 characters, a single
line, not only whitespace, no trailing whitespace, and a
byte-identical round-trip when the written file is read back.
Any failed check exits non-zero. The joke was picked from eight
drafted candidates for the judge's criteria: plainly about office
life, a twist the setup earns, a fresh concrete detail, and a
voice that sounds like a real coworker (see NOTES.md).

The file is chmod 0644 (readable by the grader); the output
directory itself is never chmodded, only the file inside it.
"""

import os
import sys

LINE = (
    "The office fridge has a sign that says 'label your food,' "
    "so I labelled mine 'evidence' \u2014 nobody touches evidence."
)


def main() -> int:
    # Self-check 1: 1-280 characters (the bounty gate).
    if not 1 <= len(LINE) <= 280:
        print(
            f"error: line is {len(LINE)} characters, must be 1-280",
            file=sys.stderr,
        )
        return 1

    # Self-check 2: a single line.
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    # Self-check 3: not only whitespace.
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1

    # Self-check 4: no trailing whitespace.
    if LINE != LINE.rstrip():
        print("error: line has trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

    # Self-check 5: byte-identical round-trip.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            print("error: round-trip mismatch", file=sys.stderr)
            return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
