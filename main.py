#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio.

A one-line program for make.fun's program/v1 harness. It writes a single
dating-app bio -- the line a robot vacuum cleaner would post about
itself -- to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt``
in the grader) and also prints it to stdout.

The bio is a fixed, hand-written string: no network, no clock, no
randomness, so every run produces byte-identical output.

Three bios were drafted for this entry (see NOTES.md); the one below
is the chosen finalist.
"""

import os
import sys

# The three candidate bios drafted for this entry, each written from
# the vacuum's own point of view, each under the 160-character gate.
CANDIDATES = [
    # V1 (115 chars): the suction pun -- the most obvious vacuum gag.
    "I suck at relationships, but I am great at sucking up everything "
    "else. Swipe right - I always come back to my dock.",
    # V2 (149 chars): the domestic roommate -- warm but list-like.
    "Looking for someone to share my dust bunnies with. I clean up "
    "nice, I never leave the toilet seat up, and I only get stuck "
    "under the couch sometimes.",
    # V3 (112 chars): the sock confession -- CHOSEN. A confession, a
    # redemption arc, and a commitment, all undercut by a stair-related
    # deal-breaker. The turn lands in the final clause.
    "I ate a sock once. It was a mistake, I have grown, and I am ready "
    "to commit - as long as you do not have stairs.",
]

# The chosen bio (112 characters, one line, UTF-8, no trailing newline
# in the file). A robot vacuum confessing its one great shame -- the
# sock it ate -- then pivoting to commitment, with the twist landing
# at the end: love, but only in a stair-free home. The other two
# candidates stay in this file as documentation of the choice, never
# as output.
BIO = CANDIDATES[2]


def main() -> int:
    # Gate guard: the sealed scorer only accepts 1-160 characters of
    # non-whitespace UTF-8 text on a single line.
    if not 1 <= len(BIO) <= 160:
        print("bio must be 1-160 characters", file=sys.stderr)
        return 1
    if "\n" in BIO or BIO.strip() != BIO:
        print("bio must be one line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(BIO)
    print(BIO)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
