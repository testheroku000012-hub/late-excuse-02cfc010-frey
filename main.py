#!/usr/bin/env python3
"""Write a one-line excuse for being late to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, my toddler hid one shoe in the fridge, "
    "so I arrived smelling of cheddar and defeat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
