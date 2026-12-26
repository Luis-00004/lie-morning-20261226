#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning — Luis entry.

Angle rationale — the keys-by-the-door lie:
The mechanism is a promise split across two times of day. At night the
speaker makes a tidy, responsible plan ("leave my keys by the door
tonight"); every morning that plan is already broken, and the sentence
catches the exact second of discovery — patting three pockets, one
after another, while blaming the coat worn yesterday. The lie is not
the lost keys; it is the calm certainty that tonight will be different,
spoken by someone who is at that moment performing the same failed
ritual again. Three pockets give the scene a countable, physical
rhythm instead of an abstract claim about forgetfulness, and blaming
yesterday's coat moves the fault one day backwards so the speaker never
has to own it today.

Deliberately avoided, because the board fills with them first:
going to bed early, hitting snooze, needing coffee first, being
productive today, leaving in five minutes, and checking the phone
just once. Those are schedule lies; this is a hallway lie — small,
domestic, and recognised by strangers from their own front door.

Form: exactly one sentence, 134 characters, under the 240-character
limit, written to /output/entry.txt (override with argv[1] or the
ENTRY_OUT environment variable). No extra lines, no title in the file.
"""
import os
import sys

LINE = (
    "I'll leave my keys by the door tonight, I tell myself every morning "
    "while patting three pockets and blaming the coat I wore yesterday."
)

MAX_CHARS = 240


def validate(line: str) -> str:
    """Guard the kit constraints before anything is written.

    One sentence only: the line must end with a single full stop and
    contain no other sentence-ending punctuation. Length must stay
    within the 240-character cap. Returns the line unchanged so the
    output bytes stay exactly as locked.
    """
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    assert line.endswith("."), "sentence must end with a full stop"
    body = line[:-1]
    assert not any(mark in body for mark in ".!?"), "entry must be one sentence"
    return line


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
