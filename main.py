#!/usr/bin/env python3
"""Write one late-reply excuse to the entry file.

The whole program is deliberately tiny: one line of plain ASCII,
well inside the 160-character cap, with no links, no handles and
no personal details. A smaller file wins ties, so nothing here is
padded and the line itself stays short enough to send as-is.
"""

import os
import sys

# The excuse. It has to read like something a person would really
# send to a friend: lightly plausible, no dead-phone alibi, and the
# laugh builds in two beats -- the brain marks a thought as sent,
# then keeps ignoring every follow-up like the matter is closed.
LINE = (
    "Sorry, I replied in my head, my brain marked it sent, "
    "and it has been ignoring follow-ups ever since."
)

MAX_CHARS = 160


def output_path():
    """Return where entry.txt belongs for this run.

    The grader mounts /output; MAKEFUN_OUTPUT_DIR lets a local run
    point somewhere writable instead, without changing the line.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check(line):
    """Refuse to write anything the gate would reject."""
    if not line or not line.strip():
        raise ValueError("the line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("the line is over the character cap")
    if "http" in line or "@" in line:
        raise ValueError("no links or handles allowed")
    line.encode("ascii")  # plain ASCII keeps byte size predictable


def main():
    check(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # One line plus a trailing newline, UTF-8, readable by anyone.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
