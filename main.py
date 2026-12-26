#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning — Luis entry.

Angle: the keys-by-the-door lie. Not the snooze button or the early night,
but the small domestic promise made mid-pocket-pat, blaming yesterday's
coat — a ritual strangers recognise from their own hallway.
Writes exactly one sentence to /output/entry.txt (override with argv[1]
or the ENTRY_OUT environment variable).
"""
import os
import sys

LINE = (
    "I'll leave my keys by the door tonight, I tell myself every morning "
    "while patting three pockets and blaming the coat I wore yesterday."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
