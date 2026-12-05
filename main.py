#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — entry program.

Writes a single original roast line (1-180 characters) to
/output/entry.txt, per RULES.txt.
"""

import os

LINE = (
    "My Wi-Fi shows full bars, then drops the call anyway \u2014 it is not a "
    "network, it is a catfish in a router costume that ghosts me every "
    "night at 2 a.m."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"line is {len(line)} characters, must be 1-180")
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
