#!/usr/bin/env python3
"""What You'd Do With Your Last $100 - entry program.

Writes one line (1-280 characters) to /output/entry.txt.
Pure standard library; no network, no secrets, no third-party deps.
"""

import os

ENTRY = (
    "I'd spend the whole $100 on a warm winter coat for my mom \u2014 "
    "the one she keeps saying she doesn't need \u2014 then take her to "
    "a simple dinner in it, because she's spent twenty years putting everyone "
    "else first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
