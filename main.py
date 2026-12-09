#!/usr/bin/env python3
"""Entry for make.fun bounty u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.

Writes a single sentence proving the writer is human to /output/entry.txt.
Fully deterministic: the entry is a constant string literal, no randomness,
no time, no network, no external input.
"""

import os

ENTRY = (
    "I once apologized to my rice cooker for unplugging it mid-steam, "
    "then ate the half-cooked rice anyway because throwing it away felt even ruder."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
