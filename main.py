#!/usr/bin/env python3
"""Santa explains the wrong gift, in one line of at most 160 chars.

The mix-up is concrete -- two similar-looking cursive labels, a train
set swapped for a trumpet -- and the cost lands on the parents, who
inherit the dawn concerts.  That delayed sting is the punchline.
"""

import os
from pathlib import Path

MAX_CHARS = 160
ENTRY = (
    "Ho ho ho — sorry, kid: the elves wrote 'train set' and 'trumpet' "
    "in cursive, and Santa reads neither. Enjoy the 6 a.m. concerts, "
    "Mum and Dad."
)


def validate(entry: str) -> None:
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_CHARS}")
    if not entry.startswith("Ho ho ho"):
        raise ValueError("Santa should open in his own voice")


def emit(entry: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    return target


def main() -> None:
    validate(ENTRY)
    emit(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} characters]")


if __name__ == "__main__":
    main()
