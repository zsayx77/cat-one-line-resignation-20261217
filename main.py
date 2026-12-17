#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters, and the
judge brief asks for one line of at most 25 words, so both limits are
checked before anything is written.
"""

import os
from pathlib import Path

LINE = (
    "Please accept my resignation, effective immediately: you came home "
    "smelling of a stranger's cat, and I refuse to be managed by a liar."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    if "\n" in line:
        raise ValueError("the resignation must be a single line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"the resignation exceeds {MAX_WORDS} words")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"the resignation must be 1 to {MAX_CHARS} characters")


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
