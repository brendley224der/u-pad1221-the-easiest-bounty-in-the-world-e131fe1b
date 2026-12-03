#!/usr/bin/env python3
"""The Easiest Bounty in the World — entry program.

Writes exactly one word to /output/entry.txt: "psithurism" —
the sound of wind whispering through the trees.

Why this word: it is a real dictionary word that lands in one
breath through beauty (the whispered "psith-" is onomatopoeic,
it sounds like wind in leaves), strangeness (rare, odd silent-p
spelling, unfamiliar on first sight), and freshness (far off the
standard "most beautiful words" lists, so it is not the obvious
first word anyone would reach for). It stands alone: the sound
alone carries the meaning, no context needed.

Pure standard library only. Deterministic: the same bytes on
every run.
"""

import os

WORD = "psithurism"


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
