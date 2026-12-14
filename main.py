#!/usr/bin/env python3
"""The Honest Excuse: write a one-line excuse to entry.txt.

The professional surface (aligning stakeholders) leaks exactly two
real causes: the playlist ending and losing the courage to open
the spreadsheet.
"""

import os
from pathlib import Path

LINE = "Sorry boss, I was aligning stakeholders \u2014 translation: my playlist ended and I lost the courage to open the spreadsheet."


def validate(line: str) -> str:
    """Enforce the bounty gate: one line, 1-280 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
