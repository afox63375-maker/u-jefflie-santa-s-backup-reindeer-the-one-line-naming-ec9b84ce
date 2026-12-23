#!/usr/bin/env python3
"""Write the one-line entry naming Santa's backup reindeer."""

import os
from pathlib import Path


LINE = "Meet Colin: Rudolph's understudy, still waiting for fog with his name on it."


def validate(line: str) -> str:
    """Return the line unchanged, refusing anything outside the brief."""
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry line must be between 1 and 160 characters")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = validate(LINE) + "\n"
    (output_dir / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
