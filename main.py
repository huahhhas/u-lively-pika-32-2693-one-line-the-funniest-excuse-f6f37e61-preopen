#!/usr/bin/env python3
"""One-line excuse: the snooze button unionised, and management (me) lost.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
validating the competition gate first: one line, 1-160 characters.
"""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my snooze button filed for overtime, "
    "my bed approved it, and I was legally required to remain horizontal."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
