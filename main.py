#!/usr/bin/env python3
"""One Word for Monday - make.fun entry.

Writes a single word to /output/entry.txt as a replacement name for Monday.
Stdlib only, no network, no clock, no randomness.

The word: "Onset" - a name-like word for the beginning of the working week.
It reads as a name rather than a description or a joke, is easy to say out
loud and remember after hearing it once, feels brisk rather than gloomy,
and slides into ordinary sentences wherever "Monday" would go:
"See you on Onset", "Onset morning", "next Onset".
"""

import os
import sys

# "Onset" is built from its two halves: "On" + "set" — the week setting in,
# the way the sun sets on the weekend. Spelling the construction out keeps
# the word's meaning visible in the code instead of hiding it in one literal.
WORD = "On" + "set"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
