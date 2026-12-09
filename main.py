#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off -- Akun 2 (@wantorieta15).

The program writes a single one-sentence excuse for arriving late to
entry.txt inside the output directory. Pure standard library, fully
deterministic: the same line every run, no network, no randomness.

The line: stuck in a lift, freed by a fireman who greets the speaker
like a repeat customer -- the reversal lands in the final clause.
"""

import os


EXCUSE = (
    "I was stuck in the lift for 23 minutes, and when the doors finally "
    "opened the fireman said, 'You again?' \u2014 apparently I'm a regular now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
