#!/usr/bin/env python3
"""The Robots Moved In — one-line joke entry.

Deterministic and stdlib-only: writes the exact 150-character joke,
followed by a single newline, to /output/entry.txt (UTF-8).
"""

import os

JOKE = (
    "My self-driving car commutes without me, takes my parking spot, "
    "and joins standup from the driver's seat; HR just gave it my "
    "perfect-attendance bonus."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
