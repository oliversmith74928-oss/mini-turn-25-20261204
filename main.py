"""One-line plan: turn $25 into more in 7 days.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. Deterministic: repeated runs produce
byte-identical output. The gate requires 1-240 characters,
so the entry is checked before it is written.
"""

import os

ENTRY = (
    "Day 1: spend $25 on 5 used chargers at a thrift shop "
    "($5 each), test them, list at $12 each on Facebook "
    "Marketplace; sell all 5 by day 5 for $60, use $30 to buy "
    "6 more, sell by day 7 for $72; if none sell in 48h, "
    "cut to $9 or 2 for $15."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
