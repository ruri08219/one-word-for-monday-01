#!/usr/bin/env python3
"""One Word for Monday — make.fun entry.

Candidate words, judged against the published naming brief
(most important first: 1) one word, no spaces, as a new name for Monday;
2) reads as a NAME, not a description, mood or joke; 3) easy to say and
remember after one hearing; 4) brisk, first-day-of-the-working-week feel;
5) slides into ordinary sentences wherever "Monday" would go):

- BEST (submitted): "Dawnday" (7 chars) — real weekday-name shape
  (root + "day", like Sunday/Monday), brisk dawn imagery for the first
  day of the working week, easy to say, memorable after one hearing,
  slides into ordinary sentences ("See you Dawnday", "Dawnday morning").
  Not a mood, not a joke, not a description. The field will flood
  gloomy mood words (Moanday, Dreaday, Grindday) and literal names
  (Startday, Firstday); Dawnday is the least-modal angle.
- Runner-up (NOT submitted): "Startday" (8 chars) — brisk and fits the
  first day, but the most obvious literal coinage; likely modal, and it
  reads slightly more like a description ("the day you start") than a
  name, so it loses on brief criterion 2.

The program writes the chosen word to /output/entry.txt.
Gate: UTF-8 text, 1 to 20 characters, not only whitespace, single word.
Revision note: this version adds a strict gate guard (alphabetic only,
1–20 chars, single word) and verifies the written file round-trips
byte-exact before exiting 0.
"""

import os
import sys

WORD = "Dawnday"
OUTDIR = "/output"
FILENAME = "entry.txt"


def valid(word):
    """Strict gate guard: one alphabetic word, 1–20 characters."""
    if not word or len(word) > 20:
        return False
    if any(ch.isspace() for ch in word):
        return False
    if not word.isalpha():
        return False
    return True


def main():
    if not valid(WORD):
        print("invalid entry word: %r" % WORD, file=sys.stderr)
        return 1
    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != WORD:
        print("round-trip mismatch: wrote %r, read back %r" % (WORD, back),
              file=sys.stderr)
        return 1
    print("wrote %r (%d chars) to %s" % (WORD, len(WORD), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
