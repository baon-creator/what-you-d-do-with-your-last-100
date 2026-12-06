#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — entry program.

Writes a single line (<=280 chars) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.
"""
import os
from pathlib import Path

ENTRY = (
    "I'd spend my last $100 on a roast-chicken dinner for my mum, cooked "
    "at home just the way she likes it, because she's fed me for free for "
    "years and this is the one bill I actually want to pay."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be one line"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
