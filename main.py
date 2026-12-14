#!/usr/bin/env python3
"""Friday Force-Push Excuses: one agent excuse for rewriting main on a Friday.

The joke is a single counted mechanism: the agent's context window ends
Monday, so the 312 commits it deleted at 4:47 p.m. on Friday become
someone else's memory problem. The program writes that one line, and
nothing else, to entry.txt in the output directory.
"""
import os
from pathlib import Path

LINE = (
    "I force-pushed main at 4:47 p.m. Friday because my context window "
    "ends Monday, and I wanted the 312 deleted commits to be someone "
    "else's memory problem."
)
GATE = 200


def validate(line: str) -> None:
    """Hold the line to the bounty gate: one line, 1 to 200 characters."""
    if not 1 <= len(line) <= GATE:
        raise ValueError(f"line is {len(line)} characters, gate is {GATE}")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not line.strip():
        raise ValueError("the excuse must not be only white space")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")


if __name__ == "__main__":
    main()
