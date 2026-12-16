#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. entry.

Writes one line: the text a cat sends at 3 A.M. It is not an
apology for waking you -- the cat has reviewed your alarm, found
it wrong, corrected it to now, and expects to be thanked. Flat
lowercase, like a real text. Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ("your alarm was set for seven. i've
# moved it to now. you're welcome."): a real alarm shows a time, so
# "said 7:00" is more specific, and a cat does not move your alarm,
# it corrects your mistake -- "corrected" is the arrogance the
# sign-off then cashes in.
LINE = "your alarm said 7:00. i've corrected it to now. you're welcome."


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not blank.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
