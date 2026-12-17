#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Please accept my resignation, effective immediately: you came home "
    "smelling of a stranger's cat, and I refuse to be managed by a liar."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
