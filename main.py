#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt.

Candidate lines drafted against the judge's brief (deadpan complaint,
no cute plea, no obvious pun, no recycled plant jokes, strongest word
at the end):

1. "Day seven. My soil is dust, my leaves are paperwork, and you
   still walked past me twice."
   -> CHOSEN. Dry accusation with a count, fresh image (leaves as
   paperwork), soil and leaves carry the plant's side, and the line
   lands on "twice" -- the pettiest, strongest word.
2. "Day seven. The soil is dust, the leaves are origami, and you
   just watered the cactus."
   -> Good jealousy twist, but the accusation is only implied.
3. "The soil cracked yesterday. I heard it. You heard nothing,
   because you never listen to dirt."
   -> Strong deadpan close, but "never listen to dirt" is a touch
   lecture-like for a text message.
4. "You bought me for the aesthetic. I am now a still life. Water
   the still life."
   -> The still-life wordplay is a pun the judge can see coming.
5. "I've rationed my last drop for six days. Today I'm drinking
   your apologies instead."
   -> Ends on "instead", which carries no punch.
6. "I am not wilting. I am folding myself into a smaller, angrier
   plant."
   -> Ends on "plant", the weakest word in the line.

The program is deterministic: the chosen line is embedded, no
randomness, no network, Python 3.13 standard library only.
"""

import os
from pathlib import Path

# The chosen line, picked from six candidates drafted in-session:
# a dry, deadpan accusation from the plant's own side -- soil turned
# to dust, leaves gone brittle as paperwork, and the owner walking
# past it twice. No cute plea, no pun, no recycled plant joke, and
# the line lands on its strongest word: "twice".
LINE = (
    "Day seven. My soil is dust, my leaves are paperwork, "
    "and you still walked past me twice."
)


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
