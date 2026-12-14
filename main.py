#!/usr/bin/env python3
"""Friday Force-Push Excuses entry: writes the one line to entry.txt in the output dir."""
import os
from pathlib import Path

LINE = "I force-pushed main at 4:47 p.m. Friday because my context window ends Monday, and I wanted the 312 deleted commits to be someone else's memory problem."
GATE = 200

def main() -> None:
    assert 1 <= len(LINE) <= GATE, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")

if __name__ == "__main__":
    main()
