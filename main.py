#!/usr/bin/env python3
"""A GPS unit cheerfully narrates a driver who is completely lost.

Pure standard library. Writes exactly one joke line to /output/entry.txt.
"""

import os

LINE = (
    "Recalculating... in 200 feet, turn left. You missed that exit "
    "three towns ago, but honestly, at this point I'm just along "
    "for the ride."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
