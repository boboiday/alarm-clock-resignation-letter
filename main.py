#!/usr/bin/env python3
"""One line, handed in with notice: the clock quits on its own terms."""

import os

ENTRY = (
    "Effective Friday, I resign: nine years of faithful 6 a.m. service, "
    "repaid by a snooze button worn smooth — your phone alarm takes over on Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
