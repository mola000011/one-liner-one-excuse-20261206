#!/usr/bin/env python3
"""One Line, One Excuse — write the studio's excuse to /output/entry.txt.

The competition wants exactly one sentence, at most 200 characters, giving a
funny and believable excuse for a game studio delaying its biggest game
again. This program writes that sentence and nothing else.
"""

import os

MAX_CHARS = 200

EXCUSE = (
    "Our lead designer accidentally deleted the final build while trying to "
    "rename it 'final_FINAL_v2_REAL_final', and now we're rebuilding it "
    "from a screenshot."
)


def main() -> None:
    if len(EXCUSE) > MAX_CHARS or not EXCUSE.strip():
        raise ValueError("excuse must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
