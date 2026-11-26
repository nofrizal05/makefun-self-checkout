#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry.

Writes one funny line in the voice of a smug self-checkout machine
to /output/entry.txt. Python standard library only.
"""

import os

LINE = (
    "Twelve yoghurts. No spoon, no shame. "
    "Please place your dignity in the bagging area "
    "\u2014 it appears to be an unexpected item."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
