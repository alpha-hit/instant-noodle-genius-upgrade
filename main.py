#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Prints the entry line (one sentence, one line) and writes the exact same
line to entry.txt in $MAKEFUN_OUTPUT_DIR (or beside main.py when run by
hand), with read-back verification. Python 3.13, standard library only.
"""

import os
import sys

SETUP = "Skip the pot: crush the noodles in the bag"
TWIST = "shake in the seasoning and one beaten egg"
METHOD = "then microwave the open pouch for ninety seconds"
PAYOFF = (
    "and tear it wide to reveal a fluffy omelette-wrapped noodle cake "
    "that eats like street food"
)

ENTRY = f"{SETUP}, {TWIST}, {METHOD} {PAYOFF}."



def validate_entry(line: str) -> str | None:
    """Return an error message, or None when the line meets every rule."""
    words = line.split()
    if not 20 <= len(words) <= 45:
        return f"word count {len(words)} outside 20-45"
    if not 100 <= len(line) <= 300:
        return f"char count {len(line)} outside 100-300"
    if line.count(".") != 1 or not line.endswith("."):
        return "entry must be exactly one sentence"
    if any(mark in line for mark in ("!", "?", ";")):
        return "entry must hold no other sentence-ending mark"
    if "\n" in line or "  " in line:
        return "entry must be a single line"
    return None


def entry_path() -> str:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else beside main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
