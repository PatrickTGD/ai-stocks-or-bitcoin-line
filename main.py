#!/usr/bin/env python3
"""One line calling AI stocks vs Bitcoin over the next 12 months."""
import os
import sys

LIMIT = 180

# The call, with the sharp fact behind it: Bitcoin near $45k after about
# $1.9B of December spot-ETF outflows (Dec 22 reports), while Nvidia,
# already halved from its October peak, still needs flawless AI capex.
LINE = (
    "Bitcoin beats AI stocks in the next 12 months: at $45k after $1.9B "
    "of December ETF outflows its bad news is priced in, while Nvidia "
    "still needs perfect AI spending."
)


def main():
    line = LINE
    if "\n" in line or not 1 <= len(line) <= LIMIT:
        print("error: line must be one line of 1-180 chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
