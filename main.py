#!/usr/bin/env python3
"""Fortune in One Breath.

Writes a single fortune-cookie line for a person living in 2026
to /output/entry.txt. Python 3.13, no dependencies, no network.
"""

import os

FORTUNE = "Phone face down, one quiet hour returns more life than a thousand scrolls."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORTUNE)


if __name__ == "__main__":
    main()
