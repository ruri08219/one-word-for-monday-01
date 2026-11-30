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
"""

import os
import sys

WORD = "Dawnday"


def main():
    if not WORD or len(WORD) > 20 or any(ch.isspace() for ch in WORD):
        print("invalid entry word: %r" % WORD, file=sys.stderr)
        return 1
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print("wrote %r (%d chars) to %s" % (WORD, len(WORD), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
