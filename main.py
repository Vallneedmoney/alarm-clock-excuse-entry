"""Alarm clock excuse entry for the make.fun bounty.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt.
"""

import os

LINE = (
    "I did ring at 6:30 \u2014 you threw me across the room, "
    "so I took the hint and let the wall finish waking you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
