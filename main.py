#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift entry: writes entry.txt for the grader."""
import os
from pathlib import Path

ENTRY = "Ho ho ho — sorry, kid: the elves labelled 'train set' and 'trumpet' in cursive, and Santa reads neither. Enjoy the 6 a.m. concerts, Mum and Dad."


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 160 characters)")


if __name__ == "__main__":
    main()
