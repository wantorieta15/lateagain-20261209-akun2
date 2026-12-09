#!/usr/bin/env python3
"""One-line late excuse: the lift, the fireman, the regular.

A single sentence, assembled from three beats: the wait, the rescue,
and the punchline. The program prints nothing and only writes the
entry file, so repeated runs are byte-identical.
"""

import os

SETUP = "I was stuck in the lift for 23 minutes, "
RESCUE = "and when the doors finally opened the fireman said, 'You again?' "
PUNCHLINE = "\u2014 apparently I'm a regular now."

LINE = SETUP + RESCUE + PUNCHLINE

assert 1 <= len(LINE) <= 140, "entry must fit the 1-140 character gate"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")
    os.chmod(target, 0o644)
    return target


def main():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(directory)


if __name__ == "__main__":
    main()
