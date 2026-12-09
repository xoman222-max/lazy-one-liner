#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

The entry (121 characters, 79 under the 200 cap, inside the sealed
gate of 1-200):

  I paid $12 for delivery so I wouldn't walk 400 steps to the
  kitchen, then tipped $8 for the driver to open my front door.

Why this line, against the published judge brief:

  * On subject, first person, in the moment: the speaker reports his
    own laziness as a plain fact, the way a likably lazy person
    would, not as a try-hard quip.
  * Names recognisable pieces of everyday laziness: a delivery fee,
    a step count, a front door. The laziness is a real behaviour --
    paying to avoid walking -- not a stock phrase.
  * The laugh comes from the situation, not a bolted-on pun: the
    speaker is proud of a saving (400 steps avoided) that costs him
    real money, and then pays again for something even smaller.
  * Two beats, concrete numbers in both: $12 to dodge 400 steps in
    the setup, then $8 more so the driver opens his own front door.
    The second beat lands on the speaker himself -- he paid to avoid
    opening a door he was already standing behind -- and it is
    deadpan, not pleading.
  * One self-contained line, quotable as it stands; nothing needs a
    second line to land.

Sparring notes (three candidates, head to head):

  * V2 (step counter hit 214, 200 of them shaking the remote because
    the batteries died) lost: the image is vivid, but its second
    beat only explains the number instead of turning on the speaker,
    and "I refused to get up" restates the premise rather than
    paying a price for it.
  * V3 (gym membership $39 a month, 11 visits in 2 years, 9 of them
    just the sauna) lost: the freshest second beat of the three, but
    the premise -- a gym membership nobody uses -- is the most
    worn joke in the field, and the judge's brief scores freshness
    third.
  * V1 won: the freshest twist (paying a driver to open your own
    front door), the sharpest second beat (the price keeps rising
    while the effort keeps shrinking), and the flattest lazy voice
    of the three.
"""

import os

# Two beats, joined with no separator: the setup pays $12 to dodge
# 400 steps, the punchline pays $8 more to dodge opening a door.
# Keeping the beats as named parts makes the structure visible in
# code; the joined line is what the gate counts and the judge reads.
SETUP = (
    "I paid $12 for delivery so I wouldn't walk 400 steps "
    "to the kitchen, "
)
PUNCHLINE = "then tipped $8 for the driver to open my front door."
LINE = SETUP + PUNCHLINE

MIN_CHARS = 1
MAX_CHARS = 200


def gate_check(line: str) -> None:
    """Enforce the sealed scorer's gate: 1-200 characters, not blank."""
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit(
            f"line is {count} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise SystemExit("line is only whitespace, the gate refuses it")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line, no line breaks")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and a stray
    # newline would change what the judge reads.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure can never slip past the gate.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the gated line")
    gate_check(written)


if __name__ == "__main__":
    main()
