#!/usr/bin/env python3
"""Write the cat's one-line hotel review to $MAKEFUN_OUTPUT_DIR/entry.txt.

The review is a single line in the cat's voice, rating its human the
way a guest rates a hotel: the food, the bed, the staff, the service.
It runs on the standard library alone and writes the same bytes on
every run, so the two grading runs agree.
"""

import os
import sys

REVIEW = (
    "Room service: brown pellets, again. "
    "The bed: a warm human who snores in surround sound. "
    "The staff: mine now. "
    "Five stars, would shed here again."
)

SHORTEST = 1
LONGEST = 159


def flaw(line):
    """Name what is wrong with a candidate review, or None if it is fine."""
    if not isinstance(line, str):
        return "the review is not text"
    if len(line) < SHORTEST or len(line) > LONGEST:
        return "the review runs %d characters; the gate allows %d to %d" % (
            len(line),
            SHORTEST,
            LONGEST,
        )
    if not line.strip():
        return "the review is blank"
    if line != line.strip():
        return "the review has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "the review must stay on one line"
    return None


def save(line, folder):
    """Write the review to entry.txt inside folder and read it back."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    with open(target, "r", encoding="utf-8") as handle:
        stored = handle.read()
    if stored != line:
        raise ValueError("entry.txt came back different from the review")
    if len(stored.encode("utf-8")) != len(line.encode("utf-8")):
        raise ValueError("entry.txt came back a different length")
    return target


def run():
    """Check the review, save it, and report where it went."""
    bad = flaw(REVIEW)
    if bad is not None:
        print("invalid review: %s" % bad, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        target = save(REVIEW, folder)
    except (OSError, ValueError) as exc:
        print("could not save the review: %s" % exc, file=sys.stderr)
        return 1
    print("saved %d characters to %s" % (len(REVIEW), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
