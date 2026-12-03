#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes one dead-straight sales pitch to /output/entry.txt and prints it.
Standard library only; deterministic across runs.
"""

import os

PITCH = "Snow shovel, $24.99 \u2014 Dubai gets one flurry a decade, and when it comes the queue at the hardware store will be longer than the winter."


def check_written(path: str, expected: str) -> None:
    with open(path, encoding="utf-8") as handle:
        stored = handle.read()
    assert stored.strip() == expected, "stored pitch differs from the one printed"
    assert 1 <= len(expected) <= 199, "pitch outside the 1-199 character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PITCH + "\n")
    check_written("/output/entry.txt", PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
