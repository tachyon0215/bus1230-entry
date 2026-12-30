#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Writes the bus's single-sentence excuse to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The gate accepts UTF-8 text of 1 to 280 characters.

The joke: the auto-announcer already called the stop, so the
bus's computer counts the rider as served. Candidates and
scoring are recorded in SELECTION.md.
"""

import os
from pathlib import Path

LINE = (
    "I saw you waving, but my announcement system had already "
    "called your stop in its calm robot voice, so on my computer "
    "you were officially served, and I don't stop twice for paperwork."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "outside the 280-character gate"
    assert LINE.strip() and "\n" not in LINE, "must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
